import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from typing import Any

import yaml

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from narrative_fixtures import write_domain
from report_fixtures import SOURCES, write_report
from pfct_gates import lanes as lanes_module
from pfct_gates.core import Report
from pfct_gates import score as score_module
from pfct_gates.score import check_score


def check(cid: str, dimension: str, run: str = "test -f built") -> dict[str, str]:
	return {"id": cid, "statement": cid, "severity": "P1", "dimension": dimension, "run": run}


def _set_floor(module: Any, name: str, value: int) -> None:
	"""Monkeypatch a module-level floor; the cleanup registered in setUp restores it."""
	setattr(module, name, value)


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
		self.target_extra = {}
		self.mode: str | None = "deep"
		self.addCleanup(setattr, score_module, "NORMAL_MIN_NEW", score_module.NORMAL_MIN_NEW)
		_set_floor(score_module, "NORMAL_MIN_NEW", 1)
		for name in ("NORMAL_MIN_POOL", "NORMAL_MIN_KEPT"):
			self.addCleanup(setattr, lanes_module, name, getattr(lanes_module, name))
			setattr(lanes_module, name, 1)
		self.addCleanup(setattr, score_module, "MIN_NEW", score_module.MIN_NEW)
		_set_floor(score_module, "MIN_NEW", 1)
		for name in ("INNOVATION_MIN_POOL", "INNOVATION_MIN_KEPT"):
			self.addCleanup(setattr, lanes_module, name, getattr(lanes_module, name))
			setattr(lanes_module, name, 1)
		write_domain(self.root, "batches", rows=1, kept=1)
		write_report(self.root, "docs/research")
		with open(os.path.join(self.root, "docs", "research", "sources.yaml"), "w", encoding="utf-8") as fh:
			yaml.safe_dump({"sources": SOURCES}, fh)
		with open(os.path.join(self.root, ".gitignore"), "w", encoding="utf-8") as fh:
			fh.write("built\n")
		self.git("init", "-q")
		self.git("add", ".")
		self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base")
		head = self.git("rev-parse", "HEAD")
		self.checks: list[dict[str, str]] = [
			check("C-1", "coverage"),
			check("S-1", "correctness", "true"),
		]
		self.job: dict[str, Any] = {
			"id": "J-01",
			"who": "quality manager",
			"job": "find why a batch failed",
			"trigger": "a batch fails",
			"done": "a decision is recorded",
			"benchmark": {"product": "Rival", "does": "two clicks", "source": "docs/benchmark.md"},
			"edge": "links the calibration in force",
			"kind": "new",
			"domain": "batches",
			"sota": {"method": "change-point detection", "source": "docs/benchmark.md"},
			"checks": ["C-1"],
		}
		self.review: Any = {
			"foundation": {"verdict": "sound", "reviewer": "fresh agent", "why": "jobs trace to interviews"},
			"plan": {"verdict": "sound", "reviewer": "fresh agent", "why": "every check has an item"},
			"rounds": [{
			"reviewer": "fresh agent",
			"commit": head,
			"added_checks": list[str](),
			"architecture": {"verdict": "sound", "why": "one owner per concept"},
			"jobs": {"J-01": {"use": "ours", "look": "ours", "why": "fewer steps, calmer screen"}},
		}]}

	def git(self, *args: str) -> str:
		return subprocess.run(["git", "-C", self.root, *args], capture_output=True, text=True, check=True).stdout.strip()

	def touch(self, rel: str) -> None:
		with open(os.path.join(self.root, rel), "w", encoding="utf-8") as fh:
			fh.write("x")

	def dump(self, name: str, data: Any) -> None:
		with open(os.path.join(self.root, "docs", "pfct", name), "w", encoding="utf-8") as fh:
			yaml.safe_dump(data, fh)

	def score(self, ui: bool = True, landing: bool = False) -> tuple[Report, str]:
		self.dump("invariants.yaml", {"invariants": self.checks})
		if self.proven:
			ledger = {c["id"]: {"run": c["run"], "baseline": "fail", "seen_fail": True, "seen_pass": False} for c in self.checks}
			with open(os.path.join(self.root, "docs", "pfct", "probe-ledger.json"), "w", encoding="utf-8") as fh:
				json.dump(ledger, fh)
			self.proven = False
		target = {"product": "p", "ui": ui, "landing": landing, "domains": [{"id": "batches", "name": "batch disposition"}], "jobs": [self.job]}
		mode = {"mode": self.mode} if self.mode else {}
		self.dump("target.yaml", {**target, **mode, **self.target_extra})
		if self.review is not None:
			self.dump("review.yaml", self.review)
		report = Report(self.root)
		out = io.StringIO()
		with contextlib.redirect_stdout(out):
			check_score(report)
		return report, out.getvalue()

	def assert_fails_with(self, fragment: str, **kwargs: Any) -> None:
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

	def innovation(self, name: str) -> str:
		return os.path.join(self.root, "docs", "pfct", "innovation", "batches", name)

	def test_each_domain_needs_a_candidate_pool(self):
		os.remove(self.innovation("pool.md"))
		self.assert_fails_with("innovation/batches/pool.md is missing")

	def test_each_lens_needs_its_narrative(self):
		os.remove(self.innovation("wardley.md"))
		self.assert_fails_with("innovation/batches/wardley.md is missing")

	def test_the_pool_meets_the_floors(self):
		_set_floor(lanes_module, "INNOVATION_MIN_POOL", 2)
		self.assert_fails_with("candidate pool has 1 candidates")

	def test_a_domain_id_cannot_leave_the_innovation_directory(self):
		self.job["domain"] = "../batches"
		self.target_extra = {"domains": [{"id": "../batches", "name": "x"}]}
		self.assert_fails_with("is not a plain directory name")

	def test_a_document_target_runs_the_document_gate(self):
		self.dump("aim.md", "## Document census\n\nDOC-BP-1 plan.md\n")
		self.assert_fails_with("[document")

	def commit(self, message: str) -> None:
		self.git("add", "-A")
		self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", message)

	def only_readme_narrative(self):
		base = os.path.join(self.root, "docs", "pfct", "innovation", "batches")
		for name in os.listdir(base):
			if name not in ("README.md", "pool.md"):
				os.remove(os.path.join(base, name))

	def test_normal_is_the_default_and_needs_only_the_readme_narrative(self):
		self.touch("built")
		self.mode = None
		self.only_readme_narrative()
		report, out = self.score()
		self.assertEqual(report.failures, [])
		self.assertIn("mode          normal", out)
		self.mode: str | None = "deep"
		self.assert_fails_with("kano.md is missing")

	def test_normal_floors_are_lower_than_deep(self):
		self.touch("built")
		_set_floor(score_module, "NORMAL_MIN_NEW", 1)
		_set_floor(score_module, "MIN_NEW", 2)
		self.mode = None
		self.assertEqual(self.score()[0].failures, [])
		self.mode: str | None = "deep"
		self.assert_fails_with("must deliver at least 2")

	def test_an_unknown_mode_fails(self):
		self.touch("built")
		self.mode = "thorough"
		self.assert_fails_with("mode must be normal or deep")

	def test_a_deep_run_cannot_become_normal_without_a_reset(self):
		self.touch("built")
		self.score()
		self.commit("deep")
		self.mode = "normal"
		self.score()
		self.commit("normal")
		self.assert_fails_with("was committed as deep")
		archive = os.path.join(self.root, "docs", "pfct-runs", "one")
		os.makedirs(archive)
		os.rename(os.path.join(self.root, "docs", "pfct", "target.yaml"), os.path.join(archive, "target.yaml"))
		self.commit("reset")
		report, _ = self.score()
		self.assertFalse([f for f in report.failures if "committed as" in f], report.failures)

	def document_target(self, record: str = "pass", reviewed: bool = True) -> None:
		self.target_extra = {"target_type": "document"}
		shutil.rmtree(os.path.join(self.root, "docs", "pfct", "innovation"), ignore_errors=True)
		self.dump("aim.md", "")
		with open(os.path.join(self.root, "docs", "pfct", "aim.md"), "w", encoding="utf-8") as fh:
			fh.write("## Document census\n\n- DOC-PLAN-01 | plan.md | business-plan\n")
		self.dump("document-evaluations.yaml", {"documents": [{"id": "DOC-PLAN-01", "verdict": record}]})
		self.review["rounds"][-1]["jobs"] = {}
		if reviewed:
			self.review["rounds"][-1]["documents"] = {"DOC-PLAN-01": {"verdict": "sound", "why": "claims trace"}}

	def document_failures(self, **kwargs: Any) -> list[str]:
		self.document_target(**kwargs)
		report, _ = self.score()
		# The record's own completeness is the document gate's business (test_document.py).
		return [f for f in report.failures if not f.startswith("[document")]

	def test_a_document_target_needs_no_pool_or_job_verdicts(self):
		self.touch("built")
		self.assertEqual(self.document_failures(), [])

	def test_a_document_target_needs_passing_records_and_a_reviewer(self):
		self.touch("built")
		self.assertTrue(any("DOC-PLAN-01 does not read pass" in f for f in self.document_failures(record="defect")))
		del self.review["rounds"][-1]["documents"]
		self.assertTrue(any("DOC-PLAN-01: no verdict" in f for f in self.document_failures(reviewed=False)))

	def test_a_product_target_cannot_become_a_document_target(self):
		self.touch("built")
		self.score()
		self.commit("product")
		self.assertTrue(any("committed as a product" in f for f in self.document_failures()))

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

	def test_a_run_must_deliver_the_floor_of_new_capabilities(self):
		self.touch("built")
		_set_floor(score_module, "MIN_NEW", 2)
		self.assert_fails_with("domain batches has 1 new capabilities; this run must deliver at least 2")
		_set_floor(score_module, "MIN_NEW", 1)
		for name in ("INNOVATION_MIN_POOL", "INNOVATION_MIN_KEPT"):
			self.addCleanup(setattr, lanes_module, name, getattr(lanes_module, name))
			setattr(lanes_module, name, 1)
		write_domain(self.root, "batches", rows=1, kept=1)
		self.job["kind"] = "improve"
		self.assert_fails_with("has 0 new capabilities")

	def test_the_floor_applies_to_every_domain(self):
		self.touch("built")
		self.target_extra = {"domains": [{"id": "batches", "name": "b"}, {"id": "lines", "name": "l"}]}
		self.assert_fails_with("domain lines has 0 new capabilities")
		self.job["domain"] = "elsewhere"
		self.assert_fails_with("J-01 names no domain")
		self.target_extra = {"domains": []}
		self.assert_fails_with("lists no domains")

	def test_many_domains_draw_a_warning(self):
		self.touch("built")
		self.target_extra = {"domains": [{"id": "batches", "name": "b"}] + [{"id": f"d{i}", "name": "n"} for i in range(10)]}
		report, _ = self.score()
		self.assertTrue(any("11 domains" in a for a in report.advisories))

	def test_a_new_capability_names_its_state_of_the_art_method(self):
		self.touch("built")
		del self.job["sota"]
		self.assert_fails_with("names no state-of-the-art method")
		self.job["sota"] = {"method": "m", "source": "docs/missing-paper.pdf"}
		self.assert_fails_with("state-of-the-art source is not an archived file")

	def test_every_job_says_what_starts_it_and_what_done_looks_like(self):
		self.touch("built")
		del self.job["done"]
		self.assert_fails_with("job needs id, who, job, trigger, done")

	def test_every_job_says_what_kind_it_is(self):
		self.touch("built")
		self.job["kind"] = "sideways"
		self.assert_fails_with("kind (improve, gap, new)")

	def test_the_target_can_raise_the_floor_but_not_lower_it(self):
		self.touch("built")
		self.target_extra = {"min_new": 3}
		self.assert_fails_with("at least 3")
		self.target_extra = {"min_new": 0}
		report, _ = self.score()
		self.assertEqual(report.failures, [])
		_set_floor(score_module, "MIN_NEW", 2)
		self.assert_fails_with("at least 2")

	def test_the_jobs_table_is_refreshed_after_the_last_product_change(self):
		self.touch("built")
		with open(os.path.join(self.root, "app.py"), "w", encoding="utf-8") as fh:
			fh.write("new feature")
		self.git("add", "app.py")
		self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "feature")
		self.review["rounds"][-1]["commit"] = self.git("rev-parse", "HEAD")
		self.assert_fails_with("docs/pfct/catalog.md predates the latest product change")
		for name in ("catalog.md", "changes.md"):
			with open(os.path.join(self.root, "docs", "pfct", name), "w", encoding="utf-8") as fh:
				fh.write("refreshed")
		self.git("add", "docs")
		self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "refresh")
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
		self.checks: list[dict[str, str]] = [c for c in self.checks if c["dimension"] != "correctness"]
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
		for domain in ("disposition", "analytics"):
			write_domain(self.root, domain, rows=1, kept=1)
		report = Report(self.root)
		with contextlib.redirect_stdout(io.StringIO()):
			check_score(report)
		judged = ("not yet", "added checks", "never been seen to fail", "new capabilities; this run must deliver")
		structural = [f for f in report.failures if not any(j in f for j in judged)]
		self.assertEqual(structural, [])


if __name__ == "__main__":
	unittest.main()
