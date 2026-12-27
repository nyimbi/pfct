"""The capability gate: taxonomy, frontier records, and plan joins."""

from __future__ import annotations

import os
import re
from typing import Any, Callable, TypedDict

from pfct_gates.core import P, Report, is_int, load_map
from pfct_gates.phases import lane_files


class _CapabilityState(TypedDict):
	ids: set[str]
	hygiene: set[str]
	management: set[str]
	agentic: set[str]
	per_domain: dict[Any, int]
	per_importance: dict[Any, dict[Any, int]]


CAP_CLASSES = ("absent", "partial", "parity", "frontier", "beyond")


CAP_IMPORTANCE = ("critical", "table_stakes", "differentiating", "optional", "hygiene", "management", "agentic")


HYGIENE_CLUSTERS = ("auth_session", "input_validation", "error_handling", "observability",
	"performance", "accessibility_i18n", "backup_restore", "secrets")


MANAGEMENT_CLUSTERS = ("user_admin", "roles_permissions", "tenant_config", "audit_review",
	"data_export_deletion", "support_impersonation", "migrations_rollback", "entitlements")


AGENTIC_CLUSTERS = ("discovery", "delegated_auth", "action_surface", "elicitation",
	"audit_attribution", "guardrails", "agent_ergonomics", "evaluation")


CAP_ENUMERATIONS = ("standards", "competitors", "literature", "incidents")


CAP_PLAN_REQUIRED = ("critical", "table_stakes", "differentiating")


CAP_KEY = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z0-9_]+)+$")


def _cap_frontier(r: Report, cid: str, frontier: object, src_index: dict[str, Any]) -> bool:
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


CAP_DECLARATION = re.compile(r"^\*\*capability:\*\*[ \t]*([^\s`]+)[ \t]*$", re.M)


def lane_declarations(root: str) -> dict[str, set[int]]:
	"""Map each capability key to the set of lanes whose gap analysis declares it."""
	out: dict[str, set[int]] = {}
	for lane, path in lane_files(root):
		with open(path, encoding="utf-8") as fh:
			for key in CAP_DECLARATION.findall(fh.read()):
				out.setdefault(key, set()).add(lane)
	return out


def check_lane_join(r: Report, tax_keys: dict[str, dict[str, Any]]) -> None:
	"""The first link of the chain: each lane declares what it introduces, and the taxonomy agrees.

	Without this, a taxonomy can name a lane that never mentions the key (the registry is then
	written by hand and nothing ties it to the lanes), and a lane can declare a key the registry
	never receives.
	"""
	ref = "capability"
	declared = lane_declarations(r.root)
	for key, lanes in sorted(declared.items()):
		entry = tax_keys.get(key)
		if entry is None:
			for lane in sorted(lanes):
				r.ok(False, ref, f"{key}: declared by lane {lane} but missing from capability-taxonomy.yaml")
			continue
		for lane in sorted(lanes):
			r.ok(entry.get("introduced_by") == lane, ref,
				f"{key}: declared by lane {lane} but the taxonomy says introduced_by {entry.get('introduced_by')}")
	for key, entry in sorted(tax_keys.items()):
		lane = entry.get("introduced_by")
		r.ok(lane in declared.get(key, set()), ref,
			f"{key}: introduced_by lane {lane} never declares it (no **capability:** line in that lane)")


def check_capability(r: Report) -> None:
	ref = "capability"
	tax: dict[str, Any] = load_map(r, P(r.root, "capability-taxonomy.yaml"), ref) or {}
	model: dict[str, Any] = load_map(r, P(r.root, "capability-model.yaml"), ref) or {}
	if not isinstance(tax, dict):
		tax = {}
	if not isinstance(model, dict):
		model = {}
	src_index = _capability_source_index(r, ref)
	selected_ids = _capability_selected_ids(r, ref)
	tax_keys = _capability_taxonomy(r, tax, ref)
	plan_caps, fix_texts = _capability_joins(r, ref)

	def joined(cid: str) -> bool:
		if cid in plan_caps:
			return True
		pat = re.compile(r"(?<![A-Za-z0-9_.])" + re.escape(cid) + r"(?![A-Za-z0-9_.])")
		return any(pat.search(t) for t in fix_texts)

	caps = model.get("capabilities") or []
	r.ok(isinstance(caps, list), ref, "capability-model.yaml has no capabilities list")
	state = _capability_model_entries(r, caps if isinstance(caps, list) else [],
		tax_keys, src_index, selected_ids, joined)
	_capability_model_summary(r, caps, tax_keys, state)


def _capability_source_index(r: Report, ref: str) -> dict[str, Any]:
	"""Frontier and standard citations resolve against this registry."""
	src_index: dict[str, Any] = {}
	spath = os.path.join(r.root, "docs", "research", "sources.yaml")
	if os.path.isfile(spath):
		sd: dict[str, Any] = load_map(r, spath, ref) or {}
		if not isinstance(sd, dict):
			sd = {}
		for s in sd.get("sources") or []:
			if isinstance(s, dict) and s.get("id"):
				src_index[s["id"]] = s
	return src_index


def _capability_selected_ids(r: Report, ref: str) -> set[Any]:
	"""Selected competitors, for the table_stakes evidence rule."""
	selected_ids: set[Any] = set()
	ipath = P(r.root, "intake.yaml")
	if os.path.isfile(ipath):
		iv: dict[str, Any] = load_map(r, ipath, ref) or {}
		if not isinstance(iv, dict):
			iv = {}
		raw_block = iv.get("competitors")
		block: dict[str, Any] = raw_block if isinstance(raw_block, dict) else {}
		selected_ids = set(block.get("selected") or [])
		if not selected_ids:
			selected_ids = {c.get("id") for c in block.get("candidates") or []
				if isinstance(c, dict) and c.get("selected")}
	return selected_ids


def _capability_taxonomy(r: Report, tax: dict[str, Any], ref: str) -> dict[str, dict[str, Any]]:
	"""Unique dotted keys, each with an owning lane (CAPABILITY.md "The join")."""
	raw_entries = tax.get("keys") or []
	r.ok(isinstance(raw_entries, list), ref, "capability-taxonomy.yaml has no keys list")
	tax_entries: list[Any] = raw_entries if isinstance(raw_entries, list) else []
	tax_keys: dict[str, dict[str, Any]] = {}
	lane_numbers = {n for n, _ in lane_files(r.root)}
	for i, entry in enumerate(tax_entries):
		_capability_taxonomy_entry(r, i, entry, tax_keys, lane_numbers, ref)
	ordered: list[Any] = [e.get("key") if isinstance(e, dict) else e for e in tax_entries]
	r.warn(all(isinstance(x, str) for x in ordered) and ordered == sorted(ordered), ref,
		"taxonomy keys are not sorted; the registry is sorted")
	if lane_numbers:
		check_lane_join(r, tax_keys)
	return tax_keys


def _capability_taxonomy_entry(r: Report, i: int, entry: Any, tax_keys: dict[str, dict[str, Any]],
		lane_numbers: set[int], ref: str) -> None:
	if isinstance(entry, str):
		entry = {"key": entry}
	if not isinstance(entry, dict):
		r.ok(False, ref, f"taxonomy entry {i} is not a mapping")
		return
	key = entry.get("key")
	r.ok(isinstance(key, str) and bool(key), ref, f"taxonomy entry {i} has no key")
	if not isinstance(key, str) or not key:
		return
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


def _capability_joins(r: Report, ref: str) -> tuple[set[Any], list[str]]:
	"""Plan and finding joins, resolved once."""
	plan_caps: set[Any] = set()
	plan_path = os.path.join(r.root, "docs", "plans", "pfct", "plan.yaml")
	if os.path.isfile(plan_path):
		pd: dict[str, Any] = load_map(r, plan_path, ref) or {}
		if not isinstance(pd, dict):
			pd = {}
		for it in pd.get("items") or []:
			if isinstance(it, dict):
				plan_caps.update(it.get("capabilities") or [])
	fix_texts = []
	fd: dict[str, Any] = load_map(r, P(r.root, "findings.yaml"), ref) or {}
	if not isinstance(fd, dict):
		fd = {}
	for f in fd.get("findings") or []:
		if isinstance(f, dict) and f.get("required_fix"):
			fix_texts.append(str(f["required_fix"]))
	return plan_caps, fix_texts


def _capability_model_entries(r: Report, caps: list[Any], tax_keys: dict[str, dict[str, Any]],
		src_index: dict[str, Any], selected_ids: set[Any],
		joined: Callable[[str], bool]) -> _CapabilityState:
	state: _CapabilityState = {"ids": set(), "hygiene": set(), "management": set(), "agentic": set(),
		"per_domain": {}, "per_importance": {}}
	for entry in caps:
		_capability_model_entry(r, entry, tax_keys, src_index, selected_ids, joined, state)
	return state


def _capability_model_entry(r: Report, entry: dict[str, Any], tax_keys: dict[str, dict[str, Any]],
		src_index: dict[str, Any], selected_ids: set[Any], joined: Callable[[str], bool],
		state: _CapabilityState) -> None:
	ref = "capability"
	if not isinstance(entry, dict):
		r.ok(False, ref, "capability-model entry is not a mapping")
		return
	cid = entry.get("id")
	r.ok(isinstance(cid, str) and bool(cid), ref, "capability-model entry has no id")
	if not isinstance(cid, str) or not cid:
		return
	r.ok(cid not in state["ids"], ref, f"duplicate capability-model id {cid}")
	state["ids"].add(cid)
	if entry.get("orphaned") is True:
		return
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

	_capability_enumerations(r, cid, entry)
	# Platform capabilities are introduced by lane 10; hygiene and management live there.
	if entry.get("domain") == "platform" and tax_row:
		r.ok(tax_row.get("introduced_by") == 10, ref,
			f"{cid}: platform capability introduced_by {tax_row.get('introduced_by')!r}, "
			"not lane 10; lane 10 owns hygiene and management")
	_capability_clusters(r, cid, entry, importance, state)

	na_reason = str(entry.get("not_applicable_reason") or "").strip()
	if na_reason:
		r.ok(klass == "parity", ref,
			f"{cid}: not_applicable_reason with class {klass!r}; a cluster that does not apply "
			"is recorded class parity with the reason")

	frontier_evidence, standard_evidence, offering = _capability_evidence(r, cid, entry, src_index)
	_capability_requirements(r, cid, entry, importance, klass,
		frontier_evidence, standard_evidence, offering, selected_ids, na_reason, joined)

	domain = entry.get("domain")
	state["per_domain"][domain] = state["per_domain"].get(domain, 0) + 1
	state["per_importance"][domain] = state["per_importance"].setdefault(domain, {})
	state["per_importance"][domain][importance] = state["per_importance"][domain].get(importance, 0) + 1

	_capability_plan_join(r, cid, importance, klass, joined)


def _capability_enumerations(r: Report, cid: str, entry: dict[str, Any]) -> None:
	ref = "capability"
	enums = entry.get("enumerations") or {}
	gone = set(CAP_ENUMERATIONS) - set(enums if isinstance(enums, dict) else {})
	r.ok(not gone, ref, f"{cid}: enumerations missing {sorted(gone)}; record all four, even as false")
	if not isinstance(enums, dict):
		return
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


def _capability_clusters(r: Report, cid: str, entry: dict[str, Any], importance: Any,
		state: _CapabilityState) -> None:
	"""Hygiene and management clusters: exact sets, platform domain only."""
	ref = "capability"
	cluster = entry.get("cluster")
	if importance == "hygiene":
		r.ok(entry.get("domain") == "platform", ref,
			f"{cid}: hygiene capability scoped to domain {entry.get('domain')!r}, not platform")
		r.ok(cluster in HYGIENE_CLUSTERS, ref,
			f"{cid}: cluster {cluster!r} not in the eight hygiene clusters")
		if cluster in HYGIENE_CLUSTERS:
			state["hygiene"].add(cluster)
	elif importance == "management":
		r.ok(entry.get("domain") == "platform", ref,
			f"{cid}: management capability scoped to domain {entry.get('domain')!r}, not platform")
		r.ok(cluster in MANAGEMENT_CLUSTERS, ref,
			f"{cid}: cluster {cluster!r} not in the eight management clusters")
		if cluster in MANAGEMENT_CLUSTERS:
			state["management"].add(cluster)
	elif importance == "agentic":
		r.ok(entry.get("domain") == "platform", ref,
			f"{cid}: agentic capability scoped to domain {entry.get('domain')!r}, not platform")
		r.ok(cluster in AGENTIC_CLUSTERS, ref,
			f"{cid}: cluster {cluster!r} not in the eight agentic clusters")
		if cluster in AGENTIC_CLUSTERS:
			state["agentic"].add(cluster)
	elif cluster:
		r.warn(False, ref, f"{cid}: carries cluster {cluster!r} but importance is {importance!r}")


def _capability_evidence(r: Report, cid: str, entry: dict[str, Any],
		src_index: dict[str, Any]) -> tuple[bool, bool, list[Any]]:
	"""Frontier and alternative evidence. Returns (frontier, standard, offering)."""
	ref = "capability"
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
	return frontier_evidence, standard_evidence, offering


def _capability_requirements(r: Report, cid: str, entry: dict[str, Any], importance: Any, klass: Any,
		frontier_evidence: bool, standard_evidence: bool, offering: list[Any], selected_ids: set[Any],
		na_reason: str, joined: Callable[[str], bool]) -> None:
	ref = "capability"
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
	elif importance in ("hygiene", "management", "agentic"):
		r.ok(frontier_evidence or standard_evidence or bool(na_reason), ref,
			f"{cid}: {importance} needs a frontier or a standard source, "
			"or a not_applicable_reason at parity")
	elif importance == "optional" and klass not in ("frontier", "beyond"):
		r.ok(joined(cid), ref,
			f"{cid}: optional capability below frontier reaches no plan item and no finding required_fix; "
			"sequence it in the plan like any other needed work: deferral is not a disposition")


def _capability_plan_join(r: Report, cid: str, importance: Any, klass: Any,
		joined: Callable[[str], bool]) -> None:
	"""The join to work: plan item, or a finding whose fix names the key."""
	ref = "capability"
	if importance in CAP_PLAN_REQUIRED:
		r.ok(joined(cid), ref,
			f"{cid}: {importance} capability reaches no plan item and no finding required_fix; "
			"discovery that stops at the model is a wish list")
	elif importance in ("hygiene", "management", "agentic") and klass in ("absent", "partial"):
		r.ok(joined(cid), ref,
			f"{cid}: {importance} below parity (class {klass}) reaches no plan item and no "
			"finding; at partial it is a finding with domain-critical weight")


def _capability_model_summary(r: Report, caps: list[Any], tax_keys: dict[str, dict[str, Any]],
		state: _CapabilityState) -> None:
	ref = "capability"
	r.warn(any(e.get("importance") == "differentiating"
		for e in caps if isinstance(e, dict) and e.get("orphaned") is not True), ref,
		"no differentiating capability in the model; a model with nothing to win on is a list, "
		"unless the market evidence says the platform is already at the frontier")
	_capability_second_link(r, tax_keys, state["ids"])
	_require_clusters(r, "hygiene", HYGIENE_CLUSTERS, state["hygiene"])
	_capability_domain_coverage(r, state)
	_require_clusters(r, "management", MANAGEMENT_CLUSTERS, state["management"])
	_require_clusters(r, "agentic", AGENTIC_CLUSTERS, state["agentic"])


def _capability_second_link(r: Report, tax_keys: dict[str, dict[str, Any]], seen_ids: set[str]) -> None:
	for key, row in sorted(tax_keys.items()):
		if row.get("orphaned") is True:
			continue
		r.ok(key in seen_ids, "capability",
			f"{key}: taxonomy key with no capability-model entry; untracked at the second link")


def _require_clusters(r: Report, label: str, expected: tuple[str, ...], seen: set[str]) -> None:
	missing = [c for c in expected if c not in seen]
	r.ok(not missing, "capability",
		f"{label} clusters missing from capability-model.yaml: {missing}; "
		"the gate checks the full set, because a sampled checklist gets skipped")


def _capability_domain_coverage(r: Report, state: _CapabilityState) -> None:
	per_domain = state["per_domain"]
	per_importance = state["per_importance"]
	for dm in sorted(x for x in per_importance if isinstance(x, str)):
		if dm == "platform":
			continue
		r.warn(per_importance[dm].get("table_stakes", 0) >= 1, "capability",
			f"{dm}: no table_stakes capability recorded; check the obvious requirements were not skipped")
	lpath = P(r.root, "03-lanes.yaml")
	if os.path.isfile(lpath):
		lp = load_map(r, lpath, "capability") or {}
		if isinstance(lp, dict):
			declared = set()
			for row in (lp.get("domain") or {}).values():
				if isinstance(row, dict):
					declared.update(row.get("domains") or [])
			thin = sorted(dm for dm in declared if per_domain.get(dm, 0) < 5)
			r.warn(not thin, "capability",
				f"domains with fewer than 5 modelled capabilities: {thin}")
