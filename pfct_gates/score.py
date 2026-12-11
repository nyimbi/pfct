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
"""

from __future__ import annotations

import os
import subprocess

from pfct_gates.core import P, load_yaml
from pfct_gates.probe import check_probe

JOB_FIELDS = ("id", "who", "job", "edge")
BENCHMARK_FIELDS = ("product", "does", "source")


def _filled(data, fields):
	return isinstance(data, dict) and all(isinstance(data.get(k), str) and data[k].strip() for k in fields)


def _jobs(r, target, results):
	"""Validate each job and return the well-formed ones."""
	jobs = []
	for job in (target or {}).get("jobs") or []:
		valid = _filled(job, JOB_FIELDS) and isinstance(job.get("checks"), list)
		if not r.ok(valid, "score", f"job needs id, who, job, edge and checks: {job!r}"):
			continue
		jid, bench = job["id"], job.get("benchmark")
		if r.ok(_filled(bench, BENCHMARK_FIELDS), "score", f"{jid} needs a benchmark with product, does and source"):
			r.ok(os.path.isfile(os.path.join(r.root, bench["source"])), "score",
				f"{jid} benchmark source is not an archived file: {bench['source']}")
		for cid in job["checks"]:
			r.ok(cid in results, "score", f"{jid} names unknown check {cid}")
		dimensions = {results[c]["dimension"] for c in job["checks"] if c in results}
		r.ok("coverage" in dimensions, "score", f"{jid} has no coverage check, so nothing shows a user can do it")
		jobs.append(job)
	return jobs


def _judged(r, verdict, label):
	"""A judgement counts only with its reasoning."""
	if not isinstance(verdict, dict):
		return r.ok(False, "score", f"{label}: no verdict")
	return r.ok(_filled(verdict, ("why",)), "score", f"{label}: the verdict gives no reason")


def _product_changed_since(root, commit):
	"""True if anything outside docs/pfct differs from commit, None if commit is unknown."""
	done = subprocess.run(
		["git", "-C", root, "diff", "--quiet", commit, "--", ".", ":(exclude)docs/pfct"],
		capture_output=True,
	)
	return {0: False, 1: True}.get(done.returncode)


def _review(r, jobs, ui, landing):
	path = P(r.root, "review.yaml")
	if not r.ok(os.path.isfile(path), "score", "docs/pfct/review.yaml is missing: no independent review yet"):
		return
	for name, what in (("catalog.md", "the feature catalog"), ("changes.md", "the synthesis of changes")):
		r.ok(os.path.isfile(P(r.root, name)), "score", f"docs/pfct/{name} is missing: people have no {what} to read")
	review = load_yaml(r, path, "score") or {}
	foundation = review.get("foundation")
	if _judged(r, foundation, "foundation review of target.yaml"):
		r.ok(foundation.get("verdict") == "sound", "score", f"target.yaml is not yet judged sound against the evidence: {foundation['why']}")
	plan = review.get("plan")
	if _judged(r, plan, "plan review"):
		r.ok(plan.get("verdict") == "sound", "score", f"the plan is not yet judged sound: {plan['why']}")
	rounds = review.get("rounds") or []
	if not r.ok(bool(rounds) and _filled(rounds[-1], ("reviewer",)), "score", "review.yaml needs a round with a reviewer"):
		return
	last = rounds[-1]
	commit = last.get("commit")
	if r.ok(isinstance(commit, str) and commit.strip(), "score", "the latest review does not record the commit it reviewed"):
		changed = _product_changed_since(r.root, commit)
		r.ok(changed is not None, "score", f"the latest review names a commit this repository does not have: {commit}")
		r.ok(changed is not True, "score", f"the product changed after the latest review (at {commit}); review it again")
	r.ok(last.get("added_checks") == [], "score",
		f"the latest review added checks ({last.get('added_checks')}); fix them and review again")
	arch = last.get("architecture")
	if _judged(r, arch, "architecture"):
		r.ok(arch.get("verdict") == "sound", "score", f"the architecture is not yet judged sound: {arch['why']}")
	if landing:
		page = last.get("landing")
		if _judged(r, page, "landing page"):
			r.ok(page.get("verdict") == "ours", "score", f"the landing page is not yet more persuasive than the benchmarks': {page['why']}")
	verdicts = last.get("jobs") or {}
	for job in jobs:
		jid, rival = job["id"], (job.get("benchmark") or {}).get("product", "the benchmark")
		verdict = verdicts.get(jid)
		if not _judged(r, verdict, jid):
			continue
		r.ok(verdict.get("use") == "ours", "score", f"{jid} is not yet better to use than {rival}")
		if ui and job.get("screen", True):
			r.ok(verdict.get("look") == "ours", "score", f"{jid} does not yet look better than {rival}")


def check_score(r):
	results = check_probe(r)
	if not results:
		return
	path = P(r.root, "target.yaml")
	if not r.ok(os.path.isfile(path), "score", "docs/pfct/target.yaml is missing"):
		return
	target = load_yaml(r, path, "score")
	jobs = _jobs(r, target, results)
	if not r.ok(bool(jobs), "score", "target.yaml lists no valid jobs"):
		return
	r.ok(any(v["dimension"] == "correctness" for v in results.values()), "score", "no correctness check exists")

	def working(job, key):
		return bool(job["checks"]) and all(results.get(c, {}).get(key) == "pass" for c in job["checks"])

	now = sum(working(j, "result") for j in jobs)
	before = sum(working(j, "baseline") for j in jobs)
	print(f"jobs working  {now}/{len(jobs)} (baseline {before}/{len(jobs)})")
	_review(r, jobs, bool(target.get("ui")), bool(target.get("landing")))
