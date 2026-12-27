"""The lengths gate: minimum sizes for documents that must not be stubs."""

from __future__ import annotations

import glob
import os
import re

from pfct_gates.core import Report, load_map, text


# (glob relative to repo root, label). A markdown artifact must state its content under headings,
# and every heading must carry content; a YAML artifact must not be empty. Per-section substance is
# checked where each section is defined (core.substance); this gate catches stubs, not thin prose.
ARTIFACTS = (
	("docs/pfct/intake.yaml", "intake"),
	("docs/pfct/00-inventory.md", "inventory"),
	("docs/pfct/00-inventory.yaml", "inventory data"),
	("docs/pfct/00-users.yaml", "users, jobs, pains"),
	("docs/pfct/01-controls.md", "controls"),
	("docs/pfct/01-controls.yaml", "controls data"),
	("docs/pfct/02-prod-evidence.md", "production evidence"),
	("docs/pfct/evidence/*.yaml", "evidence session"),
	("docs/pfct/03-lanes.md", "lane plan"),
	("docs/pfct/03-lanes.yaml", "lane plan data"),
	("docs/pfct/1[0-9]-*.md", "cross-cutting lane"),
	("docs/pfct/[2-5][0-9]-*.md", "domain lane"),
	("docs/pfct/90-architecture.md", "architecture"),
	("docs/pfct/90-services.yaml", "services"),
	("docs/pfct/90-dedup.yaml", "dedup"),
	("docs/pfct/91-workstreams.md", "workstreams"),
	("docs/pfct/99-roadmap.md", "roadmap"),
	("docs/pfct/README.md", "index"),
	("docs/pfct/99-completion-report.yaml", "completion report"),
	("docs/pfct/findings.yaml", "findings ledger"),
	("docs/pfct/capability-taxonomy.yaml", "taxonomy"),
	("docs/pfct/capability-model.yaml", "capability model"),
	("docs/pfct/benchmarks.yaml", "benchmarks"),
	("docs/pfct/quality.yaml", "quality positions"),
	("docs/pfct/governance.yaml", "governance"),
	("docs/pfct/reviews.yaml", "reviews"),
	("docs/pfct/git.yaml", "commit ledger"),
	("docs/research/findings.yaml", "research findings"),
	("docs/research/sources.yaml", "source registry"),
		("docs/research/*/README.md", "research note"),
	("docs/research/*/SYNTHESIS.md", "synthesis document"),
	("docs/plans/pfct/plan.yaml", "plan"),
	("docs/plans/pfct/items/*.md", "plan item"),
	("docs/plans/pfct/W-*.md", "workstream"),
	("docs/plans/pfct/milestones.md", "milestones"),
	("docs/plans/pfct/execution/todo.yaml", "execution todo"),
	("docs/plans/pfct/execution/report.md", "execution report"),
)


SECTION_FLOOR = 40
RESEARCH_TOPIC = re.compile(r"docs/research/([^/]+)/")

# Completed-topic README floors (non-space chars, comments stripped). A topic
# claims completion by having SYNTHESIS.md, a notes/ folder with files, or
# fragments/; its README's completion sections must then carry the executed
# audit trail, not the pre-search plan. Floors sit below the smallest
# legitimate topic in the kit corpus and above plan-only placeholder text
# (measured 2026-12-16: karibu-platform-completion plan README vs kit topics).
TOPIC_SECTION_FLOORS = {
	"Sources": 300,
	"Decisions": 200,
	"Rejected options": 200,
	"Negative results": 120,
	"Citation discharge": 250,
	"Depth review": 200,
	"Search lanes": 80,
}
PLACEHOLDER_PHRASES = (
	"populated after execution",
	"filled after synthesis",
	"will be populated",
	"summarised here after execution",
	"summarized here after execution",
	"to be filled after",
	"filled in after execution",
)


def _topic_completed(r: Report, readme_path: str) -> bool:
	topic_dir = os.path.dirname(readme_path)
	if os.path.isfile(os.path.join(topic_dir, "SYNTHESIS.md")):
		return True
	for sub in ("notes", "fragments"):
		extra = os.path.join(topic_dir, sub)
		if os.path.isdir(extra) and any(os.path.isfile(os.path.join(extra, f)) for f in os.listdir(extra)):
			return True
	return False


def _legacy_topics(r: Report) -> set[str]:
	"""Topics the research scope lists as legacy: reported elsewhere, not held to the rules here."""
	path = os.path.join(r.root, "docs", "pfct", "research-scope.yaml")
	if not os.path.isfile(path):
		return set()
	scope = load_map(r, path, "length")
	return {str(x.get("topic")) for x in scope.get("legacy") or [] if isinstance(x, dict)}


def _sections(body: str) -> list[tuple[str, str]]:
	"""(heading, content) for each ## section, in order."""
	out: list[tuple[str, str]] = []
	for chunk in re.split(r"^## ", body, flags=re.M)[1:]:
		head, _, content = chunk.partition("\n")
		out.append((head.strip(), content))
	return out


def _check_file(r: Report, path: str, label: str, page: bool = False, topic_completed: bool = False) -> None:
	rel = os.path.relpath(path, r.root)
	body = text(path)
	if path.endswith(".md") and not page:
		secs = _sections(body)
		r.ok(bool(secs), "length", f"{rel}: no ## sections; a {label} states its content under headings")
		for head, content in secs:
			size = len(re.sub(r"\s", "", re.sub(r"<!--.*?-->", "", content, flags=re.S)))
			r.ok(size >= SECTION_FLOOR, "length",
				f"{rel}: section {head!r} has {size} non-space chars; a section needs at least {SECTION_FLOOR}")
			if topic_completed and head in TOPIC_SECTION_FLOORS:
				floor = TOPIC_SECTION_FLOORS[head]
				r.ok(size >= floor, "length",
					f"{rel}: completed-topic section {head!r} has {size} non-space chars; "
					f"the audit trail needs at least {floor} (DEEP-RESEARCH.md section 8 completion contract)")
		if topic_completed:
			lowered = body.lower()
			for phrase in PLACEHOLDER_PHRASES:
				r.ok(phrase not in lowered, "length",
					f"{rel}: contains plan placeholder {phrase!r}; a completed topic's README records "
					"what was executed, not what will be populated after execution")
	else:
		r.ok(bool(body.strip()), "length", f"{rel}: empty; a {label} must carry content")


def check_lengths(r: Report) -> None:
	legacy = _legacy_topics(r)
	for pattern, label in ARTIFACTS:
		for path in sorted(glob.glob(os.path.join(r.root, pattern))):
			topic = RESEARCH_TOPIC.search(os.path.relpath(path, r.root))
			if topic and topic.group(1) in legacy:
				continue
			is_topic_readme = bool(topic) and os.path.basename(path) == "README.md"
			_check_file(r, path, label,
				topic_completed=is_topic_readme and _topic_completed(r, path))
	# A stored page is a full copy, named by the source's `markdown` field. Extracts share the
	# md/ folder with them but are quote files, so they are not held to the page rule.
	sources_path = os.path.join(r.root, "docs", "research", "sources.yaml")
	if os.path.isfile(sources_path):
		for src in load_map(r, sources_path, "length").get("sources") or []:
			if not isinstance(src, dict):
				continue
			md = str(src.get("markdown") or "")
			if md and os.path.isfile(os.path.join(r.root, md)):
				_check_file(r, os.path.join(r.root, md), "stored page", page=True)
