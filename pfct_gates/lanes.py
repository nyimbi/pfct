"""Lane gates: lane files, their substance and weak-phrase checks, and cross-cutting
lanes."""

from __future__ import annotations

import os
import re

from pfct_gates.core import EM_DASH, FINDINGS_HEADER, P, TECHNIQUE_SECTIONS, WEAK, Report, load_map, substance, text
from pfct_gates.narratives import check_narratives
from pfct_gates.phases import lane_files


# ratchet: complexity debt, to be split into per-section helpers (see pfct_gates/DEBT.md)
def check_lane(r: Report, n: int, path: str) -> None:  # noqa: C901, PLR0915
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
		r.ok(bool(re.search(r"^coverage: ", body, re.M)), "lane/cc", f"{name} missing 'coverage:' line")
		r.ok(bool(re.search(r"^signoff: ", body, re.M)), "lane/cc", f"{name} missing 'signoff:' block")
		r.ok(bool(FINDINGS_HEADER.search(body)), "lane/cc", f"{name} findings table header does not match")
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
		ureg_rows = [entry for entry in ureg_sec.splitlines()
			if entry.startswith("| ") and "---" not in entry and not entry.lower().startswith("| module")]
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
	r.ok(bool(re.search(r"^coverage: ", body, re.M)), "lane/domain", f"{name} missing 'coverage:' line")
	r.ok(bool(re.search(r"^signoff: ", body, re.M)), "lane/domain", f"{name} missing 'signoff:' block")
	ui_sec = body.split("## UI/UX analysis", 1)[-1].split("\n## ", 1)[0] if "## UI/UX analysis" in body else ""
	r.ok("```" in ui_sec or "\n| " in ui_sec or ui_sec.lstrip().startswith("|"), "lane/domain",
		f"{name}: UI/UX analysis carries no table or command output; surface, state, WCAG, and i18n claims need a table")
	_lane_innovation(r, body, path)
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
		frows = [entry for entry in fsec.splitlines()
			if entry.startswith("| ") and "---" not in entry and not entry.lower().startswith("| path")]
		r.ok(len(frows) >= int(scope_m.group(1)), "lane/domain",
			f"{name}: files_in_scope declares {scope_m.group(1)} files but the file-by-file table has "
			f"{len(frows)} rows; every in-scope source file gets a row and a disposition")
	ureg_sec = body.split("### Unit registry", 1)[-1].split("\n## ", 1)[0] if "### Unit registry" in body else ""
	ureg_rows = [entry for entry in ureg_sec.splitlines()
		if entry.startswith("| ") and "---" not in entry and not entry.lower().startswith("| module")]
	r.ok("### Unit registry" in body and len(ureg_rows) >= 2, "lane/domain",
		f"{name}: missing or thin Unit registry; a lane works against an enumerated list of modules/components/subcomponents "
		f"(DISSECTION.md, Unit taxonomy), found {len(ureg_rows)} unit rows")
	ain_sec = body.split("### AI-native analysis", 1)[-1].split("\n### ", 1)[0].split("\n## ", 1)[0] if "### AI-native analysis" in body else ""
	r.ok("\n| " in ain_sec or ain_sec.lstrip().startswith("|"), "lane/domain",
		f"{name}: AI-native analysis carries no per-component table; intelligence is embedded per component, not per slogan")
	ain_rows = [entry for entry in ain_sec.splitlines()
		if entry.startswith("| ") and "---" not in entry and not entry.lower().startswith("| component")]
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
	hits = [entry.strip() for entry in sec.splitlines() if plumbing.search(entry)]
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


# Lenses from prompts/innovation.md, every one a generator: each pattern maps a mention
# in a pool row's Lenses cell to one lens, so coverage counts lenses, not words.
GENERATOR_LENSES = (
	("triz-contradiction", r"contradiction|separation principle|inventive principle"),
	("triz-ifr", r"ideal final result|\bifr\b"),
	("triz-trends", r"evolution trend|trends? of evolution"),
	("triz-resources", r"triz[:\s]+resources?|\bresources lens"),
	("jtbd", r"\bjtbd\b|jobs[- ]to[- ]be[- ]done|outcome[- ]driven"),
	("errc", r"blue ocean|\berrc\b|strategy canvas"),
	("wardley", r"wardley"),
	("sit", r"systematic inventive|\bsit\b|subtraction|task unification|attribute dependency"),
	("analogy", r"analog"),
	("technology-push", r"technology push|tech push"),
	("autopilot", r"autopilot"),
	("inversion", r"inversion|pre-?mortem"),
	("lead-users", r"lead[- ]users?|workaround"),
	("non-consumption", r"non-?consum"),
	("morphological", r"morphological|zwicky"),
	("business-model", r"business[- ]model"),
	("10x", r"\b10x\b|forcing question"),
	("kano", r"\bkano\b"),
	("working-backwards", r"working backwards|pr[/-]?faq|press release"),
	# Structure-side generators (2026-12-22): candidates from the product's own
	# qualities, threats, couplings and rules rather than from demand.
	("quality-attributes", r"iso[/ ]?iec 25010|quality attribute|non-?functional requirement|quality characteristic"),
	("six-paths", r"six paths|alternative industries|strategic group|chain of buyers|complementary offerings"),
	("constraints-waste", r"bottleneck|theory of constraints|value stream|eight wastes|constraints and waste"),
	("threat-model", r"\bstride\b|\basvs\b|threat model|attack surface"),
	("mechanism-design", r"mechanism design|incentive[- ]compatible|revelation principle|matching market"),
	("ck-theory", r"c-?k theory|concept[- ]knowledge|hatchuel"),
	("adoption", r"diffusion of innovations|rogers|fogg|hooked model|trialability|\badoption\b"),
	("triz-sufield", r"su-?field|substance[- ]field|76 standard|standard solutions|function trimming"),
	("vsm", r"viable system|stafford beer|algedonic"),
	("axiomatic-dsm", r"axiomatic design|design structure matrix|\bdsm\b|coupling matrix"),
)
POOL_COLUMNS = ("candidate", "pain", "lenses", "evidence", "kano", "verdict")
# The deepened standard (prompts/innovation.md): recommended, not required, so
# an existing pool stays valid - but a kept candidate without them is thin.
DEEP_COLUMNS = ("must-be-true", "first-test", "risk")
KANO_CLASSES = r"must-be|must be|basic|performance|delighter|excitement|attractive|indifferent"
KEPT = re.compile(r"(kept|keep|adopt|build|chosen)")
INNOVATION_MIN_POOL = 40
INNOVATION_MIN_KEPT = 20
# A normal run (target.yaml mode, docs/modes.md) looks for fewer ideas through fewer lenses.
NORMAL_MIN_POOL = 15
NORMAL_MIN_KEPT = 5
NORMAL_LENSES = ("jtbd", "lead-users", "triz-contradiction", "autopilot", "inversion", "kano")


def _lenses_in(cell: str) -> set[str]:
	low = cell.lower()
	return {lid for lid, pat in GENERATOR_LENSES if re.search(pat, low)}


def innovation_pool(sec: str) -> list[dict[str, str]] | None:
	"""Parse the candidate pool table into dicts keyed by POOL_COLUMNS (None when there is no such table)."""
	lines = [ln.strip() for ln in sec.splitlines() if ln.strip().startswith("|")]
	for i, ln in enumerate(lines):
		# "First test" and "first-test" are the same column name.
		header = [c.strip().lower().replace(" ", "-") for c in ln.strip("|").split("|")]
		if all(col in header for col in POOL_COLUMNS):
			idx = {col: header.index(col) for col in POOL_COLUMNS}
			deep = {col: header.index(col) for col in DEEP_COLUMNS if col in header}
			rows: list[dict[str, str]] = []
			for row in lines[i + 1:]:
				cells = [c.strip() for c in row.strip("|").split("|")]
				if set("".join(cells)) <= set("-: "):
					continue
				parsed = {col: cells[j] if j < len(cells) else "" for col, j in idx.items()}
				parsed.update({col: cells[j] if j < len(cells) else "" for col, j in deep.items()})
				rows.append(parsed)
			return rows
	return None


def kept_candidates(body: str) -> list[str]:
	"""The kept candidates' names from a lane's Innovation analysis pool (empty when it has none)."""
	if "### Innovation analysis" not in body:
		return []
	sec = body.split("### Innovation analysis", 1)[-1].split("\n### ", 1)[0].split("\n## ", 1)[0]
	return [row["candidate"] for row in innovation_pool(sec) or [] if KEPT.match(row["verdict"].lower())]


def _lane_innovation(r: Report, body: str, path: str) -> None:
	"""Check the candidate pool's facts: floors, lens coverage, pains, evidence, verdicts. Quality is the reviewer's."""
	sec = ""
	if "### Innovation analysis" in body:
		sec = body.split("### Innovation analysis", 1)[-1].split("\n### ", 1)[0].split("\n## ", 1)[0]
	stem = os.path.splitext(os.path.basename(path))[0]
	check_pool(r, os.path.basename(path), sec, os.path.join(os.path.dirname(path), "innovation", stem))


def check_pool(r: Report, name: str, sec: str, base: str, mode: str = "deep") -> None:
	"""One candidate pool and its narratives in `base`: the lanes and score gates share this."""
	deep = mode == "deep"
	min_pool = INNOVATION_MIN_POOL if deep else NORMAL_MIN_POOL
	min_kept = INNOVATION_MIN_KEPT if deep else NORMAL_MIN_KEPT
	users = P(r.root, "00-users.yaml")
	known = set(re.findall(r"id:\s*([JP]-\d+)", text(users))) if os.path.isfile(users) else set()
	pool = innovation_pool(sec) or []
	if not r.ok(bool(pool), "lane/innovation",
			f"{name}: no candidate pool table with columns {', '.join(POOL_COLUMNS)} "
			"(prompts/innovation.md, Recording the pool)"):
		return
	lenses: set[str] = set()
	kept = 0
	for row in pool:
		label = row["candidate"][:40] or "unnamed candidate"
		ids = re.findall(r"\b[JP]-\d+\b", row["pain"])
		r.ok(bool(ids), "lane/innovation", f"{name}: candidate {label!r} names no pain or job id")
		missing = [i for i in ids if known and i not in known]
		r.ok(not missing, "lane/innovation",
			f"{name}: candidate {label!r} cites {', '.join(missing)}, not in 00-users.yaml")
		found = _lenses_in(row["lenses"])
		r.ok(bool(found), "lane/innovation",
			f"{name}: candidate {label!r} names no lens from prompts/innovation.md")
		lenses |= found
		verdict = row["verdict"].lower()
		if KEPT.match(verdict):
			kept += 1
			r.ok(bool(re.search(r"src-[a-z0-9-]+|\bF[-\w]*\d|\bKC-\d+|`[^`]+\.\w+`", row["evidence"])),
				"lane/innovation",
				f"{name}: kept candidate {label!r} cites no source, finding or file as evidence")
			r.ok(bool(re.search(KANO_CLASSES, row["kano"].lower())), "lane/innovation",
				f"{name}: kept candidate {label!r} has no Kano class")
		elif re.match(r"(rejected|reject|dropped|cut)", verdict):
			r.ok(len(verdict.split()) >= 4, "lane/innovation",
				f"{name}: rejected candidate {label!r} gives no reason")
		elif re.match(r"assum", verdict):
			r.ok(bool(re.search(r"test|measure|probe|experiment", verdict)), "lane/innovation",
				f"{name}: assumption {label!r} says nothing about how it will be tested")
		else:
			r.ok(False, "lane/innovation",
				f"{name}: candidate {label!r} verdict {row['verdict'][:30]!r} is not kept, rejected or assumption")
	r.ok(len(pool) >= min_pool, "lane/innovation",
		f"{name}: candidate pool has {len(pool)} candidates; at least {min_pool} before choosing "
		"(prompts/research.md, question 5)")
	r.ok(kept >= min_kept, "lane/innovation",
		f"{name}: {kept} kept candidates; at least {min_kept} per domain. A rejected candidate is "
		"replaced by generating more, not subtracted from the total")
	thin = [row["candidate"][:40] for row in pool
	        if KEPT.match(row["verdict"].lower())
	        and any(not row.get(col) for col in DEEP_COLUMNS)]
	r.warn(not thin, "lane/innovation",
		f"{name}: {len(thin)} kept candidate(s) lack the deepened columns ({', '.join(DEEP_COLUMNS)}) - "
		"record what must be true, the first test and the risk for each (prompts/innovation.md)")
	silent: list[str] = []
	for lid, pat in GENERATOR_LENSES:
		if lid in lenses or not (deep or lid in NORMAL_LENSES):
			continue
		why = [ln for ln in sec.splitlines()
			if re.match(r"\s*- no candidate from ", ln, re.I) and re.search(pat, ln.lower()) and len(ln.split()) >= 10]
		if not why:
			silent.append(lid)
	r.ok(not silent, "lane/innovation",
		f"{name}: lens(es) produced no candidate and no stated reason: {', '.join(silent)}; every lens "
		"generates, or the lane writes '- No candidate from <lens>: <why>'")
	r.warn(any(re.match(r"(rejected|reject|dropped|cut)", row["verdict"].lower()) for row in pool), "lane/innovation",
		f"{name}: candidate pool records no rejected candidate; show what the evidence check turned away")
	# No lens attribution means only the README.md narrative is checked.
	attributed: dict[str, list[dict[str, str]]] = {} if not deep else {lid: [row for row in pool if lid in _lenses_in(row["lenses"])] for lid, _pat in GENERATOR_LENSES}
	check_narratives(r, base, attributed, pool)


def check_lanes(r: Report) -> None:
	files = lane_files(r.root)
	r.ok(bool(files), "lane", "no lane files found under docs/pfct")
	for n, path in files:
		check_lane(r, n, path)
	lanes_doc = load_map(r, P(r.root, "03-lanes.yaml"), "lanes") or {}
	if isinstance(lanes_doc, dict) and lanes_doc:
		assigned: set[int] = set()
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


AXES = ("user_overlap", "job_overlap", "scale", "availability")
