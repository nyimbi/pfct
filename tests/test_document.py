import os
import tempfile
import unittest
from typing import Any

import yaml

from pfct_gates.core import Report
from pfct_gates.document import DIMENSIONS, check_document


def _record(did: str, verdict: str = "pass", claims: list[dict[str, Any]] | None = None,
		defects: list[dict[str, Any]] | None = None) -> dict[str, Any]:
	dims: dict[str, dict[str, str]] = {}
	for dim in DIMENSIONS:
		dims[dim] = {
			"verdict": "defect" if (verdict == "defect" and dim == "completeness") else "pass",
			"evidence": f"{dim} checked against the running text on 2026-12-13 with evidence recorded here in full.",
		}
	return {
		"id": did,
		"path": "plan.md",
		"genre": "business-plan",
		"dimensions": dims,
		"claims": claims if claims is not None else [
			{"statement": "TAM is $4.2B growing 11% yearly", "sources": ["src-doc-q1-sba-plan"]},
		],
		"defects": defects if defects is not None else [],
		"contradictions": [
			{"pair": ["Summary revenue $1.0M year 1", "Model revenue $1.0M year 1"],
			 "class": "numeric", "status": "consistent",
			 "resolution": "Same quantity, same value; summary rounds the model figure."},
		],
		"verdict": verdict,
	}


class DocumentGateTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))
		os.makedirs(os.path.join(self.root, "docs", "research"))

	def write(self, rel: str, text: str) -> None:
		path = os.path.join(self.root, rel)
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(text)

	def declare_document_target(self, aim_text: str, records: list[dict[str, Any]],
			source_ids: tuple[str, ...] = ("src-doc-q1-sba-plan",)) -> None:
		self.write("docs/pfct/aim.md", aim_text)
		self.write("docs/pfct/target.yaml", "target_type: document\ngenre: business-plan\n")
		self.write("docs/pfct/document-evaluations.yaml",
		           yaml.safe_dump({"documents": records}, sort_keys=False))
		self.write("docs/research/sources.yaml",
		           yaml.safe_dump({"sources": [{"id": s} for s in source_ids]}, sort_keys=False))

	def check(self):
		report = Report(self.root)
		check_document(report)
		return report

	def test_non_document_target_passes_trivially(self):
		self.write("docs/pfct/aim.md", "The billing screen has one form.\n")
		report = self.check()
		self.assertEqual(report.failures, [])

	def test_missing_census_section_fails(self):
		self.declare_document_target("No census here.\n", [_record("DOC-PLAN-01")])
		report = self.check()
		self.assertTrue(any("Document census" in f for f in report.failures), report.failures)

	def test_complete_record_passes(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | investment committee\n"
		self.declare_document_target(aim, [_record("DOC-PLAN-01")])
		report = self.check()
		self.assertEqual(report.failures, [], report.failures)

	def test_censused_document_without_record_fails(self):
		aim = ("## Document census\n\n"
		       "- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		       "- DOC-PLAN-02 | appendix.md | business-plan | seed approval | committee\n")
		self.declare_document_target(aim, [_record("DOC-PLAN-01")])
		report = self.check()
		self.assertTrue(any("DOC-PLAN-02" in f for f in report.failures), report.failures)

	def test_verdict_disagreeing_with_defects_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01", verdict="pass")
		rec["dimensions"]["honesty"] = {
			"verdict": "defect",
			"evidence": "Invented customer count on page 2 with no source anywhere in the set at all.",
		}
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("disagrees" in f for f in report.failures), report.failures)

	def test_claim_without_source_or_assumption_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01", claims=[{"statement": "TAM is $4.2B", "sources": []}])
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("neither sources nor assumption" in f for f in report.failures), report.failures)

	def test_claim_with_unknown_source_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01", claims=[{"statement": "TAM is $4.2B", "sources": ["src-nope-404"]}])
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("src-nope-404" in f for f in report.failures), report.failures)

	def test_missing_narrative_dimension_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01")
		del rec["dimensions"]["narrative_coherence"]
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("narrative_coherence" in f for f in report.failures), report.failures)

	def test_defect_with_invalid_tier_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01", verdict="defect", defects=[
			{"dimension": "completeness", "tier": "urgent",
			 "statement": "Financial projections section is absent from the plan entirely."},
		])
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("tier" in f for f in report.failures), report.failures)

	def test_pass_with_standing_contradiction_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01")
		rec["contradictions"].append(
			{"pair": ["Ask is $250k (section 1)", "Use of funds sums to $310k (section 9)"],
			 "class": "numeric", "status": "defect"})
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("does not contradict itself" in f for f in report.failures), report.failures)

	def test_pass_without_contradiction_register_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01")
		del rec["contradictions"]
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("does not contradict itself" in f for f in report.failures), report.failures)

	def test_bogus_verdict_word_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01")
		rec["verdict"] = "banana"
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("not one of pass|defect" in f for f in report.failures), report.failures)

	def test_missing_registry_fails_on_declared_target(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		self.declare_document_target(aim, [_record("DOC-PLAN-01")])
		os.remove(os.path.join(self.root, "docs", "research", "sources.yaml"))
		report = self.check()
		self.assertTrue(any("sources.yaml missing" in f for f in report.failures), report.failures)

	def test_na_on_completeness_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01")
		rec["dimensions"]["completeness"] = {
			"verdict": "not_applicable",
			"reason": "Padding text to reach forty characters in this reason field here ok."}
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("may not be not_applicable" in f for f in report.failures), report.failures)

	def test_census_genre_mismatch_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | grant-application | seed approval | committee\n"
		self.declare_document_target(aim, [_record("DOC-PLAN-01")])
		report = self.check()
		self.assertTrue(any("disagrees with census row genre" in f for f in report.failures), report.failures)

	def test_consistent_pair_without_resolution_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01")
		del rec["contradictions"][0]["resolution"]
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("resolution" in f for f in report.failures), report.failures)

	def test_malformed_target_yaml_fails_without_crashing(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		self.declare_document_target(aim, [_record("DOC-PLAN-01")])
		self.write("docs/pfct/target.yaml", "target_type: [unclosed\n")
		report = self.check()
		self.assertTrue(any("unparseable" in f for f in report.failures), report.failures)

	def test_malformed_sources_yaml_fails_without_crashing(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		self.declare_document_target(aim, [_record("DOC-PLAN-01")])
		self.write("docs/research/sources.yaml", "sources: [unclosed\n")
		report = self.check()
		self.assertTrue(any("unparseable" in f for f in report.failures), report.failures)

	def test_masked_standing_contradiction_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01", verdict="defect", defects=[
			{"dimension": "internal_consistency", "tier": "high",
			 "statement": "Unrelated wording inconsistency in appendix B note.",
			 "finding": "F-OTHER-1"},
		])
		rec["dimensions"]["internal_consistency"] = {
			"verdict": "defect",
			"evidence": "An unrelated inconsistency exists somewhere in the text here."}
		rec["contradictions"] = [
			{"pair": ["Ask is $250k (section 1)", "Use of funds sums to $310k (section 9)"],
			 "class": "numeric", "status": "defect", "finding": "F-CONTRADICTION-9"}]
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("no matching defects entry" in f for f in report.failures), report.failures)

	def test_empty_claim_statement_fails(self):
		aim = "## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan | seed approval | committee\n"
		rec = _record("DOC-PLAN-01", claims=[{"statement": "", "sources": ["src-doc-q1-sba-plan"]}])
		self.declare_document_target(aim, [rec])
		report = self.check()
		self.assertTrue(any("under 20 chars" in f for f in report.failures), report.failures)


if __name__ == "__main__":
	unittest.main()
