import os
import tempfile
import unittest
from typing import Any

import yaml

from pfct_gates.cli import _main
from pfct_gates.handoff import HANDOFF_REL, handoff_text, write_handoff
from pfct_gates.plans import check_plans
from pfct_gates.core import Report


class HandoffTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "plans", "pfct", "items"))
		os.makedirs(os.path.join(self.root, "docs", "pfct"))
		plan: dict[str, Any] = {"items": [
			{"id": "P-001", "title": "First fix", "workstream": "W-01",
			 "findings": ["F1-1"], "capabilities": [], "depends_on": [],
			 "effort": "low", "exit_test": "true # prints ok"},
			{"id": "P-002", "title": "Second fix", "workstream": "W-01",
			 "findings": [], "capabilities": ["orders.index_coverage"],
			 "depends_on": ["P-001"], "effort": "medium", "exit_test": "true"},
		]}
		with open(os.path.join(self.root, "docs", "plans", "pfct", "plan.yaml"), "w", encoding="utf-8") as fh:
			yaml.safe_dump(plan, fh)
		with open(os.path.join(self.root, "docs", "pfct", "git.yaml"), "w", encoding="utf-8") as fh:
			yaml.safe_dump({"runs": [{"branch": "pfct/2026-12-14T00-00-00Z"}]}, fh)
		with open(os.path.join(self.root, "docs", "plans", "pfct", "items", "P-001.md"), "w", encoding="utf-8") as fh:
			fh.write("# spec\n")

	def test_generated_prompt_carries_plan_and_branch(self):
		text = handoff_text(self.root)
		self.assertIn("pfct/2026-12-14T00-00-00Z", text)
		self.assertIn("P-001", text)
		self.assertIn("First fix", text)
		self.assertIn("true # prints ok", text)
		self.assertIn("items/P-001.md", text)
		self.assertIn("pfct-check fix", text)

	def test_write_is_deterministic_and_command_works(self):
		path, count = write_handoff(self.root)
		self.assertEqual(count, 2)
		assert path is not None
		first = open(path, encoding="utf-8").read()
		write_handoff(self.root)
		self.assertEqual(open(path, encoding="utf-8").read(), first)
		self.assertEqual(_main(["handoff", "--root", self.root]), 0)

	def test_plans_gate_flags_missing_and_stale_handoff(self):
		report = Report(self.root)
		check_plans(report)
		self.assertTrue(any("IMPLEMENTATION-PROMPT" in f for f in report.failures), report.failures)
		write_handoff(self.root)
		with open(os.path.join(self.root, HANDOFF_REL), "a", encoding="utf-8") as fh:
			fh.write("\nhand-edited drift\n")
		report2 = Report(self.root)
		check_plans(report2)
		self.assertTrue(any("stale against plan.yaml" in f for f in report2.failures), report2.failures)


class LoopHandoffTest(unittest.TestCase):
	"""The current loop: docs/pfct/plan.md, done when score exits 0."""

	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))
		self.plan = os.path.join(self.root, "docs", "pfct", "plan.md")

	def test_points_at_the_loop_plan_and_score(self):
		with open(self.plan, "w", encoding="utf-8") as fh:
			fh.write("# Plan\n")
		self.assertEqual(_main(["handoff", "--root", self.root]), 0)
		with open(os.path.join(self.root, "docs", "pfct", "IMPLEMENTATION-PROMPT.md"), encoding="utf-8") as fh:
			text = fh.read()
		self.assertIn("docs/pfct/plan.md", text)
		self.assertIn("score", text)
		self.assertNotIn("plan.yaml", text)
		self.assertFalse(os.path.exists(os.path.join(self.root, HANDOFF_REL)))

	def test_refuses_when_there_is_no_plan(self):
		self.assertEqual(_main(["handoff", "--root", self.root]), 1)
		self.assertFalse(os.path.exists(os.path.join(self.root, HANDOFF_REL)))


if __name__ == "__main__":
	unittest.main()
