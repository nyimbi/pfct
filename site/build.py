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
		.replace("@@LENS_COUNT@@", str(len(GENERATOR_LENSES)))
		.replace("@@STAGE_COUNT@@", str(len(content.STAGES)))
		.replace("@@GROUP_COUNT@@", str(len(content.GROUPS))))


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
	print(f"site: wrote {OUT.relative_to(ROOT)} ({len(page.encode('utf-8'))} bytes, "
		f"{len(GENERATOR_LENSES)} lenses, {len(content.STAGES)} stages)")
	return 0


if __name__ == "__main__":
	raise SystemExit(main(sys.argv[1:]))
