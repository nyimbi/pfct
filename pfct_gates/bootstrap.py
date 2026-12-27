"""Bootstrap and fingerprint: preconditions, scaffold seeding, and the git baseline."""

from __future__ import annotations

from pfct_gates.core import require_yaml
import os
import shutil
import time
from typing import Any

from pfct_gates.core import P, dirty_fingerprint, git_run


def copy_missing(src: str, dst: str) -> None:
	for base, _dirs, files in os.walk(src):
		rel = os.path.relpath(base, src)
		target = dst if rel == "." else os.path.join(dst, rel)
		os.makedirs(target, exist_ok=True)
		for name in files:
			out = os.path.join(target, name)
			if not os.path.exists(out):
				shutil.copy2(os.path.join(base, name), out)


def ensure_git_identity(root: str) -> bool:
	"""Set a repo-local committer identity when none is configured.

	Checkpoint commits are part of the run; an unset identity is an
	environment precondition the agent can remediate locally (repo-local
	config only, never global) instead of asking a human mid-run.
	Returns True when a value was set.
	"""
	email = git_run(root, "config", "user.email").stdout.strip()
	name = git_run(root, "config", "user.name").stdout.strip()
	changed = False
	if not email:
		git_run(root, "config", "user.email", "pfct-agent@localhost")
		changed = True
	if not name:
		git_run(root, "config", "user.name", "pfct-agent")
		changed = True
	return changed


# ratchet: complexity debt, to be split into per-section helpers (see pfct_gates/DEBT.md)
def cmd_bootstrap(root: str, force: bool) -> int:  # noqa: C901, PLR0915
	"""Evaluate the preconditions, seed the tree, and record the git baseline."""
	_yaml = require_yaml()

	kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
	fatal = []
	notes = []

	if os.path.isfile(os.path.join(kit, "1.md")):
		fatal.append("stale kit: 1.md is still at the kit root; move it to archive/")
	if not os.path.isdir(os.path.join(root, ".git")):
		fatal.append("not a git working tree")
	for tool in ("git", "python3"):
		if not shutil.which(tool):
			fatal.append(f"missing required tool: {tool}")
	missing = [x for x in ("rg", "psql", "jq") if not shutil.which(x)]
	if missing:
		notes.append(f"degraded: missing {missing}")

	if os.path.isfile(P(root, "_complete")) and not force:
		fatal.append("prior PFCT complete; pass --force to overwrite")
	if fatal:
		for line in fatal:
			print(f"  x {line}")
		print("bootstrap: failed")
		return 2

	os.makedirs(os.path.join(root, "docs"), exist_ok=True)
	copy_missing(os.path.join(kit, "scaffold", "docs"), os.path.join(root, "docs"))

	# Shape contracts + editor association + pre-commit hook (prevention at
	# write time, not just gate time). All copy_missing: never overwrites.
	schema_dst = P(root, "schemas")
	os.makedirs(schema_dst, exist_ok=True)
	for schema_file in sorted(os.listdir(os.path.join(kit, "schemas"))):
		if schema_file.endswith(".schema.json"):
			out = os.path.join(schema_dst, schema_file)
			if not os.path.exists(out):
				shutil.copy2(os.path.join(kit, "schemas", schema_file), out)
	copy_missing(os.path.join(kit, "scaffold", "vscode"), os.path.join(root, ".vscode"))
	copy_missing(os.path.join(kit, "scaffold", "hooks"), os.path.join(root, ".githooks"))
	hook = os.path.join(root, ".githooks", "pre-commit")
	if os.path.isfile(hook):
		os.chmod(hook, 0o755)
		if not git_run(root, "config", "--get", "core.hooksPath").stdout.strip():
			git_run(root, "config", "core.hooksPath", ".githooks")
			notes.append("pre-commit hook installed (.githooks/pfct fast gates; PFCT_SKIP_HOOK=1 bypasses)")

	for marker in ("_incomplete",):
		path = P(root, marker)
		if os.path.isfile(path):
			os.remove(path)
			notes.append("removed stale _incomplete")

	if ensure_git_identity(root):
		notes.append("git identity was unset; set repo-local pfct-agent@localhost for checkpoint commits")
	fingerprint, paths = dirty_fingerprint(root)
	ipath = P(root, "intake.yaml")
	data: dict[str, Any] = {}
	if os.path.isfile(ipath):
		with open(ipath, encoding="utf-8") as fh:
			data = _yaml.safe_load(fh) or {}
	data["schema_version"] = data.get("schema_version", 1)
	data["git_baseline"] = fingerprint
	data["git_dirty"] = paths
	data.setdefault("provisional", True)
	with open(ipath, "w", encoding="utf-8") as fh:
		_yaml.safe_dump(data, fh, sort_keys=False)

	rid = time.strftime("%Y-%m-%dT%H-%M-%SZ", time.gmtime())
	branch = git_run(root, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
	gpath = P(root, "git.yaml")
	led: dict[str, Any] = {}
	if os.path.isfile(gpath):
		with open(gpath, encoding="utf-8") as fh:
			led = _yaml.safe_load(fh) or {}
	if "runs" not in led:
		old = {"run_id": led.get("run_id"), "branch": led.get("branch"),
			"commits": led.get("commits") or []} if led else None
		led = {"schema_version": 1, "runs": [old] if old and old.get("run_id") else []}
	if branch.startswith("pfct/") and not any(r.get("branch") == branch for r in led["runs"]):
		base = rid
		n = 1
		while any(r.get("run_id") == rid for r in led["runs"]):
			n += 1
			rid = f"{base}-{n}"
		led["runs"].append({"run_id": rid, "branch": branch, "commits": []})
		with open(gpath, "w", encoding="utf-8") as fh:
			_yaml.safe_dump(led, fh, sort_keys=False)
		notes.append(f"ledger run {rid} opened on {branch}")

	if os.path.isfile(P(root, "_resumable")):
		notes.append("_resumable present: resume at the first phase without a marker")

	print("preconditions")
	print("  1 git tree        ok")
	print(f"  2 fingerprint     {fingerprint[:12]} ({len(paths)} dirty paths recorded)")
	print(f"  3 tools           ok{' ; ' + '; '.join(notes) if notes else ''}")
	print("  4 prior state     ok")
	print("bootstrap: ok")
	print("  next: complete docs/pfct/intake.yaml, then run `intake`")
	return 0
