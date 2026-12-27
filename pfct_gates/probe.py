"""probe: run the target's invariants and keep them from regressing.

An invariant is a statement about the platform plus a command that exits 0
when it holds. The ledger remembers what each command has been seen to do, so
that a pass counts as proof only after the same command has failed, a pass
that later fails is a regression, and an invariant cannot quietly disappear.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import json
import os
import subprocess
import time
from typing import Any

from pfct_gates.core import P, Report, load_map, parallel_workers

SEVERITIES = ("P0", "P1", "P2", "P3")
DIMENSIONS = ("coverage", "correctness", "architecture", "delight")
TIMEOUT_SECONDS = 600
# Shell exit codes for "not executable" and "not found".
CANNOT_RUN = (126, 127)


def _run(root: str, command: str) -> str:
	"""Return "pass", "fail" or "error" (the check itself could not run)."""
	try:
		done = subprocess.run(command, check=False, shell=True, cwd=root, capture_output=True, timeout=TIMEOUT_SECONDS)
	except subprocess.TimeoutExpired:
		return "error"
	if done.returncode == 0:
		return "pass"
	return "error" if done.returncode in CANNOT_RUN else "fail"


def _entries(r: Report, data: dict[str, Any] | None) -> list[dict[str, Any]]:
	entries: list[dict[str, Any]] = []
	seen: set[str] = set()
	items: list[Any] = []
	raw_items = (data or {}).get("invariants")
	if raw_items is not None and not isinstance(raw_items, list):
		r.ok(False, "probe", f"invariants must be a list, got {type(raw_items).__name__}")
	elif raw_items is not None:
		items = raw_items
	for item in items:
		valid = (
			isinstance(item, dict)
			and all(isinstance(item.get(k), str) and item[k].strip() for k in ("id", "statement", "run"))
			and item.get("severity") in SEVERITIES
		)
		if not r.ok(valid, "probe", f"invariant needs id, statement, run and severity P0-P3: {item!r}"):
			continue
		known = item.get("dimension", "correctness") in DIMENSIONS
		if not r.ok(known, "probe", f"{item['id']}: dimension must be one of {', '.join(DIMENSIONS)}"):
			continue
		if r.ok(item["id"] not in seen, "probe", f"duplicate invariant id {item['id']}"):
			seen.add(item["id"])
			entries.append(item)
	return entries


FORM_EXTENSIONS = {".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".erb", ".twig", ".hbs", ".ejs", ".php", ".astro"}
FORM_SKIP_DIRS = {"docs", "node_modules", ".git", "__pycache__", ".venv", "tests", "test", "__tests__"}


def _source_form_files(root: str) -> list[str]:
	"""Source files containing an opening form tag, outside docs/tests/deps."""
	hits: list[str] = []
	for base, dirs, files in os.walk(root):
		dirs[:] = [d for d in dirs if d not in FORM_SKIP_DIRS and not d.startswith(".")]
		for name in files:
			if os.path.splitext(name)[1].lower() not in FORM_EXTENSIONS:
				continue
			path = os.path.join(base, name)
			try:
				with open(path, encoding="utf-8", errors="ignore") as fh:
					text = fh.read(2_000_000)
			except OSError:
				continue
			if "<form" in text.lower():
				hits.append(os.path.relpath(path, root))
	return sorted(hits)


def _security_advisory(r: Report, entries: list[dict[str, Any]]) -> None:
	"""A run with auth surfaces should carry security invariants (prompts/measure.md in the kit).

	Advisory only: the warning makes missing security evaluation visible; it
	never blocks a run.
	"""
	if any(any(tok in e["id"].lower() for tok in ("secur", "sec-", "auth")) for e in entries):
		return
	try:
		with open(os.path.join(r.root, "docs", "pfct", "aim.md"), encoding="utf-8", errors="ignore") as fh:
			aim = fh.read()
	except OSError:
		return
	low = aim.lower()
	if any(w in low for w in ("authenticat", "login", "session", "vercel", "credential", "permission", "role")):
		r.warn(False, "probe/security",
			"aim.md names auth surfaces but invariants.yaml has no security invariant; "
			"inspect the threat surface and add per-surface checks per $KIT/prompts/measure.md (Security), or record why none is needed")


def _performance_advisory(r: Report, entries: list[dict[str, Any]]) -> None:
	"""A run with operator surfaces should carry performance invariants.

	Advisory only, same discipline as the security advisory.
	"""
	if any("perf" in e["id"].lower() for e in entries):
		return
	try:
		with open(os.path.join(r.root, "docs", "pfct", "aim.md"), encoding="utf-8", errors="ignore") as fh:
			aim = fh.read()
	except OSError:
		return
	low = aim.lower()
	if any(w in low for w in ("dashboard", "queue", "console", "operate", "report", "list", "search")):
		r.warn(False, "probe/performance",
			"aim.md names operator surfaces but invariants.yaml has no performance invariant; "
			"set latency budgets at real cardinality and add checks per $KIT/prompts/measure.md (Performance), or record why none is needed")


def _architecture_advisory(r: Report, entries: list[dict[str, Any]]) -> None:
	"""A coded repo should carry a current-state architecture model (prompts/architecture.md).

	Advisory only: the warning makes a missing model visible; it never blocks.
	"""
	if os.path.isfile(P(r.root, "architecture-inventory.yaml")):
		if not os.path.isfile(P(r.root, "architecture.html")):
			r.warn(False, "probe/architecture",
				"architecture-inventory.yaml exists but docs/pfct/architecture.html (the standalone dossier) is missing; "
				"assemble it per prompts/architecture.md section 6, with detailed explanatory text per diagram")
		return
	try:
		with open(os.path.join(r.root, "docs", "pfct", "aim.md"), encoding="utf-8", errors="ignore") as fh:
			if "architecture" not in fh.read().lower():
				return
	except OSError:
		return
	r.warn(False, "probe/architecture",
		"aim.md discusses architecture but docs/pfct/architecture-inventory.yaml is missing; "
		"run the architecture investigation (prompts/architecture.md in the kit) and record component dispositions, or record why none is needed")


def _affordance_advisory(r: Report, entries: list[dict[str, Any]]) -> None:
	"""Pages should carry generated affordances (prompts/design.md 5b).

	Advisory only: the warning makes missing affordance evaluation visible; it
	never blocks a run.
	"""
	if any("afford" in e["id"].lower() for e in entries):
		return
	try:
		with open(os.path.join(r.root, "docs", "pfct", "aim.md"), encoding="utf-8", errors="ignore") as fh:
			aim = fh.read().lower()
	except OSError:
		return
	if any(w in aim for w in ("screen", "page", "form")) and "affordance" not in aim:
		r.warn(False, "probe/affordances",
			"aim.md names screens/pages/forms but records no affordance list; "
			"generate at least 20 affordances per page in aim.md (prompts/design.md 5b), adopt or reject each with a reason, "
			"and add invariants for the adopted affordances that guard facts")


def _page_census_advisory(r: Report, entries: list[dict[str, Any]]) -> None:
	"""Every page should be censused and carry an evaluation record.

	Advisory only: the warning makes uncensused pages visible; it never
	blocks a run. Satisfied by a Page census in aim.md (prompts/page.md),
	page-evaluations.yaml, or any page invariant.
	"""
	if any("page" in e["id"].lower() for e in entries):
		return
	try:
		with open(os.path.join(r.root, "docs", "pfct", "aim.md"), encoding="utf-8", errors="ignore") as fh:
			aim = fh.read().lower()
	except OSError:
		return
	if os.path.exists(os.path.join(r.root, "docs", "pfct", "page-evaluations.yaml")):
		return
	if any(w in aim for w in ("screen", "page", "form")) and "page census" not in aim:
		r.warn(False, "probe/page-census",
			"aim.md names screens/pages/forms but records no Page census; "
			"census every page in aim.md (prompts/page.md section 1 — at parity with the forms census, error and auth pages included) "
			"and record one evaluation per page in docs/pfct/page-evaluations.yaml")


def _forms_advisory(r: Report, entries: list[dict[str, Any]]) -> None:
	"""Every form in the tree should be censused and evaluated (design.md 5a).

	Advisory only by design: a run never hard-stops on forms. The warning makes
	an unevaluated or uncensused form visible so the plan can carry it.
	"""
	files = _source_form_files(r.root)
	if not files or any("form" in e["id"].lower() for e in entries):
		return
	r.warn(False, "probe/forms",
		f"{len(files)} source file(s) contain <form> but invariants.yaml has no form invariant; "
		f"census every form in aim.md (prompts/design.md 5a) and add per-form checks, or record why none is needed: "
		f"{', '.join(files[:5])}")


def _record_result(r: Report, item: dict[str, Any], result: str,
		ledger: dict[str, dict[str, Any]], scores: dict[str, list[int]],
		results: dict[str, dict[str, Any]]) -> None:
	key, label = item["id"], f"{item['id']} {item['severity']}: {item['statement']}"
	first = ledger.get(key, {})
	# A changed command must prove itself again, but the baseline stays: it describes the product at the start.
	before = first if first.get("run") == item["run"] else {}
	now = {
		"baseline": first.get("baseline", result),
		"run": item["run"],
		"seen_fail": before.get("seen_fail", False) or result == "fail",
		"seen_pass": before.get("seen_pass", False) or result == "pass",
	}
	ledger[key] = now
	results[key] = {
		"dimension": item.get("dimension", "correctness"),
		"result": result,
		"baseline": now["baseline"],
		"proven": now["seen_fail"],
	}
	score = scores.setdefault(item.get("dimension", "correctness"), [0, 0, 0])
	score[0] += result == "pass"
	score[1] += now["baseline"] == "pass"
	score[2] += 1
	if result == "error":
		r.ok(False, "probe", f"{label} (could not run: {item['run']})")
	elif result == "fail":
		r.ok(False, "probe", f"{label} ({'regression' if now['seen_pass'] else 'does not hold'})")
	else:
		r.ok(True, "probe", label)
		r.warn(now["seen_fail"], "probe", f"{key} has never been seen to fail; break the code once to prove the check works")


def check_probe(r: Report) -> dict[str, dict[str, Any]] | None:
	"""Run every invariant; return {id: {dimension, result, baseline}}."""
	path = P(r.root, "invariants.yaml")
	if not r.ok(os.path.isfile(path), "probe", "docs/pfct/invariants.yaml is missing"):
		return
	entries = _entries(r, load_map(r, path, "probe"))
	if not r.ok(bool(entries), "probe", "invariants.yaml lists no valid invariants"):
		return

	ledger_path = P(r.root, "probe-ledger.json")
	ledger: dict[str, dict[str, Any]] = {}
	if os.path.isfile(ledger_path):
		with open(ledger_path, encoding="utf-8") as fh:
			ledger = json.load(fh)

	for gone in sorted(set(ledger) - {e["id"] for e in entries}):
		r.ok(False, "probe", f"{gone} was removed from invariants.yaml; restore it, or delete its ledger entry in a reviewed commit")

	scores: dict[str, list[int]] = {}
	results: dict[str, dict[str, Any]] = {}
	started = time.monotonic()
	ordered = sorted(entries, key=lambda e: e["severity"])
	# Invariant commands are read-only by contract (verify grammar), so they
	# run in a pool; results are consumed below in the original sorted order,
	# keeping ledger and report output identical to sequential execution.
	workers = parallel_workers()

	def run_one(it: dict[str, Any]) -> str:
		return _run(r.root, it["run"])

	if workers > 1 and len(ordered) > 1:
		with ThreadPoolExecutor(max_workers=workers) as pool:
			run_results = list(pool.map(run_one, ordered))
	else:
		run_results = [_run(r.root, it["run"]) for it in ordered]
	for item, result in zip(ordered, run_results, strict=True):
		_record_result(r, item, result, ledger, scores, results)

	print(f"ran {len(entries)} checks in {time.monotonic() - started:.0f}s")
	for name in DIMENSIONS:
		if name in scores:
			passing, baseline, total = scores[name]
			print(f"{name:<13} {passing}/{total} pass (baseline {baseline}/{total})")

	with open(ledger_path, "w", encoding="utf-8") as fh:
		json.dump(ledger, fh, indent=2, sort_keys=True)
		fh.write("\n")
	_page_census_advisory(r, entries)
	_forms_advisory(r, entries)
	_affordance_advisory(r, entries)
	_architecture_advisory(r, entries)
	_security_advisory(r, entries)
	_performance_advisory(r, entries)
	return results
