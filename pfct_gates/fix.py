"""Artifact self-repair: fix bad shapes mechanically, then carry on.

A malformed artifact (scalar where a mapping belongs, a list where the
mapping should wrap it, entries missing keys) is shape damage, not a
verdict on the work. `pfct-check fix` repairs exactly the mechanical
layer — with the original bytes backed up beside the file and every
repair logged — and leaves all judgement content untouched for the run
to address as findings/plan items. Anything it cannot safely repair
(unparseable YAML with no list skeleton, missing semantic values) is
reported, never invented.
"""

from __future__ import annotations

import os
import shutil
import time
from typing import Any

from pfct_gates.core import require_yaml
from pfct_gates.schemas import SPECS, spec_for_path

FIXABLE = (
	"docs/pfct/findings.yaml",
	"docs/pfct/invariants.yaml",
	"docs/pfct/target.yaml",
	"docs/pfct/intake.yaml",
	"docs/pfct/capability-model.yaml",
	"docs/pfct/reviews.yaml",
	"docs/pfct/document-evaluations.yaml",
	"docs/research/sources.yaml",
	"docs/research/findings.yaml",
)


def _skeleton(spec_name: str) -> dict[str, Any]:
	top_required, list_fields = SPECS[spec_name]
	data: dict[str, Any] = {}
	for key in top_required:
		data[key] = [] if key in list_fields else {}
	return data


def _backup(path: str) -> str:
	n = 0
	while True:
		suffix = ".pfct-bak" if n == 0 else f".pfct-bak.{n}"
		candidate = path + suffix
		if not os.path.exists(candidate):
			shutil.copy2(path, candidate)
			return candidate
		n += 1



def _fix_list_fields(data: dict[str, Any], list_fields: dict[str, tuple[str, ...]], actions: list[str]) -> bool:
	"""Repair list fields in place; return True when anything changed."""
	changed = False
	for field, entry_keys in list_fields.items():
		value = data.get(field)
		if value is None:
			continue
		if not isinstance(value, list):
			data[field] = []
			actions.append(f"{field}: wrong type ({type(value).__name__}); reset to []")
			changed = True
			continue
		kept: list[Any] = []
		for i, entry in enumerate(value):
			if not isinstance(entry, dict):
				actions.append(f"{field}[{i}]: dropped non-mapping entry {entry!r}")
				changed = True
				continue
			missing = [k for k in entry_keys if k not in entry]
			if missing:
				for k in missing:
					entry[k] = None
				actions.append(f"{field}[{i}] ({entry.get('id', '?')}): filled missing keys {missing} with null")
				changed = True
			kept.append(entry)
		data[field] = kept
	return changed

def fix_file(path: str) -> tuple[list[str], str | None]:
	"""Repair one artifact in place where mechanically safe.

	Returns (actions, backup_path_or_None). Actions describe each change;
	an empty list means the file was already well-formed (or absent).
	"""
	if not os.path.isfile(path):
		return [], None
	spec_name = spec_for_path(path)
	if spec_name is None:
		return [f"no spec for {os.path.basename(path)}; left unchanged"], None
	top_required, list_fields = SPECS[spec_name]
	yaml = require_yaml()
	actions: list[str] = []
	unparseable = False
	data: Any = None
	try:
		with open(path, encoding="utf-8") as fh:
			data = yaml.safe_load(fh)
	except Exception:
		data = None
		unparseable = True
		actions.append("unparseable YAML; replaced with shape skeleton (original backed up)")
	changed = bool(actions)
	if data is None and not unparseable:
		data = dict[str, Any]()
		actions.append("empty document; filled with shape skeleton")
		changed = True
	if data is not None and not isinstance(data, dict):
		kind = type(data).__name__
		if isinstance(data, list) and len(list_fields) == 1 and top_required:
			field = top_required[0]
			data = dict[str, Any]({field: data})
			actions.append(f"top-level list wrapped as {{{field}: [...]}}")
		else:
			data = _skeleton(spec_name)
			actions.append(f"top level was {kind}; replaced with shape skeleton")
		changed = True
	elif data is None:
		data = _skeleton(spec_name)
		changed = True
	for key in top_required:
		if key not in data:
			data[key] = [] if key in list_fields else {}
			actions.append(f"added missing top-level key {key!r}")
			changed = True
	changed = _fix_list_fields(data, list_fields, actions) or changed
	if not changed:
		return [], None
	backup = _backup(path)
	tmp = path + ".pfct-tmp"
	with open(tmp, "w", encoding="utf-8") as fh:
		yaml.safe_dump(data, fh, sort_keys=False, allow_unicode=True)
	os.replace(tmp, path)
	return actions, backup


def fix_artifacts(root: str) -> list[str]:
	"""Repair every known artifact under root; append to fix-log.yaml.

	Returns a list of human-readable repair lines (empty when all clean).
	"""
	yaml = require_yaml()
	repairs: list[str] = []
	for rel in FIXABLE:
		path = os.path.join(root, rel)
		actions, backup = fix_file(path)
		for action in actions:
			line = f"{rel}: {action}" + (f" (backup: {os.path.basename(backup)})" if backup else "")
			repairs.append(line)
			print(f"  fix {line}")
	if repairs:
		log_path = os.path.join(root, "docs", "pfct", "fix-log.yaml")
		os.makedirs(os.path.dirname(log_path), exist_ok=True)
		log: dict[str, Any] = {}
		if os.path.isfile(log_path):
			with open(log_path, encoding="utf-8") as fh:
				loaded = yaml.safe_load(fh)
			if isinstance(loaded, dict):
				log = loaded
		entries = log.get("fixes")
		if not isinstance(entries, list):
			entries = list[Any]()
		entries.append({
			"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
			"repairs": repairs,
		})
		log["fixes"] = entries
		with open(log_path, "w", encoding="utf-8") as fh:
			yaml.safe_dump(log, fh, sort_keys=False, allow_unicode=True)
	return repairs
