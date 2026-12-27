import os
import tempfile
import unittest

import yaml

from pfct_gates.cli import GATES as _GATES  # noqa: F401  (registry import smoke)
from pfct_gates.core import Report, text as core_text
from pfct_gates.capability import check_capability
from pfct_gates.execution import check_execution
from pfct_gates.intake import check_intake
from pfct_gates.lengths import check_lengths
from pfct_gates.phases import run_phases
from pfct_gates.plans import check_plans
from pfct_gates.quality import check_quality
from pfct_gates.probe import check_probe
from pfct_gates.research import check_research
from pfct_gates.reviews import check_reviews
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

	def write(self, rel: str, text: str) -> None:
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

	def test_entry_level_wrong_types_do_not_crash_any_gate(self):
		# Regression for the 2026-12-14 whole-kit review: non-mapping entries
		# inside otherwise well-shaped lists crashed eight gates.
		self.write("docs/pfct/target.yaml",
			"product: X\ndomains:\n  - 7\njobs:\n  - 9\n")
		self.write("docs/pfct/intake.yaml",
			"schema_version: 1\ncompleted_at: x\nstack: 5\nconstraints: [1]\n"
			"credentials: nope\nmarket: 3\ncompetitors: 4\ncore_jobs: 5\n"
			"thresholds: 6\nunknowns: 7\nprior_research: 8\n")
		self.write("docs/pfct/findings.yaml", "findings:\n  - 7\n")
		self.write("docs/pfct/capability-model.yaml",
			"capabilities:\n  - 7\n  - id: C1\n    class: bogus\n    importance: agentic\n")
		self.write("docs/pfct/capability-taxonomy.yaml", "capabilities:\n  - 5\n")
		self.write("docs/pfct/reviews.yaml", "reviews:\n  - 9\n")
		self.write("docs/plans/pfct/plan.yaml", "items:\n  - 13\n")
		self.write("docs/plans/pfct/execution/todo.yaml", "items:\n  - 17\n")
		self.write("docs/research/sources.yaml", "sources:\n  - 3\n")
		for fn in (check_intake, check_quality, check_plans, check_research,
		           check_execution, check_capability, check_reviews, check_lengths):
			report = Report(self.root)
			fn(report)  # must not raise

	def _intake_missing_credentials(self, debt_text: str,
			unknowns: list[dict[str, str]] | None = None) -> None:
		self.write("docs/pfct/intake.yaml", yaml.safe_dump({
			"schema_version": 1, "completed_at": "2026-12-14T00:00:00Z",
			"stack": {"id": "x", "confidence": "measured", "evidence": "e" * 25},
			"constraints": {"source": "inferred"},
			"credentials": {"status": "absent", "source": "", "attempts": []},
			"market": {}, "competitors": {}, "core_jobs": [], "thresholds": {},
			"unknowns": unknowns or [], "prior_research": {"searched_paths": ["docs/research"], "topics": []},
		}))
		self.write("docs/pfct/coverage-debt.md", debt_text)

	def test_scaffold_boilerplate_does_not_satisfy_degradation_check(self):
		# Regression: the seeded coverage-debt.md comment contains 'degradable'
		# and 'degradation'; a substring gate passed on the untouched template,
		# letting a run record absent credentials and then idle awaiting the
		# operator instead of degrading and continuing.
		boilerplate = ("# Coverage debt\n\n| Lane | Domains | Coverage | Reason | Owed |\n"
			"|---|---|---|---|---|\n\n<!--\n- a degradable precondition failure at intake\n"
			"- production evidence unavailable (Phase 2 degradation; VERIFY.md)\n-->\n")
		self._intake_missing_credentials(boilerplate)
		report = Report(self.root)
		check_intake(report)
		self.assertTrue(any("no entry row" in f for f in report.failures), report.failures)

	def test_real_degradation_entry_row_satisfies_check(self):
		debt = ("# Coverage debt\n\n| Lane | Domains | Coverage | Reason | Owed |\n"
			"|---|---|---|---|---|\n"
			"| 02 | platform | standard | no production credential at any rung | read-only DB credential |\n")
		self._intake_missing_credentials(debt)
		report = Report(self.root)
		check_intake(report)
		self.assertFalse(any("no entry row" in f for f in report.failures), report.failures)

	def test_requests_row_awaiting_operator_fails(self):
		debt = ("# Coverage debt\n\n| Lane | Domains | Coverage | Reason | Owed |\n"
			"|---|---|---|---|---|\n"
			"| 02 | platform | standard | no production credential at any rung | read-only DB credential |\n")
		self._intake_missing_credentials(debt)
		self.write("docs/pfct/REQUESTS.md",
			"# Requests\n\n| id | question | default taken | provisional artifacts | resolved |\n"
			"|---|---|---|---|---|\n"
			"| R1 | licensed standards | awaiting the operator to provide EN 1995 PDFs | standards claims | |\n")
		report = Report(self.root)
		check_intake(report)
		self.assertTrue(any("awaiting the operator" in f for f in report.failures), report.failures)

	def test_unknowns_without_debt_row_fail(self):
		unknowns = [{"id": "U1", "question": "device lab access", "default_taken": "unexecuted entries"}]
		self._intake_missing_credentials("# Coverage debt\n", unknowns=unknowns)
		report = Report(self.root)
		check_intake(report)
		self.assertTrue(any("no entry row" in f for f in report.failures), report.failures)

	def test_read_cache_invalidates_on_file_change(self):
		self.write("docs/pfct/target.yaml", "one\n")
		path = os.path.join(self.root, "docs", "pfct", "target.yaml")
		self.assertEqual(core_text(path), "one\n")
		self.write("docs/pfct/target.yaml", "two-two-two\n")
		self.assertEqual(core_text(path), "two-two-two\n")

	def test_frontier_only_stops_after_first_failing_phase(self):
		os.environ["PFCT_FRONTIER_ONLY"] = "1"
		try:
			report = Report(self.root)
			run_phases(report)
		finally:
			del os.environ["PFCT_FRONTIER_ONLY"]
		self.assertTrue(any("[phase-0]" in f for f in report.failures), report.failures)
		self.assertFalse(any("[phase-1]" in f or "[phase-2]" in f for f in report.failures), report.failures)
		self.assertTrue(any("frontier-only" in a for a in report.advisories), report.advisories)

	def _write_topic(self, completed: bool, body: str) -> None:
		self.write("docs/research/demo-topic/README.md", body)
		if completed:
			self.write("docs/research/demo-topic/SYNTHESIS.md", "# Synthesis\n\nEvidence gathered and archived.\n")

	def test_completed_topic_placeholder_readme_fails(self):
		# Regression (karibu-platform-completion): a README left at its
		# pre-search plan state passed the 40-char floor while its completion
		# sections held only instructions to a future author.
		body = ("# Topic\n\n## Sources\n\nPopulated after execution. Registry pointer here.\n\n"
			"## Citation discharge\n\nOne block per claim. Populated in SYNTHESIS.md and summarised here after execution.\n\n"
			"## Depth review\n\nFilled after synthesis with six axis scores and the weakest claim.\n")
		self._write_topic(completed=True, body=body)
		report = Report(self.root)
		check_lengths(report)
		self.assertTrue(any("placeholder" in f for f in report.failures), report.failures)
		self.assertTrue(any("completed-topic section" in f for f in report.failures), report.failures)

	def test_plan_only_topic_is_exempt_from_completion_floors(self):
		body = ("# Topic\n\n## Sources\n\nPopulated after execution. Registry pointer here.\n\n"
			"## Citation discharge\n\nOne block per claim, summarised here after execution.\n")
		self._write_topic(completed=False, body=body)
		report = Report(self.root)
		check_lengths(report)
		self.assertFalse(any("placeholder" in f or "completed-topic" in f for f in report.failures),
			report.failures)

	def test_completed_topic_with_substance_passes(self):
		def sect(n: int) -> str:
			return ("evidence recorded here with sources and dates " * 40)[:n]
		body = ("# Topic\n\n"
			f"## Sources\n\n{sect(400)}\n\n"
			f"## Decisions\n\n{sect(300)}\n\n"
			f"## Negative results\n\n{sect(200)}\n\n"
			f"## Citation discharge\n\n{sect(400)}\n\n"
			f"## Depth review\n\n{sect(300)}\n\n"
			f"## Search lanes\n\n{sect(150)}\n\n"
			f"## Rejected options\n\n{sect(300)}\n")
		self._write_topic(completed=True, body=body)
		report = Report(self.root)
		check_lengths(report)
		self.assertFalse(any("placeholder" in f or "completed-topic" in f for f in report.failures),
			report.failures)


if __name__ == "__main__":
	unittest.main()
