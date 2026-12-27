"""score: is the product done?

Facts are executed: every user job has a passing end-to-end check, and every
check passes. Quality is judged: the latest independent review prefers ours to
each benchmark, in use and (with a UI) in look, judges the architecture sound,
gives its reasons, and found nothing new. This gate checks that those
judgements exist and are favourable, never the form of the work. A product
sold through a landing page also needs the reviewer to prefer our page.
Before any of that counts, a separate reviewer must have judged the target
itself sound: that its jobs, benchmarks and pain follow from the evidence,
and that the plan to build it would work, safely, in a sensible order.
Every domain also keeps its candidate pool and a narrative of how each
innovation lens was applied: facts about the record, not a grade of it.
"""

from __future__ import annotations

import os
import re
import subprocess
from typing import Any, TypeGuard

from pfct_gates.core import P, Report, require_yaml, load_map, text
from pfct_gates.document import _census_ids, check_document
from pfct_gates.lanes import check_pool
from pfct_gates.probe import check_probe
from pfct_gates.report import check_report, registry

JOB_FIELDS = ("id", "who", "job", "trigger", "done", "edge")
JOB_KINDS = ("improve", "gap", "new")
# The owner's floor: in every domain, a run delivers at least this many high-value
# capabilities no product offers yet, fewer in a normal run than a deep one
# (docs/modes.md). target.yaml may raise it with min_new; never lower it.
MIN_NEW = 20
NORMAL_MIN_NEW = 5
MODES = ("normal", "deep")
BENCHMARK_FIELDS = ("product", "does", "source")


def _filled(data: object, fields: tuple[str, ...]) -> bool:
	return isinstance(data, dict) and all(isinstance(data.get(k), str) and data[k].strip() for k in fields)


def _jobs(r: Report, target: dict[str, Any], results: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
	"""Validate each job and return the well-formed ones."""
	jobs: list[dict[str, Any]] = []
	for job in (target or {}).get("jobs") or []:
		valid = _filled(job, JOB_FIELDS) and isinstance(job.get("checks"), list) and job.get("kind") in JOB_KINDS
		if not r.ok(valid, "score", f"job needs id, who, job, trigger, done, edge, checks and kind ({', '.join(JOB_KINDS)}): {job!r}"):
			continue
		jid, bench = job["id"], job.get("benchmark")
		if r.ok(_filled(bench, BENCHMARK_FIELDS), "score", f"{jid} needs a benchmark with product, does and source"):
			r.ok(os.path.isfile(os.path.join(r.root, bench["source"])), "score",
				f"{jid} benchmark source is not an archived file: {bench['source']}")
		if job["kind"] == "new":
			sota = job.get("sota")
			if r.ok(_filled(sota, ("method", "source")), "score",
				f"{jid} is new but names no state-of-the-art method with an archived source (sota: method, source)"):
				r.ok(os.path.isfile(os.path.join(r.root, sota["source"])), "score",
					f"{jid} state-of-the-art source is not an archived file: {sota['source']}")
		for cid in job["checks"]:
			r.ok(cid in results, "score", f"{jid} names unknown check {cid}")
		dimensions = {results[c]["dimension"] for c in job["checks"] if c in results}
		r.ok("coverage" in dimensions, "score", f"{jid} has no coverage check, so nothing shows a user can do it")
		jobs.append(job)
	return jobs


def _innovation(r: Report, domain: str, mode: str) -> None:
	"""The domain's candidate pool and the narratives of how each lens was applied."""
	if not r.ok(bool(re.fullmatch(r"[A-Za-z0-9][\w.-]*", domain)), "score",
			f"domain id {domain!r} is not a plain directory name, so it cannot hold its innovation narratives"):
		return
	base = P(r.root, "innovation", domain)
	rel = f"innovation/{domain}/pool.md"
	path = os.path.join(base, "pool.md")
	if r.ok(os.path.isfile(path), "score", f"docs/pfct/{rel} is missing: no record of how new capabilities were found "
			"(prompts/innovation.md)"):
		check_pool(r, rel, text(path), base, mode)


def _judged(verdict: object, r: Report, label: str) -> TypeGuard[dict[str, Any]]:
	"""A judgement counts only with its reasoning."""
	if not isinstance(verdict, dict):
		return r.ok(False, "score", f"{label}: no verdict")
	return r.ok(_filled(verdict, ("why",)), "score", f"{label}: the verdict gives no reason")


def _product_changed_since(root: str, commit: str) -> bool | None:
	"""True if anything outside docs/pfct differs from commit, None if commit is unknown."""
	done = subprocess.run(
		["git", "-C", root, "diff", "--quiet", commit, "--", ".", ":(exclude)docs/pfct", ":(exclude)docs/pfct-runs"],
		check=False, capture_output=True,
	)
	return {0: False, 1: True}.get(done.returncode)


def _git(root: str, *args: str) -> subprocess.CompletedProcess[str]:
	return subprocess.run(["git", "-C", root, *args], check=False, capture_output=True, text=True)


def _committed(root: str, rel: str) -> list[tuple[str, dict[str, Any]]]:
	"""Every committed version of a run file as (commit, data), since `reset` last archived it."""
	yaml = require_yaml()
	versions: list[tuple[str, dict[str, Any]]] = []
	for commit in _git(root, "log", "--reverse", "--format=%H", "--", rel).stdout.split():
		shown = _git(root, "show", f"{commit}:{rel}")
		if shown.returncode != 0:
			# The file is gone here. Only `reset`, which archives it, starts the history again.
			added = _git(root, "diff-tree", "--no-commit-id", "-r", "--no-renames", "--name-only",
				"--diff-filter=A", commit, "--", "docs/pfct-runs").stdout.split()
			if any(name.endswith("/" + os.path.basename(rel)) for name in added):
				versions = []
			continue
		versions.append((commit[:12], yaml.safe_load(shown.stdout) or {}))
	return versions


def _rounds_only_appended(r: Report, path: str) -> None:
	"""Each review round must read today exactly as it was first committed, and none may be removed."""
	yaml = require_yaml()
	first = {}
	for commit, data in _committed(r.root, os.path.relpath(path, r.root)):
		for i, round_ in enumerate(data.get("rounds") or []):
			first.setdefault(i, (commit, round_))
	with open(path, encoding="utf-8") as fh:
		now = (yaml.safe_load(fh) or {}).get("rounds") or []
	for i, (commit, original) in sorted(first.items()):
		r.ok(i < len(now) and now[i] == original, "score",
			f"review round {i + 1} differs from the reviewer's original in {commit}; restore it, since only the reviewer writes rounds")


def _is_document(target: dict[str, Any]) -> bool:
	return str(target.get("target_type") or "").strip().lower() == "document"


def _mode(r: Report, target: dict[str, Any], path: str) -> tuple[str, bool]:
	"""The run's mode and whether it targets documents; a committed run may not quietly make either easier."""
	mode = target.get("mode") or "normal"
	r.ok(mode in MODES, "score", f"mode must be normal or deep, not {mode!r}")
	document = _is_document(target)
	history = _committed(r.root, os.path.relpath(path, r.root))
	deep = next((c for c, was in history if was.get("mode") == "deep"), None)
	r.ok(mode == "deep" or deep is None, "score",
		f"target.yaml was committed as deep in {deep}; keep mode: deep, or `reset` the run")
	product = next((c for c, was in history if not _is_document(was)), None)
	r.ok(not document or product is None, "score",
		f"target.yaml was committed as a product in {product}; it cannot become a document target without `reset`")
	return ("deep" if mode == "deep" else "normal"), document


def _documents(r: Report, verdicts: dict[str, Any] | None) -> None:
	"""A document set is done when every record reads pass and the reviewer judges each document sound."""
	aim = P(r.root, "aim.md")
	census = _census_ids(text(aim)) if os.path.isfile(aim) else None
	evals = P(r.root, "document-evaluations.yaml")
	data = load_map(r, evals, "score") if os.path.isfile(evals) else None
	records = {d.get("id"): d for d in (data or {}).get("documents") or [] if isinstance(d, dict)}
	for did in census or []:
		r.ok((records.get(did) or {}).get("verdict") == "pass", "score",
			f"{did} does not read pass in document-evaluations.yaml")
		verdict = (verdicts or {}).get(did)
		if _judged(verdict, r, did):
			r.ok(verdict.get("verdict") == "sound", "score", f"{did} is not yet judged sound: {verdict['why']}")


def _review(r: Report, jobs: list[dict[str, Any]], ui: bool, landing: bool, document: bool) -> None:
	path = P(r.root, "review.yaml")
	if not r.ok(os.path.isfile(path), "score", "docs/pfct/review.yaml is missing: no independent review yet"):
		return
	for name, what in (("catalog.md", "the jobs table and feature catalog"), ("changes.md", "the synthesis of changes")):
		if not r.ok(os.path.isfile(P(r.root, name)), "score", f"docs/pfct/{name} is missing: people have no {what} to read"):
			continue
		last = _git(r.root, "log", "-1", "--format=%H", "--", f"docs/pfct/{name}").stdout.strip()
		r.ok(bool(last) and _product_changed_since(r.root, last) is False, "score",
			f"docs/pfct/{name} predates the latest product change; refresh {what} from the finished product, then review")
	review = load_map(r, path, "score") or {}
	_rounds_only_appended(r, path)
	foundation = review.get("foundation")
	if _judged(foundation, r, "foundation review of target.yaml"):
		r.ok(foundation.get("verdict") == "sound", "score", f"target.yaml is not yet judged sound against the evidence: {foundation['why']}")
	plan = review.get("plan")
	if _judged(plan, r, "plan review"):
		r.ok(plan.get("verdict") == "sound", "score", f"the plan is not yet judged sound: {plan['why']}")
	rounds = review.get("rounds") or []
	if not r.ok(bool(rounds) and _filled(rounds[-1], ("reviewer",)), "score", "review.yaml needs a round with a reviewer"):
		return
	last = rounds[-1]
	commit = last.get("commit")
	if r.ok(isinstance(commit, str) and bool(commit.strip()), "score", "the latest review does not record the commit it reviewed"):
		changed = _product_changed_since(r.root, commit)
		r.ok(changed is not None, "score", f"the latest review names a commit this repository does not have: {commit}")
		r.ok(changed is not True, "score", f"the product changed after the latest review (at {commit}); review it again")
	r.ok(last.get("added_checks") == [], "score",
		f"the latest review added checks ({last.get('added_checks')}); fix them and review again")
	arch = last.get("architecture")
	if _judged(arch, r, "architecture"):
		r.ok(arch.get("verdict") == "sound", "score", f"the architecture is not yet judged sound: {arch['why']}")
	if landing:
		page = last.get("landing")
		if _judged(page, r, "landing page"):
			r.ok(page.get("verdict") == "ours", "score", f"the landing page is not yet more persuasive than the benchmarks': {page['why']}")
	if document:
		_documents(r, last.get("documents"))
		return
	verdicts = last.get("jobs") or {}
	for job in jobs:
		jid, rival = job["id"], (job.get("benchmark") or {}).get("product", "the benchmark")
		verdict = verdicts.get(jid)
		if not _judged(verdict, r, jid):
			continue
		r.ok(verdict.get("use") == "ours", "score", f"{jid} is not yet better to use than {rival}")
		if ui and job.get("screen", True):
			r.ok(verdict.get("look") == "ours", "score", f"{jid} does not yet look better than {rival}")


def _working(job: dict[str, Any], results: dict[str, dict[str, Any]], key: str) -> bool:
	return bool(job["checks"]) and all(c in results and results[c].get(key) == "pass" for c in job["checks"])


def check_score(r: Report) -> None:
	results: dict[str, dict[str, Any]] | None = check_probe(r)
	if not results:
		return
	path = P(r.root, "target.yaml")
	if not r.ok(os.path.isfile(path), "score", "docs/pfct/target.yaml is missing"):
		return
	target = load_map(r, path, "score")
	check_document(r)  # does nothing unless the target is a document set
	check_report(r, "docs/research", registry(r))
	jobs = _jobs(r, target, results)
	if not r.ok(bool(jobs), "score", "target.yaml lists no valid jobs"):
		return
	mode, document = _mode(r, target, path)
	floor = 0 if document else max(MIN_NEW if mode == "deep" else NORMAL_MIN_NEW, int(target.get("min_new") or 0))
	print(f"mode          {mode}{' (document)' if document else ''}")
	domains: list[Any] = [d.get("id") for d in target.get("domains") or [] if isinstance(d, dict) and _filled(d, ("id", "name"))]
	if not r.ok(bool(domains), "score", "target.yaml lists no domains (id and name): cut the product into domains, components or modules first"):
		return
	for domain in [] if document else domains:
		_innovation(r, domain, mode)
	for job in jobs:
		r.ok(job.get("domain") in domains, "score", f"{job['id']} names no domain from target.yaml: {job.get('domain')!r}")
	r.warn(len(domains) <= 10, "score",
		f"{len(domains)} domains, so at least {len(domains) * floor} new capabilities: product domains are usually 3 to 8; merge areas too small to carry {floor} without padding")
	new = [j for j in jobs if j["kind"] == "new"]
	for domain in domains:
		count = sum(j.get("domain") == domain for j in new)
		r.ok(count >= floor, "score",
			f"domain {domain} has {count} new capabilities; this run must deliver at least {floor} that no product offers yet")
	r.ok(any(v["dimension"] == "correctness" for v in results.values()), "score", "no correctness check exists")
	for cid, result in sorted(results.items()):
		if result["result"] == "pass":
			r.ok(result["proven"], "score",
				f"{cid} passes but has never been seen to fail; break the code once and run score, to prove the check can catch it")

	for domain in domains:
		mine = [j for j in new if j.get("domain") == domain]
		print(f"new in {domain:<12} {sum(_working(j, results, 'result') for j in mine)}/{len(mine)} working (floor {floor})")
	now = sum(_working(j, results, "result") for j in jobs)
	before = sum(_working(j, results, "baseline") for j in jobs)
	print(f"jobs working  {now}/{len(jobs)} (baseline {before}/{len(jobs)})")
	_review(r, jobs, bool(target.get("ui")), bool(target.get("landing")), document)
