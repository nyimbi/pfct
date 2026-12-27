"""Phase gates 0 to 7 and the phase marker check. run_phases drives them in order."""

from __future__ import annotations

import glob
import os
import re
from typing import Any

from pfct_gates.core import DB_OBJECT, FINDING_AXES, FIX_PATH, P, STATUSES, Report, is_int, load_map, require_yaml, substance, text


CC_LANES = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]


# ratchet: complexity debt, to be split into per-section helpers (see pfct_gates/DEBT.md)
def phase0(r: Report) -> None:  # noqa: C901, PLR0915
	md = P(r.root, "00-inventory.md")
	r.ok(os.path.isfile(md), "phase-0", "missing 00-inventory.md")
	r.ok(os.path.isfile(P(r.root, "_templates", "lane.md")), "phase-0", "missing _templates/lane.md")
	d = load_map(r, P(r.root, "00-inventory.yaml"), "phase-0")
	if not d:
		return
	api = d.get("api") or {}
	ui = d.get("ui") or {}
	data = d.get("data") or {}
	r.ok(is_int(api.get("total")) and api["total"] >= 0, "phase-0", "api.total must be an integer >= 0")
	r.ok(is_int(ui.get("total")) and ui["total"] >= 0, "phase-0", "ui.total must be an integer >= 0")
	r.ok(is_int(data.get("schemas")) and data["schemas"] >= 0, "phase-0", "data.schemas must be an integer >= 0")
	r.ok(bool(str(d.get("stack") or "").strip()), "phase-0", "stack is empty; name the stack the inventory is based on")
	r.ok(isinstance(api.get("unassigned"), list), "phase-0",
		"api.unassigned missing; list every unit no domain claimed, or an explicit empty list")
	api_domains = api.get("domains")
	r.ok(isinstance(api_domains, dict) and bool(api_domains), "phase-0",
		"api.domains missing; Phase 0 must dissect the surface into named domains (DISSECTION.md)")
	if isinstance(api_domains, dict):
		units_sum = 0
		mut_sum = 0
		for name in sorted(api_domains):
			row = api_domains[name]
			r.ok(isinstance(row, dict), "phase-0", f"domain {name!r} is not a mapping with units and derivation")
			if not isinstance(row, dict):
				continue
			r.ok(bool(str(row.get("derivation") or "").strip()), "phase-0",
				f"domain {name!r} has no derivation; record which rung of the DISSECTION.md ladder produced it")
			r.ok(row.get("confidence") in ("measured", "inferred", "unknown"), "phase-0",
				f"domain {name!r} confidence {row.get('confidence')!r} not measured, inferred, or unknown")
			r.ok(isinstance(row.get("tables"), list), "phase-0",
				f"domain {name!r} tables must be a list: owned tables, empty when none, shared tables named in the lane instead of force-assigned")
			modules = row.get("modules")
			r.ok(isinstance(modules, list) and len(modules) >= 1, "phase-0",
				f"domain {name!r} has no modules list; dissect into modules/components/subcomponents (DISSECTION.md, Unit taxonomy)")
			for mod in modules if isinstance(modules, list) else []:
				if not isinstance(mod, dict):
					r.ok(False, "phase-0", f"domain {name!r} module is not a mapping")
					continue
				r.ok(bool(str(mod.get("name") or "").strip()) and bool(str(mod.get("path") or "").strip()), "phase-0",
					f"domain {name!r} module {mod.get('name')!r} needs name and path")
				comps = mod.get("components")
				r.ok(isinstance(comps, list) and len(comps) >= 1, "phase-0",
					f"domain {name!r} module {mod.get('name')!r} has no components; every module breaks into named components (DISSECTION.md, Unit taxonomy)")
				for comp in comps if isinstance(comps, list) else []:
					if not isinstance(comp, dict):
						r.ok(False, "phase-0", f"domain {name!r} component is not a mapping")
						continue
					r.ok(bool(str(comp.get("name") or "").strip()), "phase-0",
						f"domain {name!r} component has no name")
					r.ok(isinstance(comp.get("subcomponents", []), list), "phase-0",
						f"domain {name!r} component {comp.get('name')!r} subcomponents must be a list")
			if is_int(row.get("units")):
				units_sum += row["units"]
			if is_int(row.get("mutating")):
				mut_sum += row["mutating"]
		for u in api.get("unassigned") or []:
			if isinstance(u, dict) and is_int(u.get("units")):
				units_sum += u["units"]
		if is_int(api.get("total")):
			r.ok(units_sum == api["total"], "phase-0",
				f"api domain units sum {units_sum} != api.total {api['total']}; "
				"units no domain claimed belong in api.unassigned, not in the arithmetic gap")
		if is_int(api.get("mutating_total")):
			r.ok(mut_sum == api["mutating_total"], "phase-0",
				f"api domain mutating sum {mut_sum} != api.mutating_total {api['mutating_total']}")
	ui_domains = ui.get("domains")
	if isinstance(ui_domains, dict) and ui_domains and is_int(ui.get("total")):
		ok_ui = all(is_int(v) for v in ui_domains.values())
		r.ok(ok_ui, "phase-0", "ui.domains values must be integer unit counts")
		if ok_ui:
			r.ok(sum(ui_domains.values()) == ui["total"], "phase-0",
				f"ui domain units sum {sum(ui_domains.values())} != ui.total {ui['total']}")
	users = load_map(r, P(r.root, "00-users.yaml"), "phase-0")
	if users:
		if not isinstance(users, dict):
			users = dict[str, Any]()
		segments = users.get("segments") or []
		jobs = users.get("jobs") or []
		pains = users.get("pains") or []
		r.ok(isinstance(segments, list) and len(segments) >= 1, "phase-0",
			"00-users.yaml: at least one user segment required (USERS.md); operators and admins are users too")
		seg_ids = set()
		for s in segments if isinstance(segments, list) else []:
			if not isinstance(s, dict):
				r.ok(False, "phase-0", "00-users.yaml segment is not a mapping")
				continue
			sid = s.get("id")
			r.ok(bool(sid) and sid not in seg_ids, "phase-0", f"00-users segment id {sid!r} missing or duplicated")
			if sid:
				seg_ids.add(sid)
			r.ok(bool(str(s.get("evidence") or "").strip()), "phase-0",
				f"00-users segment {sid!r} has no evidence; an asserted segment with no repo or prod evidence is invented (USERS.md)")
			r.ok(s.get("strength") in ("measured", "reported", "inferred"), "phase-0",
				f"00-users segment {sid!r} strength {s.get('strength')!r} not measured, reported, or inferred")
		r.ok(isinstance(jobs, list) and len(jobs) >= 1, "phase-0",
			"00-users.yaml: at least one job-to-be-done required (USERS.md)")
		job_ids = set()
		for j in jobs if isinstance(jobs, list) else []:
			if not isinstance(j, dict):
				r.ok(False, "phase-0", "00-users.yaml job is not a mapping")
				continue
			jid = j.get("id")
			r.ok(bool(jid) and jid not in job_ids, "phase-0", f"00-users job id {jid!r} missing or duplicated")
			if jid:
				job_ids.add(jid)
			r.ok(j.get("segment") in seg_ids, "phase-0",
				f"00-users job {jid!r} segment {j.get('segment')!r} is not a declared segment")
			r.ok(bool(str(j.get("evidence") or "").strip()), "phase-0",
				f"00-users job {jid!r} has no evidence")
			r.ok(j.get("strength") in ("measured", "reported", "inferred"), "phase-0",
				f"00-users job {jid!r} strength {j.get('strength')!r} not measured, reported, or inferred")
		r.ok(isinstance(pains, list), "phase-0",
			"00-users.yaml pains must be a list; empty only after named searches found none, recorded in the inventory narrative")
		for pain in pains if isinstance(pains, list) else []:
			if not isinstance(pain, dict):
				r.ok(False, "phase-0", "00-users.yaml pain is not a mapping")
				continue
			pid = pain.get("id")
			r.ok(pain.get("job") in job_ids, "phase-0",
				f"00-users pain {pid!r} job {pain.get('job')!r} is not a declared job")
			r.ok(bool(str(pain.get("evidence") or "").strip()), "phase-0",
				f"00-users pain {pid!r} has no evidence; a pain without evidence is a persona flavour text")
			r.ok(pain.get("strength") in ("measured", "reported", "inferred"), "phase-0",
				f"00-users pain {pid!r} strength {pain.get('strength')!r} not measured, reported, or inferred")
	body = text(md)
	for heading in ("## Stack", "## API surface", "## Data layer"):
		r.ok(heading in body, "phase-0", f"00-inventory.md missing {heading!r}")


def phase1(r: Report) -> None:
	d = load_map(r, P(r.root, "01-controls.yaml"), "phase-1")
	r.ok(os.path.isfile(P(r.root, "01-controls.md")), "phase-1", "missing 01-controls.md")
	if d:
		domains = d.get("domains") or {}
		r.ok(len(domains) == d.get("domain_count"), "phase-1",
			f"domain_count {d.get('domain_count')} != {len(domains)} rows")
		need = {"mutating", "csrf", "rls", "broad", "ddl"}
		for name in sorted(domains):
			missing = need - set(domains[name] or {})
			r.ok(not missing, "phase-1", f"01-controls.yaml domain {name!r} missing {sorted(missing)}")
	body = text(P(r.root, "01-controls.md"))
	r.ok("file-level" in body, "phase-1", "01-controls.md missing the 'file-level' caveat")
	r.ok("Systemic reading" in body, "phase-1", "01-controls.md missing 'Systemic reading'")


def phase2(r: Report) -> None:
	md = P(r.root, "02-prod-evidence.md")
	if not r.ok(os.path.isfile(md), "phase-2", "missing 02-prod-evidence.md"):
		return
	body = text(md)
	sessions = sorted(glob.glob(P(r.root, "evidence", "*.yaml")))
	if not sessions:
		r.ok("degraded" in body, "phase-2",
			"no evidence session and 02-prod-evidence.md does not record a degradation")
		return
	for path in sessions:
		s = load_map(r, path, "phase-2")
		if not s:
			continue
		r.ok(s.get("read_only") is True, "phase-2", f"{os.path.basename(path)} read_only is not true")
		r.ok(len(s.get("measurements") or []) >= 1, "phase-2",
			f"{os.path.basename(path)} has no measurements")
	for heading in ("## Fixture register", "## Freshness register"):
		r.ok(heading in body, "phase-2", f"02-prod-evidence.md missing {heading!r}")


def phase3(r: Report) -> None:
	md = P(r.root, "03-lanes.md")
	r.ok(os.path.isfile(md), "phase-3", "missing 03-lanes.md")
	d = load_map(r, P(r.root, "03-lanes.yaml"), "phase-3")
	if d:
		r.ok(len(d.get("cross_cutting") or []) == 10, "phase-3", "cross_cutting must list 10 lanes")
		domains = d.get("domain") or {}
		for key in sorted(domains):
			row = domains[key] or {}
			missing = {"risk_score", "coverage"} - set(row)
			r.ok(not missing, "phase-3", f"03-lanes.yaml lane {key} missing {sorted(missing)}")
			r.ok(row.get("coverage") in ("deep", "standard", "inventory-only"), "phase-3",
				f"lane {key} coverage {row.get('coverage')!r} not deep, standard, or inventory-only")
			components = ("sensitivity", "user_impact", "mutation_weight", "liveness_weight")
			if all(is_int(row.get(c)) for c in components) and is_int(row.get("risk_score")):
				total = sum(row[c] for c in components)
				r.ok(total == row["risk_score"], "phase-3",
					f"lane {key} risk_score {row['risk_score']} != component sum {total} "
					"(sensitivity + user_impact + mutation_weight + liveness_weight); "
					"score it in DISSECTION.md Phase 3 bands, do not freehand the total")
		try:
			nums = sorted(int(k) for k in domains)
		except (TypeError, ValueError):
			r.ok(False, "phase-3", "domain lane keys must be integers")
		else:
			r.ok(nums == list(range(20, 20 + len(nums))), "phase-3",
				f"domain lane numbers are not contiguous from 20: {nums}")
	if d:
		inv = load_map(r, P(r.root, "00-inventory.yaml"), "phase-3") or {}
		if isinstance(inv, dict) and inv:
			inv_domains = set()
			for sect in ("api", "ui"):
				dd = ((inv.get(sect) or {}).get("domains") or {})
				if isinstance(dd, dict):
					inv_domains.update(dd.keys())
			assigned = set()
			for row in (d.get("domain") or {}).values():
				if isinstance(row, dict):
					assigned.update(row.get("domains") or [])
			deferred = set()
			for e in d.get("deferred") or []:
				deferred.add(e if isinstance(e, str) else (e.get("domain") or e.get("name")) if isinstance(e, dict) else None)
			deferred.discard(None)
			invented = sorted(assigned - inv_domains)
			r.ok(not invented, "phase-3",
				f"lane domains not in 00-inventory: {invented}; "
				"a lane for a domain the dissection never found is a dissection defect")
			unassigned_domains = sorted(inv_domains - assigned - deferred)
			r.ok(not unassigned_domains, "phase-3",
				f"inventory domains neither assigned to a lane nor deferred: {unassigned_domains}; "
				"assign each one or defer it explicitly in 03-lanes.yaml deferred: with a reason")
	r.ok("## Coverage debt" in text(md), "phase-3", "03-lanes.md missing '## Coverage debt'")
	r.ok(os.path.isfile(P(r.root, "coverage-debt.md")), "phase-3", "missing coverage-debt.md")


def phase4(r: Report) -> None:
	for n in CC_LANES:
		r.ok(os.path.isfile(P(r.root, "_phases", f"{n}.done")), "phase-4",
			f"missing _phases/{n}.done")


def phase5(r: Report) -> None:
	d = load_map(r, P(r.root, "03-lanes.yaml"), "phase-5")
	if not d:
		return
	for key in sorted(d.get("domain") or {}):
		r.ok(os.path.isfile(P(r.root, "_phases", f"{key}.done")), "phase-5",
			f"lane {key} has no _phases/{key}.done marker")


def phase6(r: Report) -> None:
	for name in ("90-architecture.md", "91-workstreams.md"):
		r.ok(os.path.isfile(P(r.root, name)), "phase-6", f"missing {name}")
	services = load_map(r, P(r.root, "90-services.yaml"), "phase-6")
	dedup = load_map(r, P(r.root, "90-dedup.yaml"), "phase-6")
	if services:
		items = services.get("services") or []
		ids = [s.get("id") for s in items]
		r.ok(len(ids) == len(set(ids)), "phase-6", "service ids are not unique")
		for s in items:
			missing = {"owner_lane", "consumer_lanes"} - set(s or {})
			r.ok(not missing, "phase-6", f"service {s.get('id')} missing {sorted(missing)}")
	if dedup:
		for i, row in enumerate(dedup.get("duplicates") or []):
			r.ok("service" in row, "phase-6", f"duplicate row {i} has no 'service' key")
			r.ok(bool(str(row.get("capability") or "").strip()), "phase-6",
				f"duplicate row {i} has no capability name; group duplication by normalized capability")
			lane_set = {m.get("lane") for m in row.get("members") or [] if isinstance(m, dict)}
			lane_set.update(row.get("lanes") or [])
			r.ok(len(lane_set) >= 2, "phase-6",
				f"duplicate row {i} ({row.get('capability')!r}) names {sorted(x for x in lane_set if x is not None)} lanes; "
				"a duplication set needs at least two lanes")
	body = text(P(r.root, "90-architecture.md"))
	for heading in ("## Dependency graph", "## Programme backlog", "## Non-goals"):
		substance(r, body, "90-architecture.md", heading, 150, "phase-6")
	dep_sec = body.split("## Dependency graph", 1)[-1].split("\n## ", 1)[0] if "## Dependency graph" in body else ""
	r.ok("```mermaid" in dep_sec, "phase-6",
		"90-architecture.md Dependency graph carries no mermaid diagram; the platform graph is a diagram, not prose")
	sp = P(r.root, "diagrams", "90-platform.svg")
	svg_ok = os.path.isfile(sp) and "<svg" in text(sp) and os.path.getsize(sp) >= 400
	r.ok(svg_ok, "phase-6",
		"diagrams/90-platform.svg missing or not a real SVG; render the platform mermaid to a committed SVG artifact")


def phase7(r: Report) -> None:
	required = (
		"README.md", "99-roadmap.md", "findings.yaml", "capability-taxonomy.yaml",
		"governance.yaml", "sources.yaml", "manual-checks.md", "disclosures.md",
		"out-of-scope.md", "99-completion-report.yaml",
	)
	for name in required:
		r.ok(os.path.isfile(P(r.root, name)), "phase-7", f"missing {name}")
	findings = load_map(r, P(r.root, "findings.yaml"), "phase-7")
	manual_body = text(P(r.root, "manual-checks.md"))
	if findings:
		items = findings.get("findings")
		r.ok(isinstance(items, list), "phase-7", "findings.yaml must contain a findings list")
		for item in items or []:
			if not isinstance(item, dict):
				r.ok(False, "phase-7", f"finding entry is not a mapping: {item!r}")
				continue
			fid = item.get("id", "<no id>")
			missing = {"id", "severity", "verify_cmd", "status"} - set(item)
			r.ok(not missing, "phase-7", f"finding {fid} missing {sorted(missing)}")
			r.ok(item.get("status") in STATUSES, "findings/status",
				f"finding {fid} status {item.get('status')!r} is not in the closed set")
			r.ok(item.get("severity") in ("P0", "P1", "P2", "P3"), "findings/severity",
				f"finding {fid} severity {item.get('severity')!r} not in P0 to P3")
			strength = item.get("evidence_strength")
			r.ok(strength in ("measured", "reported", "inferred"), "findings/evidence",
				f"finding {fid} evidence_strength {strength!r} not measured, reported, or inferred")
			r.ok(not (item.get("severity") == "P0" and strength != "measured"),
				"findings/severity",
				f"finding {fid} is P0 with evidence_strength {strength!r}; "
				"P0 requires measured evidence, so downgrade to P1 or measure it")
			axes = item.get("axes") or {}
			for axis, allowed in FINDING_AXES.items():
				r.ok(isinstance(axes, dict) and axes.get(axis) in allowed, "findings/axes",
					f"finding {fid} axes.{axis} {axes.get(axis) if isinstance(axes, dict) else axes!r} "
					f"not in {sorted(allowed)}")
			if item.get("verify_cmd") == "manual":
				r.ok(str(fid) in manual_body, "findings/manual",
					f"finding {fid} has verify_cmd manual but no row in manual-checks.md")
			if strength == "measured":
				r.warn(bool(item.get("evidence_ids")), "findings/evidence",
					f"finding {fid} claims measured evidence but cites no evidence_ids")
			hist = item.get("history") or []
			r.ok(bool(hist), "findings/history", f"finding {fid} has no history")
			if hist:
				r.ok(hist[-1].get("status") == item.get("status"), "findings/history",
					f"finding {fid} status does not match its last history entry")
			fix = item.get("required_fix") or ""
			r.ok(bool(FIX_PATH.search(fix) or DB_OBJECT.search(fix)), "finding/fix",
				f"finding {fid} required_fix names no file path or database object")
	report = load_map(r, P(r.root, "99-completion-report.yaml"), "phase-7")
	if report:
		r.ok(report.get("result") in ("complete", "complete_with_degradation"), "phase-7",
			f"result {report.get('result')!r} is not complete or complete_with_degradation")
	r.ok("## Verdict" in text(P(r.root, "README.md")), "phase-7",
		"README.md has no ## Verdict section; the verdict leads the report and the counts follow (RUNBOOK.md, Report quality)")
	r.ok(bool(re.search(r"^\|.*(priority|effort|rank).*\|", text(P(r.root, "99-roadmap.md")), re.M | re.I)),
		"phase-7",
		"99-roadmap.md has no priority table with rank or effort; order the work in a table a reader can act on Monday")
	if os.path.isfile(P(r.root, "_complete")):
		r.ok(True, "phase-7", "_complete present")
	else:
		r.ok(False, "phase-7",
			"_complete not written yet; write it only after every other gate passes, then re-run `all` "
			"(a complete result without the marker is not complete)")


def lane_files(root: str) -> list[tuple[int, str]]:
	out: list[tuple[int, str]] = []
	for path in sorted(glob.glob(P(root, "*.md"))):
		m = re.match(r"(\d{2})-", os.path.basename(path))
		if m and 10 <= int(m.group(1)) <= 59:
			out.append((int(m.group(1)), path))
	return out


def check_markers(r: Report) -> None:
	yaml = require_yaml()
	paths = sorted(glob.glob(P(r.root, "_phases", "*.done"))) + [P(r.root, "_complete")]
	for path in paths:
		if not os.path.isfile(path):
			continue
		name = os.path.relpath(path, r.root)
		try:
			with open(path, encoding="utf-8") as fh:
				m = yaml.safe_load(fh) or {}
		except Exception as exc:
			r.ok(False, "marker", f"{name} unparseable: {exc}")
			continue
		keys = {"phase", "completed_at", "inputs_hash", "check_output"} - set(m)
		r.ok(not keys, "marker", f"{name} missing {sorted(keys)}")
		status = m.get("status", "passed")
		r.ok(status in ("passed", "degraded"), "marker",
			f"{name} status {status!r} is not passed or degraded")
		if status == "degraded":
			r.ok(m.get("decision") == "move_on", "marker",
				f"{name} is degraded without decision: move_on; the agent records that it moved on")
			r.ok(bool(str(m.get("reason") or "").strip()), "marker",
				f"{name} is degraded without a reason; name the disclosure in disclosures.md")
		if name.endswith("_complete"):
			r.ok("tree_hash" in m, "phase-7", f"{name} missing tree_hash")


def run_phases(r: Report) -> None:
	"""Run every phase check, then gate only the frontier: the first phase with a failure.

	A run resumes at the first phase that is not yet passing, so that phase's failures are the work
	list and block the gate. Failures in later phases are not due yet: they are listed as pending
	and do not set the exit status. A failure is reported, never a block by itself: the agent
	resolves it or discloses it, as AGENTS.md describes.
	"""
	checks = [(0, phase0), (1, phase1), (2, phase2), (3, phase3),
		(4, phase4), (5, phase5), (6, phase6), (7, phase7)]
	results: list[tuple[int, Report]] = []
	frontier_only = os.environ.get("PFCT_FRONTIER_ONLY") == "1"
	for n, fn in checks:
		sub = type(r)(r.root, strict=r.strict)
		fn(sub)
		results.append((n, sub))
		if frontier_only and sub.failures:
			# Mid-run fast path (--frontier-only / PFCT_FRONTIER_ONLY=1): later
			# phases are not due yet, so do not pay to check them. Milestone
			# and final gates always run the full set.
			r.advisories.append(f"[phases] frontier-only: stopped after phase {n}; later phases not run")
			break
	frontier = next((n for n, sub in results if sub.failures), None)
	for n, sub in results:
		r.passed += sub.passed
		r.advisories.extend(sub.advisories)
		if frontier is None or n <= frontier:
			r.failures.extend(sub.failures)
		else:
			r.pending.extend(f"[phase-{n}] {item.split('] ', 1)[-1]}" for item in sub.failures)
	if frontier is None:
		r.advisories.append("[phases] every phase 0 to 7 passes")
	else:
		r.advisories.append(f"[phases] frontier is phase {frontier}: resume there")
