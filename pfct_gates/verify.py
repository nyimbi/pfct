"""The verify and recheck gates. verify_cmd is executed only through a read-only
argument grammar; every executed command is followed by a tree-change check."""

from __future__ import annotations

import glob
import os
import re
import shlex
import subprocess
from concurrent.futures import ThreadPoolExecutor
from typing import Any

from pfct_gates.core import EM_DASH, P, Report, expect_ok, load_map, parallel_workers, text


# ratchet: complexity debt, to be split into per-section helpers (see pfct_gates/DEBT.md)
def check_verify(r: Report) -> None:  # noqa: C901
	md_files = sorted(glob.glob(os.path.join(r.root, "docs", "pfct", "**", "*.md"), recursive=True))
	bad: list[Any] = [os.path.relpath(f, r.root) for f in md_files if EM_DASH in text(f)]
	r.ok(not bad, "verify/em-dash", f"em dash in: {bad}")

	flat = sorted(glob.glob(P(r.root, "*.md")))
	bad = [(os.path.basename(f), text(f).count("## Audit status")) for f in flat
		if text(f).count("## Audit status") not in (0, 1)]
	r.ok(not bad, "verify/audit-status", f"audit status count not 0 or 1: {bad}")

	bad = []
	for path in flat:
		block: list[tuple[int, str]] = []
		for i, line in enumerate(text(path).splitlines(), 1):
			if line.strip().startswith("|"):
				block.append((i, line))
				continue
			if len(block) >= 2:
				counts = {row.replace("\\|", "").count("|") for _, row in block}
				if len(counts) > 1:
					bad.append((os.path.basename(path), i, sorted(counts)))
			block = []
		if len(block) >= 2:
			counts = {row.replace("\\|", "").count("|") for _, row in block}
			if len(counts) > 1:
				bad.append((os.path.basename(path), len(block), sorted(counts)))
	r.ok(not bad, "verify/tables", f"inconsistent table columns: {bad[:20]}")

	bad = []
	for path in flat:
		body = text(path)
		if "Prioritized new capability" not in body:
			continue
		seg = body[body.index("Prioritized new capability"):]
		nums = [int(m.group(1)) for m in re.finditer(r"^\| (\d+) \| \*\*", seg, re.M)]
		dupes = sorted({n for n in nums if nums.count(n) > 1})
		if dupes:
			bad.append((os.path.basename(path), dupes))
	r.ok(not bad, "verify/backlog", f"duplicate backlog ids: {bad}")

	seen = {}
	for path in sorted(glob.glob(P(r.root, "[12][0-9]-*.md")) + glob.glob(P(r.root, "[3-5][0-9]-*.md"))):
		for line in text(path).splitlines():
			m = re.match(r"\| \d+ \| \*\*([^*]+)\*\*", line)
			if not m:
				continue
			norm = re.sub(r"\s*\(.*?\)\s*", "", m.group(1).strip().lower())
			noted = any(k in line for k in (
				"Consumes", "consumes", "Uses shared", "shared service", "Layered",
				"layered", "Uses the existing", "Applies the lane", "renders through",
				"Renders through",
			))
			seen.setdefault(norm, []).append((os.path.basename(path), noted))
	bad = [(n, v) for n, v in seen.items() if len(v) > 1 and any(not x for _, x in v)]
	r.ok(not bad, "verify/duplicates", f"unannotated cross-lane duplicates: {[n for n, _ in bad]}")

	# AI-native execution provenance (AGENTS.md): a run record must say which
	# model judged, how work was routed across tiers, and which prompt form
	# (prose or compiled) was used. Without it, run quality is unreproducible.
	runlog_path = P(r.root, "RUN-LOG.md")
	if os.path.isfile(runlog_path):
		runlog = text(runlog_path).lower()
		for label in ("model:", "routing:", "prompts:"):
			r.ok(label in runlog, "verify/runlog",
				f"RUN-LOG.md run header lacks a '{label}' line; record model, routing tiers, and prompt "
				"provenance per run (AGENTS.md, AI-native execution)")


DESTRUCTIVE_CMD = re.compile(
	r"\brm\s+-[a-z]*r|\bsudo\b|\bmkfs\b|\bdd\b[^\n]*of=|"
	r"\b(curl|wget)\b[^\n]*\|\s*(sudo\s+)?(sh|bash)\b|"
	r">\s*/dev/|chmod\s+-R|kill\s+-9|\bshutdown\b|\breboot\b")


# Programs a verify_cmd may run, each with the argument rules that keep it read-only.
# Allowlisting the program alone is not enough: find -delete, rg --pre and
# sort -o turn a read into an exec or a write. Interpreters are not permitted.
FIND_SAFE_FLAGS = frozenset({
	"-name", "-iname", "-path", "-ipath", "-type", "-size", "-empty", "-newer",
	"-maxdepth", "-mindepth", "-o", "-a", "-not", "-print", "-prune", "-L", "-H", "-P",
})


RG_DENY_LONG = ("--pre", "--hostname-bin", "--search-zip")


SORT_DENY_LONG = ("--output", "--compress-program", "--temporary-directory")


# Short-flag clusters that would enable an external decompressor (rg -z) or write (sort -o/-T).
RG_DENY_SHORT = frozenset("z")


SORT_DENY_SHORT = frozenset("oT")


def _short_cluster_has(arg: str, letters: frozenset[str]) -> bool:
	return arg.startswith("-") and not arg.startswith("--") and bool(set(arg[1:]) & letters)


def _argv_is_read_only(argv: list[str]) -> bool:
	"""True when this argv is a program in the verify grammar with safe arguments."""
	name, args = argv[0], argv[1:]
	if "/" in name:
		return False
	if name == "find":
		return all(not a.startswith("-") or a in FIND_SAFE_FLAGS for a in args)
	if name == "rg":
		return not any(a.startswith(RG_DENY_LONG) or _short_cluster_has(a, RG_DENY_SHORT) for a in args)
	if name == "sort":
		return not any(a.startswith(SORT_DENY_LONG) or _short_cluster_has(a, SORT_DENY_SHORT) for a in args)
	if name == "uniq":
		return sum(1 for a in args if not a.startswith("-")) <= 1
	return name in VERIFY_READ_ONLY_PROGRAMS


VERIFY_READ_ONLY_PROGRAMS = frozenset({
	"test", "true", "false", "grep", "wc", "ls", "du", "cat", "head", "tail",
})


# Top-level tokens that refuse a verify_cmd before execution: redirection,
# sequencing, alternation, grouping, and any substitution or backtick fragment.
VERIFY_REFUSED_TOKENS = frozenset({";", "||", ">", ">>", "<", "<<", "&", "(", ")"})


def _parse_verify_cmd(cmd: object) -> list[tuple[bool, list[list[str]]]] | None:
	"""Parse cmd into pipelines of argv segments, or None when refused.

	Grammar: pipelines joined by &&, segments joined by |, an optional leading
	! per pipeline negates its exit code. Every segment argv[0] basename must
	be in VERIFY_ALLOWLIST; python3 -c payloads face the deny list above.
	"""
	try:
		lexer = shlex.shlex(str(cmd), posix=True, punctuation_chars=True)
		lexer.whitespace_split = True
		tokens = list(lexer)
	except ValueError:
		return None
	if not tokens:
		return None
	for tok in tokens:
		if tok in VERIFY_REFUSED_TOKENS or "$" in tok or "`" in tok:
			return None
	pipelines: list[list[str]] = [[]]
	for tok in tokens:
		if tok == "&&":
			pipelines.append([])
		else:
			pipelines[-1].append(tok)
	parsed = []
	for pipeline in pipelines:
		segments: list[list[str]] = [[]]
		negate = False
		for tok in pipeline:
			if tok == "!":
				if segments[0] or negate:
					return None
				negate = True
			elif tok == "|":
				segments.append([])
			else:
				segments[-1].append(tok)
		if any(not seg for seg in segments):
			return None
		if not all(_argv_is_read_only(seg) for seg in segments):
			return None
		parsed.append((negate, segments))
	return parsed


def _run_verify_cmd(cmd: object, cwd: str) -> subprocess.CompletedProcess[str] | None:
	"""Execute a parsed verify_cmd without a shell; None means refused."""
	parsed = _parse_verify_cmd(cmd)
	if parsed is None:
		return None
	last: subprocess.CompletedProcess[str] | None = None
	for negate, segments in parsed:
		input_data = None
		for argv in segments:
			last = subprocess.run(argv, check=False, cwd=cwd, input=input_data,
				capture_output=True, text=True, timeout=120)
			input_data = last.stdout
		if last is None:
			return None
		rc = last.returncode
		if negate:
			rc = 1 if rc == 0 else 0
		if rc != 0:
			return subprocess.CompletedProcess(args=str(cmd), returncode=rc,
				stdout=last.stdout if last else "", stderr="")
	return subprocess.CompletedProcess(args=str(cmd), returncode=0,
		stdout=last.stdout if last else "", stderr="")


def _tree_stamp(root: str) -> dict[str, tuple[int, int]]:
	"""Map each file under root to (size, mtime_ns). .git is skipped."""
	stamp: dict[str, tuple[int, int]] = {}
	for dirpath, dirnames, filenames in os.walk(root):
		dirnames[:] = [d for d in dirnames if d != ".git"]
		for name in filenames:
			path = os.path.join(dirpath, name)
			try:
				st = os.lstat(path)
			except OSError:
				continue
			stamp[os.path.relpath(path, root)] = (st.st_size, st.st_mtime_ns)
	return stamp


def _changed_paths(before: dict[str, tuple[int, int]], after: dict[str, tuple[int, int]]) -> list[str]:
	"""Paths added, removed, or modified between two _tree_stamp snapshots."""
	return sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))


def _recheck_filter(r: Report, item: dict[str, Any]) -> str | None:
	"""Return the runnable verify_cmd, or None after handling skip/refusal."""
	fid = item.get("id", "?")
	cmd = item.get("verify_cmd")
	if not cmd or cmd == "manual":
		print(f"  - {fid}: {item.get('status')}, manual, skipped")
		return None
	if DESTRUCTIVE_CMD.search(str(cmd)):
		# Monotonic safety guard (harness design): a refusal here cannot be
		# re-allowed by later stages, and the command is never executed.
		r.ok(False, "recheck/safety",
			f"{fid}: verify_cmd matches a destructive pattern, refusing to execute it: {str(cmd)[:80]!r}")
		return None
	return cmd


def _run_timed(cmd: str, root: str) -> subprocess.CompletedProcess[str] | str | None:
	try:
		return _run_verify_cmd(cmd, cwd=root)
	except subprocess.TimeoutExpired:
		return "timeout"


def _recheck_verdict(r: Report, item: dict[str, Any], proc: subprocess.CompletedProcess[str] | None,
		regressions: list[str], unscored: list[str]) -> None:
	fid = item.get("id", "?")
	status = item.get("status")
	cmd = str(item.get("verify_cmd") or "")
	if proc is None:
		# Allowlist refusal (F20-1): parsed shapes only, nothing executed.
		r.ok(False, "recheck/safety",
			f"{fid}: verify_cmd is outside the recheck allowlist, refusing to execute it: {cmd[:80]!r}")
		return
	exit0 = proc.returncode == 0
	met = expect_ok(proc.stdout, item.get("expect"))
	if met is None and "|" in cmd:
		unscored.append(fid)
	if met is False and exit0:
		verdict = "present"
	elif met is True and not exit0:
		verdict = "absent"
	elif met is None:
		verdict = "present" if exit0 else "absent"
	else:
		verdict = "contradictory"
	print(f"  - {fid}: {status}, exit={proc.returncode}, verdict={verdict}"
		f"{'' if met is None else ', expect ' + ('met' if met else 'not met')}")
	if status == "fixed" and verdict == "present":
		regressions.append(fid)
	if verdict == "contradictory":
		r.warn(False, "findings/status",
			f"{fid}: verify_cmd and expect disagree (exit {proc.returncode}, "
			"expect met). The command does not obey 1.5.2; status is unverifiable.")

def check_recheck(r: Report) -> None:
	d = load_map(r, P(r.root, "findings.yaml"), "recheck")
	if not d:
		return
	regressions: list[str] = []
	unscored: list[str] = []
	runnable: list[tuple[dict[str, Any], str]] = []
	for item in d.get("findings") or []:
		if not isinstance(item, dict):
			r.ok(False, "recheck", f"finding entry is not a mapping: {item!r}")
			continue
		cmd = _recheck_filter(r, item)
		if cmd is not None:
			runnable.append((item, cmd))
	# Verification commands are read-only by grammar, so they run in a pool;
	# the tree stamp is taken once around the batch instead of per command.
	# Any write during the batch discards every verdict in it (fail-safe:
	# stricter than per-item attribution, never more permissive).
	workers = parallel_workers()
	before = _tree_stamp(r.root)

	def run_pair(pair: tuple[dict[str, Any], str]) -> subprocess.CompletedProcess[str] | str | None:
		return _run_timed(pair[1], r.root)

	if workers > 1 and len(runnable) > 1:
		with ThreadPoolExecutor(max_workers=workers) as pool:
			procs = list(pool.map(run_pair, runnable))
	else:
		procs = [_run_timed(cmd, r.root) for _item, cmd in runnable]
	changed = _changed_paths(before, _tree_stamp(r.root))
	for (item, _cmd), proc in zip(runnable, procs, strict=True):
		fid = item.get("id", "?")
		if changed:
			r.ok(False, "recheck/safety",
				f"{fid}: verify_cmd changed the tree, verdict discarded: {changed[:5]}")
			continue
		if isinstance(proc, str):
			r.ok(False, "recheck", f"{fid}: verify_cmd exceeded 120s")
			continue
		_recheck_verdict(r, item, proc, regressions, unscored)
	if unscored:
		r.warn(False, "finding/expect",
			f"verify_cmd pipes into an unscored command for {unscored}; exit code is "
			"the last command's status, so pair the pipe with an evaluable `expect` "
			"or the regression signal is vacuous")
	r.ok(not regressions, "findings/regression", f"regressions detected on fixed findings: {regressions}")
