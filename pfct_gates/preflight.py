"""Preflight: the artifacts a run needs before Phase 0, and the template for each one."""

import os

from pfct_gates.core import Report, load_map

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(KIT, "scaffold", "docs", "pfct", "_templates")


def required_artifacts(r: Report) -> list[tuple[str, str]]:
	"""(relative path, template path) for every artifact the run needs before Phase 0."""
	items = [
		("docs/pfct/intake.yaml", os.path.join(KIT, "schemas", "intake.example.yaml")),
		("docs/pfct/research-scope.yaml", os.path.join(TEMPLATES, "research-scope.yaml")),
		("docs/research/sources.yaml", os.path.join(TEMPLATES, "sources.yaml")),
		("docs/research/findings.yaml", os.path.join(TEMPLATES, "findings.yaml")),
	]
	scope_path = os.path.join(r.root, "docs", "pfct", "research-scope.yaml")
	if os.path.isfile(scope_path):
		scope = load_map(r, scope_path, "preflight") or {}
		for topic in scope.get("topics") or []:
			items.append((f"docs/research/{topic}/README.md", os.path.join(TEMPLATES, "landscape-note.md")))
			items.append((f"docs/research/{topic}/SYNTHESIS.md", os.path.join(TEMPLATES, "synthesis.md")))
	return items


def preflight(root: str) -> list[tuple[str, bool, str]]:
	"""Rows of (relative path, present, template path), in the order the run needs them."""
	r = Report(root)
	return [(rel, os.path.isfile(os.path.join(root, *rel.split("/"))), tpl)
		for rel, tpl in required_artifacts(r)]


def cmd_preflight(root: str) -> int:
	rows = preflight(root)
	for rel, present, tpl in rows:
		hint = "" if present else f"  <- copy {os.path.relpath(tpl, KIT)}"
		print(f"{'ok     ' if present else 'MISSING'} {rel}{hint}")
	missing = sum(1 for _, present, _ in rows if not present)
	print(f"{len(rows) - missing} of {len(rows)} artifact(s) present")
	return 0 if not missing else 1
