"""score: is the product done?

Done means every user job in target.yaml works, every check passes, and the
latest independent review prefers ours to the benchmark and found nothing new.
"""

from __future__ import annotations

import os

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
		if target.get("ui"):
			r.ok("delight" in dimensions, "score", f"{jid} has no delight check")
		jobs.append(job)
	return jobs


def _review(r, jobs):
	path = P(r.root, "review.yaml")
	if not r.ok(os.path.isfile(path), "score", "docs/pfct/review.yaml is missing: no independent review yet"):
		return
	rounds = (load_yaml(r, path, "score") or {}).get("rounds") or []
	if not r.ok(bool(rounds) and _filled(rounds[-1], ("reviewer",)), "score", "review.yaml needs a round with a reviewer"):
		return
	last = rounds[-1]
	r.ok(last.get("added_checks") == [], "score",
		f"the latest review added checks ({last.get('added_checks')}); fix them and review again")
	verdicts = last.get("verdicts") or {}
	for job in jobs:
		r.ok(verdicts.get(job["id"]) == "ours", "score",
			f"{job['id']} is not yet preferred over {(job.get('benchmark') or {}).get('product', 'the benchmark')}")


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
	for dimension in ("architecture", "correctness"):
		r.ok(any(v["dimension"] == dimension for v in results.values()), "score", f"no {dimension} check exists")

	def working(job, key):
		return bool(job["checks"]) and all(results.get(c, {}).get(key) == "pass" for c in job["checks"])

	now = sum(working(j, "result") for j in jobs)
	before = sum(working(j, "baseline") for j in jobs)
	print(f"jobs working  {now}/{len(jobs)} (baseline {before}/{len(jobs)})")
	_review(r, jobs)
