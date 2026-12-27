"""The plans gate: plan items, workstreams, open questions, and rationalization."""

from __future__ import annotations

import os
import re
from typing import Any

from pfct_gates.core import EFFORTS, P, Report, dirty_fingerprint, has_cycle, load_map, strip_fences, substance, text
from pfct_gates.handoff import HANDOFF_REL, handoff_text
from pfct_gates.lanes import kept_candidates
from pfct_gates.phases import lane_files


ITEM_SECTIONS = (
	"## Context and evidence", "## Target state", "## Decisions closed",
	"## Files touched", "## Interfaces", "## Algorithm and complexity",
	"## Implementation steps", "## Tests", "## Migration and rollback", "## Acceptance",
)


# Deliberately no "either ... or" alternative: rejected-alternative prose in a
# Decisions table is legitimate writing, not an open decision (precision fix,
# 2026-12-10: the pattern flagged ordinary either/or sentences).
OPEN_QUESTIONS = re.compile(
	r"\b(TBD|TODO|to be decided|choose between|as appropriate|"
	r"if needed|figure out|work out)\b", re.I)


def check_plans(r: Report) -> None:
	base = os.path.join(r.root, "docs", "plans", "pfct")
	r.ok(os.path.isdir(base), "plans", "missing docs/plans/pfct")
	for name in ("README.md", "plan.yaml", "milestones.md"):
		r.ok(os.path.isfile(os.path.join(base, name)), "plans",
			f"missing docs/plans/pfct/{name}")
	_plans_rationalization(r, base)
	ppath = os.path.join(base, "plan.yaml")
	if not os.path.isfile(ppath):
		return
	d = load_map(r, ppath, "plans")
	if not d:
		return
	items = d.get("items")
	if not r.ok(isinstance(items, list) and len(items) >= 1, "plans",
			"plan.yaml must contain a non-empty items list"):
		return
	assert isinstance(items, list)
	_plans_handoff(r)
	findings, fids, ckeys, src_ids = _plans_joins(r)
	graph = _plans_items(r, items, base, fids, ckeys, src_ids)
	_plans_dependencies(r, graph)
	_plans_coverage(r, items, findings)
	_plans_candidates(r, items)
	_plans_fingerprint(r, base)


def _plans_rationalization(r: Report, base: str) -> None:
	rat_path = os.path.join(base, "rationalization.md")
	rat_body = text(rat_path) if os.path.isfile(rat_path) else ""
	if r.strict:
		r.ok(os.path.isfile(rat_path), "plans",
			"missing docs/plans/pfct/rationalization.md; Phase 9 rationalization is required before execution (plans --strict)")
	if rat_body:
		for heading in ("## Completeness", "## Correctness", "## Implementability",
						"## Reliability", "## Robustness", "## Detail"):
			substance(r, rat_body, "rationalization.md", heading, 100, "plans")


def _plans_handoff(r: Report) -> None:
	# The plan ends by leaving a generated implementation prompt for the
	# implementing agent; freshness is gate-checked so it cannot go stale.
	handoff_path = os.path.join(r.root, HANDOFF_REL)
	if r.ok(os.path.isfile(handoff_path), "plans",
			f"missing {HANDOFF_REL}; leave the implementing agent a prompt: pfct-check handoff --root ."):
		with open(handoff_path, encoding="utf-8") as fh:
			r.ok(fh.read() == handoff_text(r.root), "plans",
				f"{HANDOFF_REL} is stale against plan.yaml; regenerate with pfct-check handoff --root .")


def _plans_joins(r: Report) -> tuple[list[Any], set[Any], set[Any], set[Any]]:
	fd = load_map(r, P(r.root, "findings.yaml"), "plans") or {}
	findings = fd.get("findings") or []
	fids = {x.get("id") for x in findings if isinstance(x, dict)}
	td = load_map(r, P(r.root, "capability-taxonomy.yaml"), "plans") or {}
	ckeys = {k.get("key") for k in td.get("keys") or [] if isinstance(k, dict)}
	src_ids = set()
	spath = os.path.join(r.root, "docs", "research", "sources.yaml")
	if os.path.isfile(spath):
		sd = load_map(r, spath, "plans") or {}
		if isinstance(sd, dict):
			src_ids = {s.get("id") for s in sd.get("sources") or [] if isinstance(s, dict)}
	return findings, fids, ckeys, src_ids


def _plans_items(r: Report, items: list[Any], base: str, fids: set[Any], ckeys: set[Any],
		src_ids: set[Any]) -> dict[str, list[str]]:
	ids = [it.get("id") for it in items if isinstance(it, dict)]
	r.ok(len(ids) == len(set(ids)), "plans", "plan item ids are not unique")
	graph: dict[str, list[str]] = {}
	for it in items:
		if not isinstance(it, dict):
			r.ok(False, "plans", f"plan item is not a mapping: {it!r}")
			continue
		_plan_item(r, it, base, fids, ckeys, src_ids, graph)
	return graph


def _plan_item(r: Report, it: dict[str, Any], base: str, fids: set[Any], ckeys: set[Any],
		src_ids: set[Any], graph: dict[str, list[str]]) -> None:
	pid = str(it.get("id") or "")
	need = {"id", "title", "workstream", "effort", "exit_test", "owner"}
	missing = need - set(it)
	r.ok(not missing, "plans", f"plan item {pid} missing {sorted(missing)}")
	r.ok(it.get("effort") in EFFORTS, "plans",
		f"{pid}: effort {it.get('effort')!r} not in {list(EFFORTS)}")
	r.warn(it.get("effort") != "xl", "plans", f"{pid} is XL and must be split before scheduling")
	r.ok(len(str(it.get("exit_test") or "")) >= 8, "plans",
		f"{pid}: exit_test is empty or too short to be runnable")
	f = it.get("findings") or []
	c = it.get("capabilities") or []
	cands = it.get("candidates") or []
	r.ok(bool(f) or bool(c) or bool(cands), "plans", f"{pid} cites no finding, no capability and no candidate")
	r.ok(len(c) <= 3, "plans",
		f"{pid} cites {len(c)} capabilities; an item closes at most 3. A larger set is a programme, "
		"and a programme scheduled as one item is a block waiting to happen")
	r.ok(len(f) <= 4, "plans",
		f"{pid} cites {len(f)} findings; split it so each fix has its own exit test")
	unknown_f = [x for x in f if x not in fids]
	r.ok(not unknown_f, "plans", f"{pid} cites findings not in findings.yaml: {unknown_f}")
	unknown_c = [x for x in c if x not in ckeys]
	r.ok(not unknown_c, "plans", f"{pid} cites capabilities not in the taxonomy: {unknown_c}")
	ws = it.get("workstream")
	r.ok(bool(ws) and os.path.isfile(os.path.join(base, f"{ws}.md")), "plans",
		f"{pid}: workstream {ws!r} has no docs/plans/pfct/{ws}.md")
	graph[pid] = [str(d) for d in it.get("depends_on") or []]
	_plan_item_document(r, pid, base, it, f, c, src_ids)


def _plan_item_document(r: Report, pid: str, base: str, it: dict[str, Any], f: list[Any], c: list[Any],
		src_ids: set[Any]) -> None:
	ipath = os.path.join(base, "items", f"{pid}.md")
	if not r.ok(os.path.isfile(ipath), "plans",
			f"{pid}: missing docs/plans/pfct/items/{pid}.md"):
		return
	body = text(ipath)
	for heading in ITEM_SECTIONS:
		substance(r, body, f"{pid} item", heading, 100, "plans")
	_plan_item_decisions(r, pid, body)
	sections: dict[str, str] = {}
	for heading in ITEM_SECTIONS:
		sections[heading] = body.split(heading, 1)[-1].split("\n## ", 1)[0]
	if f or c:
		ctx = sections.get("## Context and evidence", "")
		r.ok(any(x in ctx for x in f) or any(x in ctx for x in c), "plans",
			f"{pid}: ## Context and evidence cites neither its findings {f} "
			f"nor its capabilities {c}")
	_plan_item_files(r, pid, sections.get("## Files touched", ""))
	alg = sections.get("## Algorithm and complexity", "")
	r.ok("docs/research/sources/" in alg or any(sid and sid in alg for sid in src_ids), "plans",
		f"{pid}: ## Algorithm and complexity cites no archived source")
	acc = " ".join(sections.get("## Acceptance", "").split())
	et = " ".join(str(it.get("exit_test") or "").split())
	r.ok(bool(et) and et in acc, "plans",
		f"{pid}: ## Acceptance does not contain the plan.yaml exit_test")


def _plan_item_decisions(r: Report, pid: str, body: str) -> None:
	sec = body.split("## Decisions closed", 1)[-1].split("\n## ", 1)[0]
	rows = [row for row in sec.splitlines()
		if row.startswith("| ") and "---" not in row and not row.startswith("| Decision")]
	r.ok(len(rows) >= 2, "plans",
		f"{pid}: {len(rows)} decision(s) closed; two is the floor for a non-trivial item")
	for m in OPEN_QUESTIONS.finditer(strip_fences(body)):
		r.ok(False, "plans",
			f"{pid}: open decision phrase {m.group(0)!r}; close it before the item is scheduled")


def _plan_item_files(r: Report, pid: str, files_section: str) -> None:
	seen_paths: set[str] = set()
	for line in files_section.splitlines():
		m = re.search(r"`([^`]+)`", line)
		if not m or m.group(1) in seen_paths:
			continue
		seen_paths.add(m.group(1))
		tpath = m.group(1)
		if "/" not in tpath or "*" in tpath or tpath.endswith("/"):
			continue
		r.ok(os.path.exists(os.path.join(r.root, tpath)) or "new" in line.lower(), "plans",
			f"{pid}: touched path {tpath!r} does not exist and is not marked new")


def _plans_dependencies(r: Report, graph: dict[str, list[str]]) -> None:
	for pid, deps in graph.items():
		unknown = [x for x in deps if x not in graph]
		r.ok(not unknown, "plans", f"{pid} depends on unknown items {unknown}")
	r.ok(not has_cycle(graph), "plans", "dependency cycle in plan.yaml")


def _plans_coverage(r: Report, items: list[Any], findings: list[Any]) -> None:
	covered = {x for it in items if isinstance(it, dict) for x in (it.get("findings") or [])}
	required_planned: set[str] = {x.get("id") for x in findings
						if isinstance(x, dict) and x.get("status") not in ("fixed", "disputed", "unverifiable")
						and isinstance(x.get("id"), str)}
	uncovered = sorted(required_planned - covered)
	r.ok(not uncovered, "plans",
		f"findings with no plan item: {uncovered}; every finding that needs development is planned at every "
		"severity, P3 included: deferral is not a disposition (fix it, dispute it with evidence, or mark it "
		"unverifiable with named manual checks instead)")


def _plans_candidates(r: Report, items: list[Any]) -> None:
	"""Every kept innovation candidate is planned: a plan item lists it, however many there are."""
	def norm(c: object) -> str:
		return " ".join(str(c).split())
	planned = {norm(c): it.get("id") for it in items if isinstance(it, dict) for c in it.get("candidates") or []}
	pooled = {}
	for n, path in lane_files(r.root):
		if n >= 20:
			for c in kept_candidates(text(path)):
				pooled[norm(c)] = n
	for c, n in pooled.items():
		r.ok(c in planned, "plans",
			f"lane {n}: kept candidate {c[:70]!r} has no plan item; every kept candidate is planned, "
			"there is no cap (list it under `candidates:` on the item that implements it)")
	for c, pid in planned.items():
		r.ok(c in pooled, "plans",
			f"{pid}: lists candidate {c[:70]!r} that is in no lane's kept pool; copy the lane's text exactly")


def _plans_fingerprint(r: Report, base: str) -> None:
	if not os.path.isdir(os.path.join(r.root, ".git")):
		return
	tpath = os.path.join(base, "execution", "todo.yaml")
	started = False
	if os.path.isfile(tpath):
		td = load_map(r, tpath, "plans") or {}
		started = any(i.get("status") in ("done", "in_progress")
			for i in td.get("items") or [])
	if started:
		return
	current, paths = dirty_fingerprint(r.root)
	ipath = P(r.root, "intake.yaml")
	baseline = None
	iv: dict[str, Any] = {}
	if os.path.isfile(ipath):
		iv = load_map(r, ipath, "plans") or {}
		baseline = iv.get("git_baseline")
	if baseline:
		recorded = set(iv.get("git_dirty") or [])
		new_paths = sorted(set(paths) - recorded)
		if current != baseline:
			changed = new_paths or sorted(recorded & set(paths))
			r.ok(False, "plans",
				f"tree changed outside the docs roots since intake, contents or status "
				f"in: {changed[:5]}")
	else:
		r.ok(not paths, "plans", f"source modified before execution: {paths[:5]}")
