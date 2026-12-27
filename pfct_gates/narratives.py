"""Innovation narratives: how each innovation step was carried out and what it produced.

Each candidate pool has a directory, docs/pfct/innovation/<lane-stem or domain-id>/, holding one file per
lens and a README.md across them (spec: docs/innovation-narratives.md). The gate checks
facts: files, sections, provenance, a diagram of the framework's own form, and outcomes
that agree with the pool. Whether the narrative is insightful is the reviewer's to judge.
"""

from __future__ import annotations

import os
import re
from typing import Any

from pfct_gates.core import EM_DASH, Report, text

REF = "lane/narrative"
SECTIONS = (
	"Method", "Process", "Analysis", "Options considered", "Considerations",
	"Outcomes", "Discussion", "Diagram",
)
# Words of prose a section needs, so a heading over nothing does not pass.
MIN_WORDS = 25

_FLOW = ("flowchart", "graph")
# lens id (or README) -> (mermaid types the framework is drawn with, words the drawing must show)
LENS_DIAGRAMS: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
	"triz-contradiction": (_FLOW, ("improve", "worsen")),
	"triz-ifr": (_FLOW, ("today", "ideal")),
	"triz-trends": ((*_FLOW, "timeline"), ("next",)),
	"triz-resources": (("mindmap", *_FLOW), ("resource",)),
	"jtbd": (("journey", *_FLOW), ("job",)),
	"errc": ((*_FLOW, "quadrantChart"), ("eliminate", "reduce", "raise", "create")),
	"wardley": (("quadrantChart",), ("genesis", "commodity")),
	"sit": (_FLOW, ("subtraction",)),
	"analogy": (_FLOW, ("source",)),
	"technology-push": (_FLOW, ("capability",)),
	"autopilot": ((*_FLOW, "stateDiagram"), ("human",)),
	"inversion": (_FLOW, ("failure",)),
	"lead-users": (_FLOW, ("workaround",)),
	"non-consumption": (_FLOW, ("barrier",)),
	"morphological": ((*_FLOW, "mindmap"), ("dimension",)),
	"business-model": ((*_FLOW, "sequenceDiagram"), ("value",)),
	"10x": (_FLOW, ("10x",)),
	"kano": (("quadrantChart", *_FLOW, "mindmap"), ("must-be", "performance", "delighter")),
	"working-backwards": ((*_FLOW, "sequenceDiagram"), ("release",)),
	"quality-attributes": ((*_FLOW, "mindmap"), ("characteristic",)),
	"six-paths": (_FLOW, ("alternative",)),
	"constraints-waste": (_FLOW, ("bottleneck",)),
	"threat-model": ((*_FLOW, "mindmap"), ("threat",)),
	"mechanism-design": (("sequenceDiagram", *_FLOW), ("incentive",)),
	"ck-theory": (_FLOW, ("concept", "knowledge")),
	"adoption": (("stateDiagram", *_FLOW), ("trial",)),
	"triz-sufield": (_FLOW, ("substance", "field")),
	"vsm": ((*_FLOW, "mindmap"), ("subsystem",)),
	"axiomatic-dsm": (("quadrantChart", *_FLOW), ("coupling",)),
	"README": ((*_FLOW, "sankey"), ("kept", "rejected")),
}


def _sections(body: str) -> dict[str, str]:
	parts = re.split(r"(?m)^## +(.+?)\s*$", body)
	return {parts[i]: parts[i + 1] for i in range(1, len(parts), 2)}


def _verdict_class(verdict: str) -> str:
	low = verdict.strip().lower()
	if re.match(r"(rejected|reject|dropped|cut)", low):
		return "rejected"
	return "assumption" if low.startswith("assum") else "kept"


def _words(section: str) -> int:
	prose = re.sub(r"(?s)```.*?```", " ", section)
	return sum(len(ln.split()) for ln in prose.splitlines() if not ln.lstrip().startswith("|"))


def _check_diagram(r: Report, where: str, key: str, section: str) -> None:
	block = re.search(r"(?ms)^```mermaid\s*$(.*?)^```", section)
	if block is None:
		r.ok(False, REF, f"{where}: '## Diagram' has no mermaid block")
		return
	drawing = block.group(1)
	drawing = re.sub(r"(?s)\A\s*---\n.*?\n---\n", "", drawing)
	lines = [ln.strip() for ln in drawing.splitlines() if ln.strip() and not ln.strip().startswith("%%")]
	kind = lines[0].split()[0] if lines else ""
	kinds, terms = LENS_DIAGRAMS[key]
	r.ok(kind.startswith(kinds), REF,
		f"{where}: diagram is {kind or 'empty'!r}; this framework is drawn as {' or '.join(kinds)}")
	missing = [t for t in terms if t not in drawing.lower()]
	r.ok(not missing, REF, f"{where}: diagram does not show {', '.join(missing)}")


def _check_file(r: Report, path: str, where: str, key: str) -> dict[str, str] | None:
	if not r.ok(os.path.isfile(path), REF, f"{where} is missing (prompts/innovation.md, The narrative)"):
		return None
	body = text(path)
	r.ok(EM_DASH not in body, REF, f"{where} contains an em dash (U+2014)")
	r.ok(bool(re.search(r"(?m)^\*\*Provenance:\*\* (recorded\b|reconstructed \d{4}-\d{2}-\d{2})", body)),
		REF, f"{where}: needs '**Provenance:** recorded' or '**Provenance:** reconstructed YYYY-MM-DD'")
	sections = _sections(body)
	for name in SECTIONS:
		if not r.ok(name in sections, REF, f"{where}: missing section '## {name}'"):
			continue
		if name not in ("Diagram", "Outcomes"):
			r.ok(_words(sections[name]) >= MIN_WORDS, REF,
				f"{where}: '## {name}' says almost nothing (under {MIN_WORDS} words)")
	if "Diagram" in sections:
		_check_diagram(r, where, key, sections["Diagram"])
	return sections


def _outcome_rows(section: str) -> dict[str, str]:
	rows: dict[str, str] = {}
	table = [ln.strip() for ln in section.splitlines() if ln.strip().startswith("|")]
	for ln in table[1:]:
		cells = [c.strip() for c in ln.strip("|").split("|")]
		if set("".join(cells)) <= set("-: "):
			continue
		rows[cells[0]] = cells[1] if len(cells) > 1 else ""
	return rows


def check_narratives(r: Report, base: str, attributed: dict[str, list[dict[str, Any]]], pool: list[dict[str, Any]]) -> None:
	"""Check the narrative set in `base`. `attributed` maps every lens id to its pool rows."""
	stem = os.path.basename(base)
	for lid, rows in attributed.items():
		if not rows:
			# A lens that found nothing records one line in pool.md; a full narrative
			# with no outcome to describe is boilerplate (docs/innovation-narratives.md).
			continue
		where = f"innovation/{stem}/{lid}.md"
		sections = _check_file(r, os.path.join(base, f"{lid}.md"), where, lid)
		if sections is None or "Outcomes" not in sections:
			continue
		listed = _outcome_rows(sections["Outcomes"])
		expected = {row["candidate"]: row["verdict"] for row in rows}
		if not expected:
			r.ok(not listed and "no candidate" in sections["Outcomes"].lower()
				and _words(sections["Outcomes"]) >= 8, REF,
				f"{where}: the pool attributes no candidate to this lens; Outcomes must say 'No candidate' and why")
			continue
		absent = [c for c in expected if c not in listed]
		extra = [c for c in listed if c not in expected]
		r.ok(not absent, REF, f"{where}: Outcomes omits {len(absent)} pool candidate(s), e.g. {absent[:2]}")
		r.ok(not extra, REF,
			f"{where}: Outcomes lists {len(extra)} candidate(s) the pool does not attribute to this lens, e.g. {extra[:2]}")
		drift = [c for c, v in expected.items() if c in listed and _verdict_class(v) != _verdict_class(listed[c])]
		r.ok(not drift, REF, f"{where}: verdict differs from the pool for {drift[:2]}")

	where = f"innovation/{stem}/README.md"
	path = os.path.join(base, "README.md")
	sections = _check_file(r, path, where, "README")
	if sections is None:
		return
	classes = [_verdict_class(row["verdict"]) for row in pool]
	counts = (f"**Pool:** {len(pool)} candidates, {classes.count('kept')} kept, "
		f"{classes.count('rejected')} rejected, {classes.count('assumption')} assumptions")
	r.ok(counts in sections.get("Outcomes", ""), REF, f"{where}: Outcomes must carry the line '{counts}'")
	body = text(path)
	unlinked = [lid for lid, rows in attributed.items() if rows and f"]({lid}.md)" not in body]
	r.ok(not unlinked, REF, f"{where}: does not link {', '.join(unlinked)}")
