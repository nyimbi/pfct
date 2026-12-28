"""Inline SVG diagrams.

Each diagram is drawn from a small layout vocabulary here, so the shapes
stay consistent and every label is real text a reader (or a screen reader)
can follow. Colours come from the page's CSS variables; nothing is baked in.
"""

from __future__ import annotations

import html


def _text(x: float, y: float, value: str, cls: str = "t") -> str:
	return f'<text x="{x}" y="{y}" class="{cls}">{html.escape(value)}</text>'


def box(x: float, y: float, w: float, h: float, title: str, sub: str = "", cls: str = "node") -> str:
	"""A rounded rectangle with a title and an optional line of detail."""
	parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="{cls}"/>',
		_text(x + w / 2, y + (h / 2 - 2 if sub else h / 2 + 4), title, "t center")]
	if sub:
		parts.append(_text(x + w / 2, y + h / 2 + 15, sub, "s center"))
	return "".join(parts)


def band(y: float, h: float, label: str, w: float = 960) -> str:
	"""A full-width layer background with its name in the corner."""
	return (f'<rect x="8" y="{y}" width="{w - 16}" height="{h}" rx="12" class="band"/>'
		f'{_text(24, y + 22, label, "t band-label")}')


def arrow(x1: float, y1: float, x2: float, y2: float, marker: str, label: str = "",
		dashed: bool = False, lx: float | None = None, ly: float | None = None) -> str:
	"""A straight edge. `marker` is the id of the arrowhead in this diagram."""
	cls = "edge dashed" if dashed else "edge"
	parts = [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}" marker-end="url(#{marker})"/>']
	if label:
		parts.append(_text(lx if lx is not None else (x1 + x2) / 2, ly if ly is not None else (y1 + y2) / 2 - 6,
			label, "s center"))
	return "".join(parts)


def _defs(marker: str) -> str:
	return (f'<defs><marker id="{marker}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
		f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" class="head"/></marker></defs>')


def _svg(height: float, marker: str, title: str, desc: str, body: str) -> str:
	return (f'<figure class="diagram"><svg viewBox="0 0 960 {height}" role="img" aria-labelledby="dg-{marker}-t">'
		f'{_defs(marker)}<title id="dg-{marker}-t">{html.escape(title)}</title>'
		f"<desc>{html.escape(desc)}</desc>{body}</svg>"
		f"<figcaption>{html.escape(desc)}</figcaption></figure>")


def run_layers() -> str:
	"""Intake, evidence, prescription, execution."""
	body = [
		band(10, 92, "Intake: no human, every input decided"),
		box(190, 34, 740, 52, "Fingerprint, stack, credentials, constraints, prior research, competitors, jobs",
			"writes docs/pfct/intake.yaml; a default is recorded with its source"),
		arrow(560, 102, 560, 128, "m1", "check, repair or default, then phase 0 begins", ly=120),

		band(130, 168, "Evidence: phases 0 to 7 measure and write what is true"),
	]
	titles = [("0", "Inventory", "users, shape"), ("1", "Controls", "matrix"),
		("2", "Production", "read-only"), ("3", "Lane plan", "four bands"),
		("4", "Cross-cut", "lanes 10-19"), ("5", "Domains", "lanes 20+"),
		("6", "Architect", "whole system"), ("7", "Findings", "the ledger")]
	for index, (number, name, sub) in enumerate(titles):
		x = 26 + index * 116
		body.append(box(x, 172, 104, 84, f"{number} {name}", sub))
		if index:
			body.append(arrow(x - 12, 214, x - 1, 214, "m1"))
	body.append(_text(480, 282, "Each artifact lands under docs/pfct/; the marker _phases/N.done is the resume point",
		"s center"))
	body.append(arrow(480, 298, 480, 322, "m1", "findings become work", ly=316))

	body += [
		band(324, 112, "Prescription: phases 8 and 9 turn findings into a plan, then attack it"),
		box(40, 348, 420, 66, "8 Plan", "items with interfaces, steps, tests, rollback, acceptance"),
		box(500, 348, 420, 66, "9 Rationalization", "six passes; plans --strict must exit 0"),
		arrow(460, 381, 499, 381, "m1"),
		arrow(910, 414, 910, 444, "m1"),
		band(446, 96, "Execution: phase 10 is the only phase that edits source"),
		box(40, 470, 880, 54, "10 Build, one item at a time",
			"dependency order, one commit per item, a gate after every item"),
		_text(480, 562, "Done when score exits 0.", "t center"),
	]
	return _svg(580, "m1",
		"A PFCT run in four layers",
		"Intake decides every input, phases 0 to 7 measure the repository, phases 8 and 9 plan and attack the plan, "
		"phase 10 builds one item at a time. Each layer hands the next its artifacts, and each phase writes a marker.",
		"".join(body))


def research_stages() -> str:
	"""The nine research stages as a snake, with the repair edge."""
	top = [("1 Interpret", "frame and question"), ("2 Decompose", "sub-question DAG"),
		("3 Plan", "queries and criteria"), ("4 Execute", "archived findings"), ("5 Ground", "standards")]
	bottom = [("6 Quantify", "numbers, units, dates"), ("7 Synthesize", "patterns and gaps"),
		("8 Report", "audit, synthesis, report"), ("9 Interrogate", "scores, weakest claim, repairs")]
	body = [arrow(30, 62, 52, 62, "m2", "question", lx=16, ly=54)]
	for index, (title, sub) in enumerate(top):
		x = 60 + index * 176
		body.append(box(x, 34, 160, 56, title, sub))
		if index:
			body.append(arrow(x - 16, 62, x - 1, 62, "m2"))
	for index, (title, sub) in enumerate(bottom):
		x = 764 - index * 176
		body.append(box(x, 150, 160, 56, title, sub))
		if index:
			body.append(arrow(x + 176, 178, x + 161, 178, "m2"))
	body.append(arrow(844, 90, 844, 148, "m2"))
	body.append(_text(316, 232, "verdict, six scores, the weakest claim and its repair", "s center"))
	# repair: interrogate (node 9) back up into execute (node 4)
	body.append('<polyline points="316,150 316,118 668,118 668,92" class="edge dashed" marker-end="url(#m2)"/>')
	body.append(_text(492, 112, "a score of 1 or less: repair, then research again", "s center"))
	return _svg(250, "m2",
		"The nine research stages",
		"Interpret, decompose, plan, execute, ground, quantify, synthesize and report, then interrogate the result; "
		"a score of 1 or less sends the work back to execution, and the coverage list decides what complete means.",
		"".join(body))


def innovation_pipeline() -> str:
	"""Evidence to plan item, with the reject branch."""
	body = [box(20, 30, 200, 64, "Research evidence", "sources and findings with ids"),
		box(250, 30, 200, 64, "Pains and jobs", "P-01, J-01, measured"),
		box(480, 30, 210, 64, "29 lenses", "each generates or records why not"),
		box(720, 30, 220, 64, "Candidate pool", "kept and rejected, one table"),
		arrow(220, 62, 249, 62, "m3"), arrow(450, 62, 479, 62, "m3"), arrow(690, 62, 719, 62, "m3"),
		arrow(830, 94, 830, 148, "m3"),
		box(720, 150, 220, 64, "Evidence check", "source id, finding id, or workaround"),
		box(440, 150, 250, 64, "Kano and deepening", "must-be-true, first test, risk"),
		box(180, 150, 230, 64, "Plan item", "with its first test"),
		arrow(719, 182, 691, 182, "m3"), arrow(439, 182, 411, 182, "m3"),
		arrow(180, 182, 131, 182, "m3"),
		box(20, 150, 110, 64, "Exit test", "acceptance"),
		# reject branch
		'<polyline points="790,214 790,262 690,262" class="edge dashed" marker-end="url(#m3)"/>',
		box(590, 236, 300, 52, "Rejected, with the reason", "then generate more until the floor is met", "node reject"),
		_text(480, 320, "Floors: 15 candidates and 5 kept in a normal run; 40 and 20 in a deep run. "
			"Every lens contributes, and every kept candidate carries its Kano class.", "s center"),
	]
	return _svg(350, "m3",
		"From research to a plan item",
		"Research evidence names the pains and jobs; the lenses produce candidates; the pool keeps the rejected ones "
		"with a reason; the evidence check keeps only what a source, finding or workaround supports; Kano and the "
		"deepening columns make each kept candidate testable; then it becomes a plan item with a first test.",
		"".join(body))


def execution_item() -> str:
	"""The eight steps of one plan item, and the next item."""
	steps = [("Read", "item, files, analogues"), ("Baseline", "existing tests first"),
		("Implement", "smallest diff"), ("Verify", "tests, exit test, lint"),
		("Slop audit", "fix before commit"), ("Commit", "declared files only"),
		("Record", "sha and output"), ("Gate", "pfct-check execution")]
	body = []
	for index, (title, sub) in enumerate(steps[:4]):
		x = 30 + index * 236
		body.append(box(x, 30, 210, 62, title, sub))
		if index:
			body.append(arrow(x - 26, 61, x - 1, 61, "m4"))
	for index, (title, sub) in enumerate(steps[4:]):
		x = 738 - index * 236
		body.append(box(x, 150, 210, 62, title, sub))
		if index:
			body.append(arrow(x + 236, 181, x + 211, 181, "m4"))
	body.append(arrow(843, 92, 843, 148, "m4"))
	body.append('<polyline points="30,181 14,181 14,16 135,16 135,28" class="edge dashed" marker-end="url(#m4)"/>')
	body.append(_text(330, 12, "next item in dependency order", "s center"))
	body.append('<polyline points="607,92 607,118 660,118 660,94" class="edge dashed" marker-end="url(#m4)"/>')
	body.append(_text(610, 112, "the plan and the code disagree: amend the item", "s center"))
	return _svg(240, "m4",
		"One plan item in phase 10",
		"Read the item and the nearest analogues, record a baseline, implement the smallest diff, verify against the "
		"exit test and the repository's own lint and typecheck, audit the diff for slop, commit only the declared "
		"files, record the sha and output, then run the execution gate before the next item.",
		"".join(body))
