import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pfct_gates.core import Report
from pfct_gates.score import check_score


def check(cid, dimension, run="test -f built"):
	return {"id": cid, "statement": cid, "severity": "P1", "dimension": dimension, "run": run}


class ScoreTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))
		for name in ("catalog.md", "changes.md"):
			with open(os.path.join(self.root, "docs", "pfct", name), "w", encoding="utf-8") as fh:
				fh.write("x")
		self.touch("docs/benchmark.md")
		self.touch("app.py")
		self.proven = True
		self.git("init", "-q")
		self.git("add", ".")
		self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base")
		head = self.git("rev-parse", "HEAD")
		self.checks = [
			check("C-1", "coverage"),
			check("S-1", "correctness", "true"),
		]
		self.job = {
			"id": "J-01",
			"who": "quality manager",
			"job": "find why a batch failed",
			"benchmark": {"product": "Rival", "does": "two clicks", "source": "docs/benchmark.md"},
			"edge": "links the calibration in force",
			"checks": ["C-1"],
		}
		self.review = {
			"foundation": {"verdict": "sound", "reviewer": "fresh agent", "why": "jobs trace to interviews"},
			"plan": {"verdict": "sound", "reviewer": "fresh agent", "why": "every check has an item"},
			"rounds": [{
			"reviewer": "fresh agent",
			"commit": head,
			"added_checks": [],
			"architecture": {"verdict": "sound", "why": "one owner per concept"},
			"jobs": {"J-01": {"use": "ours", "look": "ours", "why": "fewer steps, calmer screen"}},
		}]}

	def git(self, *args):
		return subprocess.run(["git", "-C", self.root, *args], capture_output=True, text=True, check=True).stdout.strip()

	def touch(self, rel):
		with open(os.path.join(self.root, rel), "w", encoding="utf-8") as fh:
			fh.write("x")

	def dump(self, name, data):
		with open(os.path.join(self.root, "docs", "pfct", name), "w", encoding="utf-8") as fh:
			yaml.safe_dump(data, fh)

	def score(self, ui=True, landing=False):
		self.dump("invariants.yaml", {"invariants": self.checks})
		if self.proven:
			ledger = {c["id"]: {"run": c["run"], "baseline": "fail", "seen_fail": True, "seen_pass": False} for c in self.checks}
			with open(os.path.join(self.root, "docs", "pfct", "probe-ledger.json"), "w", encoding="utf-8") as fh:
				json.dump(ledger, fh)
			self.proven = False
		self.dump("target.yaml", {"product": "p", "ui": ui, "landing": landing, "jobs": [self.job]})
		if self.review is not None:
			self.dump("review.yaml", self.review)
		report = Report(self.root)
		out = io.StringIO()
		with contextlib.redirect_stdout(out):
			check_score(report)
		return report, out.getvalue()

	def assert_fails_with(self, fragment, **kwargs):
		report, _ = self.score(**kwargs)
		self.assertTrue(any(fragment in f for f in report.failures), report.failures)

	def test_done_when_jobs_work_and_the_review_prefers_ours(self):
		self.touch("built")
		report, _ = self.score()
		self.assertEqual(report.failures, [])

	def test_headline_compares_working_jobs_with_the_baseline(self):
		self.score()
		self.touch("built")
		_, out = self.score()
		self.assertIn("jobs working  1/1 (baseline 0/1)", out)

	def test_job_needs_a_coverage_check(self):
		self.job["checks"] = ["D-1"]
		self.assert_fails_with("J-01 has no coverage check")

	def test_look_is_judged_only_with_a_ui(self):
		self.touch("built")
		self.review["rounds"][-1]["jobs"]["J-01"]["look"] = "theirs"
		self.assert_fails_with("does not yet look better than Rival")
		report, _ = self.score(ui=False)
		self.assertEqual(report.failures, [])

	def test_a_landing_page_needs_the_reviewer_to_prefer_it(self):
		self.touch("built")
		self.assert_fails_with("landing page: no verdict", landing=True)
		self.review["rounds"][-1]["landing"] = {"verdict": "theirs", "why": "the pain is named in their headline, not ours"}
		self.assert_fails_with("pain is named in their headline", landing=True)
		self.review["rounds"][-1]["landing"]["verdict"] = "ours"
		report, _ = self.score(landing=True)
		self.assertEqual(report.failures, [])

	def test_not_done_until_the_target_is_judged_sound(self):
		self.touch("built")
		del self.review["foundation"]
		self.assert_fails_with("foundation review of target.yaml: no verdict")
		self.review["foundation"] = {"verdict": "not yet", "why": "the benchmark is a listicle, not a product"}
		self.assert_fails_with("benchmark is a listicle")

	def test_a_review_counts_only_for_the_code_it_saw(self):
		self.touch("built")
		del self.review["rounds"][-1]["commit"]
		self.assert_fails_with("does not record the commit")
		self.review["rounds"][-1]["commit"] = "0" * 40
		self.assert_fails_with("does not have")
		self.review["rounds"][-1]["commit"] = self.git("rev-parse", "HEAD")
		with open(os.path.join(self.root, "app.py"), "w", encoding="utf-8") as fh:
			fh.write("changed after review")
		self.assert_fails_with("the product changed after the latest review")

	def test_docs_written_after_the_review_do_not_make_it_stale(self):
		self.touch("built")
		with open(os.path.join(self.root, "docs", "pfct", "changes.md"), "w", encoding="utf-8") as fh:
			fh.write("milestone 1 shipped")
		report, _ = self.score()
		self.assertEqual(report.failures, [])

	def test_a_job_without_a_screen_is_not_judged_on_look(self):
		self.touch("built")
		self.job["screen"] = False
		del self.review["rounds"][-1]["jobs"]["J-01"]["look"]
		report, _ = self.score()
		self.assertEqual(report.failures, [])

	def test_a_passing_check_must_have_been_seen_to_fail(self):
		self.touch("built")
		self.proven = False
		self.assert_fails_with("C-1 passes but has never been seen to fail")

	def test_a_weakened_check_must_prove_itself_again(self):
		self.touch("built")
		self.score()
		self.checks[0]["run"] = "true"
		self.assert_fails_with("C-1 passes but has never been seen to fail")

	def test_a_committed_review_round_cannot_be_edited(self):
		self.review["rounds"][-1]["jobs"]["J-01"]["look"] = "theirs"
		self.score()
		self.git("add", ".")
		self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "review")
		self.review["rounds"][-1]["jobs"]["J-01"]["look"] = "ours"
		self.assert_fails_with("differs from the reviewer's original")
		self.git("add", ".")
		self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "tamper")
		self.review["rounds"][-1]["jobs"]["J-01"]["look"] = "theirs"
		report, _ = self.score()
		self.assertFalse([f for f in report.failures if "original" in f])

	def test_a_new_review_round_may_be_added(self):
		self.touch("built")
		self.score()
		self.git("add", ".")
		self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "review")
		self.review["rounds"].append(dict(self.review["rounds"][-1], commit=self.git("rev-parse", "HEAD")))
		report, _ = self.score()
		self.assertEqual(report.failures, [])

	def test_people_get_a_catalog_and_a_synthesis(self):
		self.touch("built")
		os.remove(os.path.join(self.root, "docs", "pfct", "changes.md"))
		self.assert_fails_with("docs/pfct/changes.md is missing")

	def test_not_done_until_the_plan_is_judged_sound(self):
		self.touch("built")
		del self.review["plan"]
		self.assert_fails_with("plan review: no verdict")
		self.review["plan"] = {"verdict": "not yet", "why": "the migration in M2 has no rollback"}
		self.assert_fails_with("M2 has no rollback")

	def test_a_verdict_without_a_reason_does_not_count(self):
		self.touch("built")
		self.review["rounds"][-1]["jobs"]["J-01"]["why"] = " "
		self.assert_fails_with("gives no reason")

	def test_not_done_until_the_architecture_is_judged_sound(self):
		self.touch("built")
		self.review["rounds"][-1]["architecture"] = {"verdict": "not yet", "why": "routes hold business logic"}
		self.assert_fails_with("routes hold business logic")

	def test_unknown_check_id_fails(self):
		self.job["checks"].append("NOPE")
		self.assert_fails_with("NOPE")

	def test_benchmark_source_must_be_archived(self):
		self.job["benchmark"]["source"] = "https://rival.example"
		self.assert_fails_with("benchmark source")

	def test_risky_paths_must_have_an_executed_check(self):
		self.checks = [c for c in self.checks if c["dimension"] != "correctness"]
		self.assert_fails_with("no correctness check")

	def test_not_done_without_a_review(self):
		self.touch("built")
		self.review = None
		self.assert_fails_with("review.yaml")

	def test_not_done_while_the_competitor_wins(self):
		self.touch("built")
		self.review["rounds"][-1]["jobs"]["J-01"]["use"] = "theirs"
		self.assert_fails_with("J-01")

	def test_not_done_while_the_review_still_finds_gaps(self):
		self.touch("built")
		self.review["rounds"][-1]["added_checks"] = ["C-9"]
		self.assert_fails_with("added checks")

	def test_shipped_examples_are_valid(self):
		kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
		for name in ("target", "invariants", "review"):
			with open(os.path.join(kit, "schemas", f"{name}.example.yaml"), encoding="utf-8") as fh:
				data = yaml.safe_load(fh)
			if name == "invariants":
				for item in data["invariants"]:
					item["run"] = "true"
			if name == "review":
				data["rounds"][-1]["commit"] = self.git("rev-parse", "HEAD")
			self.dump(f"{name}.yaml", data)
		for source in re.findall(r"source: (\S+)", open(os.path.join(kit, "schemas", "target.example.yaml"), encoding="utf-8").read()):
			os.makedirs(os.path.join(self.root, os.path.dirname(source)), exist_ok=True)
			self.touch(source)
		report = Report(self.root)
		with contextlib.redirect_stdout(io.StringIO()):
			check_score(report)
		judged = ("not yet", "added checks", "never been seen to fail")
		structural = [f for f in report.failures if not any(j in f for j in judged)]
		self.assertEqual(structural, [])


if __name__ == "__main__":
	unittest.main()
