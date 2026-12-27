"""The commits gate: checkpoint messages and the ledger."""

from __future__ import annotations

import os
import re
from typing import Any

from pfct_gates.core import P, Report, git_existing_shas, git_run, load_map


GIT_POINTS = re.compile(r"^pfct: (intake|phase-[0-7]|plan|rationalization)$")


GIT_ITEM = re.compile(r"^pfct\(P-\d+\): .+$")


GIT_REQUIRED = {"intake", "plan", "rationalization"} | {f"phase-{n}" for n in range(8)}



def _commit_messages(r: Report, legacy: list[dict[str, Any]], is_repo: bool) -> tuple[set[str], dict[str, tuple[str, str]]]:
	"""Batched sha resolution + messages for every ledger entry.

	One cat-file --batch-check and one git show for the whole ledger,
	instead of three subprocesses per entry (cat-file + log subject + log body).
	"""
	if not is_repo:
		return set(), {}
	all_shas = [str(e.get("sha") or "") for run in legacy for e in run.get("commits") or []
		if isinstance(e, dict)]
	existing = git_existing_shas(r.root, all_shas)
	commit_msgs: dict[str, tuple[str, str]] = {}
	if existing:
		proc = git_run(r.root, "show", "-s", "--format=%H%x00%s%x00%B%x1e", *sorted(existing))
		for record in proc.stdout.split("\x1e"):
			parts = record.strip("\n").split("\x00")
			if len(parts) == 3:
				commit_msgs[parts[0]] = (parts[1], parts[2])
	return existing, commit_msgs

def check_commits(r: Report) -> None:
	path = P(r.root, "git.yaml")
	if not r.ok(os.path.isfile(path), "commits", "missing docs/pfct/git.yaml"):
		return
	d = load_map(r, path, "commits") or {}
	runs = d.get("runs")
	legacy: list[dict[str, Any]]
	if runs:
		legacy = [{"run_id": x.get("run_id"), "branch": x.get("branch"),
			"commits": x.get("commits") or []} for x in runs if isinstance(x, dict)]
	else:
		legacy = [{"run_id": d.get("run_id"), "branch": d.get("branch"),
			"commits": d.get("commits") or []}]
	is_repo = os.path.isdir(os.path.join(r.root, ".git"))
	existing, commit_msgs = _commit_messages(r, legacy, is_repo)
	for run in legacy:
		rid = run.get("run_id")
		r.ok(str(run.get("branch") or "").startswith("pfct/"), "commits",
			f"run {rid}: branch {run.get('branch')!r} is not pfct/<run-id>")
		entries = run.get("commits") or []
		points = [e.get("point") for e in entries]
		missing = sorted(GIT_REQUIRED - set(points))
		if not missing:
			pass
		r.ok(not missing, "commits", f"run {rid}: no checkpoint commit for {missing}")
		dupes = sorted({p for p in points if points.count(p) > 1})
		r.ok(not dupes, "commits", f"run {rid}: duplicate checkpoints {dupes}")
		for e in entries:
			if not isinstance(e, dict):
				r.ok(False, "commits", "ledger entry is not a mapping")
				continue
			point, sha = e.get("point"), str(e.get("sha") or "")
			if not is_repo:
				continue
			if not r.ok(sha in existing, "commits", f"{point}: sha {sha!r} does not resolve"):
				continue
			msg, body = commit_msgs.get(sha, ("", ""))
			if str(point).startswith("item-"):
				r.ok(bool(GIT_ITEM.match(msg)), "commits",
					f"{point}: message {msg!r} is not 'pfct(<id>): <title>'")
			else:
				r.ok(bool(GIT_POINTS.match(msg)), "commits",
					f"{point}: message {msg!r} is not 'pfct: {point}'")
			low = body.lower()
			r.ok("co-authored-by" not in low and "generated with" not in low, "commits",
				f"{point}: commit carries an attribution footer")
		todo_path = os.path.join(r.root, "docs", "plans", "pfct", "execution", "todo.yaml")
		if os.path.isfile(todo_path):
			td = load_map(r, todo_path, "commits") or {}
			for it in td.get("items") or []:
				if it.get("status") == "done":
					r.ok(f"item-{it.get('id')}" in points, "commits",
						f"{it.get('id')} is done but has no item checkpoint")
