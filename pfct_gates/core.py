"""Shared primitives: the Report collector, artifact readers, text and section
helpers, the expect evaluator, git and fingerprint helpers, and the vocabularies
that more than one gate reads."""

from __future__ import annotations

import copy
import hashlib
import importlib
import os
import re
import subprocess
import sys
from collections.abc import Iterable
from typing import Any, TypeGuard




EM_DASH = "\u2014"




STATUSES = {"open", "fixed", "regressed", "unverifiable", "disputed", "manual"}


FINDING_AXES = {
	"exploitability": ("anonymous", "authenticated", "insider", "none"),
	"data_class": ("identity", "sensitive", "operational", "public"),
	"reversibility": ("irreversible", "recoverable_with_effort", "trivially_reversible"),
	"blast_radius": ("platform", "tenant", "domain", "feature"),
}


# DEEP-RESEARCH.md stage 4: base credibility by kind plus the best documented
# adjustment. Corroboration raises a claim's score, never a source's own.
# The highest credibility a source of each kind may carry: its base plus the largest
# adjustment in DEEP-RESEARCH.md (stage 4).
SEARCH_LANES = ("native", "ollama", "corpus")
SOURCE_CEILINGS = {
	"regulator": 0.90, "analyst": 0.90, "review": 0.80, "review_platform": 0.80,
	"vendor_blog": 0.35, "press": 0.60, "oss": 0.70, "vendor": 0.60,
	"comparison": 0.40, "repo": 0.30, "paper": 0.85, "benchmark": 0.85,
}
# A paper is capped by how well its result was tested, not by where it appeared (docs/sota.md).
PAPER_CEILINGS = {"reproduced": 0.85, "shared_benchmark": 0.75, "self_reported": 0.55, "asserted": 0.35}
SOTA_FIELDS = ("task", "metric", "compared_with", "measured_by", "as_of", "noise", "cost",
	"conditions", "licence", "recheck_by")


FINDINGS_HEADER = re.compile(
	r"^\| ID \| Sev \| Area \| Finding \(evidence\) \| Required fix \(exact\) \| Done when \(test/metric\) \|",
	re.M,
)


FIX_PATH = re.compile(r"[A-Za-z0-9_./-]+\.(ts|tsx|js|jsx|py|rb|go|sql|yaml|yml|json|toml|md|sh)")


DB_OBJECT = re.compile(r"\b[a-z_][a-z0-9_]*\.[a-z_][a-z0-9_]*\b")


# Appendix E technique-specific sections. Advisory: 8.3 does not test these.
TECHNIQUE_SECTIONS = {
	10: ("Largest files and their risk", "Component audit", "Claim drift"),
	11: ("Contract ladder (measured)", "Silent gaps"),
	12: ("Silent-failure patterns (measured)", "Production silent-failure evidence"),
	13: ("Migration trees and applied ledger", "Unowned objects"),
	14: ("Gates and their results", "Theatre signals"),
	15: ("Deploy state machine", "Activation proof", "Dependency and platform posture"),
	16: ("Stage counts", "Drop-off analysis"),
	17: ("Index inventory", "Plan review"),
	18: ("State-coverage matrix", "Worst offenders"),
	19: ("Rendered review (route \u00d7 viewport)", "Design token census"),
}


def P(root: str, *parts: str) -> str:
	return os.path.join(root, "docs", "pfct", *parts)


# Same-invocation read cache: gates re-read the same artifacts many times
# (phases re-load inventory per phase; research and lengths both read every
# stored page). Keyed by (path, mtime_ns, size) so a file changed mid-run
# (fix/bootstrap writes between gate passes in one process) is re-read.
_TEXT_CACHE: dict[tuple[str, int, int], str] = {}
_YAML_CACHE: dict[tuple[str, int, int], Any] = {}


def _cache_key(path: str) -> tuple[str, int, int]:
	st = os.stat(path)
	return (path, st.st_mtime_ns, st.st_size)


def parallel_workers() -> int:
	"""Worker count for command execution pools (PFCT_PARALLEL, default 4)."""
	try:
		return max(1, min(16, int(os.environ.get("PFCT_PARALLEL", "4"))))
	except ValueError:
		return 4


def git_existing_shas(root: str, shas: Iterable[Any]) -> set[str]:
	"""Which of shas resolve to objects, via one cat-file --batch-check.

	One subprocess for any number of shas instead of one per commit
	(the commits/execution gates were spawning git per ledger entry).
	"""

	want = [s for s in dict.fromkeys(str(s) for s in shas if s)]
	if not want:
		return set()
	proc = subprocess.run(["git", "cat-file", "--batch-check"], input="\n".join(want) + "\n",
		check=False, cwd=root, capture_output=True, text=True)
	found: set[str] = set()
	# batch-check answers in input order, printing the RESOLVED sha: callers
	# may hold abbreviated shas, so record both the input token and the
	# resolved object name for each hit.
	for want_sha, line in zip(want, proc.stdout.splitlines(), strict=False):
		parts = line.split()
		if len(parts) >= 2 and parts[1] != "missing":
			found.add(want_sha)
			found.add(parts[0])
	return found


def text(path: str) -> str:
	if not os.path.isfile(path):
		return ""
	key = _cache_key(path)
	if key in _TEXT_CACHE:
		return _TEXT_CACHE[key]
	with open(path, encoding="utf-8") as fh:
		body = fh.read()
	if len(_TEXT_CACHE) > 1024:
		_TEXT_CACHE.clear()
	_TEXT_CACHE[key] = body
	return body


class Report:
	def __init__(self, root: str, strict: bool = False) -> None:
		self.root = root
		# --strict: gates that only advise in normal runs demand the artifact instead.
		self.strict = strict
		self.failures: list[str] = []
		self.advisories: list[str] = []
		# Failures in phases past the run's frontier: seen, not yet due, never an exit status.
		self.pending: list[str] = []
		self.passed = 0

	def ok(self, cond: bool, ref: str, msg: str) -> bool:
		if cond:
			self.passed += 1
			return True
		self.failures.append(f"[{ref}] {msg}")
		return False

	def warn(self, cond: bool, ref: str, msg: str) -> bool:
		if cond:
			self.passed += 1
		else:
			self.advisories.append(f"[{ref}] {msg}")
		return cond


def require_yaml() -> Any:
	"""Load PyYAML lazily, so a missing install fails with a hint instead of a traceback."""
	try:
		return importlib.import_module("yaml")
	except ModuleNotFoundError:
		sys.exit("pyyaml is required: python3 -m pip install pyyaml")


def load_yaml(report: Report, path: str, ref: str) -> Any:
	yaml = require_yaml()
	if not os.path.isfile(path):
		report.failures.append(f"[{ref}] missing {os.path.relpath(path, report.root)}")
		return None
	key = _cache_key(path)
	if key in _YAML_CACHE:
		return copy.deepcopy(_YAML_CACHE[key])
	try:
		with open(path, encoding="utf-8") as fh:
			data = yaml.safe_load(fh)
	except Exception as exc:
		report.failures.append(f"[{ref}] unparseable {os.path.relpath(path, report.root)}: {exc}")
		return None
	if len(_YAML_CACHE) > 1024:
		_YAML_CACHE.clear()
	_YAML_CACHE[key] = copy.deepcopy(data)
	return data


def load_map(report: Report, path: str, ref: str) -> dict[str, Any]:
	"""load_yaml for callers that treat the top level as a mapping.

	A scalar or list at the top level records one failure and yields {}
	instead of crashing the whole gate run with AttributeError/TypeError:
	one malformed artifact must not take every other gate down with it.
	"""
	data = load_yaml(report, path, ref)
	if data is None:
		return {}
	if not isinstance(data, dict):
		report.ok(False, ref,
			f"{os.path.relpath(path, report.root)} must be a mapping at top level, got {type(data).__name__}")
		return {}
	return data


def is_int(value: Any) -> TypeGuard[int]:
	return isinstance(value, int) and not isinstance(value, bool)


WEAK = re.compile(
	r"(?i)(see (the )?(scope|above|below)|as noted (above|earlier)|"
	r"measured in this run[:,]? see|refer to (the )?(scope|table|section) above|"
	r"\bTBD\b|\bFIXME\b|<[A-Za-z][^>]{4,}>)")


def section_of(body: str, heading: str) -> str | None:
	if heading not in body:
		return None
	level = len(heading) - len(heading.lstrip("#"))
	rest = body.split(heading, 1)[1]
	m = re.search(r"\n#{1,%d} " % level, rest)
	return rest[:m.start()] if m else rest


def substance(r: Report, body: str, name: str, heading: str, floor: int, ref: str) -> None:
	"""A section must say something: enough text, and no pointer to another."""
	sec = section_of(body, heading)
	if sec is None:
		r.ok(False, ref, f"{name}: missing {heading!r}")
		return
	sec = sec.strip()
	r.ok(len(sec) >= floor, ref,
		f"{name}: {heading!r} is {len(sec)} chars, floor {floor}")
	hit = WEAK.search(sec)
	r.ok(hit is None, ref,
		f"{name}: {heading!r} defers instead of stating ({hit.group(0)!r})" if hit else "")


def expect_ok(out: str | None, expect: str | None) -> bool | None:
	"""Compare captured stdout against an `expect` expression.

	Returns True, False, or None when the expression is not mechanically
	comparable. Section 1.5.2 defines `expect` as the required post-fix output,
	which is the inverse of the defect, so this is a second, independent signal.
	"""
	s = (expect or "").strip()
	body = (out or "").strip()
	if not s:
		return None
	if s == "empty":
		return body == ""
	if re.fullmatch(r"\d+", s):
		return int(body) == int(s) if re.fullmatch(r"-?\d+", body) else None
	m = re.fullmatch(r"(>=|<=|==|>|<)\s*(\d+)", s)
	if m and re.fullmatch(r"-?\d+", body):
		op, n, v = m.group(1), int(m.group(2)), int(body)
		return {">=": v >= n, "<=": v <= n, ">": v > n, "<": v < n, "==": v == n}[op]
	if s.lower() in ("on", "off"):
		return body.lower() == s.lower()
	return None


EFFORTS = ("low", "medium", "high", "xl")


def has_cycle(graph: dict[str, list[str]]) -> bool:
	state: dict[str, int] = {}

	def visit(node: str) -> bool:
		if state.get(node) == 1:
			return True
		if state.get(node) == 2:
			return False
		state[node] = 1
		for dep in graph.get(node, []):
			if visit(dep):
				return True
		state[node] = 2
		return False

	return any(visit(n) for n in list(graph))


def strip_fences(body: str) -> str:
	out: list[str] = []
	fenced = False
	for line in body.splitlines():
		if line.strip().startswith("```"):
			fenced = not fenced
			continue
		if not fenced:
			out.append(line)
	return "\n".join(out)


def declared_files(path: str) -> set[str]:
	body = text(path)
	sec = body.split("## Files touched", 1)[-1].split("\n## ", 1)[0]
	out: set[str] = set()
	for line in sec.splitlines():
		m = re.search(r"`([^`]+)`", line)
		if m:
			out.add(m.group(1))
	return out


def git_run(root: str, *args: str) -> subprocess.CompletedProcess[str]:
	return subprocess.run(["git", *args], check=False, cwd=root, capture_output=True, text=True)


def dirty_fingerprint(root: str) -> tuple[str, list[str]]:
	"""Hash the working tree outside the two docs roots.

	Captures status, the tracked diff, and the content of every untracked file,
	so a run can prove it changed nothing without requiring a clean tree first.
	"""

	def run(*args: str) -> bytes:
		return subprocess.run(["git", *args], check=False, cwd=root, capture_output=True).stdout

	excluded = ("docs/pfct/", "docs/plans/pfct/", "docs/research/")
	status = [row for row in run("status", "--porcelain", "--untracked-files=all").decode(
		"utf-8", "replace").splitlines()
		if not re.match(r'^.{2} "?docs/(pfct|plans/pfct|research)/', row)]
	diff = run("diff", "HEAD", "--", ".", ":(exclude)docs/pfct", ":(exclude)docs/plans/pfct", ":(exclude)docs/research")
	untracked = sorted(p for p in run("ls-files", "--others", "--exclude-standard").decode(
		"utf-8", "replace").splitlines() if not p.startswith(excluded))
	digest = hashlib.sha256()
	digest.update("\n".join(status).encode())
	digest.update(diff)
	for path in untracked:
		digest.update(path.encode())
		# Stream in chunks: untracked files can be large, and the digest is unchanged
		# (sha256 of the content), so existing run markers still match.
		try:
			content = hashlib.sha256()
			with open(os.path.join(root, path), "rb") as fh:
				for chunk in iter(lambda: fh.read(1 << 20), b""):
					content.update(chunk)
			digest.update(content.digest())
		except OSError:
			digest.update(b"unreadable")
	return digest.hexdigest(), [row[3:].strip().strip('"') for row in status]
