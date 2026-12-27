"""The domain report: what the research owner reads (docs/research-report.md)."""

import os
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pfct_gates.core import Report
from pfct_gates.intake import _independent_competitor_evidence
from pfct_gates.report import REPORT_HEADINGS, check_report
from pfct_gates.research import check_research
from report_fixtures import SOURCES, report_body, write_report


class ReportTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name

	def failures(self):
		report = Report(self.root)
		check_report(report, "docs/research/t", SOURCES)
		return report.failures

	def assert_fails_with(self, fragment: str) -> None:
		found = self.failures()
		self.assertTrue(any(fragment in f for f in found), found)

	def test_complete_report_with_passing_review_passes(self):
		write_report(self.root, "docs/research/t")
		self.assertEqual(self.failures(), [])

	def test_missing_report(self):
		self.assert_fails_with("missing")

	def test_every_section_is_required(self):
		for heading in REPORT_HEADINGS:
			with self.subTest(heading):
				write_report(self.root, "docs/research/t", report_body(drop=heading))
				self.assert_fails_with(heading)

	def test_a_summary_is_not_a_report(self):
		write_report(self.root, "docs/research/t", report_body(filler="Short but over the floor. " * 16))
		self.assert_fails_with("too short")

	def test_vocabulary_needs_a_glossary(self):
		write_report(self.root, "docs/research/t", report_body(glossary=False))
		self.assert_fails_with("glossary")

	def test_how_it_works_needs_a_diagram(self):
		write_report(self.root, "docs/research/t", report_body(diagram=False))
		self.assert_fails_with("diagram")

	def test_every_link_must_be_an_archived_source(self):
		write_report(self.root, "docs/research/t", report_body(cite="[a study](https://example.org/other)"))
		self.assert_fails_with("https://example.org/other")

	def test_a_report_without_citations(self):
		write_report(self.root, "docs/research/t", report_body(cite=""))
		self.assert_fails_with("cites no")

	def test_review_is_required(self):
		write_report(self.root, "docs/research/t", review=False)
		self.assert_fails_with("REPORT-REVIEW.md")

	def test_reader_who_did_not_understand_blocks(self):
		write_report(self.root, "docs/research/t", verdict="not yet")
		self.assert_fails_with("understandable")

	def test_editing_the_report_voids_the_review(self):
		write_report(self.root, "docs/research/t", sha="0" * 64)
		self.assert_fails_with("changed since")


class TopicReportTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		self.write("docs/research/t/README.md", "# t\n")

	def write(self, rel: str, body: str) -> None:
		path = os.path.join(self.root, rel)
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)

	def missing_report(self):
		report = Report(self.root)
		check_research(report)
		return any("docs/research/t/REPORT.md" in f for f in report.failures)

	def test_standalone_topic_needs_a_report_even_with_no_source_registry(self):
		self.assertTrue(self.missing_report())

	def test_listed_older_topic_is_exempt(self):
		self.write("docs/research/report-exempt.yaml", yaml.safe_dump({"topics": ["t"]}))
		self.assertFalse(self.missing_report())

	def test_a_pfct_run_writes_one_report_so_topics_need_none(self):
		self.write("docs/pfct/target.yaml", "product: p\n")
		self.assertFalse(self.missing_report())


class SourceClassTest(unittest.TestCase):
	def run_floor(self, kinds: list[str]) -> list[str]:
		report = Report("/nonexistent")
		index = {f"s{i}": {"kind": k, "url": f"https://h{i}.org"} for i, k in enumerate(kinds)}
		_independent_competitor_evidence(report, [{"sources": list(index), "url": "https://v.com"}], index, set(kinds))
		return [f for f in report.failures if "classes" in f]

	def test_two_source_classes_fail(self):
		self.assertTrue(self.run_floor(["vendor", "press"]))

	def test_three_source_classes_pass(self):
		self.assertFalse(self.run_floor(["vendor", "press", "regulator"]))


if __name__ == "__main__":
	unittest.main()
