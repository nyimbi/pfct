"""Artifact shape contracts: the single source for what a well-formed
PFCT artifact looks like.

Each spec names a top-level mapping's required keys and, for list fields,
the keys every entry must carry. Gates stay tolerant readers (load_map);
these contracts power the explicit `pfct-check validate` command, the
exported JSON Schemas editors consume (schemas/*.schema.json, generated
from here — tests/test_schemas.py proves the committed files match), and
the hardening fuzz corpus. A spec failure is a recorded failure with the
artifact and field named, never an exception.
"""

from __future__ import annotations

import os
from typing import Any

from pfct_gates.core import Report

# spec name -> (required top-level keys, {list field: required entry keys})
SPECS: dict[str, tuple[tuple[str, ...], dict[str, tuple[str, ...]]]] = {
	"findings": (("findings",), {"findings": ("id", "severity", "verify_cmd", "status")}),
	"research-findings": (("findings",), {"findings": ("id", "statement", "sources", "status")}),
	"invariants": (("invariants",), {"invariants": ("id", "statement", "run", "severity")}),
	"sources": (("sources",), {"sources": ("id", "tier", "url", "fetched", "archive")}),
	"document-evaluations": (("documents",), {"documents": ("id", "path", "genre", "dimensions", "verdict")}),
	"capability-model": (("capabilities",), {"capabilities": ("id",)}),
	"reviews": (("reviews",), {"reviews": ("phase", "verdict")}),
	"target": (("product", "domains", "jobs"), {}),
	"intake": (("schema_version", "completed_at", "stack"), {}),
}

# basename -> spec, for files whose spec does not depend on location
BASENAME_SPECS: dict[str, str] = {
	"invariants.yaml": "invariants",
	"sources.yaml": "sources",
	"document-evaluations.yaml": "document-evaluations",
	"capability-model.yaml": "capability-model",
	"reviews.yaml": "reviews",
	"target.yaml": "target",
	"intake.yaml": "intake",
}


def spec_for_path(path: str) -> str | None:
	name = os.path.basename(path)
	if name == "findings.yaml":
		parent = os.path.basename(os.path.dirname(os.path.abspath(path)))
		grandparent = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(path))))
		if parent == "research" or grandparent == "research":
			return "research-findings"
		return "findings"
	return BASENAME_SPECS.get(name)


def validate_shape(r: Report, spec_name: str, data: Any, label: str) -> bool:
	"""Record one failure per shape violation; return True when conforming."""
	top_required, list_fields = SPECS[spec_name]
	if not isinstance(data, dict):
		r.ok(False, "validate",
			f"{label}: top level must be a mapping, got {type(data).__name__} (spec {spec_name})")
		return False
	ok = True
	for key in top_required:
		ok = r.ok(key in data, "validate",
			f"{label}: missing top-level key {key!r} (spec {spec_name})") and ok
	for field, entry_keys in list_fields.items():
		value = data.get(field)
		if value is None:
			continue
		if not isinstance(value, list):
			r.ok(False, "validate",
				f"{label}: {field} must be a list, got {type(value).__name__} (spec {spec_name})")
			ok = False
			continue
		for i, entry in enumerate(value):
			if not isinstance(entry, dict):
				r.ok(False, "validate",
					f"{label}: {field}[{i}] is not a mapping: {entry!r} (spec {spec_name})")
				ok = False
				continue
			missing = [k for k in entry_keys if k not in entry]
			if missing:
				r.ok(False, "validate",
					f"{label}: {field}[{i}] ({entry.get('id', '?')}) missing keys {missing} (spec {spec_name})")
				ok = False
	return ok


def json_schema(spec_name: str) -> dict[str, Any]:
	"""The JSON Schema (editor contract) generated from a spec."""
	top_required, list_fields = SPECS[spec_name]
	properties: dict[str, Any] = {}
	for key in top_required:
		properties[key] = {"type": "array"} if key in list_fields else {}
	for field, entry_keys in list_fields.items():
		properties[field] = {
			"type": "array",
			"items": {"type": "object", "required": list(entry_keys)},
		}
	return {
		"$schema": "https://json-schema.org/draft/2020-12/schema",
		"title": f"PFCT {spec_name}",
		"type": "object",
		"required": list(top_required),
		"properties": properties,
	}
