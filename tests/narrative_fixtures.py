"""Valid innovation pools and narratives for the tests and the simulated run."""

import os
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if KIT not in sys.path:
	sys.path.insert(0, KIT)

from pfct_gates.lanes import GENERATOR_LENSES, _lenses_in, innovation_pool  # noqa: E402
from pfct_gates.narratives import LENS_DIAGRAMS, SECTIONS  # noqa: E402

# One cell naming every lens, so each lens is credited with every candidate.
ALL_LENSES = ("contradiction, IFR, evolution trend, resources lens, JTBD, ERRC, Wardley, SIT, analogy, "
	"technology push, autopilot, inversion, lead users, non-consumption, morphological, "
	"business model, 10x, Kano, working backwards, quality attributes, six paths, "
	"constraints and waste, threat model, mechanism design, C-K theory, adoption, "
	"Su-Field, viable system, axiomatic design and DSM")


def _write(root: str, relpath: str, body: str) -> None:
	path = os.path.join(root, relpath)
	os.makedirs(os.path.dirname(path), exist_ok=True)
	with open(path, "w", encoding="utf-8") as fh:
		fh.write(body)


def write_narratives(root: str, slug: str, body: str) -> None:
	"""A valid narrative set for the lane body's candidate pool."""
	sec = body.split("### Innovation analysis", 1)[-1].split("\n### ", 1)[0].split("\n## ", 1)[0]
	pool = innovation_pool(sec) or []
	words = " ".join(["observed"] * 30)

	def doc(key: str, outcomes: str, extra: str = "") -> str:
		kinds, terms = LENS_DIAGRAMS[key]
		out = [f"# Narrative: {key}", "", "**Provenance:** recorded", ""]
		for name in SECTIONS:
			out += [f"## {name}", ""]
			if name == "Outcomes":
				out += [outcomes, ""]
			elif name == "Diagram":
				out += ["```mermaid", kinds[0] + " LR", "  " + " ".join(terms), "```", ""]
			else:
				out += [words, ""]
		return "\n".join(out) + extra

	base = f"docs/pfct/innovation/{slug}"
	for lid, _pat in GENERATOR_LENSES:
		rows = [r for r in pool if lid in _lenses_in(r["lenses"])]
		if rows:
			table = "| Candidate | Verdict |\n|---|---|\n" + "".join(
				f"| {r['candidate']} | {r['verdict']} |\n" for r in rows)
		else:
			table = "No candidate came from this lens because the lane has no case for it."
		_write(root, f"{base}/{lid}.md", doc(lid, table))
	verdicts = [r["verdict"].lower() for r in pool]
	rejected = sum(v.startswith(("rejected", "reject", "dropped", "cut")) for v in verdicts)
	assumed = sum(v.startswith("assum") for v in verdicts)
	counts = (f"**Pool:** {len(pool)} candidates, {len(pool) - rejected - assumed} kept, "
		f"{rejected} rejected, {assumed} assumptions")
	links = "\n\n" + "\n".join(f"- [{lid}]({lid}.md)" for lid, _pat in GENERATOR_LENSES) + "\n"
	_write(root, f"{base}/README.md", doc("README", counts, links))


def write_domain(root: str, domain: str, rows: int = 40, kept: int = 20) -> None:
	"""A domain's pool.md and narratives under docs/pfct/innovation/<domain>/."""
	lines = ["| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |",
		"|---|---|---|---|---|---|---|---|---|"]
	for n in range(rows):
		verdict = "kept" if n < kept else "rejected because nobody reported the pain"
		lines.append(f"| {domain} idea {n} | J-01 | {ALL_LENSES} | src-interviews | performance | {verdict} | users log in | a probe | unused |")
	body = "\n".join(lines) + "\n"
	_write(root, f"docs/pfct/innovation/{domain}/pool.md", body)
	write_narratives(root, domain, "### Innovation analysis\n" + body)


if __name__ == "__main__":
	for name in sys.argv[2:]:
		write_domain(sys.argv[1], name)
