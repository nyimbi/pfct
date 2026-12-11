import contextlib
import io
import os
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
		self.touch("docs/benchmark.md")
		self.checks = [
			check("C-1", "coverage"),
			check("D-1", "delight"),
			check("A-1", "architecture", "true"),
			check("S-1", "correctness", "true"),
		]
		self.job = {
			"id": "J-01",
			"who": "quality manager",
			"job": "find why a batch failed",
			"benchmark": {"product": "Rival", "does": "two clicks", "source": "docs/benchmark.md"},
			"edge": "links the calibration in force",
			"checks": ["C-1", "D-1"],
		}
		self.review = {"rounds": [{"reviewer": "fresh agent", "added_checks": [], "verdicts": {"J-01": "ours"}}]}

	def touch(self, rel):
		with open(os.path.join(self.root, rel), "w", encoding="utf-8") as fh:
			fh.write("x")

	def dump(self, name, data):
		with open(os.path.join(self.root, "docs", "pfct", name), "w", encoding="utf-8") as fh:
			yaml.safe_dump(data, fh)

	def score(self, ui=True):
		self.dump("invariants.yaml", {"invariants": self.checks})
		self.dump("target.yaml", {"product": "p", "ui": ui, "jobs": [self.job]})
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

	def test_job_needs_a_delight_check_only_with_a_ui(self):
		self.touch("built")
		self.job["checks"] = ["C-1"]
		self.assert_fails_with("J-01 has no delight check")
		report, _ = self.score(ui=False)
		self.assertEqual(report.failures, [])

	def test_unknown_check_id_fails(self):
		self.job["checks"].append("NOPE")
		self.assert_fails_with("NOPE")

	def test_benchmark_source_must_be_archived(self):
		self.job["benchmark"]["source"] = "https://rival.example"
		self.assert_fails_with("benchmark source")

	def test_architecture_must_be_measured(self):
		self.checks = [c for c in self.checks if c["dimension"] != "architecture"]
		self.assert_fails_with("no architecture check")

	def test_not_done_without_a_review(self):
		self.touch("built")
		self.review = None
		self.assert_fails_with("review.yaml")

	def test_not_done_while_the_competitor_wins(self):
		self.touch("built")
		self.review["rounds"][-1]["verdicts"]["J-01"] = "theirs"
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
			self.dump(f"{name}.yaml", data)
		source = "docs/research/landscape/sources/raw/cognex-vidi-overview.md"
		os.makedirs(os.path.join(self.root, os.path.dirname(source)))
		self.touch(source)
		report = Report(self.root)
		with contextlib.redirect_stdout(io.StringIO()):
			check_score(report)
		structural = [f for f in report.failures if "preferred" not in f and "added checks" not in f]
		self.assertEqual(structural, [])


if __name__ == "__main__":
	unittest.main()
