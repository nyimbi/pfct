"""The lengths gate: minimum sizes for documents that must not be stubs."""

from __future__ import annotations

import glob
import os
import re

from pfct_gates.core import load_yaml, text


# (glob relative to repo root, non-whitespace chars, label)
MINIMUMS = (
	("docs/pfct/intake.yaml", 1200, "intake"),
	("docs/pfct/00-inventory.md", 2000, "inventory"),
	("docs/pfct/00-inventory.yaml", 400, "inventory data"),
	("docs/pfct/00-users.yaml", 400, "users, jobs, pains"),
	("docs/pfct/01-controls.md", 1500, "controls"),
	("docs/pfct/01-controls.yaml", 300, "controls data"),
	("docs/pfct/02-prod-evidence.md", 2000, "production evidence"),
	("docs/pfct/evidence/*.yaml", 500, "evidence session"),
	("docs/pfct/03-lanes.md", 1500, "lane plan"),
	("docs/pfct/03-lanes.yaml", 300, "lane plan data"),
	("docs/pfct/1[0-9]-*.md", 2500, "cross-cutting lane"),
	("docs/pfct/[2-5][0-9]-*.md", 6000, "domain lane"),
	("docs/pfct/90-architecture.md", 3000, "architecture"),
	("docs/pfct/90-services.yaml", 400, "services"),
	("docs/pfct/90-dedup.yaml", 300, "dedup"),
	("docs/pfct/91-workstreams.md", 1000, "workstreams"),
	("docs/pfct/99-roadmap.md", 2000, "roadmap"),
	("docs/pfct/README.md", 1500, "index"),
	("docs/pfct/99-completion-report.yaml", 400, "completion report"),
	("docs/pfct/findings.yaml", 1500, "findings ledger"),
	("docs/pfct/capability-taxonomy.yaml", 300, "taxonomy"),
	("docs/pfct/capability-model.yaml", 2000, "capability model"),
	("docs/pfct/benchmarks.yaml", 400, "benchmarks"),
	("docs/pfct/quality.yaml", 400, "quality positions"),
	("docs/pfct/governance.yaml", 300, "governance"),
	("docs/pfct/reviews.yaml", 600, "reviews"),
	("docs/pfct/git.yaml", 300, "commit ledger"),
	("docs/research/findings.yaml", 1500, "research findings"),
	("docs/research/sources.yaml", 400, "source registry"),
	("docs/research/sources/*.md", 800, "source extract"),
	("docs/research/*/README.md", 2000, "research note"),
	("docs/research/*/SYNTHESIS.md", 3000, "synthesis document"),
	("docs/plans/pfct/plan.yaml", 800, "plan"),
	("docs/plans/pfct/items/*.md", 3000, "plan item"),
	("docs/plans/pfct/W-*.md", 600, "workstream"),
	("docs/plans/pfct/milestones.md", 400, "milestones"),
	("docs/plans/pfct/execution/todo.yaml", 300, "execution todo"),
	("docs/plans/pfct/execution/report.md", 600, "execution report"),
)


STORED_PAGE_FLOOR = 1000
RESEARCH_TOPIC = re.compile(r"docs/research/([^/]+)/")


def _legacy_topics(r):
	"""Topics the research scope lists as legacy: reported elsewhere, not held to the floors here."""
	path = os.path.join(r.root, "docs", "pfct", "research-scope.yaml")
	if not os.path.isfile(path):
		return set()
	scope = load_yaml(r, path, "length") or {}
	return {str(x.get("topic")) for x in scope.get("legacy") or [] if isinstance(x, dict)}


def _measure(r, path, floor, label):
	body = text(path)
	size = len(re.sub(r"\s", "", body))
	r.ok(size >= floor, "length",
		f"{os.path.relpath(path, r.root)}: {size} non-space chars, {label} floor is {floor}")


def check_lengths(r):
	legacy = _legacy_topics(r)
	for pattern, floor, label in MINIMUMS:
		for path in sorted(glob.glob(os.path.join(r.root, pattern))):
			topic = RESEARCH_TOPIC.search(os.path.relpath(path, r.root))
			if topic and topic.group(1) in legacy:
				continue
			_measure(r, path, floor, label)
	# A stored page is a full copy, named by the source's `markdown` field. Extracts share the
	# md/ folder with them but are quote files, so they are not held to the page floor.
	sources_path = os.path.join(r.root, "docs", "research", "sources.yaml")
	if os.path.isfile(sources_path):
		for src in (load_yaml(r, sources_path, "length") or {}).get("sources") or []:
			md = str(src.get("markdown") or "")
			if md and os.path.isfile(os.path.join(r.root, md)):
				_measure(r, os.path.join(r.root, md), STORED_PAGE_FLOOR, "stored page")
