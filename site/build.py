#!/usr/bin/env python3
"""Render the Pages site from the lens registry and site/content.py.

    python3 site/build.py           write docs/index.html
    python3 site/build.py --check   fail when docs/index.html is stale

The lens list is read from pfct_gates.lanes, so a lens added to the kit
without a card here fails the build instead of disappearing from the page.
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import content  # noqa: E402
import diagrams  # noqa: E402
from pfct_gates.lanes import GENERATOR_LENSES  # noqa: E402

OUT = ROOT / "docs" / "index.html"


def esc(text: str) -> str:
	"""HTML-escape text for an element, leaving apostrophes readable in the source."""
	return html.escape(text, quote=False)


def version() -> str:
	match = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M)
	return match.group(1) if match else ""


def coverage_errors() -> list[str]:
	"""Every registry lens needs one card and one group; nothing may be extra."""
	registered = [lens_id for lens_id, _ in GENERATOR_LENSES]
	errors = []
	missing = [lens_id for lens_id in registered if lens_id not in content.LENSES]
	extra = [lens_id for lens_id in content.LENSES if lens_id not in registered]
	if missing:
		errors.append(f"no card for: {', '.join(missing)}")
	if extra:
		errors.append(f"card for a lens the kit does not have: {', '.join(extra)}")
	grouped = [lens_id for _, _, _, ids in content.GROUPS for lens_id in ids]
	duplicate = sorted({lens_id for lens_id in grouped if grouped.count(lens_id) > 1})
	ungrouped = [lens_id for lens_id in registered if lens_id not in grouped]
	unknown = [lens_id for lens_id in grouped if lens_id not in content.LENSES]
	if duplicate:
		errors.append(f"lens in more than one group: {', '.join(duplicate)}")
	if ungrouped:
		errors.append(f"lens in no group: {', '.join(ungrouped)}")
	if unknown:
		errors.append(f"group names a lens with no card: {', '.join(sorted(set(unknown)))}")
	return errors


def loop_html() -> str:
	items = []
	for index, (name, body, artifact) in enumerate(content.LOOP, 1):
		items.append(
			f'<li><span class="step">{index}</span><div><h3>{esc(name)}</h3>'
			f"<p>{esc(body)}</p>"
			f'<p class="artifact">{esc(artifact)}</p></div></li>'
		)
	return "\n".join(items)


def stages_html() -> str:
	rows = []
	for number, name, asks, output, prevents in content.STAGES:
		rows.append(
			f'<tr><th scope="row"><span class="num">{number}</span>{esc(name)}</th>'
			f"<td>{esc(asks)}</td><td>{esc(output)}</td><td>{esc(prevents)}</td></tr>"
		)
	return "\n".join(rows)


def groups_html() -> str:
	blocks = []
	for group_id, title, intro, lens_ids in content.GROUPS:
		cards = []
		for lens_id in lens_ids:
			lens = content.LENSES[lens_id]
			cards.append(
				f'<article class="lens" id="lens-{esc(lens_id)}">'
				f'<p class="lens-id"><code>{esc(lens_id)}</code></p>'
				f"<h4>{esc(lens['name'])}</h4>"
				f'<p class="theory">{esc(lens["theory"])}</p>'
				f'<p><span class="label">In a run</span>{esc(lens["asks"])}</p>'
				f'<p><span class="label">Generates</span>{esc(lens["yields"])}</p>'
				f"</article>"
			)
		cards_html = "\n".join(cards)
		blocks.append(
			f'<section class="group" id="group-{esc(group_id)}">'
			f"<h3>{esc(title)}</h3><p class=\"group-intro\">{esc(intro)}</p>"
			f'<div class="lenses">{cards_html}</div></section>'
		)
	return "\n".join(blocks)


def intake_html() -> str:
	items = "".join(
		f'<li><h3>{esc(title)}</h3><p>{esc(body)}</p></li>' for title, body in content.INTAKE)
	return f'<ol class="steps">{items}</ol>'


def phases_html() -> str:
	cards = []
	for phase in content.PHASES:
		cards.append(
			f'<article class="phase"><p class="phase-num">Phase {esc(phase["num"])}</p>'
			f'<h3>{esc(phase["name"])}</h3>'
			f'<p><span class="label">Writes</span>{esc(phase["writes"])}</p>'
			f'<p><span class="label">Why it exists</span>{esc(phase["why"])}</p>'
			f'<p class="gate"><span class="label">Gate</span><code>{esc(phase["gate"])}</code></p>'
			f"</article>")
	return f'<div class="phases">{"".join(cards)}</div>'


def plan_sections_html() -> str:
	rows = "".join(f"<tr><th scope=\"row\"><code>{esc(name)}</code></th><td>{esc(requirement)}</td></tr>"
		for name, requirement in content.PLAN_SECTIONS)
	return f'<tbody>{rows}</tbody>'


def rationalization_html() -> str:
	items = "".join(f"<li><h3>{esc(name)}</h3><p>{esc(body)}</p></li>"
		for name, body in content.RATIONALIZATION)
	return f'<ol class="steps">{items}</ol>'


def exec_steps_html() -> str:
	items = "".join(f"<li><h3>{esc(name)}</h3><p>{esc(body)}</p></li>" for name, body in content.EXEC_STEPS)
	return f'<ol class="steps">{items}</ol>'


def resolutions_html() -> str:
	rows = "".join(f"<dt>{esc(name)}</dt><dd>{esc(body)}</dd>" for name, body in content.EXEC_RESOLUTIONS)
	return f'<dl class="pool">{rows}</dl>'


def gates_html() -> str:
	rows = "".join(f'<tr><th scope="row"><code>{esc(name)}</code></th><td>{esc(checks)}</td></tr>'
		for name, checks in content.GATES)
	return f"<tbody>{rows}</tbody>"


def records_html() -> str:
	rows = "".join(f"<dt>{esc(name)}</dt><dd>{esc(body)}</dd>" for name, body in content.RECORDS)
	return f'<dl class="pool">{rows}</dl>'


def cross_lanes_html() -> str:
	rows = "".join(f'<tr><th scope="row"><span class="num">{number}</span><code>{esc(name)}</code></th>'
		f"<td>{esc(question)}</td></tr>" for number, name, question in content.CROSS_LANES)
	return f"<tbody>{rows}</tbody>"


def axes_html() -> str:
	rows = "".join(f'<dt>{esc(axis)}</dt><dd><code>{esc(values)}</code>. {esc(meaning)}</dd>'
		for axis, values, meaning in content.AXES)
	return f'<dl class="pool">{rows}</dl>'


def statuses_html() -> str:
	rows = "".join(f"<dt>{esc(name)}</dt><dd>{esc(meaning)}</dd>" for name, meaning in content.STATUSES)
	return f'<dl class="pool">{rows}</dl>'


def modes_html() -> str:
	rows = "".join(f"<tr><th scope=\"row\">{esc(item)}</th><td>{esc(normal)}</td><td>{esc(deep)}</td></tr>"
		for item, normal, deep in content.MODES)
	return f"<tbody>{rows}</tbody>"


def autonomy_html() -> str:
	rows = "".join(f"<dt>{esc(name)}</dt><dd>{esc(body)}</dd>" for name, body in content.AUTONOMY)
	return f'<dl class="pool">{rows}</dl>'


def failure_modes_html() -> str:
	rows = "".join(f'<tr><th scope="row">{esc(symptom)}</th><td>{esc(means)}</td><td>{esc(action)}</td></tr>'
		for symptom, means, action in content.FAILURE_MODES)
	return f"<tbody>{rows}</tbody>"


def glossary_html() -> str:
	rows = "".join(f"<dt>{esc(term)}</dt><dd>{esc(meaning)}</dd>" for term, meaning in content.GLOSSARY)
	return f'<dl class="pool">{rows}</dl>'


def candidate_html() -> str:
	row = content.WORKED["candidate"]
	cells = "".join(f"<td>{esc(cell)}</td>" for cell in row)
	return (f'<div class="tablewrap"><table><thead><tr>'
		f'<th scope="col">Candidate</th><th scope="col">Pain</th><th scope="col">Lenses</th>'
		f'<th scope="col">Evidence</th><th scope="col">Kano</th><th scope="col">Verdict</th>'
		f'<th scope="col">Must-be-true</th><th scope="col">First test</th><th scope="col">Risk</th>'
		f"</tr></thead><tbody><tr>{cells}</tr></tbody></table></div>")


def models_html() -> str:
	rows = "".join(f'<tr><th scope="row">{esc(name)}</th><td>{esc(holds)}</td>'
		f'<td><code>{esc(gate)}</code></td><td>{esc(why)}</td></tr>'
		for name, holds, gate, why in content.MODELS)
	return f"<tbody>{rows}</tbody>"


def jump_html() -> str:
	links = [f'<a href="#group-{esc(gid)}">{esc(title.split(":")[0])}'
		f' <span class="count">{len(ids)}</span></a>' for gid, title, _, ids in content.GROUPS]
	return "\n".join(links)


def render() -> str:
	errors = coverage_errors()
	if errors:
		raise SystemExit("site: " + "; ".join(errors))
	template = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
	return (template
		.replace("@@TITLE@@", esc(content.SITE["title"]))
		.replace("@@DESCRIPTION@@", html.escape(content.SITE["description"]))
		.replace("@@VERSION@@", esc(version()))
		.replace("@@LOOP@@", loop_html())
		.replace("@@STAGES@@", stages_html())
		.replace("@@GROUPS@@", groups_html())
		.replace("@@JUMP@@", jump_html())
		.replace("@@INTAKE@@", intake_html())
		.replace("@@PHASES@@", phases_html())
		.replace("@@PLAN_SECTIONS@@", plan_sections_html())
		.replace("@@RATIONALIZATION@@", rationalization_html())
		.replace("@@EXEC_STEPS@@", exec_steps_html())
		.replace("@@RESOLUTIONS@@", resolutions_html())
		.replace("@@GATES@@", gates_html())
		.replace("@@RECORDS@@", records_html())
		.replace("@@DG_RUN@@", diagrams.run_layers())
		.replace("@@DG_RESEARCH@@", diagrams.research_stages())
		.replace("@@DG_PIPELINE@@", diagrams.innovation_pipeline())
		.replace("@@DG_ITEM@@", diagrams.execution_item())
		.replace("@@LENS_COUNT@@", str(len(GENERATOR_LENSES)))
		.replace("@@STAGE_COUNT@@", str(len(content.STAGES)))
		.replace("@@GROUP_COUNT@@", str(len(content.GROUPS)))
		.replace("@@GATE_COUNT@@", str(len(content.GATES)))
		.replace("@@MODELS@@", models_html())
		.replace("@@CROSS_LANES@@", cross_lanes_html())
		.replace("@@AXES@@", axes_html())
		.replace("@@STATUSES@@", statuses_html())
		.replace("@@MODES@@", modes_html())
		.replace("@@AUTONOMY@@", autonomy_html())
		.replace("@@FAILURE_MODES@@", failure_modes_html())
		.replace("@@GLOSSARY@@", glossary_html())
		.replace("@@WORK_QUESTION@@", esc(content.WORKED["question"]))
		.replace("@@WORK_FIRST@@", esc(content.WORKED["first_wording"]))
		.replace("@@WORK_CHANGED@@", esc(content.WORKED["changed"]))
		.replace("@@WORK_FINDING@@", esc(content.WORKED["finding"]))
		.replace("@@WORK_CANDIDATE@@", candidate_html())
		.replace("@@WORK_ITEM@@", esc(content.WORKED["item"])))


def main(argv: list[str]) -> int:
	page = render()
	if "--check" in argv:
		current = OUT.read_text(encoding="utf-8") if OUT.is_file() else ""
		if current != page:
			print(f"site: {OUT.relative_to(ROOT)} is stale; run python3 site/build.py", file=sys.stderr)
			return 1
		print(f"site: {OUT.relative_to(ROOT)} is current")
		return 0
	OUT.parent.mkdir(parents=True, exist_ok=True)
	OUT.write_text(page, encoding="utf-8")
	# Pages runs Jekyll by default, and its build fails on files in this tree; the marker
	# makes Pages serve docs/ as plain files. See docs/index.html for the page itself.
	(OUT.parent / ".nojekyll").write_text("", encoding="utf-8")
	print(f"site: wrote {OUT.relative_to(ROOT)} ({len(page.encode('utf-8'))} bytes, "
		f"{len(GENERATOR_LENSES)} lenses, {len(content.STAGES)} stages)")
	return 0


if __name__ == "__main__":
	raise SystemExit(main(sys.argv[1:]))
