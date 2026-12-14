import os
import tempfile
import unittest

from pfct_gates.cli import GATES as _GATES  # noqa: F401  (registry import smoke)
from pfct_gates.core import Report
from pfct_gates.phases import run_phases
from pfct_gates.probe import check_probe
from pfct_gates.research import check_research
from pfct_gates.verify import check_recheck


class MalformedArtifactHardeningTest(unittest.TestCase):
	"""One malformed artifact must record failures, never crash the gate run.

	Regression coverage for the 2026-12-14 whole-kit review: scalar/list
	top-level YAML and non-mapping entries crashed phases/recheck/research/
	lengths/probe/score with AttributeError/TypeError.
	"""

	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "research", "sources"))

	def write(self, rel, text):
		path = os.path.join(self.root, rel)
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(text)

	def test_scalar_findings_do_not_crash_phases_or_recheck(self):
		self.write("docs/pfct/findings.yaml", "42\n")
		for fn in (run_phases, check_recheck):
			report = Report(self.root)
			fn(report)  # must not raise
			self.assertTrue(report.failures, fn.__name__)

	def test_non_mapping_finding_entries_do_not_crash(self):
		self.write("docs/pfct/findings.yaml", "findings:\n  - 7\n  - [nested, list]\n")
		for fn in (run_phases, check_recheck):
			report = Report(self.root)
			fn(report)  # must not raise

	def test_scalar_invariants_do_not_crash_probe(self):
		self.write("docs/pfct/invariants.yaml", "invariants: 7\n")
		report = Report(self.root)
		check_probe(report)  # must not raise
		self.assertTrue(report.failures)

	def test_list_shaped_research_findings_do_not_crash(self):
		self.write("docs/research/sources.yaml", "sources:\n  - id: src-x-1\n")
		self.write("docs/research/sources/INDEX.md", "# index\n")
		self.write("docs/research/findings.yaml", "findings:\n  - 7\n")
		report = Report(self.root)
		check_research(report)  # must not raise
		self.assertTrue(report.failures)


if __name__ == "__main__":
	unittest.main()
