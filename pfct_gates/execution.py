"""The execution gate: todo items, exit evidence, and attempt records."""

from __future__ import annotations

import os
import re
from typing import Any

from pfct_gates.core import P, Report, declared_files, git_existing_shas, git_run, is_int, load_map, text
from pfct_gates.secrets import SECRET_ALLOW, SECRET_PATTERNS


EXEC_STATUS = ("pending", "in_progress", "done", "blocked", "skipped")


EXIT_TOKEN = re.compile(r"exit=\d{1,3}(?::|\s|$)")


def _exit_token_ok(value: Any) -> bool:
	return bool(value) and bool(EXIT_TOKEN.search(str(value)))


# ratchet: complexity debt, to be split into per-section helpers (see pfct_gates/DEBT.md)
def check_execution(r: Report) -> None:  # noqa: C901, PLR0915
	base = os.path.join(r.root, "docs", "plans", "pfct")
	tpath = os.path.join(base, "execution", "todo.yaml")
	if not r.ok(os.path.isfile(tpath), "execution",
			"missing docs/plans/pfct/execution/todo.yaml"):
		return
	d = load_map(r, tpath, "execution") or {}
	need = {"schema_version", "run_id", "branch", "items"}
	missing = need - set(d)
	r.ok(not missing, "execution", f"todo.yaml missing {sorted(missing)}")
	r.ok(str(d.get("branch") or "").startswith("pfct/"), "execution",
		f"branch {d.get('branch')!r} is not pfct/<run-id>")

	plan = load_map(r, os.path.join(base, "plan.yaml"), "execution") or {}
	pitems = plan.get("items") or []
	plan_ids: set[Any] = {i.get("id") for i in pitems if isinstance(i, dict)}
	todo: dict[Any, Any] = {i.get("id"): i for i in d.get("items") or [] if isinstance(i, dict)}
	r.ok(set(todo) == plan_ids, "execution",
		f"todo ids {sorted(set(todo) - plan_ids, key=str)} unknown; missing {sorted(plan_ids - set(todo), key=str)}")

	find = load_map(r, P(r.root, "findings.yaml"), "execution") or {}
	fstatus: dict[Any, Any] = {x.get("id"): x.get("status") for x in find.get("findings") or [] if isinstance(x, dict)}

	pending_items = [k for k, v in todo.items() if v.get("status") in ("pending", "in_progress")]
	r.warn(not pending_items, "execution",
		f"{len(pending_items)} item(s) not terminal ({pending_items[:4]}); "
		"a complete run ends with every item done, blocked, or skipped with a reason")
	running = [k for k, v in todo.items() if v.get("status") == "in_progress"]
	r.ok(len(running) <= 1, "execution", f"more than one item in progress: {running}")

	for pid, it in todo.items():
		status = it.get("status")
		r.ok(status in EXEC_STATUS, "execution", f"{pid}: status {status!r} invalid")
		attempts = it.get("attempts")
		r.ok(is_int(attempts) and attempts >= 0, "execution",
			f"{pid}: attempts {attempts!r} must be an integer >= 0; attempts are the resume record")
		if status in ("in_progress", "done", "blocked", "skipped"):
			r.ok(is_int(attempts) and attempts >= 1, "execution",
				f"{pid}: status {status!r} with attempts {attempts!r}; "
				"an item that started has at least one attempt")
		if status == "done":
			r.ok(bool(re.fullmatch(r"[0-9a-f]{7,40}", str(it.get("commit") or ""))), "execution",
				f"{pid}: done without a commit sha")
			r.ok(_exit_token_ok(it.get("exit_output")), "execution",
				f"{pid}: done without structured exit token (exit=N)")
			r.ok(bool(str(it.get("quality_output") or "").strip()), "execution/quality",
				f"{pid}: done without quality_output; record the repo lint and typecheck commands and their "
				"results, or that the repo defines none (EXECUTION.md, Quality gates per item)")
		if status in ("blocked", "skipped"):
			r.ok(bool(it.get("blocker")), "execution", f"{pid}: {status} without a blocker")

	done_ids = [pid for pid, it in todo.items() if it.get("status") == "done"]
	if done_ids:
		rp = os.path.join(base, "execution", "report.md")
		if r.ok(os.path.isfile(rp), "execution",
				"missing execution/report.md; execution is not validated without it"):
			rbody = text(rp)
			for pid in done_ids:
				r.ok(pid in rbody, "execution", f"report.md does not account for {pid}")
			r.ok(bool(re.search(r"(?i)recheck|regression|exit test|suite", rbody)), "execution",
				"report.md records no validation: no recheck, no regression comparison, no exit test")
			r.ok("slop" in rbody.lower(), "execution",
				"report.md has no slop audit; record the diff slop scan result per EXECUTION.md (AI slop)")
			r.ok("code review" in rbody.lower(), "execution",
				"report.md has no code review record; name the reviewer per item in the report, "
				"with a second-opinion pass for sensitive-path items where the harness allows one (EXECUTION.md)")
			r.ok(bool(re.search(r"reviewer:|second-opinion:|self:[A-Za-z0-9]", rbody, re.I)), "execution",
				"report.md code review names no reviewer; record `reviewer: self:<model>` or "
				"`reviewer: second-opinion:<id>` per item (EXECUTION.md)")

	if any(it.get("status") != "pending" for it in todo.values()):
		rp = os.path.join(base, "execution", "report.md")
		rbody = text(rp) if os.path.isfile(rp) else ""
		m = re.search(r"^Run status: (complete with degradation|complete|blocked)\s*$", rbody, re.M)
		r.ok(bool(m), "execution/run status",
			"report.md states no run status; write `Run status: complete`, `Run status: complete with "
			"degradation`, or `Run status: blocked`. The report is the only place a run can end blocked")
		if m:
			done = sum(1 for it in todo.values() if it.get("status") == "done")
			total = len(todo)
			if m.group(1) == "complete":
				r.ok(done == total, "execution/run status",
					f"run status is complete but {total - done} item(s) are not done")
			elif m.group(1) == "complete with degradation":
				r.ok(done >= 1, "execution/run status",
					"run status is complete with degradation but no item is done; that is a blocked run")
			else:
				r.ok(done == 0, "execution/run status",
					f"run status is blocked but {done} item(s) are done; a run is blocked only when no item can be completed")

	for it in pitems:
		if not isinstance(it, dict):
			continue
		if todo.get(it.get("id"), {}).get("status") != "done":
			continue
		for dep in it.get("depends_on") or []:
			ds = todo.get(dep, {}).get("status")
			r.ok(ds in ("done", "skipped"), "execution",
				f"{it.get('id')} is done while dependency {dep} is {ds}")

	is_repo = os.path.isdir(os.path.join(r.root, ".git"))
	# One batched sha resolution for every done item (was one cat-file per item).
	existing_shas = git_existing_shas(r.root, [it.get("commit") for it in todo.values()]) if is_repo else set()
	checked = set()
	for pid, it in todo.items():
		if it.get("status") != "done":
			continue
		item_file = os.path.join(base, "items", f"{pid}.md")
		allowed = declared_files(item_file) if os.path.isfile(item_file) else set()
		if not r.ok(bool(allowed), "execution",
				f"{pid}: cannot verify scope, no declared files in items/{pid}.md"):
			continue
		for item in pitems:
			if not isinstance(item, dict):
				continue
			if todo.get(item.get("id"), {}).get("status") != "done":
				continue
			for fid in item.get("findings") or []:
				if fid in checked:
					continue
				checked.add(fid)
				r.ok(fstatus.get(fid) == "fixed", "execution",
					f"{item.get('id')} is done but {fid} reads {fstatus.get(fid)!r}; "
					"update findings.yaml status and history")

		if not is_repo:
			continue
		sha = str(it.get("commit") or "")
		if not r.ok(sha in existing_shas, "execution", f"{pid}: commit {sha} does not exist"):
			continue
		diff_text = git_run(r.root, "show", "--format=", "--unified=0", sha).stdout
		# Changed files come from the diff headers (+++ b/<path>) already being
		# scanned for slop below: one git show per item, not two.
		changed = sorted({line[6:].strip() for line in diff_text.splitlines()
			if line.startswith("+++ b/")})
		extra = [p for p in changed if p not in allowed and not p.startswith("docs/plans/pfct/")]
		r.ok(not extra, "execution",
			f"{pid}: commit {sha} touched undeclared files {extra[:5]}")
		slop_hits = []
		secret_hits = []
		added_asserts = removed_asserts = 0
		cur_file = ""
		assert_pat = re.compile(r"\b(assert|expect|should)\b|def test_|^\s*(it|test)\(")
		for dline in diff_text.splitlines():
			if dline.startswith("+++ b/"):
				cur_file = dline[6:].strip()
			elif dline.startswith("+") and not dline.startswith("+++"):
				body = dline[1:]
				_test_file = bool(re.search(r"(^|/)(test|tests|spec|__tests__)/", cur_file) or re.search(r"(_test\.|test_.*\.|\.test\.|\.spec\.)", cur_file))
				_debug_call = bool(re.search(r"debugger;|console\.log\(|breakpoint\(\)|pdb\.set_trace", body))
				if re.search(r"\b(TODO|FIXME|XXX)\b", body) or (_debug_call and not _test_file):
					slop_hits.append(f"{cur_file}: {body.strip()[:60]}")
				for _pat, _label in SECRET_PATTERNS:
					_m = _pat.search(body)
					if _m and not any(_a in _m.group(0) for _a in SECRET_ALLOW):
						secret_hits.append(f"{cur_file}: {_label}")
				if _test_file and assert_pat.search(body):
					added_asserts += 1
			elif dline.startswith("-") and not dline.startswith("---"):
				body = dline[1:]
				if (re.search(r"(^|/)(test|tests|spec|__tests__)/", cur_file) or re.search(r"(_test\.|test_.*\.|\.test\.|\.spec\.)", cur_file)) and assert_pat.search(body):
					removed_asserts += 1
		r.ok(not secret_hits, "execution/quality",
			f"{pid}: credential-shaped string in added lines {secret_hits[:2]}; "
			"rotate it and remove it, secrets are never committed (EXECUTION.md)")
		r.ok(not slop_hits, "execution/slop",
			f"{pid}: AI-slop markers in added lines {slop_hits[:3]}; remove them, the item is not done")
		r.ok(added_asserts >= removed_asserts, "execution/slop",
			f"{pid}: test assertions removed ({removed_asserts}) exceed added ({added_asserts}); "
			"weakening a test to pass is fraud (EXECUTION.md)")
