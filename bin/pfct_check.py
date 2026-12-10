#!/usr/bin/env python3
"""PFCT artifact validator.

Mirrors the kit's completion checks so they are runnable without a human
re-reading the manual. Every failure names the section it enforces.

Usage:
	python3 bin/pfct_check.py --root DIR intake
	python3 bin/pfct_check.py --root DIR phases
	python3 bin/pfct_check.py --root DIR lanes
	python3 bin/pfct_check.py --root DIR verify
	python3 bin/pfct_check.py --root DIR markers
	python3 bin/pfct_check.py --root DIR recheck
	python3 bin/pfct_check.py --root DIR quality
	python3 bin/pfct_check.py --root DIR plans
	python3 bin/pfct_check.py --root DIR research
	python3 bin/pfct_check.py --root DIR execution
	python3 bin/pfct_check.py --root DIR commits
	python3 bin/pfct_check.py --root DIR capability
	python3 bin/pfct_check.py --root DIR reviews
	python3 bin/pfct_check.py --root DIR lengths
	python3 bin/pfct_check.py --root DIR secrets
	python3 bin/pfct_check.py --root DIR disclosures
	python3 bin/pfct_check.py --root DIR fingerprint
	python3 bin/pfct_check.py --root DIR bootstrap
	python3 bin/pfct_check.py --root DIR all
	python3 bin/pfct_check.py --root DIR --force all

Exit 0 only when every requested check passes. Advisory findings (structure
that Appendix E requires but 8.3 and 9.6 do not test) are printed but do not
fail the run unless --strict is given.

`recheck` executes every finding's `verify_cmd` with cwd at the target root and
reports its exit code. Per 1.6.4, exit 0 means the defect is present, so a
finding whose status is `fixed` and whose command exits 0 is a regression. It
does not evaluate `expect` unless the expression is mechanically comparable;
the exit code alone is unreliable when the command pipes. Only run it on a
tree you produced, since the commands come from findings.yaml.

`intake` enforces INTAKE.md: the derived inputs exist, no credential value is
present, degradations are recorded when access is absent or refused, and the
competitor set is the top of its own ranking rather than a hand-picked subset.

`quality` enforces QUALITY.md: benchmark integrity, the ranking rule, the seven
property rows in every domain lane, and the anti-theatre lexicon. It is the
gate that decides whether a claim to lead the category is earned.
"""

from __future__ import annotations

import argparse
import contextlib
import glob
import io
import json
import os
import re
import sys

EM_DASH = "\u2014"
STRICT = False  # set from --strict in main(); check_plans reads it for the Phase 9 rationalization requirement
STACKS = {"nextjs", "django", "rails", "go", "node", "generic"}
STATUSES = {"open", "fixed", "regressed", "unverifiable", "disputed", "deferred", "manual"}
CC_LANES = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
FINDING_AXES = {
	"exploitability": ("anonymous", "authenticated", "insider", "none"),
	"data_class": ("identity", "sensitive", "operational", "public"),
	"reversibility": ("irreversible", "recoverable_with_effort", "trivially_reversible"),
	"blast_radius": ("platform", "tenant", "domain", "feature"),
}
# DEEP-RESEARCH.md stage 4: base credibility by kind plus the best documented
# adjustment. Corroboration raises a claim's score, never a source's own.
SOURCE_CEILINGS = {
	"regulator": 0.90, "analyst": 0.90, "review": 0.80, "review_platform": 0.80,
	"vendor_blog": 0.35, "press": 0.60, "oss": 0.70, "vendor": 0.60,
	"comparison": 0.40, "repo": 0.30,
}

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


def P(root, *parts):
	return os.path.join(root, "docs", "pfct", *parts)


def text(path):
	if not os.path.isfile(path):
		return ""
	with open(path, encoding="utf-8") as fh:
		return fh.read()


class Report:
	def __init__(self, root):
		self.root = root
		self.failures = []
		self.advisories = []
		self.passed = 0

	def ok(self, cond, ref, msg):
		if cond:
			self.passed += 1
			return True
		self.failures.append(f"[{ref}] {msg}")
		return False

	def warn(self, cond, ref, msg):
		if cond:
			self.passed += 1
		else:
			self.advisories.append(f"[{ref}] {msg}")
		return cond


def load_yaml(report, path, ref):
	try:
		import yaml
	except ModuleNotFoundError:
		sys.exit("pyyaml is required: python3 -m pip install pyyaml")
	if not os.path.isfile(path):
		report.failures.append(f"[{ref}] missing {os.path.relpath(path, report.root)}")
		return None
	try:
		with open(path, encoding="utf-8") as fh:
			return yaml.safe_load(fh)
	except Exception as exc:
		report.failures.append(f"[{ref}] unparseable {os.path.relpath(path, report.root)}: {exc}")
		return None


def is_int(value):
	return isinstance(value, int) and not isinstance(value, bool)


# --------------------------------------------------------------------------
# Phases 0 to 7
# --------------------------------------------------------------------------

def phase0(r):
	md = P(r.root, "00-inventory.md")
	r.ok(os.path.isfile(md), "phase-0", "missing 00-inventory.md")
	r.ok(os.path.isfile(P(r.root, "_templates", "lane.md")), "phase-0", "missing _templates/lane.md")
	d = load_yaml(r, P(r.root, "00-inventory.yaml"), "phase-0")
	if not d:
		return
	api = d.get("api") or {}
	ui = d.get("ui") or {}
	data = d.get("data") or {}
	r.ok(is_int(api.get("total")) and api["total"] >= 0, "phase-0", "api.total must be an integer >= 0")
	r.ok(is_int(ui.get("total")) and ui["total"] >= 0, "phase-0", "ui.total must be an integer >= 0")
	r.ok(is_int(data.get("schemas")) and data["schemas"] >= 0, "phase-0", "data.schemas must be an integer >= 0")
	r.ok(d.get("stack") in STACKS, "phase-0", f"stack {d.get('stack')!r} not in {sorted(STACKS)}")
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
	users = load_yaml(r, P(r.root, "00-users.yaml"), "phase-0")
	if users:
		if not isinstance(users, dict):
			users = {}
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


def phase1(r):
	d = load_yaml(r, P(r.root, "01-controls.yaml"), "phase-1")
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


def phase2(r):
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
		s = load_yaml(r, path, "phase-2")
		if not s:
			continue
		r.ok(s.get("read_only") is True, "phase-2", f"{os.path.basename(path)} read_only is not true")
		r.ok(len(s.get("measurements") or []) >= 1, "phase-2",
			f"{os.path.basename(path)} has no measurements")
	for heading in ("## Fixture register", "## Freshness register"):
		r.ok(heading in body, "phase-2", f"02-prod-evidence.md missing {heading!r}")


def phase3(r):
	md = P(r.root, "03-lanes.md")
	r.ok(os.path.isfile(md), "phase-3", "missing 03-lanes.md")
	d = load_yaml(r, P(r.root, "03-lanes.yaml"), "phase-3")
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
		inv = load_yaml(r, P(r.root, "00-inventory.yaml"), "phase-3") or {}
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


def phase4(r):
	for n in CC_LANES:
		r.ok(os.path.isfile(P(r.root, "_phases", f"{n}.done")), "phase-4",
			f"missing _phases/{n}.done")


def phase5(r):
	d = load_yaml(r, P(r.root, "03-lanes.yaml"), "phase-5")
	if not d:
		return
	for key in sorted(d.get("domain") or {}):
		r.ok(os.path.isfile(P(r.root, "_phases", f"{key}.done")), "phase-5",
			f"lane {key} has no _phases/{key}.done marker")


def phase6(r):
	for name in ("90-architecture.md", "91-workstreams.md"):
		r.ok(os.path.isfile(P(r.root, name)), "phase-6", f"missing {name}")
	services = load_yaml(r, P(r.root, "90-services.yaml"), "phase-6")
	dedup = load_yaml(r, P(r.root, "90-dedup.yaml"), "phase-6")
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


def phase7(r):
	required = (
		"README.md", "99-roadmap.md", "findings.yaml", "capability-taxonomy.yaml",
		"governance.yaml", "sources.yaml", "manual-checks.md", "disclosures.md",
		"out-of-scope.md", "99-completion-report.yaml",
	)
	for name in required:
		r.ok(os.path.isfile(P(r.root, name)), "phase-7", f"missing {name}")
	findings = load_yaml(r, P(r.root, "findings.yaml"), "phase-7")
	manual_body = text(P(r.root, "manual-checks.md"))
	if findings:
		items = findings.get("findings")
		r.ok(isinstance(items, list), "phase-7", "findings.yaml must contain a findings list")
		for item in items or []:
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
	report = load_yaml(r, P(r.root, "99-completion-report.yaml"), "phase-7")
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


# --------------------------------------------------------------------------
# Lanes
# --------------------------------------------------------------------------

def lane_files(root):
	out = []
	for path in sorted(glob.glob(P(root, "*.md"))):
		m = re.match(r"(\d{2})-", os.path.basename(path))
		if m and 10 <= int(m.group(1)) <= 59:
			out.append((int(m.group(1)), path))
	return out



WEAK = re.compile(
	r"(?i)(see (the )?(scope|above|below)|as noted (above|earlier)|"
	r"measured in this run[:,]? see|refer to (the )?(scope|table|section) above|"
	r"\bTBD\b|\bFIXME\b|<[A-Za-z][^>]{4,}>)")


def section_of(body, heading):
	if heading not in body:
		return None
	level = len(heading) - len(heading.lstrip("#"))
	rest = body.split(heading, 1)[1]
	m = re.search(r"\n#{1,%d} " % level, rest)
	return rest[:m.start()] if m else rest


def substance(r, body, name, heading, floor, ref):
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

def check_lane(r, n, path):
	name = os.path.basename(path)
	body = text(path)
	r.ok(EM_DASH not in body, "lane", f"{name} contains an em dash (U+2014)")
	if 10 <= n <= 19:
		for heading in (
			"## Method", "## Scope and inventory (measured)", "## Findings",
			"## Verification gates", "## Acceptance criteria", "## Audit status",
			"## Deepening pass",
		):
			r.ok(heading in body, "lane/cc", f"{name} missing {heading!r}")
		self_rev = body.split("## Self-review", 1)[-1].split("\n## ", 1)[0].strip() if "## Self-review" in body else ""
		r.ok(bool(self_rev), "lane/self", f"{name}: no '## Self-review'; read what you wrote")
		r.ok(len(self_rev) >= 200, "lane/self",
			f"{name}: self-review is {len(self_rev)} chars; a heading is not a review")
		r.ok(bool(re.search(r"(?im)^- Re-read:\s*\S", self_rev)), "lane/self",
			f"{name}: self-review does not say what was re-read")
		r.ok(bool(re.search(r"(?im)^- (Changed|Nothing changed because):\s*\S", self_rev)), "lane/self",
			f"{name}: self-review records neither a change nor a reason for none")
		r.ok(not re.search(r"<[^>]{4,}>", self_rev), "lane/self",
			f"{name}: self-review still contains placeholders")
		r.ok(bool(re.search(r"(?im)^- Residual:\s*\S", self_rev)), "lane/self",
			f"{name}: self-review states no residual weakness")

		for heading, floor in (("## Method", 150), ("## Scope and inventory (measured)", 120),
				("## Findings", 100), ("## Verification gates", 80),
				("## Acceptance criteria", 80), ("## Deepening pass", 100)):
			substance(r, body, name, heading, floor, "lane/cc")
		r.ok(re.search(r"^coverage: ", body, re.M), "lane/cc", f"{name} missing 'coverage:' line")
		r.ok(re.search(r"^signoff: ", body, re.M), "lane/cc", f"{name} missing 'signoff:' block")
		r.ok(FINDINGS_HEADER.search(body), "lane/cc", f"{name} findings table header does not match")
		for heading in TECHNIQUE_SECTIONS.get(n, ()):
			marker = f"## {heading}"
			if not r.ok(marker in body, "lane/technique", f"{name} missing technique section {heading!r}"):
				continue
			sec = body.split(marker, 1)[-1].split("\n## ", 1)[0]
			r.ok(len(sec.strip()) >= 200, "lane/technique",
				f"{name}: {heading!r} is {len(sec.strip())} chars; a section without measurement is a placeholder")
			r.ok("```" in sec or "\n| " in sec, "lane/technique",
				f"{name}: {heading!r} carries no command output and no table")
			hit = WEAK.search(sec)
			r.ok(hit is None, "lane/technique",
				f"{name}: {heading!r} defers instead of stating ({hit.group(0)!r})" if hit else "")
		cmds = len(re.findall(r"`(?:rg|psql|find|curl|ssh|python3|node|redis-cli|bao|zed|git)\b", body))
		r.ok(cmds >= 4, "lane/technique",
			f"{name}: {cmds} command(s) recorded; a measured lane records at least 4")
		ureg_sec = body.split("### Unit registry", 1)[-1].split("\n## ", 1)[0] if "### Unit registry" in body else ""
		ureg_rows = [l for l in ureg_sec.splitlines()
			if l.startswith("| ") and "---" not in l and not l.lower().startswith("| module")]
		r.ok("### Unit registry" in body and len(ureg_rows) >= 2, "lane/cc",
			f"{name}: missing or thin Unit registry; cross-cutting lanes also work against enumerated "
			f"modules/components/subcomponents, found {len(ureg_rows)} unit rows")
		return
	for heading in (
		"## Scope and inventory", "## SOTA baseline", "## Prod read-only evidence",
		"## Findings", "## Prescriptive target architecture", "## Verification gates",
		"## Acceptance criteria", "## Immediate execution order",
		"## Deep capability research", "## Audit status",
		"## UI/UX analysis", "## File-by-file analysis",
		"## Theoretical underpinnings", "## Architecture and control flow",
		"## Deepening pass",
	):
		r.ok(heading in body, "lane/domain", f"{name} missing {heading!r}")
	for heading in (
		"### Method", "### Existing capability inventory", "### SOTA capability research",
		"### Gap analysis", "### Capability maturity assessment",
		"### Prioritized new capability backlog", "### Capability gap summary",
		"### Recommended implementation sequence", "### Innovation analysis",
		"### AI-native analysis",
	):
		r.ok(heading in body, "lane/domain", f"{name} missing {heading!r}")
	self_rev = body.split("## Self-review", 1)[-1].split("\n## ", 1)[0].strip() if "## Self-review" in body else ""
	r.ok(bool(self_rev), "lane/self", f"{name}: no '## Self-review'; read what you wrote")
	r.ok(len(self_rev) >= 200, "lane/self",
		f"{name}: self-review is {len(self_rev)} chars; a heading is not a review")
	r.ok(bool(re.search(r"(?im)^- Re-read:\s*\S", self_rev)), "lane/self",
		f"{name}: self-review does not say what was re-read")
	r.ok(bool(re.search(r"(?im)^- (Changed|Nothing changed because):\s*\S", self_rev)), "lane/self",
		f"{name}: self-review records neither a change nor a reason for none")
	r.ok(bool(re.search(r"(?im)^- Residual:\s*\S", self_rev)), "lane/self",
		f"{name}: self-review states no residual weakness")
	for heading, floor in (
			("## Scope and inventory", 150), ("## SOTA baseline", 200),
			("## Prod read-only evidence", 80), ("## Findings", 100),
			("## Prescriptive target architecture", 200), ("## Verification gates", 80),
			("## Acceptance criteria", 80), ("## Immediate execution order", 80),
			("## Deep capability research", 150), ("## UI/UX analysis", 200),
			("## File-by-file analysis", 100), ("## Theoretical underpinnings", 200),
			("## Architecture and control flow", 150), ("## Deepening pass", 100)):
		substance(r, body, name, heading, floor, "lane/domain")
	for heading in ("### Method", "### Existing capability inventory", "### SOTA capability research",
			"### Gap analysis", "### Capability maturity assessment",
			"### Prioritized new capability backlog", "### Capability gap summary",
			"### Recommended implementation sequence", "### Innovation analysis",
			"### AI-native analysis"):
		substance(r, body, name, heading, 100, "lane/domain")
	r.ok(re.search(r"^coverage: ", body, re.M), "lane/domain", f"{name} missing 'coverage:' line")
	r.ok(re.search(r"^signoff: ", body, re.M), "lane/domain", f"{name} missing 'signoff:' block")
	ui_sec = body.split("## UI/UX analysis", 1)[-1].split("\n## ", 1)[0] if "## UI/UX analysis" in body else ""
	r.ok("```" in ui_sec or "\n| " in ui_sec or ui_sec.lstrip().startswith("|"), "lane/domain",
		f"{name}: UI/UX analysis carries no table or command output; surface, state, WCAG, and i18n claims need a table")
	inn_sec = ""
	if "### Innovation analysis" in body:
		inn_sec = body.split("### Innovation analysis", 1)[-1].split("\n### ", 1)[0].split("\n## ", 1)[0]
	r.ok(any(k in inn_sec.lower() for k in ("triz", "kano", "errc", "jobs-to-be-done", "jtbd", "contradiction")),
		"lane/domain",
		f"{name}: Innovation analysis names no framework (TRIZ contradiction, Kano, ERRC, JTBD); "
		"innovation by adjective is not innovation")
	theory_sec = body.split("## Theoretical underpinnings", 1)[-1].split("\n## ", 1)[0] if "## Theoretical underpinnings" in body else ""
	r.ok("\n| " in theory_sec or theory_sec.lstrip().startswith("|"), "lane/domain",
		f"{name}: Theoretical underpinnings carries no conformance table; theory, implemented behaviour, and conformance verdict belong in rows")
	r.warn(bool(re.search(r"O\(|\$\$|>=|<=|≥|≤|∑|∏|Pr\[|no formal", theory_sec, re.I)), "lane/domain",
		f"{name}: Theoretical underpinnings carries no mathematical elucidation; state the claim as an invariant, bound, "
		"complexity, or probability where the theory admits it, or say why it does not formalise")
	arch_sec = body.split("## Architecture and control flow", 1)[-1].split("\n## ", 1)[0] if "## Architecture and control flow" in body else ""
	r.ok(arch_sec.count("```mermaid") >= 2, "lane/domain",
		f"{name}: Architecture and control flow needs at least two mermaid diagrams (architecture and control flow), "
		f"found {arch_sec.count('```mermaid')}")
	r.ok("### Integration" in arch_sec, "lane/domain",
		f"{name}: Architecture and control flow has no ### Integration subsection; contracts with other components belong there")
	stem = os.path.basename(path)[:-3]
	for kind in ("architecture", "control-flow"):
		sp = P(r.root, "diagrams", f"{stem}-{kind}.svg")
		r.ok(os.path.isfile(sp) and "<svg" in text(sp) and os.path.getsize(sp) >= 400, "lane/domain",
			f"{name}: rendered diagram diagrams/{stem}-{kind}.svg missing or not a real SVG; "
			"the mermaid source renders to a committed SVG artifact (DISSECTION.md, Diagrams)")
	if "## File-by-file analysis" in body:
		fsec_all = body.split("## File-by-file analysis", 1)[-1].split("\n## ", 1)[0]
		for fline in fsec_all.splitlines():
			if not fline.startswith("| ") or "---" in fline or fline.lower().startswith("| path"):
				continue
			cells = [c.strip() for c in fline.strip().strip("|").split("|")]
			if len(cells) >= 4 and any(k in cells[2].lower() for k in ("correct", "optimize", "improve", "enhance")):
				r.ok(bool(re.search(r"F\d+-\d+|[a-z][a-z0-9_]*\.[a-z][a-z0-9_]+", cells[3])), "lane/domain",
					f"{name}: file-by-file row for {cells[0]} disposition {cells[2]!r} cites no finding or capability key; "
					"corrections, optimizations, and enhancements must trace to the ledger")
	scope_m = re.search(r"^files_in_scope:\s*(\d+)", body, re.M)
	r.ok(scope_m is not None, "lane/domain",
		f"{name}: missing 'files_in_scope: <count>' line; every in-scope source file is read and dispositioned")
	if scope_m:
		fsec = body.split("## File-by-file analysis", 1)[-1].split("\n## ", 1)[0] if "## File-by-file analysis" in body else ""
		frows = [l for l in fsec.splitlines()
			if l.startswith("| ") and "---" not in l and not l.lower().startswith("| path")]
		r.ok(len(frows) >= int(scope_m.group(1)), "lane/domain",
			f"{name}: files_in_scope declares {scope_m.group(1)} files but the file-by-file table has "
			f"{len(frows)} rows; every in-scope source file gets a row and a disposition")
	ureg_sec = body.split("### Unit registry", 1)[-1].split("\n## ", 1)[0] if "### Unit registry" in body else ""
	ureg_rows = [l for l in ureg_sec.splitlines()
		if l.startswith("| ") and "---" not in l and not l.lower().startswith("| module")]
	r.ok("### Unit registry" in body and len(ureg_rows) >= 2, "lane/domain",
		f"{name}: missing or thin Unit registry; a lane works against an enumerated list of modules/components/subcomponents "
		f"(DISSECTION.md, Unit taxonomy), found {len(ureg_rows)} unit rows")
	ain_sec = body.split("### AI-native analysis", 1)[-1].split("\n### ", 1)[0].split("\n## ", 1)[0] if "### AI-native analysis" in body else ""
	r.ok("\n| " in ain_sec or ain_sec.lstrip().startswith("|"), "lane/domain",
		f"{name}: AI-native analysis carries no per-component table; intelligence is embedded per component, not per slogan")
	ain_rows = [l for l in ain_sec.splitlines()
		if l.startswith("| ") and "---" not in l and not l.lower().startswith("| component")]
	r.ok(len(ain_rows) >= 2, "lane/domain",
		f"{name}: AI-native analysis table has {len(ain_rows)} component rows; analyse components and subcomponents, at least two")
	r.ok("token" in ain_sec.lower(), "lane/domain",
		f"{name}: AI-native analysis never addresses token or context cost; intelligence without a token budget is wished, not designed")
	r.ok(bool(re.search(r"\b[JP]-\d+\b", ain_sec)), "lane/domain",
		f"{name}: AI-native analysis cites no job or pain id from 00-users.yaml; embedded intelligence must serve a named user job or pain")
	sec = body.split("## SOTA baseline", 1)[-1].split("\n## ", 1)[0]
	reqs = re.findall(r"^\d+\.\s+\S", sec, re.M)
	r.ok(len(reqs) >= 20, "lane/domain",
		f"{name}: SOTA baseline lists {len(reqs)} requirements, 20 required")
	for line in sec.splitlines():
		if re.match(r"^\d+\.\s+\S", line):
			r.ok(bool(re.search(r"src-[\w-]+|own platform|existing capability|\([^)]*\)\s*\.?\s*$", line)),
				"lane/domain",
				f"{name}: SOTA requirement without a source tag: {line[:70]!r}")
	plumbing = re.compile(r"(?i)\b(backup|restore|observability|tracing|log aggregation|"
		r"password reset|session expiry|pagination|credential rotation|audit log export|"
		r"role management|impersonation|entitlements|migration rollback)\b")
	hits = [l.strip() for l in sec.splitlines() if plumbing.search(l)]
	r.warn(not hits, "lane/domain",
		f"{name}: SOTA baseline reads like platform hygiene {hits[:2]}; those belong to "
		"capability-model.yaml at domain 'platform'")
	gaps = len(re.findall(r"^\*\*New capability:\*\*", body, re.M))
	keys = len(re.findall(r"^\*\*capability:\*\*", body, re.M))
	links = len(re.findall(r"^\*\*Link:\*\* F\d+-\d+", body, re.M))
	r.ok(gaps == keys == links, "lane/domain",
		f"{name} gap triplet mismatch: {gaps} New capability / {keys} capability / {links} Link")
	r.warn(gaps > 0, "lane/domain", f"{name} has no gaps in its gap analysis")
	for row in re.findall(r"^\| F\d+-\d+ \|.*$", body, re.M):
		r.warn("exp:" in row and "blast:" in row, "severity",
			f"{name} finding row without the four-axis annotation: {row[:60]}...")


def check_lanes(r):
	files = lane_files(r.root)
	r.ok(bool(files), "lane", "no lane files found under docs/pfct")
	for n, path in files:
		check_lane(r, n, path)
	lanes_doc = load_yaml(r, P(r.root, "03-lanes.yaml"), "lanes") or {}
	if isinstance(lanes_doc, dict) and lanes_doc:
		assigned = set()
		for key in lanes_doc.get("domain") or {}:
			try:
				assigned.add(int(key))
			except (TypeError, ValueError):
				pass
		if assigned:
			for n, path in files:
				if n >= 20 and n not in assigned:
					r.ok(False, "lanes/rerun",
						f"stale lane file {os.path.basename(path)} is not assigned in 03-lanes.yaml; "
						"remove superseded lane files (and their diagrams) on rerun or assign the domain "
						"(AGENTS.md, Re-runs)")


# --------------------------------------------------------------------------
# The five verification checks (11.9)
# --------------------------------------------------------------------------

def check_verify(r):
	md_files = sorted(glob.glob(os.path.join(r.root, "docs", "pfct", "**", "*.md"), recursive=True))
	bad = [os.path.relpath(f, r.root) for f in md_files if EM_DASH in text(f)]
	r.ok(not bad, "verify/em-dash", f"em dash in: {bad}")

	flat = sorted(glob.glob(P(r.root, "*.md")))
	bad = [(os.path.basename(f), text(f).count("## Audit status")) for f in flat
		if text(f).count("## Audit status") not in (0, 1)]
	r.ok(not bad, "verify/audit-status", f"audit status count not 0 or 1: {bad}")

	bad = []
	for path in flat:
		block = []
		for i, line in enumerate(text(path).splitlines(), 1):
			if line.strip().startswith("|"):
				block.append((i, line))
				continue
			if len(block) >= 2:
				counts = {l.replace("\\|", "").count("|") for _, l in block}
				if len(counts) > 1:
					bad.append((os.path.basename(path), i, sorted(counts)))
			block = []
		if len(block) >= 2:
			counts = {l.replace("\\|", "").count("|") for _, l in block}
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


# --------------------------------------------------------------------------
# Markers
# --------------------------------------------------------------------------

def check_markers(r):
	try:
		import yaml
	except ModuleNotFoundError:
		sys.exit("pyyaml is required: python3 -m pip install pyyaml")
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
		if name.endswith("_complete"):
			r.ok("tree_hash" in m, "phase-7", f"{name} missing tree_hash")


# --------------------------------------------------------------------------
# Recheck (13.3, 1.6.4)
# --------------------------------------------------------------------------

def expect_ok(out, expect):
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


def _short_cluster_has(arg, letters):
	return arg.startswith("-") and not arg.startswith("--") and bool(set(arg[1:]) & letters)


def _argv_is_read_only(argv):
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


def _parse_verify_cmd(cmd):
	"""Parse cmd into pipelines of argv segments, or None when refused.

	Grammar: pipelines joined by &&, segments joined by |, an optional leading
	! per pipeline negates its exit code. Every segment argv[0] basename must
	be in VERIFY_ALLOWLIST; python3 -c payloads face the deny list above.
	"""
	import os as _os
	import shlex as _shlex
	try:
		lexer = _shlex.shlex(str(cmd), posix=True, punctuation_chars=True)
		lexer.whitespace_split = True
		tokens = list(lexer)
	except ValueError:
		return None
	if not tokens:
		return None
	for tok in tokens:
		if tok in VERIFY_REFUSED_TOKENS or "$" in tok or "`" in tok:
			return None
	pipelines = [[]]
	for tok in tokens:
		if tok == "&&":
			pipelines.append([])
		else:
			pipelines[-1].append(tok)
	parsed = []
	for pipeline in pipelines:
		segments = [[]]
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


def _run_verify_cmd(cmd, cwd):
	"""Execute a parsed verify_cmd without a shell; None means refused."""
	import subprocess as _subprocess
	parsed = _parse_verify_cmd(cmd)
	if parsed is None:
		return None
	last = None
	for negate, segments in parsed:
		input_data = None
		for argv in segments:
			last = _subprocess.run(argv, cwd=cwd, input=input_data,
				capture_output=True, text=True, timeout=120)
			input_data = last.stdout
		rc = last.returncode
		if negate:
			rc = 1 if rc == 0 else 0
		if rc != 0:
			return _subprocess.CompletedProcess(args=str(cmd), returncode=rc,
				stdout=last.stdout if last else "", stderr="")
	return _subprocess.CompletedProcess(args=str(cmd), returncode=0,
		stdout=last.stdout if last else "", stderr="")


def _tree_stamp(root):
	"""Map each file under root to (size, mtime_ns). .git is skipped."""
	stamp = {}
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


def _changed_paths(before, after):
	"""Paths added, removed, or modified between two _tree_stamp snapshots."""
	return sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))


def check_recheck(r):
	import subprocess
	d = load_yaml(r, P(r.root, "findings.yaml"), "recheck")
	if not d:
		return
	regressions = []
	unscored = []
	for item in d.get("findings") or []:
		fid = item.get("id", "?")
		status = item.get("status")
		cmd = item.get("verify_cmd")
		if not cmd or cmd == "manual":
			print(f"  - {fid}: {status}, manual, skipped")
			continue
		if DESTRUCTIVE_CMD.search(str(cmd)):
			# Monotonic safety guard (harness design): a refusal here cannot be
			# re-allowed by later stages, and the command is never executed.
			r.ok(False, "recheck/safety",
				f"{fid}: verify_cmd matches a destructive pattern, refusing to execute it: {str(cmd)[:80]!r}")
			continue
		before = _tree_stamp(r.root)
		try:
			proc = _run_verify_cmd(cmd, cwd=r.root)
		except subprocess.TimeoutExpired:
			r.ok(False, "recheck", f"{fid}: verify_cmd exceeded 120s")
			continue
		changed = _changed_paths(before, _tree_stamp(r.root))
		if changed:
			# Defence in depth behind the argument grammar: a verify step is read-only,
			# so any write it causes makes its verdict untrustworthy.
			r.ok(False, "recheck/safety",
				f"{fid}: verify_cmd changed the tree, verdict discarded: {changed[:5]}")
			continue
		if proc is None:
			# Allowlist refusal (F20-1): parsed shapes only, nothing executed.
			r.ok(False, "recheck/safety",
				f"{fid}: verify_cmd is outside the recheck allowlist, refusing to execute it: {str(cmd)[:80]!r}")
			continue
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
	if unscored:
		r.warn(False, "finding/expect",
			f"verify_cmd pipes into an unscored command for {unscored}; exit code is "
			"the last command's status, so pair the pipe with an evaluable `expect` "
			"or the regression signal is vacuous")
	r.ok(not regressions, "findings/regression", f"regressions detected on fixed findings: {regressions}")


# --------------------------------------------------------------------------
# Intake (INTAKE.md)
# --------------------------------------------------------------------------

AXES = ("user_overlap", "job_overlap", "scale", "availability")


def check_intake(r):
	d = load_yaml(r, P(r.root, "intake.yaml"), "intake")
	if not d:
		return
	need = {"schema_version", "completed_at", "stack", "constraints", "credentials",
		"market", "competitors", "core_jobs", "thresholds", "unknowns", "prior_research"}
	missing = need - set(d)
	r.ok(not missing, "intake", f"intake.yaml missing {sorted(missing)}")

	raw = text(P(r.root, "intake.yaml"))
	r.ok(not re.search(r"://[^/\s\"']+:[^@\s\"']+@", raw), "intake",
		"intake.yaml contains a URL with embedded credentials")
	r.ok(not re.search(r"(?i)(password|secret|api[_-]?key)\s*[:=]\s*[A-Za-z0-9+/_-]{12,}", raw),
		"intake", "intake.yaml contains something that looks like a credential value")

	stack = d.get("stack") or {}
	r.ok(stack.get("id") in STACKS, "intake", f"stack {stack.get('id')!r} not in {sorted(STACKS)}")
	r.ok(stack.get("confidence") in ("measured", "inferred"), "intake",
		f"stack confidence {stack.get('confidence')!r} not measured or inferred")

	r.ok((d.get("constraints") or {}).get("source") in ("inferred", "config"), "intake",
		"constraints source not inferred or config")

	cred = d.get("credentials") or {}
	status = cred.get("status")
	r.ok(status in ("ok", "absent", "refused"), "intake", f"credentials status {status!r} invalid")
	source = str(cred.get("source") or "")
	if status == "ok":
		r.ok(cred.get("read_only") is True, "intake", "credentials ok but read_only is not true")
		r.ok(bool(re.match(r"^(pass|remote_env|env|kit|repo|platform|local|ci):", source)),
			"intake", f"credentials source {source!r} names no rung")
	else:
		debt = text(P(r.root, "coverage-debt.md")).lower()
		r.ok("degrad" in debt or "standard" in debt, "intake",
			f"credentials {status} but coverage-debt.md records no degradation")
		if status == "refused":
			r.ok(bool(cred.get("reason")), "intake", "credentials refused without a reason")
	attempts = cred.get("attempts") or []
	for a in attempts:
		r.ok(a.get("rung") in ("pass", "remote_env", "env", "kit", "repo", "platform",
			"local", "ci"), "intake",
			f"credential attempt rung {a.get('rung')!r} invalid")
		r.ok(a.get("status") in ("ok", "absent", "refused"), "intake",
			f"credential attempt {a.get('rung')}: status {a.get('status')!r} invalid")
		if a.get("rung") == "remote_env":
			r.ok(bool(a.get("host")), "intake", "remote_env attempt records no host")
	if attempts:
		succeeded = any(a.get("status") == "ok" for a in attempts)
		if status == "ok":
			r.ok(succeeded, "intake", "credentials ok but no attempt recorded success")
			r.ok(attempts[-1].get("status") == "ok", "intake",
				"credentials ok but the last recorded attempt did not succeed")
		else:
			r.ok(not succeeded, "intake",
				"an attempt succeeded but credentials status is not ok")

	market = d.get("market") or {}
	for field in ("category", "buyer", "job", "deployment", "source"):
		r.ok(bool(market.get(field)), "intake", f"market.{field} is empty")

	block = d.get("competitors") or {}
	cands = block.get("candidates") or []
	selected_list = block.get("selected") or []
	if cands:
		r.ok(bool(block.get("selection_rule")), "intake", "competitors.selection_rule is empty")
		r.ok(len(cands) >= 3, "intake",
			f"only {len(cands)} candidate(s) evaluated; 3 required before selecting")
	ids = [c.get("id") for c in cands]
	r.ok(len(ids) == len(set(ids)), "intake", "duplicate competitor id")
	for c in cands:
		cid = c.get("id")
		ax = c.get("axes") or {}
		gone = set(AXES) - set(ax)
		r.ok(not gone, "intake", f"{cid}: axes missing {sorted(gone)}")
		if not gone:
			total = sum(ax.values())
			r.ok(total == c.get("score"), "intake",
				f"{cid}: score {c.get('score')} does not equal axes sum {total}")
			r.ok(all(isinstance(v, int) and 0 <= v <= 3 for v in ax.values()), "intake",
				f"{cid}: axis values must be integers 0 to 3")
		if not c.get("selected"):
			r.ok(bool(c.get("rejected_because")), "intake", f"{cid}: rejected without a reason")
			continue
	if cands:
		flagged = {c.get("id") for c in cands if c.get("selected")}
		r.ok(flagged == set(selected_list), "intake",
			f"selected list {sorted(selected_list)} != flagged {sorted(flagged)}")
		k = 5
		if os.path.isfile(P(r.root, "config", "quality.yaml")):
			cfg = load_yaml(r, P(r.root, "config", "quality.yaml"), "intake") or {}
			k = cfg.get("competitor_count") or 5
		admissible = [c for c in cands
			if (c.get("axes") or {}).get("user_overlap", 0) >= 2
			and (c.get("axes") or {}).get("job_overlap", 0) >= 2]
		k = min(k, len(admissible))
		order = sorted(admissible, key=lambda c: (
			-c.get("score", 0), -((c.get("axes") or {}).get("scale", 0)), c.get("name", "")))
		top = {c.get("id") for c in order[:k]}
		r.ok(flagged == top, "intake",
			f"selection {sorted(flagged)} is not the top {k} of the admissible ranking {sorted(top)}")
		r.ok(len(admissible) >= 2, "intake",
			f"only {len(admissible)} admissible competitor(s); a market claim needs 2")
		r.warn(any(c.get("on_vendor_site") is False for c in cands if c.get("selected")),
			"intake", "no independently sourced competitor; the set may mirror the vendor's own comparison page")

	src_index = {}
	spath = os.path.join(r.root, "docs", "research", "sources.yaml")
	if os.path.isfile(spath):
		sd = load_yaml(r, spath, "intake") or {}
		for s in sd.get("sources") or []:
			src_index[s.get("id")] = s
	kinds = set()
	for c in cands:
		cid = c.get("id")
		cites = c.get("sources") or []
		strings = [x for x in cites if isinstance(x, str)]
		r.ok(len(strings) == len(cites), "intake",
			f"{cid}: sources must be a list of source ids from sources.yaml, not inline objects")
		for sid in strings:
			r.ok(sid in src_index, "intake", f"{cid}: cites unknown source {sid!r}")
			if sid in src_index:
				kind = src_index[sid].get("kind")
				r.ok(kind in SOURCE_CEILINGS, "intake",
					f"{sid}: kind {kind!r} is not a source class")
				kinds.add(kind)
				if kind in ("review", "vendor_blog", "review_platform"):
					r.ok(isinstance(src_index[sid].get("publisher_sells"), bool), "intake",
						f"{sid}: {kind} must record publisher_sells true or false")
				cred = src_index[sid].get("credibility")
				r.ok(isinstance(cred, (int, float)) and not isinstance(cred, bool)
					and 0.0 <= cred <= 1.0, "intake",
					f"{sid}: credibility {cred!r} must be a number in 0..1")
				if isinstance(cred, (int, float)) and not isinstance(cred, bool) and kind in SOURCE_CEILINGS:
					r.ok(cred <= SOURCE_CEILINGS[kind], "intake",
						f"{sid}: credibility {cred} exceeds the {kind} ceiling "
						f"{SOURCE_CEILINGS[kind]} (DEEP-RESEARCH.md stage 4); "
						"corroboration raises a claim, not a source")
		if c.get("selected"):
			r.ok(len(set(strings)) >= 2, "intake",
				f"{cid}: selected on {len(set(strings))} source(s); 2 required")
	if cands:
		from urllib.parse import urlparse
		cand_hosts = {urlparse(str(c.get("url") or "")).netloc for c in cands}
		ind_kinds = {"analyst", "review", "review_platform", "oss", "press", "regulator"}
		independent = set()
		for sid in {x for c in cands for x in (c.get("sources") or []) if isinstance(x, str)}:
			src = src_index.get(sid) or {}
			if src.get("kind") not in ind_kinds:
				continue
			if src.get("publisher_sells") is True:
				continue
			if urlparse(str(src.get("url") or "")).netloc in cand_hosts:
				continue
			independent.add(sid)
		r.ok(bool(independent), "intake",
			f"competitor evidence has no independent source: {sorted(kinds)} found, but every one "
			"is vendor-authored, sells into the list, or shares a host with a candidate")

	research = d.get("research") or {}
	note_rel = str(research.get("note") or "docs/research/competitive-landscape/README.md")
	note = os.path.join(r.root, note_rel)
	if cands:
		r.ok(os.path.isfile(note), "intake", f"missing research note {note_rel}")
		body = text(note)
		for heading in ("## Sources", "## Decisions", "## Rejected options",
			"## Negative results", "## Search lanes", "## Citation discharge"):
			r.ok(heading in body, "intake", f"{note_rel} missing {heading!r}")
		r.ok(bool(re.search(r"(?im)^(-\s+)?category:|^## .*market", body)), "intake",
			f"{note_rel} defines no market, buyer, or job")
		for concept, pat in (("contradictions", r"(?i)contradict"),
			("gaps or unknowns", r"(?i)\bgap|\bunknown|not evidenced"),
			("limitations", r"(?i)limitation|\bstop\b")):
			r.ok(bool(re.search(pat, body)), "intake", f"{note_rel} records no {concept}")
		depth = body.split("## Depth review", 1)[-1].split("\n## ", 1)[0].strip() if "## Depth review" in body else ""
		r.ok(len(depth) >= 300, "intake",
			f"{note_rel} has no depth review; the research must judge itself")
		r.ok(bool(re.search(r"(?i)weakest|weakness|would change|not checked", depth)), "intake",
			"depth review names no weakness; a review that finds nothing is unfinished")
		scores = [int(m.group(1)) for m in re.finditer(r"^\| [A-Za-z][\w ]+ \| (\d) \|", depth, re.M)]
		if any(s <= 1 for s in scores):
			repair = depth.split("Fixed after review", 1)[-1] if "Fixed after review" in depth else ""
			r.ok(len(repair.strip()) >= 40, "intake",
				"depth review scores a 1 or less but records no repair; a low score is a work order")
		matrix = ""
		if "## Capability matrix" in body:
			matrix = body
		else:
			import glob as _glob
			for cand in _glob.glob(os.path.join(os.path.dirname(note), "*matrix*.md")):
				matrix += text(cand)
		r.ok(bool(matrix), "intake",
			f"{note_rel} and its folder have no capability matrix")
		rows = [l for l in matrix.splitlines() if l.startswith("| ") and "---" not in l]
		r.ok(len(rows) >= 11, "intake",
			f"capability matrix has {max(len(rows) - 1, 0)} rows; 10 capabilities required")
		header = next((l for l in matrix.splitlines() if l.startswith("| ")), "")
		cols = [c for c in header.strip().strip("|").split("|") if c.strip()]
		r.ok(len(cols) >= len(selected_list) + 1, "intake",
			f"capability matrix has {len(cols)} columns; {len(selected_list)} competitors plus a label required")
		if "## PRISMA flow" in body:
			prisma = {}
			for key in ("identified", "screened", "included", "archived"):
				m = re.search(rf"(?i)^- {key}:\s*(\d+)", body, re.M)
				if m:
					prisma[key] = int(m.group(1))
			r.ok(len(prisma) == 4, "intake", f"PRISMA flow incomplete: found {sorted(prisma)}")
			if len(prisma) == 4:
				r.ok(prisma["identified"] >= prisma["screened"] >= prisma["included"] >= 1,
					"intake", f"PRISMA counts do not add up: {prisma}")

	synth_path = os.path.join(os.path.dirname(note), "SYNTHESIS.md") if cands else ""
	if cands:
		rel_synth = os.path.relpath(synth_path, r.root)
		if r.ok(os.path.isfile(synth_path), "intake",
				f"missing synthesis document {rel_synth}; the landscape note is the audit trail, "
				"SYNTHESIS.md is the knowledge product (DEEP-RESEARCH.md)"):
			sbody = text(synth_path)
			for heading in SYNTHESIS_HEADINGS:
				r.ok(heading in sbody, "intake", f"{rel_synth} missing {heading!r}")

	jobs = d.get("core_jobs") or []
	r.ok(1 <= len(jobs) <= 5, "intake", f"{len(jobs)} core jobs; 1 to 5 required")
	for j in jobs:
		gone = {"id", "name", "entry"} - set(j)
		r.ok(not gone, "intake", f"core job {j.get('id')} missing {sorted(gone)}")

	baseline = str(d.get("git_baseline") or "")
	r.ok(bool(re.fullmatch(r"[0-9a-f]{64}", baseline)), "intake",
		"intake.yaml has no git_baseline fingerprint; run pfct_check.py fingerprint and record it")
	r.ok(isinstance(d.get("git_dirty"), list), "intake", "intake.yaml has no git_dirty path list")

	fleet = d.get("fleet_services")
	if fleet is not None:
		r.ok(isinstance(fleet, list), "intake", "fleet_services must be a list")
		for entry in fleet or []:
			svc = entry.get("service")
			r.ok(svc in ("keycloak", "openbao", "spicedb"), "intake",
				f"fleet service {svc!r} not in keycloak, openbao, spicedb")
			r.ok(entry.get("mode") in ("readonly", "scoped"), "intake",
				f"{svc}: mode {entry.get('mode')!r} not readonly or scoped")
			r.ok(entry.get("status") in ("ok", "unreachable", "absent"), "intake",
				f"{svc}: status {entry.get('status')!r} not ok, unreachable, or absent")
			endpoint = str(entry.get("endpoint") or "")
			r.ok(bool(endpoint), "intake", f"{svc}: no endpoint recorded")
			r.ok(not re.search(r"://[^/\s\"']+:[^@\s\"']+@", endpoint), "intake",
				f"{svc}: endpoint carries credentials")

	research = d.get("research") or {}
	lanes = research.get("search_lanes") or []
	if cands:
		r.ok(bool(lanes), "intake",
			"no research.search_lanes recorded; search availability is unproven")
		r.ok(any(l.get("status") == "ok" for l in lanes), "intake",
			"no working search lane recorded; a market ranked without search is unproven")
	for lane in lanes:
		r.ok(lane.get("lane") in ("native", "ollama", "corpus"), "intake",
			f"search lane {lane.get('lane')!r} not native, ollama, or corpus")
		r.ok(lane.get("status") in ("ok", "failed", "absent"), "intake",
			f"{lane.get('lane')}: status {lane.get('status')!r} not ok, failed, or absent")

	r.ok((d.get("thresholds") or {}).get("source") in ("defaults", "repo"), "intake",
		"thresholds source not defaults or repo")

	for u in d.get("unknowns") or []:
		r.ok(bool(u.get("default_taken")), "intake",
			f"unknown {u.get('id')} records no default taken")

	prior = d.get("prior_research")
	r.ok(isinstance(prior, dict), "intake",
		"prior_research must be a mapping inventorying pre-existing research (INTAKE.md, Prior research); "
		"an empty topics list with recorded searched_paths is the honest no-corpus case")
	if isinstance(prior, dict):
		searched = prior.get("searched_paths") or []
		r.ok(isinstance(searched, list) and len(searched) >= 1, "intake",
			"prior_research.searched_paths must list where prior research was looked for "
			"(docs/research, docs/adrs, docs/architecture, ...)")
		topics = prior.get("topics") or []
		r.ok(isinstance(topics, list), "intake", "prior_research.topics must be a list")
		for topic in topics if isinstance(topics, list) else []:
			if not isinstance(topic, dict):
				r.ok(False, "intake", "prior_research topic is not a mapping with path/kind/use")
				continue
			tpath = topic.get("path")
			exists = bool(tpath) and (os.path.isfile(os.path.join(r.root, str(tpath)))
									  or os.path.isdir(os.path.join(r.root, str(tpath))))
			r.ok(exists, "intake",
				f"prior_research topic {tpath!r} does not exist in the repository")
			r.ok(bool(str(topic.get("kind") or "").strip()), "intake",
				f"prior_research topic {tpath!r} has no kind (research|adr|audit|report|other)")
			r.ok(bool(str(topic.get("use") or "").strip()), "intake",
				f"prior_research topic {tpath!r} has no use statement (which lanes or decisions it informs, or background only)")
	rpath = P(r.root, "REQUESTS.md")
	if os.path.isfile(rpath):
		for i, line in enumerate(text(rpath).splitlines(), 1):
			if not line.startswith("| "):
				continue
			if line.startswith("| id ") or set(line.replace("|", "").strip()) <= set("-: "):
				continue
			cells = [c.strip() for c in line.strip().strip("|").split("|")]
			r.ok(len(cells) >= 3 and bool(cells[2]), "intake",
				f"REQUESTS.md:{i} records no decision in the 'default taken' column")


# --------------------------------------------------------------------------
# Quality bar (QUALITY.md)
# --------------------------------------------------------------------------

SUPERLATIVES = (
	"world-class", "best-in-class", "world class", "industry-leading",
	"industry leading", "cutting-edge", "cutting edge", "revolutionary",
	"seamless", "unrivaled", "unrivalled", "second to none",
)
POSITIONS = {"leads", "parity", "behind", "unproven"}
BAR_ROWS = ("state of the art", "leading", "stable", "reliable", "robust", "ergonomic", "beautiful")
QC_VERDICTS = {"pass", "fail", "unproven"}


def check_quality(r):
	cfg = {}
	if os.path.isfile(P(r.root, "config", "quality.yaml")):
		cfg = load_yaml(r, P(r.root, "config", "quality.yaml"), "quality") or {}
	competitors = []
	comp_ids = set()
	for c in list(cfg.get("competitors") or []):
		if c.get("id") in comp_ids:
			continue
		comp_ids.add(c.get("id"))
		competitors.append(c)
	if os.path.isfile(P(r.root, "intake.yaml")):
		iv = load_yaml(r, P(r.root, "intake.yaml"), "quality") or {}
		for c in ((iv.get("competitors") or {}).get("candidates") or []):
			if not c.get("selected") or c.get("id") in comp_ids:
				continue
			comp_ids.add(c.get("id"))
			competitors.append(c)

	rows = []
	if os.path.isfile(P(r.root, "benchmarks.yaml")):
		b = load_yaml(r, P(r.root, "benchmarks.yaml"), "quality") or {}
		rows = b.get("benchmarks") or []
	by_id = {}
	for row in rows:
		bid = row.get("id")
		need = {"id", "capability", "axis", "unit", "method", "platform", "competitors", "direction"}
		missing = need - set(row)
		r.ok(not missing, "quality", f"benchmark {bid} missing {sorted(missing)}")
		r.ok(bid not in by_id, "quality", f"duplicate benchmark id {bid}")
		by_id[bid] = row
		r.ok(len(row.get("competitors") or []) >= 1, "quality", f"benchmark {bid} names no competitor")
		pv = (row.get("platform") or {}).get("value")
		r.ok(isinstance(pv, (int, float)) and not isinstance(pv, bool), "quality",
			f"benchmark {bid} platform value is not numeric")
		for c in row.get("competitors") or []:
			r.ok(isinstance(c.get("value"), (int, float)), "quality",
				f"benchmark {bid} competitor value is not numeric")
			if comp_ids and c.get("id"):
				r.ok(c["id"] in comp_ids, "quality",
					f"benchmark {bid}: competitor {c['id']!r} is not a configured competitor")

	q = {}
	if os.path.isfile(P(r.root, "quality.yaml")):
		q = load_yaml(r, P(r.root, "quality.yaml"), "quality") or {}
	caps = q.get("capabilities") or []
	if caps:
		r.ok(bool(q.get("axis")), "quality", "quality.yaml has no axis")
	seen = set()
	for c in caps:
		key = c.get("key")
		r.ok(key not in seen, "quality", f"duplicate capability {key}")
		seen.add(key)
		v = c.get("verdict")
		r.ok(v in POSITIONS, "quality", f"{key}: verdict {v!r} not in {sorted(POSITIONS)}")
		if v == "leads":
			bid = c.get("benchmark")
			found = r.ok(bid in by_id, "quality", f"{key}: leads without a benchmark row")
			r.ok(len(competitors) >= 2, "quality",
				f"{key}: leads with {len(competitors)} configured competitor(s), 2 required")
			if found:
				row = by_id[bid]
				r.ok(len(row.get("competitors") or []) >= 2, "quality",
					f"{bid}: benchmark names {len(row.get('competitors') or [])} competitor(s); "
					"a leads claim requires at least two")
				pv = row["platform"]["value"]
				vals = [x["value"] for x in row["competitors"]]
				noise = row.get("noise") or 0
				direction = row.get("direction")
				if direction == "lower_is_better":
					best = min(vals)
					r.ok(pv < best, "quality", f"{key}: leads but {bid} shows {pv} against best {best}")
					r.ok(best - pv > noise, "quality",
						f"{key}: margin {best - pv} does not exceed noise {noise}")
				elif direction == "higher_is_better":
					best = max(vals)
					r.ok(pv > best, "quality", f"{key}: leads but {bid} shows {pv} against best {best}")
					r.ok(pv - best > noise, "quality",
						f"{key}: margin {pv - best} does not exceed noise {noise}")
				else:
					r.ok(False, "quality",
						f"{bid}: direction {direction!r} not in ('higher_is_better', 'lower_is_better')")
		elif v == "behind":
			r.ok(bool(re.fullmatch(r"F\d+-\d+", str(c.get("finding") or ""))), "quality",
				f"{key}: behind without a finding link")
		elif v == "parity":
			r.ok(bool((c.get("best_competitor") or {}).get("id")), "quality",
				f"{key}: parity without a named competitor")
		elif v == "unproven":
			r.ok(bool(c.get("reason")), "quality", f"{key}: unproven without a reason")

	for n, path in lane_files(r.root):
		if n < 20:
			continue
		name = os.path.basename(path)
		body = text(path)
		r.ok("## Quality bar" in body, "quality", f"{name} has no '## Quality bar' section")
		for label in BAR_ROWS:
			row = re.search(rf"^\| {re.escape(label)} \|(.+)$", body, re.M)
			if not r.ok(row is not None, "quality", f"{name}: quality bar missing the {label!r} row"):
				continue
			cells = [c.strip() for c in row.group(1).split("|")]
			if len(cells) < 3:
				r.ok(False, "quality", f"{name}: {label!r} row has too few cells")
				continue
			for label_index, what in ((-3, "measurement"), (-2, "verdict")):
				cell = cells[label_index]
				if cell.startswith("<"):
					r.warn(False, "quality", f"{name}: {label!r} {what} placeholder not filled")
				elif what == "verdict":
					r.ok(cell in QC_VERDICTS, "quality",
						f"{name}: {label!r} verdict {cell!r} not in {sorted(QC_VERDICTS)}")
				else:
					r.ok(bool(cell), "quality", f"{name}: {label!r} measurement is empty")

	targets = [p for _, p in lane_files(r.root)]
	for name in ("README.md", "90-architecture.md", "99-roadmap.md"):
		path = P(r.root, name)
		if os.path.isfile(path):
			targets.append(path)
	for path in targets:
		for i, line in enumerate(text(path).splitlines(), 1):
			low = line.lower()
			if not any(s in low for s in SUPERLATIVES):
				continue
			if "bm-" in low or "benchmark" in low:
				continue
			r.warn(False, "QUALITY",
				f"{os.path.basename(path)}:{i} superlative without a benchmark: {line.strip()[:70]}")


# --------------------------------------------------------------------------
# Capability model (CAPABILITY.md)
# --------------------------------------------------------------------------

CAP_CLASSES = ("absent", "partial", "parity", "frontier", "beyond")
CAP_IMPORTANCE = ("critical", "table_stakes", "differentiating", "optional", "hygiene", "management")
HYGIENE_CLUSTERS = ("auth_session", "input_validation", "error_handling", "observability",
	"performance", "accessibility_i18n", "backup_restore", "secrets")
MANAGEMENT_CLUSTERS = ("user_admin", "roles_permissions", "tenant_config", "audit_review",
	"data_export_deletion", "support_impersonation", "migrations_rollback", "entitlements")
CAP_ENUMERATIONS = ("standards", "competitors", "literature", "incidents")
CAP_PLAN_REQUIRED = ("critical", "table_stakes", "differentiating")
CAP_KEY = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z0-9_]+)+$")


def _cap_frontier(r, cid, frontier, src_index):
	"""Validate one frontier object. Returns True only when it stands as evidence."""
	if not isinstance(frontier, dict):
		r.ok(False, "capability", f"{cid}: frontier is not a mapping with statement, source, tier, archive")
		return False
	ok = True
	statement = str(frontier.get("statement") or "").strip()
	ok = r.ok(len(statement) >= 40, "capability",
		f"{cid}: frontier statement {statement[:40]!r} is not a measurable property; "
		"'best practice' is not a frontier") and ok
	source = str(frontier.get("source") or "")
	ok = r.ok(bool(source), "capability", f"{cid}: frontier names no source") and ok
	if source:
		src = src_index.get(source)
		ok = r.ok(src is not None, "capability",
			f"{cid}: frontier source {source!r} is not in docs/research/sources.yaml; "
			"a frontier without an archived source is an assertion") and ok
		if src is not None and src.get("archive"):
			ok = r.ok(str(frontier.get("archive") or "") == str(src["archive"]), "capability",
				f"{cid}: frontier archive {frontier.get('archive')!r} != sources.yaml archive "
				f"{src['archive']!r} for {source}") and ok
			if frontier.get("tier") and src.get("tier"):
				r.warn(str(frontier["tier"]) == str(src["tier"]), "capability",
					f"{cid}: frontier tier {frontier['tier']!r} != sources.yaml tier {src['tier']!r}")
	tier = str(frontier.get("tier") or "")
	ok = r.ok(tier in ("T1", "T2", "T3"), "capability",
		f"{cid}: frontier tier {tier!r} not T1, T2, or T3") and ok
	archive = str(frontier.get("archive") or "")
	ok = r.ok(archive.startswith("docs/research/sources/"), "capability",
		f"{cid}: frontier archive {archive!r} is not under docs/research/sources/") and ok
	if archive.startswith("docs/research/sources/"):
		ok = r.ok(os.path.isfile(os.path.join(r.root, archive)), "capability",
			f"{cid}: frontier archive {archive} does not exist") and ok
	return ok


def check_capability(r):
	ref = "capability"
	tax = load_yaml(r, P(r.root, "capability-taxonomy.yaml"), ref) or {}
	model = load_yaml(r, P(r.root, "capability-model.yaml"), ref) or {}
	if not isinstance(tax, dict):
		tax = {}
	if not isinstance(model, dict):
		model = {}

	# Source registry: frontier and standard citations must resolve against it.
	src_index = {}
	spath = os.path.join(r.root, "docs", "research", "sources.yaml")
	if os.path.isfile(spath):
		sd = load_yaml(r, spath, ref) or {}
		if not isinstance(sd, dict):
			sd = {}
		for s in sd.get("sources") or []:
			if isinstance(s, dict) and s.get("id"):
				src_index[s["id"]] = s

	# Selected competitors, for the table_stakes evidence rule.
	selected_ids = set()
	ipath = P(r.root, "intake.yaml")
	if os.path.isfile(ipath):
		iv = load_yaml(r, ipath, ref) or {}
		if not isinstance(iv, dict):
			iv = {}
		block = iv.get("competitors") or {}
		selected_ids = set(block.get("selected") or [])
		if not selected_ids:
			selected_ids = {c.get("id") for c in block.get("candidates") or []
				if isinstance(c, dict) and c.get("selected")}

	# Taxonomy: unique dotted keys, each with an owning lane (CAPABILITY.md "The join").
	tax_entries = tax.get("keys") or []
	r.ok(isinstance(tax_entries, list), ref, "capability-taxonomy.yaml has no keys list")
	tax_keys = {}
	lane_numbers = {n for n, _ in lane_files(r.root)}
	for i, entry in enumerate(tax_entries if isinstance(tax_entries, list) else []):
		if isinstance(entry, str):
			entry = {"key": entry}
		if not isinstance(entry, dict):
			r.ok(False, ref, f"taxonomy entry {i} is not a mapping")
			continue
		key = entry.get("key")
		r.ok(isinstance(key, str) and bool(key), ref, f"taxonomy entry {i} has no key")
		if not isinstance(key, str) or not key:
			continue
		r.ok(key not in tax_keys, ref, f"duplicate taxonomy key {key}")
		r.ok(bool(CAP_KEY.match(key)), ref,
			f"taxonomy key {key!r} is not a dotted capability key (prefix.name)")
		missing = {"owner_service", "introduced_by", "description"} - set(entry)
		r.ok(not missing, ref, f"taxonomy key {key} missing {sorted(missing)}")
		introduced = entry.get("introduced_by")
		r.ok(is_int(introduced), ref, f"{key}: introduced_by {introduced!r} is not a lane number")
		if is_int(introduced) and lane_numbers:
			r.ok(introduced in lane_numbers, ref,
				f"{key}: introduced_by lane {introduced} has no lane file; a key with no lane is untracked")
		tax_keys[key] = entry
	ordered = [e.get("key") if isinstance(e, dict) else e for e in tax_entries]
	r.warn(all(isinstance(x, str) for x in ordered) and ordered == sorted(ordered), ref,
		"taxonomy keys are not sorted; the registry is sorted")

	# Plan and finding joins, resolved once.
	plan_caps = set()
	plan_path = os.path.join(r.root, "docs", "plans", "pfct", "plan.yaml")
	if os.path.isfile(plan_path):
		pd = load_yaml(r, plan_path, ref) or {}
		if not isinstance(pd, dict):
			pd = {}
		for it in pd.get("items") or []:
			if isinstance(it, dict):
				plan_caps.update(it.get("capabilities") or [])
	fix_texts = []
	fd = load_yaml(r, P(r.root, "findings.yaml"), ref) or {}
	if not isinstance(fd, dict):
		fd = {}
	for f in fd.get("findings") or []:
		if isinstance(f, dict) and f.get("required_fix"):
			fix_texts.append(str(f["required_fix"]))

	def joined(cid):
		if cid in plan_caps:
			return True
		pat = re.compile(r"(?<![A-Za-z0-9_.])" + re.escape(cid) + r"(?![A-Za-z0-9_.])")
		return any(pat.search(t) for t in fix_texts)

	caps = model.get("capabilities") or []
	r.ok(isinstance(caps, list), ref, "capability-model.yaml has no capabilities list")
	seen_ids = set()
	hygiene_seen = set()
	management_seen = set()
	per_domain = {}
	per_importance = {}

	for entry in caps if isinstance(caps, list) else []:
		if not isinstance(entry, dict):
			r.ok(False, ref, "capability-model entry is not a mapping")
			continue
		cid = entry.get("id")
		r.ok(isinstance(cid, str) and bool(cid), ref, "capability-model entry has no id")
		if not isinstance(cid, str) or not cid:
			continue
		r.ok(cid not in seen_ids, ref, f"duplicate capability-model id {cid}")
		seen_ids.add(cid)
		if entry.get("orphaned") is True:
			continue
		r.ok(cid in tax_keys, ref,
			f"{cid}: model entry with no taxonomy key; the join is broken at the first link")
		tax_row = tax_keys.get(cid) or {}

		missing = {"domain", "statement", "importance", "class", "enumerations"} - set(entry)
		r.ok(not missing, ref, f"{cid}: missing {sorted(missing)}")
		importance = entry.get("importance")
		r.ok(importance in CAP_IMPORTANCE, ref,
			f"{cid}: importance {importance!r} not in {sorted(CAP_IMPORTANCE)}")
		klass = entry.get("class")
		r.ok(klass in CAP_CLASSES, ref, f"{cid}: class {klass!r} not in {sorted(CAP_CLASSES)}")
		r.ok(bool(str(entry.get("statement") or "").strip()), ref, f"{cid}: no statement")

		enums = entry.get("enumerations") or {}
		gone = set(CAP_ENUMERATIONS) - set(enums if isinstance(enums, dict) else {})
		r.ok(not gone, ref, f"{cid}: enumerations missing {sorted(gone)}; record all four, even as false")
		if isinstance(enums, dict):
			for name in CAP_ENUMERATIONS:
				if name in enums:
					r.ok(isinstance(enums[name], bool), ref,
						f"{cid}: enumerations.{name} {enums[name]!r} is not true or false")
			hits = sum(1 for name in CAP_ENUMERATIONS if enums.get(name) is True)
			r.warn(hits >= 3, ref,
				f"{cid}: found by {hits} of 4 enumerations; fewer than 3 is thin evidence "
				"for a capability claims-making entry")
			if enums and not any(enums.get(name) is True for name in CAP_ENUMERATIONS):
				r.ok(False, ref,
					f"{cid}: found by none of the four enumerations; remove it from the model or evidence it "
					"from an enumeration: an unevidenced preference is not planned work, and optional "
					"importance with a deferral reason does not excuse it")

		# Platform capabilities are introduced by lane 10; hygiene and management live there.
		if entry.get("domain") == "platform" and tax_row:
			r.ok(tax_row.get("introduced_by") == 10, ref,
				f"{cid}: platform capability introduced_by {tax_row.get('introduced_by')!r}, "
				"not lane 10; lane 10 owns hygiene and management")

		# Hygiene and management clusters: exact sets, platform domain only.
		cluster = entry.get("cluster")
		if importance == "hygiene":
			r.ok(entry.get("domain") == "platform", ref,
				f"{cid}: hygiene capability scoped to domain {entry.get('domain')!r}, not platform")
			r.ok(cluster in HYGIENE_CLUSTERS, ref,
				f"{cid}: cluster {cluster!r} not in the eight hygiene clusters")
			if cluster in HYGIENE_CLUSTERS:
				hygiene_seen.add(cluster)
		elif importance == "management":
			r.ok(entry.get("domain") == "platform", ref,
				f"{cid}: management capability scoped to domain {entry.get('domain')!r}, not platform")
			r.ok(cluster in MANAGEMENT_CLUSTERS, ref,
				f"{cid}: cluster {cluster!r} not in the eight management clusters")
			if cluster in MANAGEMENT_CLUSTERS:
				management_seen.add(cluster)
		elif cluster:
			r.warn(False, ref, f"{cid}: carries cluster {cluster!r} but importance is {importance!r}")

		na_reason = str(entry.get("not_applicable_reason") or "").strip()
		if na_reason:
			r.ok(klass == "parity", ref,
				f"{cid}: not_applicable_reason with class {klass!r}; a cluster that does not apply "
				"is recorded class parity with the reason")

		# Frontier and alternative evidence.
		frontier_evidence = False
		if entry.get("frontier") is not None:
			frontier_evidence = _cap_frontier(r, cid, entry.get("frontier"), src_index)
		standard = str(entry.get("standard") or "")
		standard_evidence = False
		if standard:
			standard_evidence = standard in src_index
			r.ok(standard_evidence, ref,
				f"{cid}: standard {standard!r} is not a source id in sources.yaml; "
				"an unevidenced standard is 'obviously every product has this'")
		offering = entry.get("competitors_offering") or []

		if importance == "differentiating":
			r.ok(frontier_evidence, ref,
				f"{cid}: differentiating without a valid frontier; the frontier is the claim")
			if klass == "parity":
				r.ok(bool(str(entry.get("parity_justification") or "").strip()), ref,
					f"{cid}: parity on a differentiating capability needs a parity_justification")
		elif importance == "table_stakes":
			distinct = {x for x in offering if isinstance(x, str)}
			if selected_ids and distinct:
				unknown = sorted(distinct - selected_ids)
				r.ok(not unknown, ref,
					f"{cid}: competitors_offering {unknown} are not selected competitors")
			if not (standard_evidence or frontier_evidence):
				r.ok(len(distinct) >= 2, ref,
					f"{cid}: table_stakes needs competitors_offering naming at least two selected "
					"competitors, or a standard source, or a frontier")
		elif importance == "critical":
			r.ok(frontier_evidence or standard_evidence, ref,
				f"{cid}: critical needs a frontier or a standard source; absence is a defect, "
				"so the requirement must be citable")
		elif importance in ("hygiene", "management"):
			r.ok(frontier_evidence or standard_evidence or bool(na_reason), ref,
				f"{cid}: {importance} needs a frontier or a standard source, "
				"or a not_applicable_reason at parity")
		elif importance == "optional" and klass not in ("frontier", "beyond"):
			r.ok(joined(cid), ref,
				f"{cid}: optional capability below frontier reaches no plan item and no finding required_fix; "
				"sequence it in the plan like any other needed work: deferral is not a disposition")

		domain = entry.get("domain")
		per_domain[domain] = per_domain.get(domain, 0) + 1
		per_importance[domain] = per_importance.setdefault(domain, {})
		per_importance[domain][importance] = per_importance[domain].get(importance, 0) + 1

		# The join to work: plan item, or a finding whose fix names the key.
		if importance in CAP_PLAN_REQUIRED:
			r.ok(joined(cid), ref,
				f"{cid}: {importance} capability reaches no plan item and no finding required_fix; "
				"discovery that stops at the model is a wish list")
		elif importance in ("hygiene", "management") and klass in ("absent", "partial"):
			r.ok(joined(cid), ref,
				f"{cid}: {importance} below parity (class {klass}) reaches no plan item and no "
				"finding; at partial it is a finding with domain-critical weight")

	r.warn(any(e.get("importance") == "differentiating"
		for e in caps if isinstance(e, dict) and e.get("orphaned") is not True), ref,
		"no differentiating capability in the model; a model with nothing to win on is a list, "
		"unless the market evidence says the platform is already at the frontier")

	for key, row in sorted(tax_keys.items()):
		if row.get("orphaned") is True:
			continue
		r.ok(key in seen_ids, ref,
			f"{key}: taxonomy key with no capability-model entry; untracked at the second link")

	missing_hygiene = [c for c in HYGIENE_CLUSTERS if c not in hygiene_seen]
	r.ok(not missing_hygiene, ref,
		f"hygiene clusters missing from capability-model.yaml: {missing_hygiene}; "
		"the gate checks the full set, because a sampled checklist gets skipped")
	for dm in sorted(x for x in per_importance if isinstance(x, str)):
		if dm == "platform":
			continue
		r.warn(per_importance[dm].get("table_stakes", 0) >= 1, ref,
			f"{dm}: no table_stakes capability recorded; check the obvious requirements were not skipped")
	lpath = P(r.root, "03-lanes.yaml")
	if os.path.isfile(lpath):
		lp = load_yaml(r, lpath, ref) or {}
		if isinstance(lp, dict):
			declared = set()
			for row in (lp.get("domain") or {}).values():
				if isinstance(row, dict):
					declared.update(row.get("domains") or [])
			thin = sorted(dm for dm in declared if per_domain.get(dm, 0) < 5)
			r.warn(not thin, ref,
				f"domains with fewer than 5 modelled capabilities: {thin}")

	missing_management = [c for c in MANAGEMENT_CLUSTERS if c not in management_seen]
	r.ok(not missing_management, ref,
		f"management clusters missing from capability-model.yaml: {missing_management}; "
		"the gate checks the full set, because a sampled checklist gets skipped")


# --------------------------------------------------------------------------
# Plans (PLAN.md)
# --------------------------------------------------------------------------

EFFORTS = ("low", "medium", "high", "xl")


def has_cycle(graph):
	state = {}

	def visit(node):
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


def strip_fences(body):
	out = []
	fenced = False
	for line in body.splitlines():
		if line.strip().startswith("```"):
			fenced = not fenced
			continue
		if not fenced:
			out.append(line)
	return "\n".join(out)


def declared_files(path):
	body = text(path)
	sec = body.split("## Files touched", 1)[-1].split("\n## ", 1)[0]
	out = set()
	for line in sec.splitlines():
		m = re.search(r"`([^`]+)`", line)
		if m:
			out.add(m.group(1))
	return out


def git_run(root, *args):
	import subprocess
	return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)



def dirty_fingerprint(root):
	"""Hash the working tree outside the two docs roots.

	Captures status, the tracked diff, and the content of every untracked file,
	so a run can prove it changed nothing without requiring a clean tree first.
	"""
	import hashlib
	import subprocess

	def run(*args):
		return subprocess.run(["git", *args], cwd=root, capture_output=True).stdout

	excluded = ("docs/pfct/", "docs/plans/pfct/", "docs/research/")
	status = [l for l in run("status", "--porcelain", "--untracked-files=all").decode(
		"utf-8", "replace").splitlines()
		if not re.match(r'^.{2} "?docs/(pfct|plans/pfct|research)/', l)]
	diff = run("diff", "HEAD", "--", ".", ":(exclude)docs/pfct", ":(exclude)docs/plans/pfct", ":(exclude)docs/research")
	untracked = sorted(p for p in run("ls-files", "--others", "--exclude-standard").decode(
		"utf-8", "replace").splitlines() if not p.startswith(excluded))
	digest = hashlib.sha256()
	digest.update("\n".join(status).encode())
	digest.update(diff)
	for path in untracked:
		digest.update(path.encode())
		try:
			with open(os.path.join(root, path), "rb") as fh:
				digest.update(hashlib.sha256(fh.read()).digest())
		except OSError:
			digest.update(b"unreadable")
	return digest.hexdigest(), [l[3:].strip().strip('"') for l in status]

def check_plans(r):
	base = os.path.join(r.root, "docs", "plans", "pfct")
	r.ok(os.path.isdir(base), "plans", "missing docs/plans/pfct")
	for name in ("README.md", "plan.yaml", "milestones.md"):
		r.ok(os.path.isfile(os.path.join(base, name)), "plans",
			f"missing docs/plans/pfct/{name}")
	rat_path = os.path.join(base, "rationalization.md")
	rat_body = text(rat_path) if os.path.isfile(rat_path) else ""
	if STRICT:
		r.ok(os.path.isfile(rat_path), "plans",
			"missing docs/plans/pfct/rationalization.md; Phase 9 rationalization is required before execution (plans --strict)")
	if rat_body:
		for heading in ("## Completeness", "## Correctness", "## Implementability",
						"## Reliability", "## Robustness", "## Detail"):
			substance(r, rat_body, "rationalization.md", heading, 100, "plans")
	ppath = os.path.join(base, "plan.yaml")
	if not os.path.isfile(ppath):
		return
	d = load_yaml(r, ppath, "plans")
	if not d:
		return
	items = d.get("items")
	if not r.ok(isinstance(items, list) and len(items) >= 1, "plans",
			"plan.yaml must contain a non-empty items list"):
		return

	fd = load_yaml(r, P(r.root, "findings.yaml"), "plans") or {}
	findings = fd.get("findings") or []
	fids = {x.get("id") for x in findings}
	td = load_yaml(r, P(r.root, "capability-taxonomy.yaml"), "plans") or {}
	ckeys = {k.get("key") for k in td.get("keys") or []}
	src_ids = set()
	spath = os.path.join(r.root, "docs", "research", "sources.yaml")
	if os.path.isfile(spath):
		sd = load_yaml(r, spath, "plans") or {}
		if isinstance(sd, dict):
			src_ids = {s.get("id") for s in sd.get("sources") or [] if isinstance(s, dict)}

	ids = [it.get("id") for it in items]
	r.ok(len(ids) == len(set(ids)), "plans", "plan item ids are not unique")
	graph = {}
	for it in items:
		pid = it.get("id")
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
		r.ok(bool(f) or bool(c), "plans", f"{pid} cites no finding and no capability")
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
		graph[pid] = list(it.get("depends_on") or [])

		ipath = os.path.join(base, "items", f"{pid}.md")
		if not r.ok(os.path.isfile(ipath), "plans",
				f"{pid}: missing docs/plans/pfct/items/{pid}.md"):
			continue
		body = text(ipath)
		for heading in ITEM_SECTIONS:
			substance(r, body, f"{pid} item", heading, 100, "plans")
		sec = body.split("## Decisions closed", 1)[-1].split("\n## ", 1)[0]
		rows = [l for l in sec.splitlines()
			if l.startswith("| ") and "---" not in l and not l.startswith("| Decision")]
		r.ok(len(rows) >= 2, "plans",
			f"{pid}: {len(rows)} decision(s) closed; two is the floor for a non-trivial item")
		for m in OPEN_QUESTIONS.finditer(strip_fences(body)):
			r.ok(False, "plans",
				f"{pid}: open decision phrase {m.group(0)!r}; close it before the item is scheduled")
		sections = {}
		for heading in ITEM_SECTIONS:
			sections[heading] = body.split(heading, 1)[-1].split("\n## ", 1)[0]
		if f or c:
			ctx = sections.get("## Context and evidence", "")
			r.ok(any(x in ctx for x in f) or any(x in ctx for x in c), "plans",
				f"{pid}: ## Context and evidence cites neither its findings {f} "
				f"nor its capabilities {c}")
		seen_paths = set()
		for line in sections.get("## Files touched", "").splitlines():
			m = re.search(r"`([^`]+)`", line)
			if not m or m.group(1) in seen_paths:
				continue
			seen_paths.add(m.group(1))
			tpath = m.group(1)
			if "/" not in tpath or "*" in tpath or tpath.endswith("/"):
				continue
			r.ok(os.path.exists(os.path.join(r.root, tpath)) or "new" in line.lower(), "plans",
				f"{pid}: touched path {tpath!r} does not exist and is not marked new")
		alg = sections.get("## Algorithm and complexity", "")
		r.ok("docs/research/sources/" in alg or any(sid and sid in alg for sid in src_ids), "plans",
			f"{pid}: ## Algorithm and complexity cites no archived source")
		acc = " ".join(sections.get("## Acceptance", "").split())
		et = " ".join(str(it.get("exit_test") or "").split())
		r.ok(bool(et) and et in acc, "plans",
			f"{pid}: ## Acceptance does not contain the plan.yaml exit_test")

	for pid, deps in graph.items():
		unknown = [x for x in deps if x not in graph]
		r.ok(not unknown, "plans", f"{pid} depends on unknown items {unknown}")
	r.ok(not has_cycle(graph), "plans", "dependency cycle in plan.yaml")

	covered = {x for it in items for x in (it.get("findings") or [])}
	required_planned = {x.get("id") for x in findings
						if x.get("status") not in ("fixed", "disputed", "unverifiable")}
	uncovered = sorted(required_planned - covered)
	r.ok(not uncovered, "plans",
		f"findings with no plan item: {uncovered}; every finding that needs development is planned at every "
		"severity, P3 included: deferral is not a disposition (fix it, dispute it with evidence, or mark it "
		"unverifiable with named manual checks instead)")

	if os.path.isdir(os.path.join(r.root, ".git")):
		tpath = os.path.join(base, "execution", "todo.yaml")
		started = False
		if os.path.isfile(tpath):
			td = load_yaml(r, tpath, "plans") or {}
			started = any(i.get("status") in ("done", "in_progress")
				for i in td.get("items") or [])
		if not started:
			current, paths = dirty_fingerprint(r.root)
			ipath = P(r.root, "intake.yaml")
			baseline = None
			if os.path.isfile(ipath):
				iv = load_yaml(r, ipath, "plans") or {}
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


# --------------------------------------------------------------------------
# Research (RESEARCH.md)
# --------------------------------------------------------------------------

RESEARCH_SECTIONS = ("## Sources", "## Decisions", "## Rejected options",
	"## Negative results", "## Search lanes", "## Citation discharge", "## Depth review")
# The synthesis document (DEEP-RESEARCH.md): the knowledge product every deep
# research topic must produce beside its audit-trail note.
SYNTHESIS_HEADINGS = (
	"## Executive synthesis", "## Problem framing",
	"## Historical context and evolution", "## Theoretical underpinnings",
	"## SOTA synthesis", "## Contested and open questions",
	"## Implications for design", "## Gaps and next research",
)


def check_research(r):
	spath = os.path.join(r.root, "docs", "research", "sources.yaml")
	if not os.path.isfile(spath):
		r.warn(False, "research", "no sources.yaml: nothing cited, nothing archived")
		return
	d = load_yaml(r, spath, "research") or {}
	srcs = d.get("sources") or []
	adir = os.path.join(r.root, "docs", "research", "sources")
	index_path = os.path.join(adir, "INDEX.md")
	r.ok(os.path.isdir(adir), "research", "missing docs/research/sources/")
	r.ok(os.path.isfile(index_path), "research", "missing docs/research/sources/INDEX.md")
	index_body = text(index_path)
	lanes = {n for n, _ in lane_files(r.root)}

	for s in srcs:
		sid = s.get("id")
		need = {"id", "tier", "url", "fetched", "archive"}
		missing = need - set(s)
		r.ok(not missing, "research", f"source {sid} missing {sorted(missing)}")
		r.ok(s.get("tier") in ("T1", "T2", "T3"), "research",
			f"{sid}: tier {s.get('tier')!r} not T1, T2, or T3")
		arc = str(s.get("archive") or "")
		if not r.ok(arc.startswith("docs/research/sources/"), "research",
				f"{sid}: archive {arc!r} is not under docs/research/sources/"):
			continue
		ap = os.path.join(r.root, arc)
		if r.ok(os.path.isfile(ap), "research", f"{sid}: archive {arc} does not exist"):
			size = os.path.getsize(ap)
			r.ok(size >= 200, "research", f"{sid}: archive is a stub ({size} bytes)")
			body = text(ap)
			quotes = re.findall(r"^> (.+)$", body, re.M)
			total = sum(len(q.strip()) for q in quotes)
			r.ok(len(quotes) >= 2, "research",
				f"{sid}: extract has {len(quotes)} quoted passage(s); 2 required")
			r.ok(total >= 300, "research",
				f"{sid}: quoted text totals {total} chars; 300 required, or it is a summary, not evidence")
			r.ok(bool(re.search(r"^- locator:", body, re.M)), "research",
				f"{sid}: no locator; every passage needs where it sits in the document")
			nav = sum(body.count(x) for x in ("Log in", "Get Started", "Cookie", "Subscribe", "Menu", "Light mode"))
			r.ok(nav < 3, "research",
				f"{sid}: extract carries {nav} navigation markers; it is a page dump, not a passage")
		r.ok(os.path.basename(arc) in index_body, "research",
			f"{sid}: {os.path.basename(arc)} is not listed in INDEX.md")
		raw = str(s.get("raw") or "")
		exc = s.get("archive_exception")
		if raw:
			rp = os.path.join(r.root, raw)
			if r.ok(os.path.isfile(rp), "research", f"{sid}: raw file {raw} does not exist"):
				size = os.path.getsize(rp)
				r.ok(size >= 1024 or exc, "research",
					f"{sid}: raw file is {size} bytes; store the document or record an archive_exception")
				sha = str(s.get("sha256") or "")
				if sha:
					import hashlib
					with open(rp, "rb") as fh:
						h = hashlib.sha256(fh.read()).hexdigest()
					r.ok(h == sha, "research",
						f"{sid}: sha256 mismatch for {raw}; extract and document are different documents")
			r.ok(os.path.basename(raw) in index_body, "research",
				f"{sid}: raw {os.path.basename(raw)} is not listed in INDEX.md")
		elif not exc:
			r.ok(False, "research",
				f"{sid}: no raw archive and no archive_exception; store the document")
		if exc:
			r.ok(exc in ("oversize", "licence", "paywall", "js_only"), "research",
				f"{sid}: archive_exception {exc!r} not in oversize, licence, paywall, js_only")
		md = str(s.get("markdown") or "")
		if not md:
			md = f"docs/research/sources/md/{sid}.md"
		mp = os.path.join(r.root, md)
		if r.ok(os.path.isfile(mp), "research",
				f"{sid}: full markdown {md} does not exist; store the page, not only a link",):
			msize = os.path.getsize(mp)
			r.ok(msize >= 1000, "research",
				f"{sid}: full markdown is {msize} bytes; a page is larger than a snippet",)
			mbody = " ".join(text(mp).split())
			nav = sum(mbody.count(x) for x in ("Log in", "Get Started", "Subscribe", "Light mode"))
			r.ok(nav < 5, "research",
				f"{sid}: full markdown carries {nav} navigation markers; strip the chrome",)
			for q in quotes:
				head = " ".join(q.split())[:80]
				if head:
					r.ok(head in mbody, "research",
						f"{sid}: quoted passage is not in the stored markdown: {head[:50]!r}",)
			r.ok(os.path.basename(md) in index_body, "research",
				f"{sid}: markdown {os.path.basename(md)} is not listed in INDEX.md",)
		for lane in s.get("used_in") or []:
			try:
				n = int(lane)
			except (TypeError, ValueError):
				r.ok(False, "research", f"{sid}: used_in {lane!r} is not a lane number")
				continue
			r.ok(n in lanes, "research", f"{sid}: used_in lane {n} has no lane file")

	rpath = os.path.join(r.root, "docs", "research", "findings.yaml")
	if os.path.isfile(rpath):
		rd = load_yaml(r, rpath, "research") or {}
		known = {s.get("id") for s in srcs}
		seen = set()
		for f in rd.get("findings") or []:
			fid = f.get("id")
			r.ok(fid not in seen, "research", f"duplicate research finding {fid}")
			seen.add(fid)
			r.ok(f.get("status") in ("supported", "contradicted", "unresolved"), "research",
				f"{fid}: status {f.get('status')!r} invalid")
			cites = f.get("sources") or []
			r.ok(bool(cites), "research", f"{fid}: cites no source")
			unknown = [x for x in cites if x not in known]
			r.ok(not unknown, "research", f"{fid}: cites unknown sources {unknown}")
			if f.get("status") == "contradicted":
				r.ok(len(cites) >= 2, "research",
					f"{fid}: contradicted needs at least two sources, both sides")
	else:
		r.ok(False, "research",
			"no docs/research/findings.yaml; every claim the lanes make is untraceable to a stored finding")

	for n, path in lane_files(r.root):
		if n < 20:
			continue
		note = None
		for cand in (os.path.join(r.root, "docs", "research", os.path.basename(path)[:-3], "README.md"),):
			if os.path.isfile(cand):
				note = cand
				break
		if not r.ok(note is not None, "research", f"lane {n}: missing research note"):
			continue
		body = text(note)
		for heading in RESEARCH_SECTIONS:
			substance(r, body, os.path.relpath(note, r.root), heading, 100, "research")

	for note in sorted(glob.glob(os.path.join(r.root, "docs", "research", "*", "README.md"))):
		synth = os.path.join(os.path.dirname(note), "SYNTHESIS.md")
		rel = os.path.relpath(synth, r.root)
		if not r.ok(os.path.isfile(synth), "research",
				f"missing synthesis document {rel}; deep research always produces a synthesis (DEEP-RESEARCH.md)"):
			continue
		sbody = text(synth)
		for heading in SYNTHESIS_HEADINGS:
			substance(r, sbody, rel, heading, 100, "research")
		stheory = sbody.split("## Theoretical underpinnings", 1)[-1].split("\n## ", 1)[0] if "## Theoretical underpinnings" in sbody else ""
		r.warn(bool(re.search(r"O\(|\$\$|>=|<=|≥|≤|∑|∏|Pr\[|no formal", stheory, re.I)), "research",
			f"{rel}: Theoretical underpinnings carries no mathematical elucidation; state the theory formally "
			"(invariant, bound, complexity, probability, cost identity) or say why it does not formalise")



# --------------------------------------------------------------------------
# Execution (EXECUTION.md)
# --------------------------------------------------------------------------

EXEC_STATUS = ("pending", "in_progress", "done", "blocked", "skipped")


EXIT_TOKEN = re.compile(r"exit=\d{1,3}(?::|\s|$)")


def _exit_token_ok(value):
	return bool(value) and bool(EXIT_TOKEN.search(str(value)))


def check_execution(r):
	base = os.path.join(r.root, "docs", "plans", "pfct")
	tpath = os.path.join(base, "execution", "todo.yaml")
	if not r.ok(os.path.isfile(tpath), "execution",
			"missing docs/plans/pfct/execution/todo.yaml"):
		return
	d = load_yaml(r, tpath, "execution") or {}
	need = {"schema_version", "run_id", "branch", "items"}
	missing = need - set(d)
	r.ok(not missing, "execution", f"todo.yaml missing {sorted(missing)}")
	r.ok(str(d.get("branch") or "").startswith("pfct/"), "execution",
		f"branch {d.get('branch')!r} is not pfct/<run-id>")

	plan = load_yaml(r, os.path.join(base, "plan.yaml"), "execution") or {}
	pitems = plan.get("items") or []
	plan_ids = {i.get("id") for i in pitems}
	todo = {i.get("id"): i for i in d.get("items") or []}
	r.ok(set(todo) == plan_ids, "execution",
		f"todo ids {sorted(set(todo) - plan_ids)} unknown; missing {sorted(plan_ids - set(todo))}")

	find = load_yaml(r, P(r.root, "findings.yaml"), "execution") or {}
	fstatus = {x.get("id"): x.get("status") for x in find.get("findings") or []}

	pending_items = [k for k, v in todo.items() if v.get("status") in ("pending", "in_progress")]
	r.warn(not pending_items, "execution",
		f"{len(pending_items)} item(s) not terminal ({pending_items[:4]}); "
		"a complete run ends with every item done, blocked, or skipped with a reason")
	running = [k for k, v in todo.items() if v.get("status") == "in_progress"]
	r.ok(len(running) <= 1, "execution", f"more than one item in progress: {running}")

	for pid, it in todo.items():
		status = it.get("status")
		r.ok(status in EXEC_STATUS, "execution", f"{pid}: status {status!r} invalid")
		attempts = it.get("attempts")
		r.ok(is_int(attempts) and attempts >= 0, "execution",
			f"{pid}: attempts {attempts!r} must be an integer >= 0; attempts are the resume record")
		if status in ("in_progress", "done", "blocked", "skipped"):
			r.ok(is_int(attempts) and attempts >= 1, "execution",
				f"{pid}: status {status!r} with attempts {attempts!r}; "
				"an item that started has at least one attempt")
		if status == "done":
			r.ok(bool(re.fullmatch(r"[0-9a-f]{7,40}", str(it.get("commit") or ""))), "execution",
				f"{pid}: done without a commit sha")
			r.ok(_exit_token_ok(it.get("exit_output")), "execution",
				f"{pid}: done without structured exit token (exit=N)")
			r.ok(bool(str(it.get("quality_output") or "").strip()), "execution/quality",
				f"{pid}: done without quality_output; record the repo lint and typecheck commands and their "
				"results, or that the repo defines none (EXECUTION.md, Quality gates per item)")
		if status in ("blocked", "skipped"):
			r.ok(bool(it.get("blocker")), "execution", f"{pid}: {status} without a blocker")

	done_ids = [pid for pid, it in todo.items() if it.get("status") == "done"]
	if done_ids:
		rp = os.path.join(base, "execution", "report.md")
		if r.ok(os.path.isfile(rp), "execution",
				"missing execution/report.md; execution is not validated without it"):
			rbody = text(rp)
			for pid in done_ids:
				r.ok(pid in rbody, "execution", f"report.md does not account for {pid}")
			r.ok(bool(re.search(r"(?i)recheck|regression|exit test|suite", rbody)), "execution",
				"report.md records no validation: no recheck, no regression comparison, no exit test")
			r.ok("slop" in rbody.lower(), "execution",
				"report.md has no slop audit; record the diff slop scan result per EXECUTION.md (AI slop)")
			r.ok("code review" in rbody.lower(), "execution",
				"report.md has no code review record; name the reviewer per item in the report, "
				"with a second-opinion pass for sensitive-path items where the harness allows one (EXECUTION.md)")
			r.ok(bool(re.search(r"reviewer:|second-opinion:|self:[A-Za-z0-9]", rbody, re.I)), "execution",
				"report.md code review names no reviewer; record `reviewer: self:<model>` or "
				"`reviewer: second-opinion:<id>` per item (EXECUTION.md)")

	for it in pitems:
		if todo.get(it.get("id"), {}).get("status") != "done":
			continue
		for dep in it.get("depends_on") or []:
			ds = todo.get(dep, {}).get("status")
			r.ok(ds in ("done", "skipped"), "execution",
				f"{it.get('id')} is done while dependency {dep} is {ds}")

	is_repo = os.path.isdir(os.path.join(r.root, ".git"))
	checked = set()
	for pid, it in todo.items():
		if it.get("status") != "done":
			continue
		item_file = os.path.join(base, "items", f"{pid}.md")
		allowed = declared_files(item_file) if os.path.isfile(item_file) else set()
		if not r.ok(bool(allowed), "execution",
				f"{pid}: cannot verify scope, no declared files in items/{pid}.md"):
			continue
		for item in pitems:
			if todo.get(item.get("id"), {}).get("status") != "done":
				continue
			for fid in item.get("findings") or []:
				if fid in checked:
					continue
				checked.add(fid)
				r.ok(fstatus.get(fid) == "fixed", "execution",
					f"{item.get('id')} is done but {fid} reads {fstatus.get(fid)!r}; "
					"update findings.yaml status and history")

		if not is_repo:
			continue
		sha = it.get("commit")
		if not r.ok(git_run(r.root, "cat-file", "-e", f"{sha}^{{commit}}").returncode == 0,
				"execution", f"{pid}: commit {sha} does not exist"):
			continue
		changed = [l for l in git_run(r.root, "show", "--name-only", "--format=", sha).stdout.splitlines()
			if l.strip()]
		extra = [p for p in changed if p not in allowed and not p.startswith("docs/plans/pfct/")]
		r.ok(not extra, "execution",
			f"{pid}: commit {sha} touched undeclared files {extra[:5]}")
		diff_text = git_run(r.root, "show", "--format=", "--unified=0", sha).stdout
		slop_hits = []
		secret_hits = []
		added_asserts = removed_asserts = 0
		cur_file = ""
		assert_pat = re.compile(r"\b(assert|expect|should)\b|def test_|^\s*(it|test)\(")
		for dline in diff_text.splitlines():
			if dline.startswith("+++ b/"):
				cur_file = dline[6:].strip()
			elif dline.startswith("+") and not dline.startswith("+++"):
				body = dline[1:]
				_test_file = bool(re.search(r"(^|/)(test|tests|spec|__tests__)/", cur_file) or re.search(r"(_test\.|test_.*\.|\.test\.|\.spec\.)", cur_file))
				_debug_call = bool(re.search(r"debugger;|console\.log\(|breakpoint\(\)|pdb\.set_trace", body))
				if re.search(r"\b(TODO|FIXME|XXX)\b", body) or (_debug_call and not _test_file):
					slop_hits.append(f"{cur_file}: {body.strip()[:60]}")
				for _pat, _label in SECRET_PATTERNS:
					_m = _pat.search(body)
					if _m and not any(_a in _m.group(0) for _a in SECRET_ALLOW):
						secret_hits.append(f"{cur_file}: {_label}")
				if _test_file and assert_pat.search(body):
					added_asserts += 1
			elif dline.startswith("-") and not dline.startswith("---"):
				body = dline[1:]
				if (re.search(r"(^|/)(test|tests|spec|__tests__)/", cur_file) or re.search(r"(_test\.|test_.*\.|\.test\.|\.spec\.)", cur_file)) and assert_pat.search(body):
					removed_asserts += 1
		r.ok(not secret_hits, "execution/quality",
			f"{pid}: credential-shaped string in added lines {secret_hits[:2]}; "
			"rotate it and remove it, secrets are never committed (EXECUTION.md)")
		r.ok(not slop_hits, "execution/slop",
			f"{pid}: AI-slop markers in added lines {slop_hits[:3]}; remove them, the item is not done")
		r.ok(added_asserts >= removed_asserts, "execution/slop",
			f"{pid}: test assertions removed ({removed_asserts}) exceed added ({added_asserts}); "
			"weakening a test to pass is fraud (EXECUTION.md)")


# --------------------------------------------------------------------------
# Commits (GIT.md)
# --------------------------------------------------------------------------

GIT_POINTS = re.compile(r"^pfct: (intake|phase-[0-7]|plan|rationalization)$")
GIT_ITEM = re.compile(r"^pfct\(P-\d+\): .+$")
GIT_REQUIRED = {"intake", "plan", "rationalization"} | {f"phase-{n}" for n in range(8)}


# --------------------------------------------------------------------------
# Bootstrap (INTAKE.md Step 1)
# --------------------------------------------------------------------------

def copy_missing(src, dst):
	import shutil
	for base, _dirs, files in os.walk(src):
		rel = os.path.relpath(base, src)
		target = dst if rel == "." else os.path.join(dst, rel)
		os.makedirs(target, exist_ok=True)
		for name in files:
			out = os.path.join(target, name)
			if not os.path.exists(out):
				shutil.copy2(os.path.join(base, name), out)


def ensure_git_identity(root):
	"""Set a repo-local committer identity when none is configured.

	Checkpoint commits are part of the run; an unset identity is an
	environment precondition the agent can remediate locally (repo-local
	config only, never global) instead of asking a human mid-run.
	Returns True when a value was set.
	"""
	email = git_run(root, "config", "user.email").stdout.strip()
	name = git_run(root, "config", "user.name").stdout.strip()
	changed = False
	if not email:
		git_run(root, "config", "user.email", "pfct-agent@localhost")
		changed = True
	if not name:
		git_run(root, "config", "user.name", "pfct-agent")
		changed = True
	return changed


def cmd_bootstrap(root, force):
	"""Evaluate the preconditions, seed the tree, and record the git baseline."""
	import shutil
	import time
	import yaml as _yaml

	kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
	fatal = []
	notes = []

	if os.path.isfile(os.path.join(kit, "1.md")):
		fatal.append("stale kit: 1.md is still at the kit root; move it to archive/")
	if not os.path.isdir(os.path.join(root, ".git")):
		fatal.append("not a git working tree")
	for tool in ("git", "python3"):
		if not shutil.which(tool):
			fatal.append(f"missing required tool: {tool}")
	missing = [x for x in ("rg", "psql", "jq") if not shutil.which(x)]
	if missing:
		notes.append(f"degraded: missing {missing}")

	if os.path.isfile(P(root, "_complete")) and not force:
		fatal.append("prior PFCT complete; pass --force to overwrite")
	if fatal:
		for line in fatal:
			print(f"  x {line}")
		print("bootstrap: failed")
		return 2

	os.makedirs(os.path.join(root, "docs"), exist_ok=True)
	copy_missing(os.path.join(kit, "scaffold", "docs"), os.path.join(root, "docs"))

	for marker in ("_incomplete",):
		path = P(root, marker)
		if os.path.isfile(path):
			os.remove(path)
			notes.append("removed stale _incomplete")

	if ensure_git_identity(root):
		notes.append("git identity was unset; set repo-local pfct-agent@localhost for checkpoint commits")
	fingerprint, paths = dirty_fingerprint(root)
	ipath = P(root, "intake.yaml")
	data = {}
	if os.path.isfile(ipath):
		with open(ipath, encoding="utf-8") as fh:
			data = _yaml.safe_load(fh) or {}
	data["schema_version"] = data.get("schema_version", 1)
	data["git_baseline"] = fingerprint
	data["git_dirty"] = paths
	data.setdefault("provisional", True)
	with open(ipath, "w", encoding="utf-8") as fh:
		_yaml.safe_dump(data, fh, sort_keys=False)

	rid = time.strftime("%Y-%m-%dT%H-%M-%SZ", time.gmtime())
	branch = git_run(root, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
	gpath = P(root, "git.yaml")
	led = {}
	if os.path.isfile(gpath):
		with open(gpath, encoding="utf-8") as fh:
			led = _yaml.safe_load(fh) or {}
	if "runs" not in led:
		old = {"run_id": led.get("run_id"), "branch": led.get("branch"),
			"commits": led.get("commits") or []} if led else None
		led = {"schema_version": 1, "runs": [old] if old and old.get("run_id") else []}
	if branch.startswith("pfct/") and not any(r.get("branch") == branch for r in led["runs"]):
		base = rid
		n = 1
		while any(r.get("run_id") == rid for r in led["runs"]):
			n += 1
			rid = f"{base}-{n}"
		led["runs"].append({"run_id": rid, "branch": branch, "commits": []})
		with open(gpath, "w", encoding="utf-8") as fh:
			_yaml.safe_dump(led, fh, sort_keys=False)
		notes.append(f"ledger run {rid} opened on {branch}")

	if os.path.isfile(P(root, "_resumable")):
		notes.append("_resumable present: resume at the first phase without a marker")

	print("preconditions")
	print("  1 git tree        ok")
	print(f"  2 fingerprint     {fingerprint[:12]} ({len(paths)} dirty paths recorded)")
	print(f"  3 tools           ok{' ; ' + '; '.join(notes) if notes else ''}")
	print("  4 prior state     ok")
	print("bootstrap: ok")
	print("  next: complete docs/pfct/intake.yaml, then run `intake`")
	return 0


def check_commits(r):
	path = P(r.root, "git.yaml")
	if not r.ok(os.path.isfile(path), "commits", "missing docs/pfct/git.yaml"):
		return
	d = load_yaml(r, path, "commits") or {}
	runs = d.get("runs")
	if runs:
		legacy = [{"run_id": x.get("run_id"), "branch": x.get("branch"),
			"commits": x.get("commits") or []} for x in runs]
	else:
		legacy = [{"run_id": d.get("run_id"), "branch": d.get("branch"),
			"commits": d.get("commits") or []}]
	is_repo = os.path.isdir(os.path.join(r.root, ".git"))
	for run in legacy:
		rid = run.get("run_id")
		r.ok(str(run.get("branch") or "").startswith("pfct/"), "commits",
			f"run {rid}: branch {run.get('branch')!r} is not pfct/<run-id>")
		entries = run.get("commits") or []
		points = [e.get("point") for e in entries]
		missing = sorted(GIT_REQUIRED - set(points))
		if not missing:
			pass
		r.ok(not missing, "commits", f"run {rid}: no checkpoint commit for {missing}")
		dupes = sorted({p for p in points if points.count(p) > 1})
		r.ok(not dupes, "commits", f"run {rid}: duplicate checkpoints {dupes}")
		for e in entries:
			point, sha = e.get("point"), str(e.get("sha") or "")
			if not is_repo:
				continue
			if not r.ok(git_run(r.root, "cat-file", "-e", f"{sha}^{{commit}}").returncode == 0,
					"commits", f"{point}: sha {sha!r} does not resolve"):
				continue
			msg = git_run(r.root, "log", "-1", "--format=%s", sha).stdout.strip()
			body = git_run(r.root, "log", "-1", "--format=%B", sha).stdout
			if str(point).startswith("item-"):
				r.ok(bool(GIT_ITEM.match(msg)), "commits",
					f"{point}: message {msg!r} is not 'pfct(<id>): <title>'")
			else:
				r.ok(bool(GIT_POINTS.match(msg)), "commits",
					f"{point}: message {msg!r} is not 'pfct: {point}'")
			low = body.lower()
			r.ok("co-authored-by" not in low and "generated with" not in low, "commits",
				f"{point}: commit carries an attribution footer")
		todo_path = os.path.join(r.root, "docs", "plans", "pfct", "execution", "todo.yaml")
		if os.path.isfile(todo_path):
			td = load_yaml(r, todo_path, "commits") or {}
			for it in td.get("items") or []:
				if it.get("status") == "done":
					r.ok(f"item-{it.get('id')}" in points, "commits",
						f"{it.get('id')} is done but has no item checkpoint")


# --------------------------------------------------------------------------
# Judgement reviews (VERIFY.md)
# --------------------------------------------------------------------------

def check_reviews(r):
	path = P(r.root, "reviews.yaml")
	if not r.ok(os.path.isfile(path), "reviews",
			"missing docs/pfct/reviews.yaml; no phase was judged, only checked"):
		return
	d = load_yaml(r, path, "reviews") or {}
	entries = {e.get("phase"): e for e in d.get("reviews") or []}
	markers = sorted(int(os.path.basename(p)[:-5]) for p in glob.glob(P(r.root, "_phases", "*.done"))
		if os.path.basename(p)[:-5].isdigit())
	defects = 0
	for n in markers:
		e = entries.get(n)
		if not r.ok(e is not None, "reviews",
				f"phase {n} has a completion marker but no judgement entry"):
			continue
		v = e.get("verdict")
		r.ok(v in ("pass", "pass_with_notes", "fail"), "reviews",
			f"phase {n}: verdict {v!r} not pass, pass_with_notes, or fail")
		r.ok(v != "fail", "reviews",
			f"phase {n}: verdict is fail but the marker exists; the phase is not done")
		r.ok(len(e.get("checked") or []) >= 2, "reviews",
			f"phase {n}: fewer than two things checked")
		r.ok(bool(str(e.get("residual") or "").strip()), "reviews",
			f"phase {n}: no residual risk stated")
		found = e.get("found") or []
		fixed = e.get("fixed") or []
		deferred = e.get("deferred") or []
		r.ok(len(fixed) + len(deferred) >= len(found), "reviews",
			f"phase {n}: {len(found)} defect(s) found, {len(fixed)} fixed, {len(deferred)} deferred; "
			"fix it or file it")
		for d in deferred:
			gone = {"item", "reason", "finding"} - set(d)
			r.ok(not gone, "reviews", f"phase {n}: deferred entry missing {sorted(gone)}")
		if v == "pass":
			r.ok(not deferred, "reviews",
				f"phase {n}: verdict pass with deferred work; use pass_with_notes")
		rev = str(e.get("reviewer") or "")
		r.ok(rev == "self" or rev.startswith("self:") or rev.startswith("second-opinion:"),
			"reviews", f"phase {n}: reviewer {rev!r} not self, self:<model>, or second-opinion:<id>")
		if rev.startswith("second-opinion:"):
			r.ok(bool(str(e.get("second_opinion_basis") or "").strip()), "reviews",
				f"phase {n}: second-opinion reviewer without second_opinion_basis; record what the second "
				"pass re-derived from the evidence (a name alone is not a second opinion)")
		defects += len(e.get("found") or [])
	r.warn(defects > 0, "reviews",
		"no defect was found in any phase; a review that finds nothing is unfinished")


# --------------------------------------------------------------------------
# Minimum length per document (DOCUMENTS.md section 9)
# --------------------------------------------------------------------------

# (glob relative to repo root, non-whitespace chars, label)
MINIMUMS = (
	("docs/pfct/intake.yaml", 1200, "intake"),
	("docs/pfct/00-inventory.md", 2000, "inventory"),
	("docs/pfct/00-inventory.yaml", 400, "inventory data"),
	("docs/pfct/00-users.yaml", 400, "users, jobs, pains"),
	("docs/pfct/01-controls.md", 1500, "controls"),
	("docs/pfct/01-controls.yaml", 300, "controls data"),
	("docs/pfct/02-prod-evidence.md", 2000, "production evidence"),
	("docs/pfct/evidence/*.yaml", 500, "evidence session"),
	("docs/pfct/03-lanes.md", 1500, "lane plan"),
	("docs/pfct/03-lanes.yaml", 300, "lane plan data"),
	("docs/pfct/1[0-9]-*.md", 2500, "cross-cutting lane"),
	("docs/pfct/[2-5][0-9]-*.md", 6000, "domain lane"),
	("docs/pfct/90-architecture.md", 3000, "architecture"),
	("docs/pfct/90-services.yaml", 400, "services"),
	("docs/pfct/90-dedup.yaml", 300, "dedup"),
	("docs/pfct/91-workstreams.md", 1000, "workstreams"),
	("docs/pfct/99-roadmap.md", 2000, "roadmap"),
	("docs/pfct/README.md", 1500, "index"),
	("docs/pfct/99-completion-report.yaml", 400, "completion report"),
	("docs/pfct/findings.yaml", 1500, "findings ledger"),
	("docs/pfct/capability-taxonomy.yaml", 300, "taxonomy"),
	("docs/pfct/capability-model.yaml", 2000, "capability model"),
	("docs/pfct/benchmarks.yaml", 400, "benchmarks"),
	("docs/pfct/quality.yaml", 400, "quality positions"),
	("docs/pfct/governance.yaml", 300, "governance"),
	("docs/pfct/reviews.yaml", 600, "reviews"),
	("docs/pfct/git.yaml", 300, "commit ledger"),
	("docs/research/findings.yaml", 1500, "research findings"),
	("docs/research/sources.yaml", 400, "source registry"),
	("docs/research/sources/*.md", 800, "source extract"),
	("docs/research/sources/md/*.md", 1000, "stored page"),
	("docs/research/*/README.md", 2000, "research note"),
	("docs/research/*/SYNTHESIS.md", 3000, "synthesis document"),
	("docs/plans/pfct/plan.yaml", 800, "plan"),
	("docs/plans/pfct/items/*.md", 3000, "plan item"),
	("docs/plans/pfct/W-*.md", 600, "workstream"),
	("docs/plans/pfct/milestones.md", 400, "milestones"),
	("docs/plans/pfct/execution/todo.yaml", 300, "execution todo"),
	("docs/plans/pfct/execution/report.md", 600, "execution report"),
)


def check_lengths(r):
	for pattern, floor, label in MINIMUMS:
		for path in sorted(glob.glob(os.path.join(r.root, pattern))):
			body = text(path)
			size = len(re.sub(r"\s", "", body))
			r.ok(size >= floor, "length",
				f"{os.path.relpath(path, r.root)}: {size} non-space chars, {label} floor is {floor}")



# --------------------------------------------------------------------------
# Secrets and disclosure consistency
# --------------------------------------------------------------------------

SECRET_PATTERNS = (
	(re.compile(r"postgres(ql)?://[^\s:/@]+:[^\s@<]{6,}@"), "connection URL carrying a password"),
	(re.compile(r"(?i)\bPGPASSWORD=(?!<|redacted|change-me|\$\{)[^\s]{6,}"), "PGPASSWORD literal"),
	(re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key)\s*[:=]\s*['\"]?[A-Za-z0-9+/=_-]{20,}"),
		"credential-shaped assignment"),
)
SECRET_ALLOW = ("<", "change-me", "REDACTED", "redacted", "xxx", "${")


def check_secrets(r):
	roots = [P(r.root), os.path.join(r.root, "docs", "research"),
		os.path.join(r.root, "docs", "plans")]
	for base in roots:
		for path in glob.glob(os.path.join(base, "**", "*"), recursive=True):
			if not os.path.isfile(path) or path.endswith(".example"):
				continue
			if os.path.basename(path).startswith("db.env"):
				continue
			# Archived raw bytes are fetched evidence, byte-identical by sha256
			# design. A credential-shaped string inside vendor page script is
			# their publication, not a secret this run wrote or can rotate, and
			# altering the bytes would break the evidence chain. Everything the
			# run authored (extracts, conversions, registries, lanes) is scanned.
			if f"{os.sep}sources{os.sep}raw{os.sep}" in path:
				continue
			try:
				body = open(path, encoding="utf-8", errors="replace").read()
			except OSError:
				continue
			for pat, label in SECRET_PATTERNS:
				for m in pat.finditer(body):
					line = body[:m.start()].count("\n") + 1
					if any(a in m.group(0) for a in SECRET_ALLOW):
						continue
					r.ok(False, "secrets",
						f"{os.path.relpath(path, r.root)}:{line} {label}; rotate it and redact the file")


def check_disclosures(r):
	path = P(r.root, "disclosures.md")
	fpath = P(r.root, "findings.yaml")
	if not (os.path.isfile(path) and os.path.isfile(fpath)):
		return
	body = text(path)
	fd = load_yaml(r, fpath, "disclosures") or {}
	status = {x.get("id"): x.get("status") for x in fd.get("findings") or []}
	for block in re.split(r"^## ", body, flags=re.M)[1:]:
		m = re.match(r"(F\d+-\d+)", block.strip())
		if not m:
			continue
		fid = m.group(1)
		s = status.get(fid)
		if s is None:
			continue
		stated = re.search(r"(?im)^- \*\*Status:\*\*\s*(\w+)", block)
		if stated and stated.group(1).lower() == "open" and s == "fixed":
			r.ok(False, "disclosures",
				f"{fid} reads open in disclosures.md but fixed in findings.yaml; update the disclosure")
		if stated and stated.group(1).lower() in ("fixed", "mitigated") and s == "open":
			r.ok(False, "disclosures",
				f"{fid} reads {stated.group(1)} in disclosures.md but open in findings.yaml")

# --------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------

def run_phases(r):
	checks = [(0, phase0), (1, phase1), (2, phase2), (3, phase3),
		(4, phase4), (5, phase5), (6, phase6), (7, phase7)]
	blocked = False
	for n, fn in checks:
		if blocked:
			r.failures.append(f"[phase {n}] blocked: an earlier phase failed its check")
			continue
		before = len(r.failures)
		fn(r)
		if len(r.failures) > before:
			blocked = True


def _main(argv=None):
	parser = argparse.ArgumentParser(description="Validate a PFCT artifact tree against the kit",
		epilog=("intake and all seed a missing scaffold into --root before checking "
			"(bootstrap): scaffold copy, intake.yaml baseline, git.yaml ledger run."))
	parser.add_argument("command",
		choices=("intake", "phases", "lanes", "verify", "markers", "recheck", "quality", "plans", "research", "execution", "commits", "capability", "fingerprint", "bootstrap", "reviews", "lengths", "secrets", "disclosures", "all"))
	parser.add_argument("--root", default=os.getcwd(), help="target repository root")
	parser.add_argument("--strict", action="store_true", help="treat advisories as failures")
	parser.add_argument("--json", action="store_true", dest="json_output",
		help="emit machine-readable gate results as JSON (harness interface; see main wrapper)")
	parser.add_argument("--force", action="store_true",
		help="remove _phases/*.done and write _resumable before checking (3.6)")
	args = parser.parse_args(argv)

	global STRICT
	STRICT = bool(args.strict)
	root = os.path.abspath(args.root)
	report = Report(root)

	if args.force:
		if not os.path.isdir(P(root)):
			sys.exit(f"--force: no docs/pfct under {root}")
		removed = []
		for path in sorted(glob.glob(P(root, "_phases", "*.done"))):
			os.remove(path)
			removed.append(os.path.basename(path))
		with open(P(root, "_resumable"), "w", encoding="utf-8") as fh:
			fh.write("")
		print(f"forced: removed {len(removed)} phase marker(s), wrote _resumable")

	if args.command in ("intake", "all"):
		if not os.path.isfile(P(root, "intake.yaml")) and os.path.isdir(os.path.join(root, ".git")):
			print("not bootstrapped; running bootstrap")
			code = cmd_bootstrap(root, args.force)
			if code != 0:
				return code
			print("")
		check_intake(report)
	if args.command in ("phases", "all"):
		run_phases(report)
	if args.command in ("lanes", "all"):
		check_lanes(report)
	if args.command in ("verify", "all"):
		check_verify(report)
	if args.command in ("markers", "all"):
		check_markers(report)
	if args.command in ("recheck", "all"):
		check_recheck(report)
	if args.command in ("quality", "all"):
		check_quality(report)
	if args.command in ("plans", "all"):
		check_plans(report)
	if args.command in ("research", "all"):
		check_research(report)
	if args.command in ("execution", "all"):
		check_execution(report)
	if args.command in ("commits", "all"):
		check_commits(report)
	if args.command == "bootstrap":
		return cmd_bootstrap(root, args.force)
	if args.command == "fingerprint":
		if not os.path.isdir(os.path.join(root, ".git")):
			sys.exit("fingerprint: not a git working tree")
		value, paths = dirty_fingerprint(root)
		print(value)
		for p in paths:
			print(p, file=sys.stderr)
		return 0
	if args.command in ("capability", "all"):
		check_capability(report)
	if args.command in ("reviews", "all"):
		check_reviews(report)
	if args.command in ("lengths", "all"):
		check_lengths(report)
	if args.command in ("secrets", "all"):
		check_secrets(report)
	if args.command in ("disclosures", "all"):
		check_disclosures(report)

	if report.passed or report.advisories:
		print(f"{report.passed} check(s) passed")
	if report.advisories:
		print(f"\n{len(report.advisories)} advisory:")
		for item in report.advisories:
			print(f"  ~ {item}")
	if report.failures:
		print(f"\n{len(report.failures)} failure(s):")
		for item in report.failures:
			print(f"  x {item}")
		return 1
	if args.strict and report.advisories:
		return 1
	print("ok")
	return 0


def main(argv=None):
	"""Entry point. `--json` wraps the text CLI: same checks, same exit codes,
	but stdout becomes one JSON object (command, passed_checks, failures,
	advisories, exit_code, log) so an agent harness can consume gate results
	structurally instead of scraping prose. Failure strings keep their
	[ref] prefixes from the text report."""
	argv = list(sys.argv[1:] if argv is None else argv)
	if "--json" not in argv:
		return _main(argv)
	argv.remove("--json")
	buf = io.StringIO()
	with contextlib.redirect_stdout(buf):
		code = _main(argv)
	captured = buf.getvalue()
	failures = [line.strip()[2:] for line in captured.splitlines() if line.startswith("  x ")]
	advisories = [line.strip()[2:] for line in captured.splitlines() if line.startswith("  ~ ")]
	m = re.search(r"(\d+) check\(s\) passed", captured)
	payload = {
		"command": next((a for a in argv if a in (
			"intake", "phases", "lanes", "verify", "markers", "recheck", "quality",
			"plans", "research", "execution", "commits", "capability", "fingerprint",
			"bootstrap", "reviews", "lengths", "secrets", "disclosures", "all")), None),
		"passed_checks": int(m.group(1)) if m else 0,
		"failures": failures,
		"advisories": advisories,
		"exit_code": code,
		"log": captured[-4000:],
	}
	print(json.dumps(payload))
	return code


if __name__ == "__main__":
	sys.exit(main())
