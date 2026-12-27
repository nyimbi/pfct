"""A valid domain report and its reader review, for tests."""

import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pfct_gates.report import REPORT_HEADINGS

URL = "https://example.org/a"
SOURCES = [{"id": "src-a", "url": URL}]

FILLER = "The reader learns what this part of the domain is, with a number, a date and a case. " * 16


def report_body(drop: str | None = None, cite: str = f"[a study]({URL})",
		glossary: bool = True, diagram: bool = True, filler: str = FILLER) -> str:
	parts = ["# Domain report\n"]
	for heading in REPORT_HEADINGS:
		if heading == drop:
			continue
		body = f"{filler} {cite}\n"
		if heading == "## Vocabulary" and glossary:
			body += "\n| Term | Meaning |\n|---|---|\n" + "".join(f"| t{i} | a meaning |\n" for i in range(5))
		if heading == "## How it works" and diagram:
			body += "\n```mermaid\nflowchart LR\n  a --> b\n```\n"
		parts.append(f"{heading}\n\n{body}")
	return "\n".join(parts)


def write_report(root: str, rel_dir: str, body: str | None = None,
		verdict: str = "understandable", sha: str | None = None, review: bool = True) -> None:
	folder = os.path.join(root, rel_dir)
	os.makedirs(folder, exist_ok=True)
	body = report_body() if body is None else body
	with open(os.path.join(folder, "REPORT.md"), "w", encoding="utf-8") as fh:
		fh.write(body)
	if not review:
		return
	sha = sha or hashlib.sha256(body.encode()).hexdigest()
	said = "I can explain who does what, why it is hard and what it costs, from the report alone. " * 3
	with open(os.path.join(folder, "REPORT-REVIEW.md"), "w", encoding="utf-8") as fh:
		fh.write(f"# Reader review\n\nReport sha256: {sha}\nVerdict: {verdict}\n\n"
			f"## What I can now explain\n\n{said}\n\n## What I could not understand or answer\n\n{said}\n")


if __name__ == "__main__":
	write_report(sys.argv[1], "docs/research")
	with open(os.path.join(sys.argv[1], "docs", "research", "sources.yaml"), "w", encoding="utf-8") as fh:
		fh.write(f"sources:\n  - {{id: src-a, url: '{URL}'}}\n")
