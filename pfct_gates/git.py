"""The commits gate: checkpoint messages and the ledger."""

from __future__ import annotations

import os
import re

from pfct_gates.core import P, git_run, load_yaml


GIT_POINTS = re.compile(r"^pfct: (intake|phase-[0-7]|plan|rationalization)$")


GIT_ITEM = re.compile(r"^pfct\(P-\d+\): .+$")


GIT_REQUIRED = {"intake", "plan", "rationalization"} | {f"phase-{n}" for n in range(8)}


def check_commits(r):
	path = P(r.root, "git.yaml")
	if not r.ok(os.path.isfile(path), "commits", "missing docs/pfct/git.yaml"):
		return
	d = load_yaml(r, path, "commits") or {}
	runs = d.get("runs")
	if runs:
		legacy = [{"run_id": x.get("run_id"), "branch": x.get("branch"),
			"commits": x.get("commits") or []} for x in runs]
	else:
		legacy = [{"run_id": d.get("run_id"), "branch": d.get("branch"),
			"commits": d.get("commits") or []}]
	is_repo = os.path.isdir(os.path.join(r.root, ".git"))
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
			point, sha = e.get("point"), str(e.get("sha") or "")
			if not is_repo:
				continue
			if not r.ok(git_run(r.root, "cat-file", "-e", f"{sha}^{{commit}}").returncode == 0,
					"commits", f"{point}: sha {sha!r} does not resolve"):
				continue
			msg = git_run(r.root, "log", "-1", "--format=%s", sha).stdout.strip()
			body = git_run(r.root, "log", "-1", "--format=%B", sha).stdout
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
			td = load_yaml(r, todo_path, "commits") or {}
			for it in td.get("items") or []:
				if it.get("status") == "done":
					r.ok(f"item-{it.get('id')}" in points, "commits",
						f"{it.get('id')} is done but has no item checkpoint")
