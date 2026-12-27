"""The domain report a research owner reads (prompts/report.md).

Facts only: the report and a reader's review exist, the sections carry text,
every web link is an archived source, and the review was written about these
bytes. Whether the report teaches the domain is the reader's judgement.
"""

from __future__ import annotations

import glob
import hashlib
import os
import re
from typing import Any

from pfct_gates.core import Report, load_map, section_of, substance, text

REPORT_HEADINGS = (
	"## In short",
	"## The domain and why it matters",
	"## Vocabulary",
	"## How it works",
	"## How it got here",
	"## Who is who",
	"## The state of the art",
	"## What the numbers say",
	"## Disputes and unknowns",
	"## What to do",
	"## Further reading",
)
SECTION_FLOOR = 400
# Editorial choice: below this it is a summary, whatever its headings say.
REPORT_FLOOR = 10_000
REVIEW_HEADINGS = ("## What I can now explain", "## What I could not understand or answer")
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")


def check_report(r: Report, rel_dir: str, sources: list[Any]) -> None:
	"""Check `rel_dir`/REPORT.md and its REPORT-REVIEW.md against the source registry."""
	rel = f"{rel_dir}/REPORT.md"
	path = os.path.join(r.root, rel)
	if not r.ok(os.path.isfile(path), "report",
			f"missing {rel}: research ends in a report its owner can learn the domain from (prompts/report.md)"):
		return
	body = text(path)
	for heading in REPORT_HEADINGS:
		substance(r, body, rel, heading, SECTION_FLOOR, "report")
	size = len(re.sub(r"\s", "", body))
	r.ok(size >= REPORT_FLOOR, "report", f"{rel} is too short to teach a domain: {size} characters, floor {REPORT_FLOOR}")
	r.ok(bool(re.search(r"(?m)^\|[ :|-]*---", section_of(body, "## Vocabulary") or "")), "report",
		f"{rel}: Vocabulary needs a glossary table")
	r.ok("```mermaid" in (section_of(body, "## How it works") or ""), "report",
		f"{rel}: How it works needs a mermaid diagram")
	_citations(r, rel, body, sources)
	_review(r, rel_dir, path)


def _citations(r: Report, rel: str, body: str, sources: list[Any]) -> None:
	known = {str(s.get("url")) for s in sources if isinstance(s, dict)}
	links = LINK.findall(body)
	r.ok(bool(links), "report", f"{rel} cites no source")
	for url in sorted(set(links) - known):
		r.ok(False, "report", f"{rel} links {url}, which is not an archived source in docs/research/sources.yaml")


def _review(r: Report, rel_dir: str, report_path: str) -> None:
	rel = f"{rel_dir}/REPORT-REVIEW.md"
	path = os.path.join(r.root, rel)
	if not r.ok(os.path.isfile(path), "report",
			f"missing {rel}: a reader who has only the report must judge it (prompts/report.md)"):
		return
	body = text(path)
	for heading in REVIEW_HEADINGS:
		substance(r, body, rel, heading, 100, "report")
	r.ok(bool(re.search(r"(?m)^Verdict: understandable\s*$", body)), "report",
		f"{rel}: the reader's verdict is not 'understandable'; repair the report and review it again")
	with open(report_path, "rb") as fh:
		digest = hashlib.sha256(fh.read()).hexdigest()
	r.ok(f"Report sha256: {digest}" in body, "report",
		f"{rel}: REPORT.md changed since it was reviewed (its sha256 is {digest})")


def registry(r: Report) -> list[Any]:
	path = os.path.join(r.root, "docs", "research", "sources.yaml")
	if not os.path.isfile(path):
		return []
	return load_map(r, path, "report").get("sources") or []


def check_topic_reports(r: Report) -> None:
	"""Outside a PFCT run each topic is its own domain and owes its own report."""
	if os.path.isfile(os.path.join(r.root, "docs", "pfct", "target.yaml")):
		return
	exempt_path = os.path.join(r.root, "docs", "research", "report-exempt.yaml")
	exempt: set[str] = set()
	if os.path.isfile(exempt_path):
		exempt = {str(t) for t in load_map(r, exempt_path, "report").get("topics") or []}
	scope_path = os.path.join(r.root, "docs", "pfct", "research-scope.yaml")
	legacy: set[str] = set()
	if os.path.isfile(scope_path):
		legacy = {str(x.get("topic")) for x in load_map(r, scope_path, "report").get("legacy") or [] if isinstance(x, dict)}
	topics = sorted(os.path.basename(os.path.dirname(p))
		for p in glob.glob(os.path.join(r.root, "docs", "research", "*", "README.md")))
	skipped = sorted(exempt & set(topics))
	r.warn(not skipped, "report",
		f"{len(skipped)} topic(s) predate the report and have none (docs/research/report-exempt.yaml): {', '.join(skipped)}")
	sources = registry(r)
	for topic in topics:
		if topic not in exempt and topic not in legacy:
			check_report(r, f"docs/research/{topic}", sources)
