import contextlib
import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pfct_gates.core import Report
from pfct_gates.probe import check_probe

ENTRY = "  - id: {id}\n    statement: {id} holds\n    severity: {severity}\n    run: {run}\n"


class ProbeTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))

	def probe(self, *entries: tuple[str, str, str]) -> Report:
		body = "invariants:\n" + "".join(
			ENTRY.format(id=i, severity=s, run=r) for i, s, r in entries
		)
		with open(os.path.join(self.root, "docs", "pfct", "invariants.yaml"), "w", encoding="utf-8") as fh:
			fh.write(body)
		report = Report(self.root)
		check_probe(report)
		return report

	def flag(self, present: bool) -> None:
		path = os.path.join(self.root, "ok")
		if present:
			open(path, "w").close()
		elif os.path.exists(path):
			os.remove(path)

	def test_missing_file_fails(self):
		report = Report(self.root)
		check_probe(report)
		self.assertIn("invariants.yaml", report.failures[0])

	def test_failures_are_listed_most_severe_first(self):
		report = self.probe(("LOW", "P3", "'false'"), ("HIGH", "P0", "'false'"))
		self.assertEqual(len(report.failures), 2)
		self.assertIn("HIGH", report.failures[0])

	def test_a_check_never_seen_to_fail_is_unproven(self):
		report = self.probe(("A", "P1", "'true'"))
		self.assertEqual(report.failures, [])
		self.assertTrue(any("never been seen to fail" in a for a in report.advisories))

	def test_fail_then_pass_is_proven(self):
		self.probe(("A", "P1", "test -f ok"))
		self.flag(True)
		report = self.probe(("A", "P1", "test -f ok"))
		self.assertEqual(report.failures, [])
		self.assertEqual(report.advisories, [])

	def test_changing_the_command_discards_the_proof_but_keeps_the_baseline(self):
		self.probe(("A", "P1", "test -f ok"))
		out = io.StringIO()
		with contextlib.redirect_stdout(out):
			report = self.probe(("A", "P1", "'true'"))
		self.assertTrue(any("never been seen to fail" in a for a in report.advisories))
		self.assertIn("1/1 pass (baseline 0/1)", out.getvalue())

	def test_regression_is_named(self):
		self.flag(True)
		self.probe(("A", "P1", "test -f ok"))
		self.flag(False)
		report = self.probe(("A", "P1", "test -f ok"))
		self.assertIn("regression", report.failures[0])

	def test_removing_an_invariant_fails(self):
		self.probe(("A", "P1", "'true'"), ("B", "P1", "'true'"))
		report = self.probe(("A", "P1", "'true'"))
		self.assertTrue(any("B" in f and "removed" in f for f in report.failures))

	def test_a_command_that_cannot_run_is_not_proof(self):
		self.probe(("A", "P1", "no-such-command-xyz"))
		report = self.probe(("A", "P1", "no-such-command-xyz"))
		self.assertIn("could not run", report.failures[0])

	def test_scoreboard_compares_with_the_first_run(self):
		self.probe(("A", "P1", "test -f ok"))
		self.flag(True)
		out = io.StringIO()
		with contextlib.redirect_stdout(out):
			self.probe(("A", "P1", "test -f ok"))
		self.assertIn("correctness   1/1 pass (baseline 0/1)", out.getvalue())

	def test_unknown_dimension_fails(self):
		report = self.probe(("A", "P1", "'true'\n    dimension: vibes"))
		self.assertTrue(any("dimension" in f for f in report.failures))


class FormsCensusAdvisoryTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))

	def probe(self, *entries: tuple[str, str, str]) -> Report:
		body = "invariants:\n" + "".join(
			ENTRY.format(id=i, severity=s, run=r) for i, s, r in entries
		)
		with open(os.path.join(self.root, "docs", "pfct", "invariants.yaml"), "w", encoding="utf-8") as fh:
			fh.write(body)
		report = Report(self.root)
		check_probe(report)
		return report

	def add_form_file(self):
		os.makedirs(os.path.join(self.root, "src"))
		with open(os.path.join(self.root, "src", "Page.tsx"), "w", encoding="utf-8") as fh:
			fh.write("<form><input /></form>")

	def test_source_forms_without_form_invariants_warn(self):
		self.add_form_file()
		report = self.probe(("A", "P1", "'true'"))
		self.assertTrue(any("form invariant" in a for a in report.advisories), report.advisories)
		self.assertEqual(report.failures, [])

	def test_form_invariant_silences_advisory(self):
		self.add_form_file()
		report = self.probe(("FORM-labels", "P1", "'true'"))
		self.assertFalse(any("form invariant" in a for a in report.advisories), report.advisories)

	def test_no_forms_no_advisory(self):
		report = self.probe(("A", "P1", "'true'"))
		self.assertFalse(any("form invariant" in a for a in report.advisories), report.advisories)


class SecurityPerformanceAdvisoryTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))

	def probe(self, *entries: tuple[str, str, str]) -> Report:
		body = "invariants:\n" + "".join(
			ENTRY.format(id=i, severity=s, run=r) for i, s, r in entries
		)
		with open(os.path.join(self.root, "docs", "pfct", "invariants.yaml"), "w", encoding="utf-8") as fh:
			fh.write(body)
		report = Report(self.root)
		check_probe(report)
		return report

	def write_aim(self, text: str) -> None:
		with open(os.path.join(self.root, "docs", "pfct", "aim.md"), "w", encoding="utf-8") as fh:
			fh.write(text)

	def test_auth_surface_without_security_invariant_warns(self):
		self.write_aim("Operators login with session auth.")
		report = self.probe(("A", "P1", "'true'"))
		self.assertTrue(any("security invariant" in a for a in report.advisories), report.advisories)
		self.assertEqual(report.failures, [])

	def test_security_invariant_silences_advisory(self):
		self.write_aim("Users login with session auth.")
		report = self.probe(("SEC-01", "P1", "'true'"))
		self.assertFalse(any("security invariant" in a for a in report.advisories), report.advisories)

	def test_operator_surface_without_perf_invariant_warns(self):
		self.write_aim("A dashboard queue for operators.")
		report = self.probe(("A", "P1", "'true'"))
		self.assertTrue(any("performance invariant" in a for a in report.advisories), report.advisories)
		self.assertEqual(report.failures, [])

	def test_perf_invariant_silences_advisory(self):
		self.write_aim("A dashboard queue for operators.")
		report = self.probe(("PERF-01", "P1", "'true'"))
		self.assertFalse(any("performance invariant" in a for a in report.advisories), report.advisories)

	def test_no_aim_no_advisory(self):
		report = self.probe(("A", "P1", "'true'"))
		self.assertFalse(any("invariant" in a for a in report.advisories if "security" in a or "performance" in a), report.advisories)


class ArchitectureAdvisoryTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))

	def probe(self, *entries: tuple[str, str, str]) -> Report:
		body = "invariants:\n" + "".join(
			ENTRY.format(id=i, severity=s, run=r) for i, s, r in entries
		)
		with open(os.path.join(self.root, "docs", "pfct", "invariants.yaml"), "w", encoding="utf-8") as fh:
			fh.write(body)
		report = Report(self.root)
		check_probe(report)
		return report

	def test_architecture_mentioned_without_inventory_warns(self):
		with open(os.path.join(self.root, "docs", "pfct", "aim.md"), "w", encoding="utf-8") as fh:
			fh.write("Target architecture: layered services.")
		report = self.probe(("A", "P1", "'true'"))
		self.assertTrue(any("architecture-inventory" in a for a in report.advisories), report.advisories)
		self.assertEqual(report.failures, [])

	def test_inventory_silences_advisory(self):
		with open(os.path.join(self.root, "docs", "pfct", "aim.md"), "w", encoding="utf-8") as fh:
			fh.write("Target architecture: layered services.")
		with open(os.path.join(self.root, "docs", "pfct", "architecture-inventory.yaml"), "w", encoding="utf-8") as fh:
			fh.write("schema_version: 1\ncomponents: []\n")
		with open(os.path.join(self.root, "docs", "pfct", "architecture.html"), "w", encoding="utf-8") as fh:
			fh.write("<html><body>dossier</body></html>")
		report = self.probe(("A", "P1", "'true'"))
		self.assertFalse(any("architecture" in a for a in report.advisories), report.advisories)


class ArchitectureDossierAdvisoryTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))
		with open(os.path.join(self.root, "docs", "pfct", "architecture-inventory.yaml"), "w", encoding="utf-8") as fh:
			fh.write("schema_version: 1\ncomponents: []\n")

	def test_inventory_without_dossier_warns(self):
		with open(os.path.join(self.root, "docs", "pfct", "invariants.yaml"), "w", encoding="utf-8") as fh:
			fh.write("invariants:\n" + ENTRY.format(id="A", severity="P1", run="'true'"))
		report = Report(self.root)
		check_probe(report)
		self.assertTrue(any("architecture.html" in a for a in report.advisories), report.advisories)
		self.assertEqual(report.failures, [])

	def test_dossier_silences_advisory(self):
		with open(os.path.join(self.root, "docs", "pfct", "architecture.html"), "w", encoding="utf-8") as fh:
			fh.write("<html><body>dossier</body></html>")
		with open(os.path.join(self.root, "docs", "pfct", "invariants.yaml"), "w", encoding="utf-8") as fh:
			fh.write("invariants:\n" + ENTRY.format(id="A", severity="P1", run="'true'"))
		report = Report(self.root)
		check_probe(report)
		self.assertFalse(any("architecture.html" in a for a in report.advisories), report.advisories)


class AffordanceAdvisoryTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))

	def probe(self, *entries: tuple[str, str, str]) -> Report:
		body = "invariants:\n" + "".join(
			ENTRY.format(id=i, severity=s, run=r) for i, s, r in entries
		)
		with open(os.path.join(self.root, "docs", "pfct", "invariants.yaml"), "w", encoding="utf-8") as fh:
			fh.write(body)
		report = Report(self.root)
		check_probe(report)
		return report

	def write_aim(self, text: str) -> None:
		with open(os.path.join(self.root, "docs", "pfct", "aim.md"), "w", encoding="utf-8") as fh:
			fh.write(text)

	def test_screen_without_affordance_list_warns(self):
		self.write_aim("The billing screen has one form.")
		report = self.probe(("A", "P1", "'true'"))
		self.assertTrue(any("affordance" in a for a in report.advisories), report.advisories)
		self.assertEqual(report.failures, [])

	def test_affordance_list_in_aim_silences_advisory(self):
		self.write_aim("The billing screen: affordances listed per page below.")
		report = self.probe(("A", "P1", "'true'"))
		self.assertFalse(any("affordance" in a for a in report.advisories), report.advisories)

	def test_affordance_invariant_silences_advisory(self):
		self.write_aim("The billing screen has one form.")
		report = self.probe(("AFFORD-01", "P1", "'true'"))
		self.assertFalse(any("affordance" in a for a in report.advisories), report.advisories)


class PageCensusAdvisoryTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))

	def probe(self, *entries: tuple[str, str, str]) -> Report:
		body = "invariants:\n" + "".join(
			ENTRY.format(id=i, severity=s, run=r) for i, s, r in entries
		)
		with open(os.path.join(self.root, "docs", "pfct", "invariants.yaml"), "w", encoding="utf-8") as fh:
			fh.write(body)
		report = Report(self.root)
		check_probe(report)
		return report

	def write_aim(self, text: str) -> None:
		with open(os.path.join(self.root, "docs", "pfct", "aim.md"), "w", encoding="utf-8") as fh:
			fh.write(text)

	def test_screen_without_page_census_warns(self):
		self.write_aim("The billing screen has one form.")
		report = self.probe(("A", "P1", "'true'"))
		self.assertTrue(any("Page census" in a for a in report.advisories), report.advisories)
		self.assertEqual(report.failures, [])

	def test_page_census_in_aim_silences_advisory(self):
		self.write_aim("Page census: BILLING-01 /billing operate; ERROR-404 /404.")
		report = self.probe(("A", "P1", "'true'"))
		self.assertFalse(any("Page census" in a for a in report.advisories), report.advisories)

	def test_page_evaluations_file_silences_advisory(self):
		self.write_aim("The billing screen has one form.")
		with open(os.path.join(self.root, "docs", "pfct", "page-evaluations.yaml"), "w", encoding="utf-8") as fh:
			fh.write("pages: []\n")
		report = self.probe(("A", "P1", "'true'"))
		self.assertFalse(any("Page census" in a for a in report.advisories), report.advisories)

	def test_page_invariant_silences_advisory(self):
		self.write_aim("The billing screen has one form.")
		report = self.probe(("PAGE-01", "P1", "'true'"))
		self.assertFalse(any("Page census" in a for a in report.advisories), report.advisories)


if __name__ == "__main__":
	unittest.main()