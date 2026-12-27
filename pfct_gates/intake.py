"""The intake gate: the zero-touch inputs derived before Phase 0."""

from __future__ import annotations

import glob
import os
import re
from typing import Any
from urllib.parse import urlparse

from pfct_gates.core import P, Report, SEARCH_LANES, SOURCE_CEILINGS, load_map, text
from pfct_gates.lanes import AXES
from pfct_gates.research import SYNTHESIS_HEADINGS


def matrix_section(body: str) -> str:
	"""The capability matrix: the text under its own heading, up to the next section."""
	if "## Capability matrix" not in body:
		return ""
	return body.split("## Capability matrix", 1)[1].split("\n## ", 1)[0]


def _debt_rows(r: Report) -> list[str]:
	"""Coverage-debt entry rows (comment boilerplate stripped).

	The seeded template's guidance comments contain words like 'degradable'
	that must never satisfy a degradation check by themselves; only real
	table rows count.
	"""
	body = re.sub(r"<!--.*?-->", "", text(P(r.root, "coverage-debt.md")), flags=re.S)
	return [ln for ln in body.splitlines()
		if ln.strip().startswith("|") and "---" not in ln and "Lane" not in ln]


def check_intake(r: Report) -> None:
	d = load_map(r, P(r.root, "intake.yaml"), "intake")
	if not d:
		return
	_intake_required_fields(r, d)
	_intake_stack(r, d)
	_intake_constraints(r, d)
	_intake_credentials(r, d)
	_intake_market(r, d)
	cands, selected_list = _intake_competitors(r, d)
	_intake_competitor_sources(r, cands)
	note = _intake_research_note(r, d, cands, selected_list)
	_intake_synthesis(r, note, cands)
	_intake_core_jobs(r, d)
	_intake_git_baseline(r, d)
	_intake_fleet_services(r, d)
	_intake_search_lanes(r, d, cands)
	_intake_thresholds(r, d)
	_intake_unknowns(r, d)
	_intake_prior_research(r, d)
	_intake_requests(r)


def _intake_required_fields(r: Report, d: dict[str, Any]) -> None:
	need = {"schema_version", "completed_at", "stack", "constraints", "credentials",
		"market", "competitors", "core_jobs", "thresholds", "unknowns", "prior_research"}
	missing = need - set(d)
	r.ok(not missing, "intake", f"intake.yaml missing {sorted(missing)}")

	raw = text(P(r.root, "intake.yaml"))
	r.ok(not re.search(r"://[^/\s\"']+:[^@\s\"']+@", raw), "intake",
		"intake.yaml contains a URL with embedded credentials")
	r.ok(not re.search(r"(?i)(password|secret|api[_-]?key)\s*[:=]\s*[A-Za-z0-9+/_-]{12,}", raw),
		"intake", "intake.yaml contains something that looks like a credential value")


def _intake_stack(r: Report, d: dict[str, Any]) -> None:
	raw_stack = d.get("stack")
	stack: dict[str, Any] = raw_stack if isinstance(raw_stack, dict) else {}
	# No closed list of frameworks: the agent names the stack and cites the files that show it.
	r.ok(bool(str(stack.get("id") or "").strip()), "intake", "stack id is empty")
	r.ok(len(str(stack.get("evidence") or "").strip()) >= 20, "intake",
		"stack evidence is missing or too short; cite the manifests and files that establish the stack")
	r.ok(stack.get("confidence") in ("measured", "inferred"), "intake",
		f"stack confidence {stack.get('confidence')!r} not measured or inferred")


def _intake_constraints(r: Report, d: dict[str, Any]) -> None:
	constraints = d.get("constraints")
	r.ok((constraints if isinstance(constraints, dict) else {}).get("source") in ("inferred", "config"),
		"intake", "constraints source not inferred or config")


def _intake_credentials(r: Report, d: dict[str, Any]) -> None:
	raw_cred = d.get("credentials")
	cred: dict[str, Any] = raw_cred if isinstance(raw_cred, dict) else {}
	status = cred.get("status")
	r.ok(status in ("ok", "absent", "refused"), "intake", f"credentials status {status!r} invalid")
	source = str(cred.get("source") or "")
	if status == "ok":
		r.ok(cred.get("read_only") is True, "intake", "credentials ok but read_only is not true")
		r.ok(bool(re.match(r"^(pass|remote_env|env|kit|repo|platform|local|ci):", source)),
			"intake", f"credentials source {source!r} names no rung")
	else:
		# A real entry row is required, not the scaffold boilerplate: the
		# seeded coverage-debt.md comment itself contains 'degradable' and
		# 'degradation', so a substring check passes on an untouched template
		# and licenses exactly the wait-for-the-operator stall this prevents.
		rows = _debt_rows(r)
		r.ok(any(re.search(r"credential", ln, re.I) and re.search(r"standard|degrad", ln, re.I)
			for ln in rows), "intake",
			f"credentials {status} but coverage-debt.md has no entry row recording the credential "
			"degradation (standard coverage, owed access); record it and continue — never wait for the operator")
		if status == "refused":
			r.ok(bool(cred.get("reason")), "intake", "credentials refused without a reason")
	_intake_credential_attempts(r, cred, status)


def _intake_credential_attempts(r: Report, cred: dict[str, Any], status: Any) -> None:
	attempts = cred.get("attempts") or []
	for a in attempts:
		r.ok(a.get("rung") in ("pass", "remote_env", "env", "kit", "repo", "platform",
			"local", "ci"), "intake",
			f"credential attempt rung {a.get('rung')!r} invalid")
		r.ok(a.get("status") in ("ok", "absent", "refused"), "intake",
			f"credential attempt {a.get('rung')}: status {a.get('status')!r} invalid")
		if a.get("rung") == "remote_env":
			r.ok(bool(a.get("host")), "intake", "remote_env attempt records no host")
	if not attempts:
		return
	succeeded = any(a.get("status") == "ok" for a in attempts)
	if status == "ok":
		r.ok(succeeded, "intake", "credentials ok but no attempt recorded success")
		r.ok(attempts[-1].get("status") == "ok", "intake",
			"credentials ok but the last recorded attempt did not succeed")
	else:
		r.ok(not succeeded, "intake",
			"an attempt succeeded but credentials status is not ok")


def _intake_market(r: Report, d: dict[str, Any]) -> None:
	raw_market = d.get("market")
	market: dict[str, Any] = raw_market if isinstance(raw_market, dict) else {}
	for field in ("category", "buyer", "job", "deployment", "source"):
		r.ok(bool(market.get(field)), "intake", f"market.{field} is empty")


def _intake_competitors(r: Report, d: dict[str, Any]) -> tuple[list[dict[str, Any]], list[Any]]:
	raw_block = d.get("competitors")
	block: dict[str, Any] = raw_block if isinstance(raw_block, dict) else {}
	raw_cands = block.get("candidates") or []
	_raw_cands: list[Any] = raw_cands if isinstance(raw_cands, list) else []
	cands = [c for c in _raw_cands if isinstance(c, dict)]
	r.ok(len(cands) == len(_raw_cands), "intake", "competitor candidate entries must all be mappings")
	selected_list = block.get("selected") or []
	if cands:
		r.ok(bool(block.get("selection_rule")), "intake", "competitors.selection_rule is empty")
		r.ok(len(cands) >= 3, "intake",
			f"only {len(cands)} candidate(s) evaluated; 3 required before selecting")
	ids = [c.get("id") for c in cands if isinstance(c, dict)]
	r.ok(len(ids) == len(set(ids)), "intake", "duplicate competitor id")
	for c in cands:
		_intake_competitor_entry(r, c)
	if cands:
		_intake_competitor_selection(r, cands, selected_list)
	return cands, selected_list


def _intake_competitor_entry(r: Report, c: dict[str, Any]) -> None:
	cid = c.get("id")
	raw_ax = c.get("axes")
	ax: dict[str, Any] = raw_ax if isinstance(raw_ax, dict) else {}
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


def _intake_competitor_selection(r: Report, cands: list[dict[str, Any]], selected_list: list[Any]) -> None:
	flagged: set[Any] = {c.get("id") for c in cands if c.get("selected")}
	r.ok(flagged == set(selected_list), "intake",
		f"selected list {sorted(selected_list)} != flagged {sorted(flagged)}")
	k = 5
	if os.path.isfile(P(r.root, "config", "quality.yaml")):
		cfg = load_map(r, P(r.root, "config", "quality.yaml"), "intake") or {}
		k = cfg.get("competitor_count") or 5
	admissible = [c for c in cands
		if isinstance(c.get("axes"), dict)
		and (c.get("axes") or {}).get("user_overlap", 0) >= 2
		and (c.get("axes") or {}).get("job_overlap", 0) >= 2]
	k = min(k, len(admissible))

	def _rank(c: dict[str, Any]) -> tuple[int, int, str]:
		axes = c.get("axes")
		score = c.get("score")
		scale = axes.get("scale") if isinstance(axes, dict) else None
		name = c.get("name")
		return (-score if isinstance(score, int) else 0,
			-scale if isinstance(scale, int) else 0,
			name if isinstance(name, str) else "")

	order = sorted(admissible, key=_rank)
	top: set[Any] = {c.get("id") for c in order[:k]}
	r.ok(flagged == top, "intake",
		f"selection {sorted(flagged)} is not the top {k} of the admissible ranking {sorted(top)}")
	r.ok(len(admissible) >= 2, "intake",
		f"only {len(admissible)} admissible competitor(s); a market claim needs 2")
	r.warn(any(c.get("on_vendor_site") is False for c in cands if c.get("selected")),
		"intake", "no independently sourced competitor; the set may mirror the vendor's own comparison page")


def _source_index(r: Report) -> dict[Any, dict[str, Any]]:
	src_index: dict[Any, dict[str, Any]] = {}
	spath = os.path.join(r.root, "docs", "research", "sources.yaml")
	if os.path.isfile(spath):
		sd = load_map(r, spath, "intake") or {}
		for s in sd.get("sources") or []:
			if isinstance(s, dict):
				src_index[s.get("id")] = s
	return src_index


def _intake_competitor_sources(r: Report, cands: list[dict[str, Any]]) -> None:
	src_index = _source_index(r)
	kinds: set[Any] = set()
	for c in cands:
		_candidate_citations(r, c, src_index, kinds)
	if cands:
		_independent_competitor_evidence(r, cands, src_index, kinds)


def _candidate_citations(r: Report, c: dict[str, Any], src_index: dict[Any, dict[str, Any]],
		kinds: set[Any]) -> None:
	cid = c.get("id")
	cites = c.get("sources") or []
	strings = [x for x in cites if isinstance(x, str)]
	r.ok(len(strings) == len(cites), "intake",
		f"{cid}: sources must be a list of source ids from sources.yaml, not inline objects")
	for sid in strings:
		_source_citation(r, cid, sid, src_index, kinds)
	if c.get("selected"):
		# A recorded negative result for the second source relaxes the rule to one source.
		note = str(c.get("second_source_negative") or "").strip()
		needed = 1 if len(note) >= 40 else 2
		r.ok(len(set(strings)) >= needed, "intake",
			f"{cid}: selected on {len(set(strings))} source(s); {needed} required")


def _source_citation(r: Report, cid: Any, sid: str, src_index: dict[Any, dict[str, Any]],
		kinds: set[Any]) -> None:
	r.ok(sid in src_index, "intake", f"{cid}: cites unknown source {sid!r}")
	if sid not in src_index:
		return
	kind = src_index[sid].get("kind")
	r.ok(kind in SOURCE_CEILINGS, "intake",
		f"{sid}: kind {kind!r} is not a source class")
	kinds.add(kind)
	if kind in ("review", "vendor_blog", "review_platform", "paper", "benchmark"):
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


def _independent_competitor_evidence(r: Report, cands: list[dict[str, Any]],
		src_index: dict[Any, dict[str, Any]], kinds: set[Any]) -> None:
	cand_hosts = {urlparse(str(c.get("url") or "")).netloc for c in cands}
	ind_kinds = {"analyst", "review", "review_platform", "oss", "press", "regulator", "paper", "benchmark"}
	independent: set[Any] = set()
	for sid in {x for c in cands for x in (c.get("sources") or []) if isinstance(x, str)}:
		src = src_index.get(sid) or {}
		if src.get("kind") not in ind_kinds:
			continue
		if src.get("publisher_sells") is True:
			continue
		if urlparse(str(src.get("url") or "")).netloc in cand_hosts:
			continue
		independent.add(sid)
	r.ok(len(kinds) >= 3, "intake",
		f"competitor evidence spans {len(kinds)} source classes {sorted(kinds)}; three required")
	r.ok(bool(independent), "intake",
		f"competitor evidence has no independent source: {sorted(kinds)} found, but every one "
		"is vendor-authored, sells into the list, or shares a host with a candidate")


def _intake_research_note(r: Report, d: dict[str, Any], cands: list[dict[str, Any]],
		selected_list: list[Any]) -> str:
	raw_research = d.get("research")
	research: dict[str, Any] = raw_research if isinstance(raw_research, dict) else {}
	note_rel = str(research.get("note") or "docs/research/competitive-landscape/README.md")
	note = os.path.join(r.root, note_rel)
	if cands:
		r.ok(os.path.isfile(note), "intake", f"missing research note {note_rel}")
		body = text(note)
		_intake_note_sections(r, note_rel, body)
		_intake_depth_review(r, note_rel, body)
		_intake_capability_matrix(r, note_rel, note, body, selected_list)
		if "## PRISMA flow" in body:
			_intake_prisma(r, body)
	return note


def _intake_note_sections(r: Report, note_rel: str, body: str) -> None:
	for heading in ("## Sources", "## Decisions", "## Rejected options",
		"## Negative results", "## Search lanes", "## Citation discharge"):
		r.ok(heading in body, "intake", f"{note_rel} missing {heading!r}")
	r.ok(bool(re.search(r"(?im)^(-\s+)?category:|^## .*market", body)), "intake",
		f"{note_rel} defines no market, buyer, or job")
	for concept, pat in (("contradictions", r"(?i)contradict"),
		("gaps or unknowns", r"(?i)\bgap|\bunknown|not evidenced"),
		("limitations", r"(?i)limitation|\bstop\b")):
		r.ok(bool(re.search(pat, body)), "intake", f"{note_rel} records no {concept}")


def _intake_depth_review(r: Report, note_rel: str, body: str) -> None:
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


def _intake_capability_matrix(r: Report, note_rel: str, note: str, body: str,
		selected_list: list[Any]) -> None:
	matrix = ""
	if "## Capability matrix" in body:
		matrix = matrix_section(body)
	else:
		for cand in glob.glob(os.path.join(os.path.dirname(note), "*matrix*.md")):
			matrix += text(cand)
	r.ok(bool(matrix), "intake",
		f"{note_rel} and its folder have no capability matrix")
	rows = [row for row in matrix.splitlines() if row.startswith("| ") and "---" not in row]
	r.ok(len(rows) >= 11, "intake",
		f"capability matrix has {max(len(rows) - 1, 0)} rows; 10 capabilities required")
	header = next((row for row in matrix.splitlines() if row.startswith("| ")), "")
	cols = [c for c in header.strip().strip("|").split("|") if c.strip()]
	r.ok(len(cols) >= len(selected_list) + 1, "intake",
		f"capability matrix has {len(cols)} columns; {len(selected_list)} competitors plus a label required")


def _intake_prisma(r: Report, body: str) -> None:
	prisma = {}
	for key in ("identified", "screened", "included", "archived"):
		m = re.search(rf"(?i)^- {key}:\s*(\d+)", body, re.M)
		if m:
			prisma[key] = int(m.group(1))
	r.ok(len(prisma) == 4, "intake", f"PRISMA flow incomplete: found {sorted(prisma)}")
	if len(prisma) == 4:
		r.ok(prisma["identified"] >= prisma["screened"] >= prisma["included"] >= 1,
			"intake", f"PRISMA counts do not add up: {prisma}")


def _intake_synthesis(r: Report, note: str, cands: list[dict[str, Any]]) -> None:
	if not cands:
		return
	synth_path = os.path.join(os.path.dirname(note), "SYNTHESIS.md")
	rel_synth = os.path.relpath(synth_path, r.root)
	if r.ok(os.path.isfile(synth_path), "intake",
			f"missing synthesis document {rel_synth}; the landscape note is the audit trail, "
			"SYNTHESIS.md is the knowledge product (DEEP-RESEARCH.md)"):
		sbody = text(synth_path)
		for heading in SYNTHESIS_HEADINGS:
			r.ok(heading in sbody, "intake", f"{rel_synth} missing {heading!r}")


def _intake_core_jobs(r: Report, d: dict[str, Any]) -> None:
	raw_jobs = d.get("core_jobs")
	jobs: list[Any] = raw_jobs if isinstance(raw_jobs, list) else []
	if not isinstance(raw_jobs, list):
		r.ok(False, "intake", "core_jobs must be a list")
	r.ok(1 <= len(jobs) <= 5, "intake", f"{len(jobs)} core jobs; 1 to 5 required")
	for j in jobs:
		if not isinstance(j, dict):
			r.ok(False, "intake", f"core job entry is not a mapping: {j!r}")
			continue
		gone = {"id", "name", "entry"} - set(j)
		r.ok(not gone, "intake", f"core job {j.get('id')} missing {sorted(gone)}")


def _intake_git_baseline(r: Report, d: dict[str, Any]) -> None:
	baseline = str(d.get("git_baseline") or "")
	r.ok(bool(re.fullmatch(r"[0-9a-f]{64}", baseline)), "intake",
		"intake.yaml has no git_baseline fingerprint; run pfct_check.py fingerprint and record it")
	r.ok(isinstance(d.get("git_dirty"), list), "intake", "intake.yaml has no git_dirty path list")


def _intake_fleet_services(r: Report, d: dict[str, Any]) -> None:
	fleet = d.get("fleet_services")
	if fleet is None:
		return
	r.ok(isinstance(fleet, list), "intake", "fleet_services must be a list")
	for entry in fleet or []:
		if not isinstance(entry, dict):
			r.ok(False, "intake", f"fleet service entry is not a mapping: {entry!r}")
			continue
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


def _intake_search_lanes(r: Report, d: dict[str, Any], cands: list[dict[str, Any]]) -> None:
	raw_research = d.get("research")
	research: dict[str, Any] = raw_research if isinstance(raw_research, dict) else {}
	raw_lanes = research.get("search_lanes") or []
	lanes: list[Any] = raw_lanes if isinstance(raw_lanes, list) else []
	if cands:
		r.ok(bool(lanes), "intake",
			"no research.search_lanes recorded; search availability is unproven")
		r.ok(any(row.get("status") == "ok" for row in lanes), "intake",
			"no working search lane recorded; a market ranked without search is unproven")
	for lane in lanes:
		if not isinstance(lane, dict):
			r.ok(False, "intake", f"search lane entry is not a mapping: {lane!r}")
			continue
		r.ok(lane.get("lane") in SEARCH_LANES, "intake",
			f"search lane {lane.get('lane')!r} not native, ollama, or corpus")
		r.ok(lane.get("status") in ("ok", "failed", "absent"), "intake",
			f"{lane.get('lane')}: status {lane.get('status')!r} not ok, failed, or absent")


def _intake_thresholds(r: Report, d: dict[str, Any]) -> None:
	thresholds = d.get("thresholds")
	r.ok((thresholds if isinstance(thresholds, dict) else {}).get("source") in ("defaults", "repo"),
		"intake", "thresholds source not defaults or repo")


def _intake_unknowns(r: Report, d: dict[str, Any]) -> None:
	unknowns = d.get("unknowns")
	if isinstance(unknowns, list) and unknowns:
		r.ok(bool(_debt_rows(r)), "intake",
			"unknowns recorded but coverage-debt.md has no entry row; record each "
			"degradation (licensed standards, interviews, translations, device/a11y "
			"labs, credentials) and continue — never wait for the operator")
	for u in unknowns if isinstance(unknowns, list) else []:
		if not isinstance(u, dict):
			r.ok(False, "intake", f"unknown entry is not a mapping: {u!r}")
			continue
		r.ok(bool(u.get("default_taken")), "intake",
			f"unknown {u.get('id')} records no default taken")


def _intake_prior_research(r: Report, d: dict[str, Any]) -> None:
	prior = d.get("prior_research")
	r.ok(isinstance(prior, dict), "intake",
		"prior_research must be a mapping inventorying pre-existing research (INTAKE.md, Prior research); "
		"an empty topics list with recorded searched_paths is the honest no-corpus case")
	if not isinstance(prior, dict):
		return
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
		_intake_prior_topic(r, topic)


def _intake_prior_topic(r: Report, topic: dict[str, Any]) -> None:
	tpath = topic.get("path")
	exists = bool(tpath) and (os.path.isfile(os.path.join(r.root, str(tpath)))
							  or os.path.isdir(os.path.join(r.root, str(tpath))))
	r.ok(exists, "intake",
		f"prior_research topic {tpath!r} does not exist in the repository")
	r.ok(bool(str(topic.get("kind") or "").strip()), "intake",
		f"prior_research topic {tpath!r} has no kind (research|adr|audit|report|other)")
	r.ok(bool(str(topic.get("use") or "").strip()), "intake",
		f"prior_research topic {tpath!r} has no use statement (which lanes or decisions it informs, or background only)")


def _intake_requests(r: Report) -> None:
	rpath = P(r.root, "REQUESTS.md")
	if not os.path.isfile(rpath):
		return
	for i, line in enumerate(text(rpath).splitlines(), 1):
		if not line.startswith("| "):
			continue
		if line.startswith("| id ") or set(line.replace("|", "").strip()) <= set("-: "):
			continue
		cells = [c.strip() for c in line.strip().strip("|").split("|")]
		r.ok(len(cells) >= 3 and bool(cells[2]), "intake",
			f"REQUESTS.md:{i} records no decision in the 'default taken' column")
		r.ok(not re.search(r"(?i)awaiting|waiting (on|for)|please provide|needs you|"
			r"need(ed)? from (you|the operator)|blocked on (you|the operator)", " ".join(cells)),
			"intake",
			f"REQUESTS.md:{i} is phrased as awaiting the operator; convert it to a decision "
			"taken with its degradation (coverage-debt row) and continue this turn")
