"""Offline tests for the DSPy spike: fixtures, metrics, imports. No LM calls."""

import pathlib
import sys
import unittest
from types import SimpleNamespace

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

import dspy

from pfct_dspy import fixtures, metrics


class FixtureValidityTest(unittest.TestCase):
	def test_severity_fixtures_validate(self):
		self.assertTrue(metrics.validate_fixtures(fixtures.severity_cases()))

	def test_fixture_counts_and_split(self):
		cases = fixtures.severity_cases()
		self.assertEqual(len(cases), 120)
		train, val = fixtures.split_severity(cases)
		self.assertEqual((len(train), len(val)), (80, 40))

	def test_review_fixtures_shape(self):
		train, val = fixtures.review_cases()
		self.assertEqual((len(train), len(val)), (18, 14))
		for case in train + val:
			self.assertIn(case["verdict"], metrics.VERDICTS)


class SeverityMetricTest(unittest.TestCase):
	def _gold(self, index=0):
		return dspy.Example(**fixtures.severity_cases()[index])

	def test_exact_severity_scores_one(self):
		gold = self._gold()
		pred = SimpleNamespace(severity=gold.severity, reason="floor")
		self.assertEqual(metrics.severity_metric_float(gold, pred), 1.0)

	def test_adjacent_severity_scores_half(self):
		gold = self._gold()
		order = metrics.SEVERITIES
		adjacent = order[order.index(gold.severity) + 1]
		pred = SimpleNamespace(severity=adjacent, reason="near miss")
		self.assertEqual(metrics.severity_metric_float(gold, pred), 0.5)

	def test_wrong_severity_scores_zero(self):
		gold = self._gold()
		pred = SimpleNamespace(severity="P3", reason="far")
		if gold.severity == "P3":
			pred.severity = "P0"
		self.assertEqual(metrics.severity_metric_float(gold, pred), 0.0)


class ReviewMetricTest(unittest.TestCase):
	def test_exact_verdict_with_keyword_scores_one(self):
		gold = SimpleNamespace(verdict="fail", defect_label="placeholder",
							   defect_keywords=["placeholder"])
		pred = SimpleNamespace(verdict="fail", weakest_point="placeholder token left in lane",
							   fix_suggestion="fill it")
		self.assertEqual(metrics.review_metric_float(gold, pred), 1.0)

	def test_wrong_verdict_no_keyword_scores_zero(self):
		gold = SimpleNamespace(verdict="fail", defect_label="placeholder",
							   defect_keywords=["placeholder"])
		pred = SimpleNamespace(verdict="pass", weakest_point="looks fine", fix_suggestion="none")
		self.assertEqual(metrics.review_metric_float(gold, pred), 0.0)

	def test_pass_case_without_keywords_scores_one(self):
		gold = SimpleNamespace(verdict="pass", defect_label="", defect_keywords=[])
		pred = SimpleNamespace(verdict="pass", weakest_point="", fix_suggestion="")
		self.assertEqual(metrics.review_metric_float(gold, pred), 1.0)


class SignatureImportTest(unittest.TestCase):
	def test_signatures_import_and_construct_without_lm(self):
		from pfct_dspy.signatures import ReviewModule, SeverityModule
		self.assertIsNotNone(SeverityModule())
		self.assertIsNotNone(ReviewModule())



class FeedbackFallbackTest(unittest.TestCase):
	def test_feedback_flag_is_bool(self):
		self.assertIsInstance(metrics.FEEDBACK_AVAILABLE, bool)

	def test_no_silent_none_assignment(self):
		src = pathlib.Path(metrics.__file__).read_text()
		self.assertNotIn("ScoreWithFeedback = N" + "one", src)


class PreflightTest(unittest.TestCase):
	def test_lm_probe_failure_exits_named(self):
		import run_spike
		with self.assertRaises(SystemExit) as ctx:
			run_spike.preflight(None, [])
		self.assertIn("preflight failed: lm probe", str(ctx.exception))

	def test_fake_lm_probe_passes(self):
		import run_spike
		class FakeLM:
			def __call__(self, prompt):
				return ["ok"]
		run_spike.preflight(FakeLM(), [])

if __name__ == "__main__":
	unittest.main()
