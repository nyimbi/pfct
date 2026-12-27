"""Tests for bin/pfct_check.py, focused on the capability gate.

Run: python3 -m unittest discover -s tests -v
"""

import importlib.util
import inspect
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections.abc import Callable, Sequence
from typing import Any, TypedDict
from unittest import mock

import yaml

from narrative_fixtures import write_narratives
from pfct_gates.lanes import GENERATOR_LENSES
from pfct_gates.narratives import LENS_DIAGRAMS

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKER = os.path.join(KIT, "bin", "pfct_check.py")

spec = importlib.util.spec_from_file_location("pfct_check", CHECKER)
assert spec is not None and spec.loader is not None
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

from pfct_gates import lengths, phases as phase_gates, preflight  # noqa: E402

HYGIENE = checker.HYGIENE_CLUSTERS
MANAGEMENT = checker.MANAGEMENT_CLUSTERS
ALL_ENUMS = {"standards": True, "competitors": True, "literature": True, "incidents": True}
FRONTIER_STATEMENT = "Append-only log with per-row hash chain, 24 month retention, tamper alerts"


def frontier() -> dict[str, str]:
	return {
		"statement": FRONTIER_STATEMENT,
		"source": "src-std",
		"tier": "T1",
		"archive": "docs/research/sources/src-std.md",
	}


def entry(cid: str, domain: str, importance: str, klass: str, **extra: Any) -> dict[str, Any]:
	row = {
		"id": cid,
		"domain": domain,
		"statement": f"statement for {cid}",
		"importance": importance,
		"class": klass,
		"enumerations": dict(ALL_ENUMS),
	}
	row.update(extra)
	return row


class TaxonomyFixture(TypedDict):
	schema_version: int
	keys: list[dict[str, Any]]


class ModelFixture(TypedDict):
	schema_version: int
	capabilities: list[dict[str, Any]]


class CapabilityFixture(TypedDict):
	taxonomy: TaxonomyFixture
	model: ModelFixture
	plan_caps: list[str]
	findings: list[dict[str, Any]]


def base_fixture() -> CapabilityFixture:
	"""A capability tree that passes check_capability with no failures."""
	caps: list[dict[str, Any]] = [
		entry("audit.immutable_trail", "warnings", "critical", "partial", frontier=frontier()),
		entry("warning.dissemination", "warnings", "table_stakes", "partial",
			  competitors_offering=["C-01", "C-02"]),
		entry("orders.index_coverage", "warnings", "differentiating", "absent", frontier=frontier()),
		entry("extra.saved_views", "warnings", "optional", "absent",
			  deferral_reason="useful later; no buyer evidence yet"),
	]
	keys: list[dict[str, Any]] = [
		{"key": "audit.immutable_trail", "owner_service": "S-01", "introduced_by": 20,
		 "description": "append-only audit"},
		{"key": "extra.saved_views", "owner_service": "S-01", "introduced_by": 20,
		 "description": "saved views"},
		{"key": "orders.index_coverage", "owner_service": "S-02", "introduced_by": 20,
		 "description": "index coverage"},
		{"key": "warning.dissemination", "owner_service": "S-03", "introduced_by": 20,
		 "description": "multi-channel dissemination"},
	]
	for cluster in HYGIENE:
		cid = f"hygiene.{cluster}"
		caps.append(entry(cid, "platform", "hygiene", "parity", cluster=cluster, frontier=frontier()))
		keys.append({"key": cid, "owner_service": "S-00", "introduced_by": 10,
					 "description": f"hygiene {cluster}"})
	for cluster in MANAGEMENT:
		cid = f"management.{cluster}"
		caps.append(entry(cid, "platform", "management", "parity", cluster=cluster, frontier=frontier()))
		keys.append({"key": cid, "owner_service": "S-00", "introduced_by": 10,
					 "description": f"management {cluster}"})
	for cluster in checker.AGENTIC_CLUSTERS:
		cid = f"agentic.{cluster}"
		caps.append(entry(cid, "platform", "agentic", "parity", cluster=cluster, frontier=frontier()))
		keys.append({"key": cid, "owner_service": "S-00", "introduced_by": 10,
					 "description": f"agentic {cluster}"})
	keys.sort(key=lambda k: k["key"])
	fx: CapabilityFixture = {
		"taxonomy": {"schema_version": 1, "keys": keys},
		"model": {"schema_version": 1, "capabilities": caps},
		"plan_caps": ["audit.immutable_trail", "warning.dissemination", "orders.index_coverage",
					  "extra.saved_views"],
		"findings": [],
	}
	return fx


class CapabilityTree:
	def __init__(self, root: str) -> None:
		self.root = root

	def write(self, relpath: str, data: Any) -> str:
		path = os.path.join(self.root, relpath)
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as fh:
			yaml.safe_dump(data, fh, sort_keys=False)
		return path

	def write_text(self, relpath: str, body: str) -> str:
		path = os.path.join(self.root, relpath)
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)
		return path


def build_tree(root: str, fx: CapabilityFixture) -> CapabilityTree:
	tree = CapabilityTree(root)
	tree.write("docs/pfct/capability-taxonomy.yaml", fx["taxonomy"])
	tree.write("docs/pfct/capability-model.yaml", fx["model"])
	tree.write("docs/pfct/findings.yaml", {"schema_version": 1, "findings": fx["findings"]})
	tree.write("docs/pfct/intake.yaml", {
		"schema_version": 1,
		"competitors": {"selected": ["C-01", "C-02"], "candidates": []},
	})
	tree.write("docs/plans/pfct/plan.yaml", {
		"schema_version": 1,
		"items": [{"id": "P-001", "capabilities": fx["plan_caps"]}],
	})
	tree.write("docs/research/sources.yaml", {"schema_version": 1, "sources": [
		{"id": "src-std", "tier": "T1", "archive": "docs/research/sources/src-std.md"},
	]})
	tree.write_text("docs/research/sources/src-std.md",
					"# Standard\n\n> " + FRONTIER_STATEMENT + ".\n\n> A second quoted passage follows here.\n")
	# Each lane declares the keys it introduces, as its gap analysis does, so the
	# taxonomy and the lanes agree by construction unless a test breaks it on purpose.
	declared = {10: [], 20: []}
	for entry in fx["taxonomy"]["keys"]:
		declared.setdefault(entry["introduced_by"], []).append(entry["key"])
	for lane, name in ((10, "10-core-platform.md"), (20, "20-warnings.md")):
		body = f"# lane {lane}\n" + "".join(f"\n**capability:** {key}\n" for key in declared.get(lane, []))
		tree.write_text(f"docs/pfct/{name}", body)
	return tree


def run_capability(root: str) -> Any:
	report = checker.Report(root)
	checker.check_capability(report)
	return report


def failures_about(report: Any, needle: str) -> list[str]:
	return [f for f in report.failures if needle in f]


class LaneDeclarationJoinTest(unittest.TestCase):
	"""The first link: a lane's **capability:** declarations and the taxonomy must agree."""

	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-join-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		self.fx = base_fixture()
		build_tree(self.tmp, self.fx)

	def lane_path(self, name: str) -> str:
		return os.path.join(self.tmp, "docs/pfct", name)

	def test_declared_key_missing_from_taxonomy_fails(self):
		with open(self.lane_path("20-warnings.md"), "a", encoding="utf-8") as fh:
			fh.write("\n**capability:** warnings.undeclared\n")
		self.assertTrue(failures_about(run_capability(self.tmp), "warnings.undeclared: declared by lane 20"))

	def test_taxonomy_key_its_lane_never_declares_fails(self):
		key = "orders.index_coverage"
		with open(self.lane_path("20-warnings.md"), encoding="utf-8") as fh:
			lines = [line for line in fh.read().splitlines(True) if key not in line]
		with open(self.lane_path("20-warnings.md"), "w", encoding="utf-8") as fh:
			fh.write("".join(lines))
		self.assertTrue(failures_about(run_capability(self.tmp), f"{key}: introduced_by lane 20 never declares it"))

	def test_key_declared_by_a_lane_other_than_its_owner_fails(self):
		with open(self.lane_path("10-core-platform.md"), "a", encoding="utf-8") as fh:
			fh.write("\n**capability:** orders.index_coverage\n")
		self.assertTrue(failures_about(run_capability(self.tmp), "orders.index_coverage: declared by lane 10"))


class CapabilityGateTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-test-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def fresh(self, fx: CapabilityFixture | None = None) -> tuple[CapabilityTree, CapabilityFixture]:
		fx = fx or base_fixture()
		return build_tree(self.tmp, fx), fx

	def test_base_fixture_passes(self):
		self.fresh()
		report = run_capability(self.tmp)
		self.assertEqual(report.failures, [])

	def test_missing_model_is_a_failure_not_a_crash(self):
		# Regression: `capability` and `all` crashed with NameError because
		# check_capability was called but never defined.
		tree, _fx = self.fresh()
		os.remove(os.path.join(self.tmp, "docs/pfct/capability-model.yaml"))
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "missing docs/pfct/capability-model.yaml"))

	def test_duplicate_taxonomy_key(self):
		_tree, fx = self.fresh()
		fx["taxonomy"]["keys"].append(dict(fx["taxonomy"]["keys"][0]))
		build_tree(self.tmp, fx)
		self.assertTrue(failures_about(run_capability(self.tmp), "duplicate taxonomy key"))

	def test_taxonomy_key_without_model_entry(self):
		_tree, fx = self.fresh()
		fx["taxonomy"]["keys"].append(
			{"key": "zzz.untracked", "owner_service": "S-01", "introduced_by": 20,
			 "description": "never modelled"})
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "zzz.untracked: taxonomy key with no capability-model entry"))

	def test_orphaned_taxonomy_key_needs_no_model_entry(self):
		_tree, fx = self.fresh()
		fx["taxonomy"]["keys"].append(
			{"key": "zzz.orphaned", "owner_service": "S-01", "introduced_by": 20,
			 "description": "dropped on re-run", "orphaned": True})
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertFalse(failures_about(report, "zzz.orphaned"))

	def test_model_entry_without_taxonomy_key(self):
		_tree, fx = self.fresh()
		fx["model"]["capabilities"].append(
			entry("ghost.capability", "warnings", "optional", "absent",
				  deferral_reason="probe"))
		fx["taxonomy"]["keys"].sort(key=lambda k: k["key"])
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "ghost.capability: model entry with no taxonomy key"))

	def test_missing_hygiene_cluster(self):
		_tree, fx = self.fresh()
		fx["model"]["capabilities"] = [
			c for c in fx["model"]["capabilities"] if c.get("cluster") != "secrets"]
		fx["taxonomy"]["keys"] = [
			k for k in fx["taxonomy"]["keys"] if k["key"] != "hygiene.secrets"]
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "hygiene clusters missing"))

	def test_hygiene_scoped_to_business_domain(self):
		_tree, fx = self.fresh()
		for c in fx["model"]["capabilities"]:
			if c["id"] == "hygiene.secrets":
				c["domain"] = "warnings"
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "hygiene.secrets: hygiene capability scoped to domain"))

	def test_differentiating_without_frontier(self):
		_tree, fx = self.fresh()
		for c in fx["model"]["capabilities"]:
			if c["id"] == "orders.index_coverage":
				del c["frontier"]
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "orders.index_coverage: differentiating without a valid frontier"))

	def test_frontier_source_must_be_registered(self):
		_tree, fx = self.fresh()
		fx["model"]["capabilities"][0]["frontier"]["source"] = "src-ghost"
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "frontier source 'src-ghost' is not in"))

	def test_frontier_archive_must_exist(self):
		_tree, fx = self.fresh()
		fx["model"]["capabilities"][0]["frontier"]["archive"] = "docs/research/sources/src-std.md"
		build_tree(self.tmp, fx)
		os.remove(os.path.join(self.tmp, "docs/research/sources/src-std.md"))
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "frontier archive docs/research/sources/src-std.md does not exist"))

	def test_table_stakes_needs_two_offering_competitors(self):
		_tree, fx = self.fresh()
		for c in fx["model"]["capabilities"]:
			if c["id"] == "warning.dissemination":
				c["competitors_offering"] = ["C-01"]
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "warning.dissemination: table_stakes needs"))

	def test_table_stakes_offering_must_be_selected(self):
		_tree, fx = self.fresh()
		for c in fx["model"]["capabilities"]:
			if c["id"] == "warning.dissemination":
				c["competitors_offering"] = ["C-01", "C-99"]
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "not selected competitors"))

	def test_critical_without_plan_join(self):
		_tree, fx = self.fresh()
		fx["plan_caps"] = [c for c in fx["plan_caps"] if c != "audit.immutable_trail"]
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "audit.immutable_trail: critical capability reaches no plan item"))

	def test_finding_required_fix_joins_without_plan_item(self):
		_tree, fx = self.fresh()
		fx["plan_caps"] = [c for c in fx["plan_caps"] if c != "audit.immutable_trail"]
		fx["findings"] = [{"id": "F20-1", "required_fix": "implement audit.immutable_trail in the audit service"}]
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertFalse(failures_about(report, "audit.immutable_trail: critical"))

	def test_optional_with_deferral_reason_still_needs_plan_item(self):
		_tree, fx = self.fresh()
		fx["plan_caps"] = [c for c in fx["plan_caps"] if c != "extra.saved_views"]
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "extra.saved_views: optional capability"))

	def test_differentiating_parity_needs_justification(self):
		_tree, fx = self.fresh()
		for c in fx["model"]["capabilities"]:
			if c["id"] == "orders.index_coverage":
				c["class"] = "parity"
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "parity_justification"))

	def test_not_applicable_reason_requires_parity_class(self):
		_tree, fx = self.fresh()
		for c in fx["model"]["capabilities"]:
			if c["id"] == "hygiene.secrets":
				c["class"] = "partial"
				c["not_applicable_reason"] = "no secrets managed here"
		fx["plan_caps"].append("hygiene.secrets")
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "not_applicable_reason with class 'partial'"))

	def test_platform_key_must_be_introduced_by_lane_10(self):
		_tree, fx = self.fresh()
		for k in fx["taxonomy"]["keys"]:
			if k["key"] == "hygiene.secrets":
				k["introduced_by"] = 20
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertTrue(failures_about(report, "not lane 10"))


	def test_no_differentiating_capability_is_advisory_only(self):
		_tree, fx = self.fresh()
		fx["model"]["capabilities"] = [
			c for c in fx["model"]["capabilities"] if c["id"] != "orders.index_coverage"]
		fx["taxonomy"]["keys"] = [
			k for k in fx["taxonomy"]["keys"] if k["key"] != "orders.index_coverage"]
		build_tree(self.tmp, fx)
		report = run_capability(self.tmp)
		self.assertEqual(report.failures, [])
		self.assertTrue(any("no differentiating capability" in a for a in report.advisories))


class CliSmokeTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-cli-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def run_checker(self, *args: str) -> subprocess.CompletedProcess[str]:
		return subprocess.run(
			[sys.executable, CHECKER, "--root", self.tmp, *args],
			check=False, capture_output=True, text=True, timeout=120)

	def test_capability_command_does_not_crash_on_empty_tree(self):
		proc = self.run_checker("capability")
		self.assertNotIn("Traceback", proc.stderr)
		self.assertIn(proc.returncode, (0, 1))

	def test_all_command_does_not_crash_on_scaffolded_tree(self):
		subprocess.run(["git", "init", "-q", self.tmp], check=True)
		shutil.copytree(os.path.join(KIT, "scaffold", "docs"),
						os.path.join(self.tmp, "docs"), dirs_exist_ok=True)
		proc = self.run_checker("all")
		self.assertNotIn("Traceback", proc.stderr)
		self.assertNotIn("NameError", proc.stderr)
		self.assertIn(proc.returncode, (0, 1))


class TemplateInvariantTest(unittest.TestCase):
	"""README invariant 2: templates satisfy their own structural checks."""

	def load_template(self, name: str) -> str:
		path = os.path.join(KIT, "scaffold", "docs", "pfct", "_templates", name)
		with open(path, encoding="utf-8") as fh:
			return fh.read()

	def test_templates_have_signoff_coverage_and_no_em_dash(self):
		for name in ("lane.md", "cross-cutting.md"):
			body = self.load_template(name)
			self.assertNotIn("\u2014", body, name)
			self.assertRegex(body, r"(?m)^coverage: ", name)
			self.assertRegex(body, r"(?m)^signoff: ", name)
			self.assertIsNotNone(checker.FINDINGS_HEADER.search(body), name)

	def test_exemplar_lane_passes_lane_and_quality_gates(self):
		tmp = tempfile.mkdtemp(prefix="pfct-exemplar-")
		self.addCleanup(shutil.rmtree, tmp, True)
		src = os.path.join(KIT, "schemas", "lane-exemplar.example.md")
		dst_dir = os.path.join(tmp, "docs", "pfct")
		os.makedirs(dst_dir, exist_ok=True)
		dst = os.path.join(dst_dir, "20-billing.md")
		shutil.copyfile(src, dst)
		with open(src, encoding="utf-8") as fh:
			write_narratives(tmp, "20-billing", fh.read())
		_wt(tmp, "docs/pfct/diagrams/20-billing-architecture.svg", _svg_bytes("architecture"))
		_wt(tmp, "docs/pfct/diagrams/20-billing-control-flow.svg", _svg_bytes("control-flow"))
		report = checker.Report(tmp)
		checker.check_lane(report, 20, dst)
		self.assertEqual(report.failures, [])
		qreport = checker.Report(tmp)
		checker.check_quality(qreport)
		self.assertEqual([f for f in qreport.failures if "20-billing" in f], [])

	def test_domain_template_gap_triplet_counts_balance(self):
		body = self.load_template("lane.md")
		gaps = len(re.findall(r"^\*\*New capability:\*\*", body, re.M))
		keys = len(re.findall(r"^\*\*capability:\*\*", body, re.M))
		links = len(re.findall(r"^\*\*Link:\*\* F\d+-\d+", body, re.M))
		self.assertEqual(gaps, keys)
		self.assertEqual(keys, links)




def _wy(root: str, relpath: str, data: Any) -> str:
	path = os.path.join(root, relpath)
	os.makedirs(os.path.dirname(path), exist_ok=True)
	with open(path, "w", encoding="utf-8") as fh:
		yaml.safe_dump(data, fh, sort_keys=False)
	return path


def _wt(root: str, relpath: str, body: str) -> str:
	path = os.path.join(root, relpath)
	os.makedirs(os.path.dirname(path), exist_ok=True)
	with open(path, "w", encoding="utf-8") as fh:
		fh.write(body)
	return path


VALID_AXES = {
	"exploitability": "authenticated",
	"data_class": "sensitive",
	"reversibility": "recoverable_with_effort",
	"blast_radius": "tenant",
}


def valid_finding(**extra: Any) -> dict[str, Any]:
	row = {
		"id": "F20-1",
		"lane": 20,
		"title": "Refund endpoint skips tenant scope check",
		"severity": "P1",
		"evidence_strength": "measured",
		"axes": dict(VALID_AXES),
		"verify_cmd": "true",
		"expect": "0",
		"status": "open",
		"history": [{"date": "2026-12-10T00:00:00Z", "status": "open", "note": "created"}],
		"required_fix": "src/refund.py scopes every query by tenant",
		"evidence_ids": ["ev-1"],
	}
	row.update(extra)
	return row


class FindingsGateTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-findings-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def build(self, findings: list[dict[str, Any]], manual_body: str = "") -> None:
		_wt(self.tmp, "docs/pfct/README.md", "# PFCT run\n\n## Verdict\n\nThe platform works and billing is the risk.\n")
		_wt(self.tmp, "docs/pfct/99-roadmap.md", "# Roadmap\n\n| Rank | Item | Effort | Exit criterion |\n|---:|---|---|---|\n| 1 | P-001 | low | tests pass |\n")
		for name in ("disclosures.md", "out-of-scope.md"):
			_wt(self.tmp, f"docs/pfct/{name}", "# x\n")
		_wt(self.tmp, "docs/pfct/manual-checks.md", manual_body or "# Manual checks\n")
		_wy(self.tmp, "docs/pfct/capability-taxonomy.yaml", {"schema_version": 1, "keys": []})
		_wy(self.tmp, "docs/pfct/governance.yaml", {"schema_version": 1, "invariants": []})
		_wy(self.tmp, "docs/pfct/sources.yaml", {"schema_version": 1, "sources": []})
		_wy(self.tmp, "docs/pfct/findings.yaml", {"schema_version": 1, "findings": findings})
		_wy(self.tmp, "docs/pfct/99-completion-report.yaml", {"result": "complete"})

	def run_phase7(self) -> Any:
		report = checker.Report(self.tmp)
		checker.phase7(report)
		return report

	def test_valid_finding_passes(self):
		self.build([valid_finding()])
		self.assertEqual(failures_about(self.run_phase7(), "F20-1"), [])

	def test_deferred_is_not_a_finding_status(self):
		self.build([valid_finding(status="deferred")])
		self.assertTrue(failures_about(self.run_phase7(), "findings/status"))

	def test_invalid_axis_value(self):
		row = valid_finding()
		row["axes"]["blast_radius"] = "galaxy"
		self.build([row])
		self.assertTrue(failures_about(self.run_phase7(), "blast_radius"))

	def test_missing_axes(self):
		row = valid_finding()
		del row["axes"]
		self.build([row])
		self.assertTrue(failures_about(self.run_phase7(), "F20-1"))

	def test_p0_requires_measured_evidence(self):
		self.build([valid_finding(severity="P0", evidence_strength="inferred")])
		self.assertTrue(failures_about(self.run_phase7(), "P0"))

	def test_complete_result_requires_complete_marker(self):
		self.build([valid_finding()])
		self.assertTrue(failures_about(self.run_phase7(), "_complete"))
		_wt(self.tmp, "docs/pfct/_complete", "phase: complete\n")
		self.assertFalse(failures_about(self.run_phase7(), "_complete not written"))

	def test_manual_finding_must_appear_in_manual_checks(self):
		row = valid_finding(verify_cmd="manual", status="manual",
							history=[{"date": "2026-12-10T00:00:00Z", "status": "manual", "note": "x"}])
		self.build([row])
		self.assertTrue(failures_about(self.run_phase7(), "manual-checks"))
		self.build([row], manual_body="# Manual checks\n\n| F20-1 | P1 | check by hand |\n")
		self.assertFalse(failures_about(self.run_phase7(), "manual-checks"))


class IntakeKindsTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-intake-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def build(self, source: dict[str, Any], selected: bool = False,
			extra: dict[str, Any] | None = None, stack: dict[str, str] | None = None) -> None:
		_wy(self.tmp, "docs/pfct/intake.yaml", {
			"schema_version": 1,
			"completed_at": "2026-12-10T00:00:00Z",
			"stack": stack or {"id": "nextjs", "confidence": "measured",
				"evidence": "package.json lists next; app/ directory present"},
			"constraints": {"source": "inferred"},
			"credentials": {"status": "absent", "source": "", "attempts": list[str]()},
			"market": {"category": "c", "buyer": "b", "job": "j", "deployment": "d", "source": "s"},
			"competitors": {
				"selection_rule": "top scores",
				"selected": ["C-01"] if selected else [],
				"candidates": [{
					"id": "C-01", "name": "X", "url": "https://x.example",
					"axes": {"user_overlap": 1, "job_overlap": 1, "scale": 1, "availability": 1},
					"score": 4, "selected": selected,
					**({} if selected else {"rejected_because": "too small"}),
					"sources": [source["id"]], **(extra or {}),
				}],
			},
			"research": {"search_lanes": list[str]()},
			"core_jobs": [{"id": "J-1", "name": "n", "entry": "e"}],
			"thresholds": {"source": "defaults"},
			"unknowns": [],
			"git_baseline": "a" * 64,
			"git_dirty": [],
		})
		_wy(self.tmp, "docs/research/sources.yaml", {"schema_version": 1, "sources": [source]})
		_wt(self.tmp, "docs/pfct/coverage-debt.md", "# Coverage debt\n\nstandard coverage\n")

	def run_intake(self) -> Any:
		report = checker.Report(self.tmp)
		checker.check_intake(report)
		return report

	def test_any_stack_id_with_evidence_passes(self):
		self.build(self.one_source(), stack={"id": "elixir-phoenix",
			"confidence": "measured", "evidence": "mix.exs lists phoenix 1.7; lib/app_web/router.ex"})
		self.assertFalse(failures_about(self.run_intake(), "stack"))

	def test_stack_without_evidence_fails(self):
		self.build(self.one_source(), stack={"id": "elixir-phoenix", "confidence": "measured", "evidence": ""})
		self.assertTrue(failures_about(self.run_intake(), "stack evidence"))

	def one_source(self) -> dict[str, Any]:
		return {"id": "src-a", "tier": "T3", "kind": "vendor", "url": "https://x.example/",
			"fetched": "2026-12-10", "archive": "docs/research/sources/md/a.md", "credibility": 0.4}

	def test_selected_on_one_source_fails_without_negative_result(self):
		self.build(self.one_source(), selected=True)
		report = self.run_intake()
		self.assertTrue(any("selected on 1 source(s); 2 required" in f for f in report.failures), report.failures)

	def test_selected_on_one_source_passes_with_recorded_negative_result(self):
		note = "Searched the Ghana company registry and LinkedIn for a second source on 2026-12-11; nothing found."
		self.build(self.one_source(), selected=True, extra={"second_source_negative": note})
		report = self.run_intake()
		self.assertFalse(any("selected on" in f for f in report.failures), report.failures)

	def test_vendor_blog_is_a_source_class(self):
		self.build({"id": "src-b", "kind": "vendor_blog", "credibility": 0.35, "publisher_sells": True})
		self.assertFalse(failures_about(self.run_intake(), "not a source class"))

	def test_credibility_ceiling_per_kind(self):
		self.build({"id": "src-p", "kind": "press", "credibility": 0.95, "publisher_sells": False})
		self.assertTrue(failures_about(self.run_intake(), "credibility"))


PLAN_PARAGRAPH = (
	"The refund handler validates the tenant scope before reading the request body "
	"and writes exactly one audit row for every attempt, allowed or rejected. "
	"The limiter runs before the handler so a rejected attempt writes no row.\n"
)


def plan_item_body(files_touched: str,
				   context: str = "Findings: F20-1 (tenant scope skipped on refunds).",
				   algorithm_extra: str = "Archived source: docs/research/sources/src-example.md.",
				   acceptance: str = "rg -q needle src") -> str:
	parts = []
	for heading in checker.ITEM_SECTIONS:
		if heading == "## Context and evidence":
			body = context + "\n\n" + PLAN_PARAGRAPH
		elif heading == "## Decisions closed":
			body = ("| Decision | Chosen | Rejected | Why |\n|---|---|---|---|\n"
					"| Storage | Redis hash per tenant | in-process map | shared state survives restarts |\n"
					"| Failure mode | fail open with a log line | fail closed | refunds during an incident still matter |\n")
		elif heading == "## Files touched":
			body = files_touched + "\n" + PLAN_PARAGRAPH
		elif heading == "## Algorithm and complexity":
			body = algorithm_extra + "\n\n" + PLAN_PARAGRAPH
		elif heading == "## Acceptance":
			body = PLAN_PARAGRAPH + "\n```bash\n" + acceptance + "\n```\n"
		else:
			body = PLAN_PARAGRAPH
		parts.append(f"{heading}\n\n{body}\n")
	return "# P-001: Scope refunds by tenant\n\n" + "\n".join(parts)


class PlansGateTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-plans-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "src/exists.py", "# exists\n")

	def build(self, item_body: str | None = None, owner: str | None = "unassigned") -> None:
		_wy(self.tmp, "docs/pfct/findings.yaml", {"schema_version": 1, "findings": [valid_finding()]})
		_wy(self.tmp, "docs/pfct/capability-taxonomy.yaml", {"schema_version": 1, "keys": []})
		item: dict[str, Any] = {
			"id": "P-001", "title": "Scope refunds by tenant", "workstream": "W-01",
			"effort": "low", "exit_test": "rg -q needle src",
			"findings": ["F20-1"], "capabilities": [], "depends_on": [],
		}
		if owner is not None:
			item["owner"] = owner
		_wy(self.tmp, "docs/plans/pfct/plan.yaml", {"schema_version": 1, "items": [item]})
		_wt(self.tmp, "docs/plans/pfct/W-01.md", "# W-01\n\n" + PLAN_PARAGRAPH)
		_wt(self.tmp, "docs/plans/pfct/milestones.md", "# Milestones\n")
		_wt(self.tmp, "docs/plans/pfct/README.md", "# Plan\n")
		files = "| Path | Change |\n|---|---|\n| `src/exists.py` | modified |\n| `src/new_mod.py` | new |\n"
		_wt(self.tmp, "docs/plans/pfct/items/P-001.md", item_body or plan_item_body(files))

	def run_plans(self) -> Any:
		report = checker.Report(self.tmp)
		checker.check_plans(report)
		return report

	def test_either_or_prose_is_not_an_open_decision(self):
		files = "| `src/exists.py` | modified |\n"
		body = plan_item_body(files).replace(
			"exactly one audit row for every attempt",
			"exactly one audit row for every attempt, either written by the handler or by the job")
		self.build(body)
		self.assertFalse(failures_about(self.run_plans(), "open decision"))

	def test_valid_plan_item_passes(self):
		self.build()
		self.assertEqual(failures_about(self.run_plans(), "P-001"), [])

	POOL = (
		"### Innovation analysis\n\n| Candidate | Pain | Lenses | Evidence | Kano | Verdict |\n|---|---|---|---|---|---|\n"
		"| Signed refund webhooks | P-1 | Wardley | F20-1 | performance | kept |\n"
		"| Refund leaderboard | P-1 | ERRC | - | - | rejected because it rewards volume |\n"
		+ "".join(f"- No candidate from {lid}: the fixture pool is small on purpose.\n"
			for lid in ("quality-attributes", "six-paths", "constraints-waste", "threat-model",
				"mechanism-design", "ck-theory", "adoption", "triz-sufield", "vsm", "axiomatic-dsm")))

	def build_with_pool(self, candidates: list[str]) -> None:
		self.build()
		_wt(self.tmp, "docs/pfct/20-billing.md", "# Lane 20\n\n" + self.POOL + "\n### AI-native analysis\n")
		d: dict[str, Any] = {"schema_version": 1, "items": [{
			"id": "P-001", "title": "Scope refunds by tenant", "workstream": "W-01", "effort": "low",
			"exit_test": "rg -q needle src", "findings": ["F20-1"], "capabilities": [], "depends_on": [],
			"owner": "unassigned", "candidates": candidates}]}
		_wy(self.tmp, "docs/plans/pfct/plan.yaml", d)

	def test_kept_candidate_without_a_plan_item_fails(self):
		self.build_with_pool([])
		self.assertTrue(failures_about(self.run_plans(), "has no plan item"))

	def test_kept_candidate_listed_on_an_item_passes(self):
		self.build_with_pool(["Signed refund webhooks"])
		self.assertFalse(failures_about(self.run_plans(), "kept candidate"))
		self.assertFalse(failures_about(self.run_plans(), "kept pool"))

	def test_item_listing_a_candidate_no_lane_kept_fails(self):
		self.build_with_pool(["Signed refund webhooks", "Refund leaderboard"])
		self.assertTrue(failures_about(self.run_plans(), "kept pool"))

	def test_touched_path_must_exist_or_be_new(self):
		files = "| Path | Change |\n|---|---|\n| `src/missing.py` | modified |\n"
		self.build(plan_item_body(files))
		self.assertTrue(failures_about(self.run_plans(), "does not exist and is not marked new"))

	def test_acceptance_must_contain_exit_test(self):
		self.build(plan_item_body("| `src/exists.py` | modified |\n", acceptance="echo done"))
		self.assertTrue(failures_about(self.run_plans(), "exit_test"))

	def test_algorithm_must_cite_an_archived_source(self):
		self.build(plan_item_body("| `src/exists.py` | modified |\n", algorithm_extra="Token bucket, O(1)."))
		self.assertTrue(failures_about(self.run_plans(), "archived source"))

	def test_owner_required(self):
		self.build(owner=None)
		self.assertTrue(failures_about(self.run_plans(), "owner"))

	def test_context_must_cite_finding_or_capability(self):
		self.build(plan_item_body("| `src/exists.py` | modified |\n",
								  context="General work on the refund path."))
		self.assertTrue(failures_about(self.run_plans(), "Context and evidence"))


class ExecutionAttemptsTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-exec-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wy(self.tmp, "docs/plans/pfct/plan.yaml", {"schema_version": 1, "items": [
			{"id": "P-001", "title": "t", "workstream": "W-01", "effort": "low",
			 "exit_test": "true", "findings": [], "capabilities": [], "depends_on": []}]})

	def run_exec(self, todo_item: dict[str, Any]) -> Any:
		_wy(self.tmp, "docs/plans/pfct/execution/todo.yaml", {
			"schema_version": 1, "run_id": "r1", "branch": "pfct/r1", "items": [todo_item]})
		report = checker.Report(self.tmp)
		checker.check_execution(report)
		return report

	def test_attempts_required(self):
		report = self.run_exec({"id": "P-001", "status": "pending"})
		self.assertTrue(failures_about(report, "attempts"))

	def test_zero_attempts_cannot_be_in_progress(self):
		report = self.run_exec({"id": "P-001", "status": "in_progress", "attempts": 0})
		self.assertTrue(failures_about(report, "attempts"))

	def test_pending_items_are_advisory_until_terminal(self):
		report = self.run_exec({"id": "P-001", "status": "pending", "attempts": 0})
		self.assertFalse(failures_about(report, "attempts"))
		self.assertTrue(any("not terminal" in a for a in report.advisories))

	def test_pending_with_zero_attempts_is_fine(self):
		report = self.run_exec({"id": "P-001", "status": "pending", "attempts": 0})
		self.assertFalse(failures_about(report, "attempts"))


class QualityBenchmarkTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-quality-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wy(self.tmp, "docs/pfct/config/quality.yaml", {
			"schema_version": 1,
			"competitors": [{"id": "C-01"}, {"id": "C-02"}],
		})

	def build(self, competitors: list[dict[str, Any]]) -> None:
		_wy(self.tmp, "docs/pfct/benchmarks.yaml", {"schema_version": 1, "benchmarks": [{
			"id": "BM-001", "capability": "x.y", "axis": "retention", "unit": "months",
			"direction": "higher_is_better", "method": "measured over 30 days of production rows",
			"noise": 0, "platform": {"value": 24}, "competitors": competitors,
		}]})
		_wy(self.tmp, "docs/pfct/quality.yaml", {"schema_version": 1, "axis": "core job", "capabilities": [
			{"key": "x.y", "verdict": "leads", "benchmark": "BM-001"}]})

	def run_quality(self):
		report = checker.Report(self.tmp)
		checker.check_quality(report)
		return report

	def test_leads_row_needs_two_competitors(self):
		self.build([{"id": "C-01", "value": 12}])
		self.assertTrue(failures_about(self.run_quality(), "at least two"))

	def test_benchmark_competitor_must_be_configured(self):
		self.build([{"id": "C-01", "value": 12}, {"id": "C-99", "value": 18}])
		self.assertTrue(failures_about(self.run_quality(), "not a configured competitor"))

	def test_valid_leads_row_passes(self):
		self.build([{"id": "C-01", "value": 12}, {"id": "C-02", "value": 18}])
		self.assertEqual(failures_about(self.run_quality(), "BM-001"), [])
		self.assertEqual(failures_about(self.run_quality(), "x.y"), [])


class ReviewsGateTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-reviews-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "docs/pfct/_phases/1.done", "phase: 1\n")

	def build(self, reviewer: str) -> None:
		_wy(self.tmp, "docs/pfct/reviews.yaml", {"schema_version": 1, "reviews": [{
			"phase": 1, "verdict": "pass", "reviewer": reviewer,
			"checked": ["a", "b"], "found": [], "fixed": [], "deferred": [],
			"residual": "counts from an earlier session could not be re-run",
		}]})

	def run_reviews(self):
		report = checker.Report(self.tmp)
		checker.check_reviews(report)
		return report

	def test_self_with_model_id_accepted(self):
		self.build("self:qwen3-test")
		self.assertFalse(failures_about(self.run_reviews(), "reviewer"))

	def test_second_opinion_needs_basis(self):
		self.build("second-opinion:qwen3-test")
		self.assertTrue(failures_about(self.run_reviews(), "second_opinion_basis"))

	def test_second_opinion_with_basis_passes(self):
		_wy(self.tmp, "docs/pfct/reviews.yaml", {"schema_version": 1, "reviews": [{
			"phase": 1, "verdict": "pass", "reviewer": "second-opinion:qwen3-test",
			"second_opinion_basis": "re-derived the two P1 severities from session ev-1 counts before reading the lane conclusions",
			"checked": ["a", "b"], "found": [], "fixed": [], "deferred": [],
			"residual": "counts from an earlier session could not be re-run",
		}]})
		self.assertFalse(failures_about(self.run_reviews(), "reviewer"))

	def test_unknown_reviewer_rejected(self):
		self.build("intern")
		self.assertTrue(failures_about(self.run_reviews(), "reviewer"))




def _inventory_domains():
	return {
		"orders": {"units": 6, "mutating": 3, "derivation": "route grouping plus schema orders",
				   "confidence": "measured", "tables": ["orders.orders"],
				   "modules": [{"name": "orders-api", "kind": "app", "path": "apps/orders",
								"components": [{"name": "order CRUD", "paths": ["apps/orders/**"],
												"subcomponents": [{"name": "pricing", "paths": ["apps/orders/pricing.py"]}]}]}]},
		"catalog": {"units": 4, "mutating": 1, "derivation": "explicit module apps/catalog",
					"confidence": "measured", "tables": ["catalog.items"],
					"modules": [{"name": "catalog", "kind": "module", "path": "apps/catalog",
								 "components": [{"name": "catalogue", "paths": ["apps/catalog/**"], "subcomponents": list[dict[str, Any]]()}]}]},
	}


class Phase0DissectionTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-phase0-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "docs/pfct/00-inventory.md", "# Inventory\n\n## Stack\n\nx\n\n## API surface\n\ny\n\n## Data layer\n\nz\n")
		_wt(self.tmp, "docs/pfct/_templates/lane.md", "# template\n")

	def build(self, api: dict[str, Any]) -> None:
		_wy(self.tmp, "docs/pfct/00-users.yaml", {
			"schema_version": 1,
			"segments": [{"id": "ops", "name": "operators", "evidence": "role guard", "strength": "measured"}],
			"jobs": [{"id": "J-1", "segment": "ops", "job": "do the job", "entry": "nav", "evidence": "route", "strength": "measured"}],
			"pains": [],
		})
		_wy(self.tmp, "docs/pfct/00-inventory.yaml", {
			"schema_version": 1, "stack": "nextjs", "api": api,
			"ui": {"total": 2, "domains": {"orders": 2}},
			"data": {"schemas": 1},
		})

	def run0(self) -> Any:
		report = checker.Report(self.tmp)
		checker.phase0(report)
		return report

	def valid_api(self):
		return {"total": 10, "mutating_total": 4, "domains": _inventory_domains(), "unassigned": list[str]()}

	def test_valid_dissection_passes(self):
		self.build(self.valid_api())
		self.assertEqual(self.run0().failures, [])

	def test_domain_units_must_sum_to_total(self):
		api = self.valid_api()
		api["total"] = 99
		self.build(api)
		self.assertTrue(failures_about(self.run0(), "sum"))

	def test_domain_requires_derivation(self):
		api = self.valid_api()
		del api["domains"]["orders"]["derivation"]
		self.build(api)
		self.assertTrue(failures_about(self.run0(), "derivation"))

	def test_domain_confidence_closed_set(self):
		api = self.valid_api()
		api["domains"]["orders"]["confidence"] = "certain"
		self.build(api)
		self.assertTrue(failures_about(self.run0(), "confidence"))

	def test_unassigned_list_required(self):
		api = self.valid_api()
		del api["unassigned"]
		self.build(api)
		self.assertTrue(failures_about(self.run0(), "unassigned"))


class Phase3ReconcileTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-phase3-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "docs/pfct/03-lanes.md", "# Lanes\n\n## Coverage debt\n\nx\n")
		_wt(self.tmp, "docs/pfct/coverage-debt.md", "# Coverage debt\n")
		_wy(self.tmp, "docs/pfct/00-inventory.yaml", {
			"schema_version": 1, "stack": "nextjs",
			"api": {"total": 10, "domains": {
				"orders": {"units": 6, "mutating": 3}, "catalog": {"units": 4, "mutating": 1},
				"legacy_reports": {"units": 0, "mutating": 0}}},
			"ui": {"total": 0, "domains": {}},
			"data": {"schemas": 1},
		})

	def lanes_yaml(self, rows: dict[str, dict[str, Any]] | None = None,
			deferred: list[str] | None = None) -> dict[str, Any]:
		if rows is None:
			rows = {
				"20": {"risk_score": 85, "sensitivity": 30, "user_impact": 15,
					   "mutation_weight": 20, "liveness_weight": 20,
					   "coverage": "deep", "domains": ["orders"]},
				"21": {"risk_score": 40, "sensitivity": 20, "user_impact": 10,
					   "mutation_weight": 10, "liveness_weight": 0,
					   "coverage": "standard", "domains": ["catalog"]},
			}
		doc: dict[str, Any] = {"schema_version": 1, "cross_cutting": list(range(10, 20)), "domain": rows}
		if deferred is not None:
			doc["deferred"] = deferred
		return doc

	def build(self, doc: dict[str, Any]) -> None:
		_wy(self.tmp, "docs/pfct/03-lanes.yaml", doc)

	def run3(self) -> Any:
		report = checker.Report(self.tmp)
		checker.phase3(report)
		return report

	def test_valid_assignment_reconciles(self):
		self.build(self.lanes_yaml(deferred=["legacy_reports"]))
		self.assertEqual(failures_about(self.run3(), "phase-3"), [])

	def test_risk_score_must_equal_components(self):
		doc = self.lanes_yaml(deferred=["legacy_reports"])
		doc["domain"]["20"]["risk_score"] = 86
		self.build(doc)
		self.assertTrue(failures_about(self.run3(), "risk_score"))

	def test_every_inventory_domain_assigned_or_deferred(self):
		self.build(self.lanes_yaml(deferred=[]))
		self.assertTrue(failures_about(self.run3(), "legacy_reports"))

	def test_lane_domain_must_exist_in_inventory(self):
		doc = self.lanes_yaml(deferred=["legacy_reports"])
		doc["domain"]["21"]["domains"] = ["catalog", "ghost"]
		self.build(doc)
		self.assertTrue(failures_about(self.run3(), "ghost"))

	def test_coverage_values_closed_set(self):
		doc = self.lanes_yaml(deferred=["legacy_reports"])
		doc["domain"]["21"]["coverage"] = "shallow"
		self.build(doc)
		self.assertTrue(failures_about(self.run3(), "coverage"))




class LedgerCheckCanaryTest(unittest.TestCase):
	"""A check on a fixed finding must still report the defect when it comes back."""

	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-canary-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		for d in ("bin", "pfct_gates"):
			shutil.copytree(os.path.join(KIT, d), os.path.join(self.tmp, d),
				ignore=shutil.ignore_patterns("__pycache__"))
		shutil.copyfile(os.path.join(KIT, "README.md"), os.path.join(self.tmp, "README.md"))
		with open(os.path.join(KIT, "docs", "pfct", "findings.yaml"), encoding="utf-8") as fh:
			self.cmds = {f["id"]: f.get("verify_cmd") for f in yaml.safe_load(fh)["findings"]}

	def defect_present(self, fid: str) -> bool:
		if KIT not in sys.path:
			sys.path.insert(0, KIT)
		from pfct_gates.verify import _run_verify_cmd  # noqa: PLC0415

		proc = _run_verify_cmd(self.cmds[fid], cwd=self.tmp)
		self.assertIsNotNone(proc, f"{fid}: verify_cmd is outside the recheck grammar")
		self.assertIn(proc.returncode, (0, 1), f"{fid}: verify_cmd errored")
		return proc.returncode == 0

	def edit(self, rel: str, fn: Callable[[str], str]) -> None:
		path = os.path.join(self.tmp, rel)
		body = ""
		if os.path.isfile(path):
			with open(path, encoding="utf-8") as fh:
				body = fh.read()
		new = fn(body)
		self.assertNotEqual(new, body)
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(new)

	def assert_canary(self, fid: str, rel: str, fn: Callable[[str], str]) -> None:
		self.assertFalse(self.defect_present(fid), f"{fid}: reported on the current tree")
		self.edit(rel, fn)
		self.assertTrue(self.defect_present(fid), f"{fid}: check cannot fail")

	def test_monolith_check_sees_an_oversized_gate_module(self):
		self.assert_canary("F10-1", "pfct_gates/big.py", lambda _b: "x = 1\n" * 2001)

	def test_shell_check_sees_a_shell_in_recheck(self):
		self.assert_canary("F20-1", "pfct_gates/verify.py",
			lambda b: b + "subprocess.run(cmd, shell=True)\n")

	def test_exit_token_check_sees_the_gate_drop_the_token(self):
		self.assert_canary("F20-2", "pfct_gates/execution.py",
			lambda b: b.replace("r.ok(_exit_token_ok(", "r.ok(bool("))


class LensRegistryTest(unittest.TestCase):
	def test_every_lens_has_a_narrative_diagram(self):
		missing = [lid for lid, _ in GENERATOR_LENSES if lid not in LENS_DIAGRAMS]
		self.assertEqual(missing, [])
		self.assertEqual(len({lid for lid, _ in GENERATOR_LENSES}), len(GENERATOR_LENSES))

	def test_every_lens_has_a_prompt_section(self):
		body = open(os.path.join(KIT, "prompts", "innovation.md"), encoding="utf-8").read().lower()
		for lid, pat in GENERATOR_LENSES:
			self.assertTrue(re.search(pat, body), lid)


class DomainLaneDeepeningTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-deepen-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		os.makedirs(os.path.join(self.tmp, "docs", "pfct"), exist_ok=True)
		with open(os.path.join(KIT, "schemas", "lane-exemplar.example.md"), encoding="utf-8") as fh:
			self.exemplar = fh.read()

	def build(self, body: str) -> str:
		path = os.path.join(self.tmp, "docs", "pfct", "20-billing.md")
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)
		_wt(self.tmp, "docs/pfct/diagrams/20-billing-architecture.svg", _svg_bytes("architecture"))
		_wt(self.tmp, "docs/pfct/diagrams/20-billing-control-flow.svg", _svg_bytes("control-flow"))
		write_narratives(self.tmp, "20-billing", body)
		return path

	def run_lane(self, body: str) -> Any:
		return self.check(self.build(body))

	def check(self, path: str) -> Any:
		report = checker.Report(self.tmp)
		checker.check_lane(report, 20, path)
		return report

	def test_exemplar_passes_with_deepening_sections(self):
		self.assertEqual(self.run_lane(self.exemplar).failures, [])

	def test_deepening_columns_are_advised_not_required(self):
		# The exemplar carries all nine columns: no advisory.
		report = self.run_lane(self.exemplar)
		self.assertEqual(report.failures, [])
		self.assertFalse(any('deepened columns' in a for a in report.advisories), report.advisories)
		# Drop the three deepened columns: still valid, with one advisory.
		sec = self.exemplar.split("### Innovation analysis", 1)[1].split("\n### ", 1)[0]
		out = []
		for ln in sec.splitlines():
			if ln.startswith("|"):
				cells = ln.strip().strip("|").split("|")
				ln = "|" + "|".join(cells[:6]) + "|"
			out.append(ln)
		report = self.run_lane(self.exemplar.replace(sec, "\n".join(out)))
		self.assertEqual(report.failures, [])
		self.assertTrue(any('deepened columns' in a for a in report.advisories), report.advisories)

	def narrative_failures(self, name: str, old: str, new: str) -> list[str]:
		path = self.build(self.exemplar)
		target = os.path.join(self.tmp, "docs", "pfct", "innovation", "20-billing", name)
		with open(target, encoding="utf-8") as fh:
			before = fh.read()
		self.assertIn(old, before)
		with open(target, "w", encoding="utf-8") as fh:
			fh.write(before.replace(old, new, 1))
		return failures_about(self.check(path), "narrative")

	def test_narrative_file_per_lens_and_overview_is_required(self):
		for name in ("wardley.md", "README.md"):
			path = self.build(self.exemplar)
			os.remove(os.path.join(self.tmp, "docs", "pfct", "innovation", "20-billing", name))
			self.assertTrue(failures_about(self.check(path), name))

	def test_narrative_sections_and_provenance_are_required(self):
		self.assertTrue(self.narrative_failures("jtbd.md", "## Options considered", "## Choices"))
		self.assertTrue(self.narrative_failures("jtbd.md", "## Method\n\n" + " ".join(["observed"] * 30), "## Method\n\nthin"))
		self.assertTrue(self.narrative_failures("jtbd.md", "**Provenance:** recorded", ""))
		self.assertTrue(self.narrative_failures("jtbd.md", "**Provenance:** recorded", "**Provenance:** reconstructed"))

	def test_narrative_diagram_belongs_to_the_framework(self):
		self.assertTrue(self.narrative_failures("wardley.md", "```mermaid", "```text"))
		self.assertTrue(self.narrative_failures("wardley.md", "quadrantChart", "flowchart"))
		self.assertTrue(self.narrative_failures("wardley.md", "genesis", "start"))

	def test_narrative_outcomes_must_match_the_pool(self):
		self.build(self.exemplar)
		target = os.path.join(self.tmp, "docs", "pfct", "innovation", "20-billing", "jtbd.md")
		with open(target, encoding="utf-8") as fh:
			row = next(ln for ln in fh.read().splitlines() if ln.startswith("| ") and "| Verdict |" not in ln)
		candidate, verdict = [c.strip() for c in row.strip("|").split("|")]
		self.assertTrue(self.narrative_failures("jtbd.md", row + "\n", ""))
		self.assertTrue(self.narrative_failures("jtbd.md", row, row + "\n| Invented idea | kept |"))
		other = "rejected because it was not wanted" if verdict.startswith("kept") else "kept"
		self.assertTrue(self.narrative_failures("jtbd.md", row, f"| {candidate} | {other} |"))

	def test_narrative_overview_counts_and_links_match_the_pool(self):
		self.assertTrue(self.narrative_failures("README.md", "**Pool:** ", "**Pool:** 9"))
		self.assertTrue(self.narrative_failures("README.md", "(wardley.md)", "(gone.md)"))

	def test_missing_uiux_section_fails(self):
		body = self.exemplar.replace("## UI/UX analysis", "## Interface notes")
		self.assertTrue(failures_about(self.run_lane(body), "UI/UX"))

	def test_missing_innovation_section_fails(self):
		body = self.exemplar.replace("### Innovation analysis", "### Future ideas")
		self.assertTrue(failures_about(self.run_lane(body), "Innovation"))

	def innovation_rows(self, body: str) -> list[str]:
		sec = body.split("### Innovation analysis", 1)[1].split("\n### ", 1)[0]
		return [ln for ln in sec.splitlines() if ln.startswith("| ") and not ln.startswith("| Candidate")]

	def test_framework_names_without_a_pool_fail(self):
		# The old gate passed any section that mentioned TRIZ or Kano.
		sec = self.exemplar.split("### Innovation analysis", 1)[1].split("\n### ", 1)[0]
		body = self.exemplar.replace(sec, "\n\nTRIZ contradiction resolved; Kano says delighter; ERRC raise.\n\n")
		self.assertTrue(failures_about(self.run_lane(body), "candidate pool table"))

	def test_pool_below_floor_fails(self):
		body = self.exemplar
		for row in self.innovation_rows(body)[22:]:
			body = body.replace(row + "\n", "", 1)
		self.assertTrue(failures_about(self.run_lane(body), "at least 40"))

	def test_kept_below_floor_fails_and_rejection_does_not_lower_it(self):
		body = self.exemplar
		kept = [r for r in self.innovation_rows(self.exemplar) if r.split("|")[6].strip() == "kept"]
		for row in kept[:len(kept) - 19]:
			body = body.replace(row, row.replace("| kept |", "| rejected because it was turned away |", 1), 1)
		self.assertTrue(failures_about(self.run_lane(body), "at least 20 per domain"))

	def test_silent_lens_fails_and_a_stated_reason_passes(self):
		rows = [r for r in self.innovation_rows(self.exemplar) if "Wardley" in r]
		body = self.exemplar
		for row in rows:
			body = body.replace(row, row.replace("Wardley (webhooks now a commodity), ", "").replace("Wardley", "analogy"), 1)
		self.assertTrue(failures_about(self.run_lane(body), "wardley"))
		reason = "\n- No candidate from Wardley mapping: every component in the refund chain is already a product or commodity.\n"
		body = body.replace("| Candidate | Pain |", reason.strip() + "\n\n| Candidate | Pain |", 1)
		self.assertFalse(failures_about(self.run_lane(body), "wardley"))

	def test_kept_candidate_without_evidence_fails(self):
		row = next(r for r in self.innovation_rows(self.exemplar) if r.split("|")[6].strip() == "kept")
		cells = row.split("|")
		cells[4] = " a hunch "
		body = self.exemplar.replace(row, "|".join(cells), 1)
		self.assertTrue(failures_about(self.run_lane(body), "cites no source"))

	def test_rejected_candidate_without_reason_fails(self):
		row = next(r for r in self.innovation_rows(self.exemplar) if "| rejected because" in r)
		body = self.exemplar.replace(row, row.split("| rejected because")[0] + "| rejected |", 1)
		self.assertTrue(failures_about(self.run_lane(body), "gives no reason"))

	def test_pain_id_must_exist_in_users_file(self):
		_wt(self.tmp, "docs/pfct/00-users.yaml", "pains:\n  - id: P-1\njobs:\n  - id: J-1\n")
		self.assertTrue(failures_about(self.run_lane(self.exemplar), "J-2, not in 00-users.yaml"))

	def test_files_in_scope_must_match_table(self):
		body = self.exemplar.replace("files_in_scope: 6", "files_in_scope: 99")
		self.assertTrue(failures_about(self.run_lane(body), "files_in_scope"))

	def test_sota_requirement_needs_source_tag(self):
		body = self.exemplar.replace(
			"13. A refund against a charge that was itself refunded in part states the remaining refundable balance in its response (competitors: src-competitor-refund-docs).",
			"13. A refund against a partially refunded charge states the remaining refundable balance in its response.")
		self.assertTrue(failures_about(self.run_lane(body), "source"))


class UsersArtifactTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-users-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "docs/pfct/00-inventory.md", "# Inventory\n\n## Stack\n\nx\n\n## API surface\n\ny\n\n## Data layer\n\nz\n")
		_wt(self.tmp, "docs/pfct/_templates/lane.md", "# template\n")
		_wy(self.tmp, "docs/pfct/00-inventory.yaml", {
			"schema_version": 1, "stack": "nextjs",
			"api": {"total": 1, "domains": {"orders": {"units": 1, "mutating": 0, "derivation": "rung 2",
						"confidence": "measured", "tables": list[str]()}}, "unassigned": []},
			"ui": {"total": 0, "domains": {}}, "data": {"schemas": 1},
		})

	def valid_users(self) -> dict[str, Any]:
		return {
			"schema_version": 1,
			"segments": [{"id": "ops", "name": "support operators", "evidence": "role guard in apps/web/lib/auth", "strength": "measured"}],
			"jobs": [{"id": "J-1", "segment": "ops", "job": "refund a duplicate charge", "entry": "order page refund button", "evidence": "console route", "strength": "measured"}],
			"pains": [{"id": "P-1", "job": "J-1", "statement": "nightly refunds cannot be attributed", "evidence": "221 null operator rows", "strength": "measured"}],
		}

	def run0(self) -> Any:
		report = checker.Report(self.tmp)
		checker.phase0(report)
		return report

	def build(self, users: dict[str, Any]) -> None:
		_wy(self.tmp, "docs/pfct/00-users.yaml", users)

	def test_valid_users_passes(self):
		self.build(self.valid_users())
		self.assertEqual(failures_about(self.run0(), "00-users"), [])

	def test_missing_users_file_fails(self):
		self.assertTrue(failures_about(self.run0(), "00-users"))

	def test_segment_needs_evidence(self):
		users = self.valid_users()
		users["segments"][0]["evidence"] = ""
		self.build(users)
		self.assertTrue(failures_about(self.run0(), "evidence"))

	def test_job_segment_must_exist(self):
		users = self.valid_users()
		users["jobs"][0]["segment"] = "ghost"
		self.build(users)
		self.assertTrue(failures_about(self.run0(), "ghost"))




def _svg_bytes(label: str) -> str:
	return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
			f"<title>{label}</title>" + "<!-- diagram -->" * 40 + "</svg>\n")


class DomainDocumentationTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-domaindoc-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		os.makedirs(os.path.join(self.tmp, "docs", "pfct", "diagrams"), exist_ok=True)
		with open(os.path.join(KIT, "schemas", "lane-exemplar.example.md"), encoding="utf-8") as fh:
			self.exemplar = fh.read()

	def build(self, body: str, svgs: Sequence[str] = ("architecture", "control-flow")) -> str:
		path = os.path.join(self.tmp, "docs", "pfct", "20-billing.md")
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)
		for kind in svgs:
			_wt(self.tmp, f"docs/pfct/diagrams/20-billing-{kind}.svg", _svg_bytes(kind))
		write_narratives(self.tmp, "20-billing", body)
		return path

	def run_lane(self, body: str, svgs: Sequence[str] = ("architecture", "control-flow")) -> Any:
		path = self.build(body, svgs)
		report = checker.Report(self.tmp)
		checker.check_lane(report, 20, path)
		return report

	def test_exemplar_documentation_passes(self):
		self.assertEqual(self.run_lane(self.exemplar).failures, [])

	def test_missing_deepening_pass_fails(self):
		body = self.exemplar.replace("## Deepening pass", "## Further checks")
		self.assertTrue(failures_about(self.run_lane(body), "Deepening"))

	def test_missing_theoretical_underpinnings_fails(self):
		body = self.exemplar.replace("## Theoretical underpinnings", "## Background")
		self.assertTrue(failures_about(self.run_lane(body), "Theoretical"))

	def test_architecture_needs_two_mermaid_diagrams(self):
		body = self.exemplar.replace("```mermaid\nsequenceDiagram", "```text\nsequenceDiagram")
		self.assertTrue(failures_about(self.run_lane(body), "mermaid"))

	def test_rendered_svgs_required(self):
		report = self.run_lane(self.exemplar, svgs=("architecture",))
		self.assertTrue(failures_about(report, "svg"))

	def test_theory_without_mathematical_elucidation_warns(self):
		body = self.exemplar.replace("O(1)", "constant-time")
		report = self.run_lane(body)
		self.assertFalse(failures_about(report, "mathematical"))
		self.assertTrue(any("mathematical" in a for a in report.advisories))

	def test_theory_needs_conformance_table(self):
		lines = self.exemplar.splitlines()
		start = next(i for i, line in enumerate(lines) if line.startswith("## Theoretical"))
		end = next(i for i, line in enumerate(lines) if line.startswith("## Architecture"))
		body = "\n".join(lines[:start] + [line for line in lines[start:end] if not line.startswith("|")] + lines[end:])
		self.assertTrue(failures_about(self.run_lane(body), "conformance table"))


class Phase6DocumentationTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-phase6-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "docs/pfct/91-workstreams.md", "# Workstreams\n")
		_wt(self.tmp, "docs/pfct/diagrams/90-platform.svg", _svg_bytes("platform"))

	def arch_body(self, with_mermaid: bool = True) -> str:
		diagram = ("```mermaid\ngraph TD\n  A[Console] --> B[Billing]\n  B --> C[Ledger]\n```\n"
				   if with_mermaid else "The graph is described in prose only.\n")
		table = ("| Domain | Hotspots | Duplication | Maintainability driver |\n|---|---|---|---|\n"
				 "| billing | 2 files over 90% of churn | idempotency in 2 lanes | shared kernel extraction |\n")
		return (
			"# Architecture\n\n"
			"## Dependency graph\n\n" + diagram + table
			+ "The dependency graph derives from the Phase 0 component map, with the shared kernel owned by lane 10 "
			"and every cross-domain edge counted from import sites in code. Edges into the kernel are the extraction "
			"candidates for the programme backlog, in dependency order rather than severity order.\n\n"
			"## Programme backlog\n\n"
			"The programme backlog sequences shared services before the domain work that consumes them, because a "
			"consumer built against a provisional interface costs a second migration. Each item names its owner "
			"lane, its consumer lanes, and the exit criterion that proves the service exists before consumers depend on it.\n\n"
			"## Non-goals\n\n"
			"Non-goals are recorded so nobody rebuilds what already works: the existing audit trail in lane 10 stays, "
			"the nightly job stays a job and is not rebuilt as a service, and no new message bus is introduced for "
			"workloads the current queue already carries within its latency budget.\n"
		)

	def build(self, arch: str | None = None, duplicates: list[dict[str, Any]] | None = None,
			with_svg: bool = True) -> None:
		_wt(self.tmp, "docs/pfct/90-architecture.md", arch or self.arch_body())
		_wy(self.tmp, "docs/pfct/90-services.yaml", {"schema_version": 1, "services": [
			{"id": "S-01", "owner_lane": 10, "consumer_lanes": [20]}]})
		if duplicates is None:
			duplicates = [{"capability": "idempotency key", "service": "S-02", "rule": 2,
						   "members": [{"lane": 20, "row": 2, "name": "Idempotent refund"},
									   {"lane": 21, "row": 1, "name": "Idempotent order"}]}]
		_wy(self.tmp, "docs/pfct/90-dedup.yaml", {"schema_version": 1, "duplicates": duplicates})
		if not with_svg:
			os.remove(os.path.join(self.tmp, "docs/pfct/diagrams/90-platform.svg"))

	def run6(self) -> Any:
		report = checker.Report(self.tmp)
		checker.phase6(report)
		return report

	def test_valid_phase6_documentation_passes(self):
		self.build()
		self.assertEqual(self.run6().failures, [])

	def test_platform_diagram_mermaid_required(self):
		self.build(arch=self.arch_body(with_mermaid=False))
		self.assertTrue(failures_about(self.run6(), "mermaid"))

	def test_platform_svg_required(self):
		self.build(with_svg=False)
		self.assertTrue(failures_about(self.run6(), "svg"))

	def test_duplicate_row_needs_two_lanes(self):
		self.build(duplicates=[{"capability": "one lane only", "service": "S-09", "rule": 2,
								"members": [{"lane": 20, "row": 1, "name": "Solo"}]}])
		self.assertTrue(failures_about(self.run6(), "lanes"))




class SecretsGateTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-secrets-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def run_secrets(self):
		report = checker.Report(self.tmp)
		checker.check_secrets(report)
		return report

	def test_raw_archived_bytes_are_not_scanned(self):
		# Fetched vendor HTML is evidence, byte-identical by sha256 design; a
		# credential-shaped string in vendor page script is their publication,
		# not a secret this run wrote or can rotate.
		_wt(self.tmp, "docs/research/sources/raw/vendor.html",
			"<script>var api_key=\"ea11y-99ef0123456789abcdef0123456789\"</script>\n")
		self.assertEqual(self.run_secrets().failures, [])

	def test_authored_extract_is_scanned(self):
		_wt(self.tmp, "docs/research/sources/vendor.md",
			"api_key=\"ea11y-99ef0123456789abcdef0123456789\"\n")
		self.assertTrue(failures_about(self.run_secrets(), "secrets"))




class AiNativeTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-ainative-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		os.makedirs(os.path.join(self.tmp, "docs", "pfct", "diagrams"), exist_ok=True)
		with open(os.path.join(KIT, "schemas", "lane-exemplar.example.md"), encoding="utf-8") as fh:
			self.exemplar = fh.read()
		write_narratives(self.tmp, "20-billing", self.exemplar)
		_wt(self.tmp, "docs/pfct/diagrams/20-billing-architecture.svg", _svg_bytes("architecture"))
		_wt(self.tmp, "docs/pfct/diagrams/20-billing-control-flow.svg", _svg_bytes("control-flow"))

	def run_lane(self, body: str) -> Any:
		path = os.path.join(self.tmp, "docs", "pfct", "20-billing.md")
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)
		report = checker.Report(self.tmp)
		checker.check_lane(report, 20, path)
		return report

	def test_exemplar_ai_native_passes(self):
		self.assertEqual(self.run_lane(self.exemplar).failures, [])

	def test_missing_ai_native_section_fails(self):
		body = self.exemplar.replace("### AI-native analysis", "### Automation ideas")
		self.assertTrue(failures_about(self.run_lane(body), "AI-native"))

	def test_token_economics_must_be_addressed(self):
		body = self.exemplar.replace("token", "budget").replace("Token", "Budget")
		self.assertTrue(failures_about(self.run_lane(body), "token"))

	def test_intelligence_must_serve_a_named_job_or_pain(self):
		body = self.exemplar.replace("P-1", "users").replace("P-2", "users").replace("J-1", "users").replace("J-2", "users")
		self.assertTrue(failures_about(self.run_lane(body), "00-users"))

	def test_ai_native_needs_component_table(self):
		lines = self.exemplar.splitlines()
		start = next(i for i, line in enumerate(lines) if line.startswith("### AI-native"))
		end = next(i for i, line in enumerate(lines) if line.startswith("## Audit status"))
		body = "\n".join(lines[:start] + [line for line in lines[start:end] if not line.startswith("|")] + lines[end:])
		self.assertTrue(failures_about(self.run_lane(body), "table"))




class UnitRegistryTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-units-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		os.makedirs(os.path.join(self.tmp, "docs", "pfct", "diagrams"), exist_ok=True)
		with open(os.path.join(KIT, "schemas", "lane-exemplar.example.md"), encoding="utf-8") as fh:
			self.exemplar = fh.read()
		write_narratives(self.tmp, "20-billing", self.exemplar)
		_wt(self.tmp, "docs/pfct/diagrams/20-billing-architecture.svg", _svg_bytes("architecture"))
		_wt(self.tmp, "docs/pfct/diagrams/20-billing-control-flow.svg", _svg_bytes("control-flow"))

	def run_lane(self, body: str) -> Any:
		path = os.path.join(self.tmp, "docs", "pfct", "20-billing.md")
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)
		report = checker.Report(self.tmp)
		checker.check_lane(report, 20, path)
		return report

	def test_exemplar_unit_registry_passes(self):
		self.assertEqual(self.run_lane(self.exemplar).failures, [])

	def test_missing_unit_registry_fails(self):
		body = self.exemplar.replace("### Unit registry", "### Scope notes")
		self.assertTrue(failures_about(self.run_lane(body), "Unit registry"))

	def test_unit_registry_needs_rows(self):
		lines = self.exemplar.splitlines()
		start = next(i for i, line in enumerate(lines) if line.startswith("### Unit registry"))
		end = next(i for i, line in enumerate(lines) if line.startswith("## SOTA baseline"))
		body = "\n".join(lines[:start] + [line for line in lines[start:end] if not line.startswith("|")] + lines[end:])
		self.assertTrue(failures_about(self.run_lane(body), "Unit registry"))


class Phase0ModulesTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-modules-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "docs/pfct/00-inventory.md", "# Inventory\n\n## Stack\n\nx\n\n## API surface\n\ny\n\n## Data layer\n\nz\n")
		_wt(self.tmp, "docs/pfct/_templates/lane.md", "# template\n")
		_wy(self.tmp, "docs/pfct/00-users.yaml", {
			"schema_version": 1,
			"segments": [{"id": "ops", "name": "operators", "evidence": "role guard", "strength": "measured"}],
			"jobs": [{"id": "J-1", "segment": "ops", "job": "do the job", "entry": "nav", "evidence": "route", "strength": "measured"}],
			"pains": [],
		})

	def build(self, domains: dict[str, Any]) -> None:
		_wy(self.tmp, "docs/pfct/00-inventory.yaml", {
			"schema_version": 1, "stack": "nextjs",
			"api": {"total": 1, "domains": domains, "unassigned": []},
			"ui": {"total": 0, "domains": {}}, "data": {"schemas": 1},
		})

	def run0(self) -> Any:
		report = checker.Report(self.tmp)
		checker.phase0(report)
		return report

	def test_domain_without_modules_fails(self):
		domains = {"orders": {"units": 1, "mutating": 0, "derivation": "rung 2",
							  "confidence": "measured", "tables": list[str]()}}
		self.build(domains)
		self.assertTrue(failures_about(self.run0(), "modules"))

	def test_module_without_components_fails(self):
		domains = {"orders": {"units": 1, "mutating": 0, "derivation": "rung 2",
							  "confidence": "measured", "tables": list[str](),
							  "modules": [{"name": "orders-api", "path": "apps/orders",
										   "components": list[dict[str, Any]]()}]}}
		self.build(domains)
		self.assertTrue(failures_about(self.run0(), "components"))




SYNTH_PARAGRAPH = (
	"The evidence reviewed for this topic converges on a small set of load-bearing claims, "
	"each traced to archived sources in the registry with quoted passages and stated limits, "
	"so a reader can re-derive every conclusion without reopening the underlying documents. "
	"Effects are reported with rates such as recall >= 0.9 on the held-out set.\n"
)


def synthesis_body(drop_heading: str | None = None) -> str:
	parts = []
	for heading in checker.SYNTHESIS_HEADINGS:
		if heading == drop_heading:
			continue
		parts.append(f"{heading}\n\n{SYNTH_PARAGRAPH}\n{SYNTH_PARAGRAPH}")
	return "# Synthesis\n\n" + "\n".join(parts)


class _SynthesisFixture(unittest.TestCase):
	def setUp(self) -> None:
		self.tmp = tempfile.mkdtemp(prefix="pfct-synth-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wy(self.tmp, "docs/research/sources.yaml", {"schema_version": 1, "sources": []})
		_wt(self.tmp, "docs/research/sources/INDEX.md", "# Source archive index\n")
		_wy(self.tmp, "docs/research/findings.yaml", {"schema_version": 1, "findings": []})
		note = ["# Competitive landscape\n"]
		for heading in checker.RESEARCH_SECTIONS:
			note.append(f"{heading}\n\n{SYNTH_PARAGRAPH}\n")
		_wt(self.tmp, "docs/research/competitive-landscape/README.md", "\n".join(note))

	def run_research(self) -> Any:
		report = checker.Report(self.tmp)
		checker.check_research(report)
		return report


class SynthesisGateTest(_SynthesisFixture):
	def test_valid_synthesis_passes(self):
		_wt(self.tmp, "docs/research/competitive-landscape/SYNTHESIS.md", synthesis_body())
		self.assertEqual(failures_about(self.run_research(), "SYNTHESIS"), [])

	def test_synthesis_theory_without_mathematical_elucidation_warns(self):
		_wt(self.tmp, "docs/research/competitive-landscape/SYNTHESIS.md",
			synthesis_body().replace(">= 0.9", "well above the bar"))
		report = self.run_research()
		self.assertFalse(failures_about(report, "mathematical"))
		self.assertTrue(any("mathematical" in a for a in report.advisories))

	def test_missing_synthesis_fails(self):
		self.assertTrue(failures_about(self.run_research(), "SYNTHESIS"))

	def test_synthesis_needs_historical_context(self):
		_wt(self.tmp, "docs/research/competitive-landscape/SYNTHESIS.md",
			synthesis_body(drop_heading="## Historical context and evolution"))
		self.assertTrue(failures_about(self.run_research(), "Historical"))


class PaperAndSotaGateTest(_SynthesisFixture):

	PAPER = {"id": "src-p", "kind": "paper", "tier": "T2", "url": "https://arxiv.org/abs/1", "fetched": "2026-12-22",
		"archive": "docs/research/sources/p.md", "tested": "self_reported", "credibility": 0.55,
		"tested_note": "The authors' own evaluation on their data.", "publisher_sells": False}
	SOTA = {k: "not reported" for k in ("task", "metric", "compared_with", "measured_by", "as_of", "noise", "cost",
		"conditions", "licence", "recheck_by")}
	BOARD = {**{k: v for k, v in PAPER.items() if k not in ("tested", "tested_note")}, "kind": "benchmark", "credibility": 0.85}

	def failures(self, source: dict[str, Any] | None = None,
			sota: dict[str, str] | str | None = None) -> list[str]:
		_wy(self.tmp, "docs/research/sources.yaml", {"schema_version": 1, "sources": [source] if source else []})
		if sota is not None:
			_wy(self.tmp, "docs/research/findings.yaml", {"schema_version": 1, "findings": [
				{"id": "F-1", "status": "unresolved", "sources": ["src-p"], "sota": sota}]})
		return self.run_research().failures

	def about(self, word: str, **kw: Any) -> list[str]:
		return [f for f in self.failures(**kw) if word in f]

	def test_graded_paper_passes(self):
		for word in ("tested", "ceiling", "publisher_sells"):
			self.assertEqual(self.about(word, source=self.PAPER), [])

	def test_paper_needs_grade_note_and_seller_flag(self):
		for key in ("tested", "tested_note", "publisher_sells"):
			source = {k: v for k, v in self.PAPER.items() if k != key}
			self.assertTrue(self.about(f"src-p: paper needs {key}", source=source), key)

	def test_grade_caps_credibility(self):
		self.assertTrue(self.about("ceiling", source={**self.PAPER, "credibility": 0.7}))
		self.assertEqual(self.about("ceiling", source={**self.PAPER, "credibility": 0.7, "tested": "shared_benchmark"}), [])

	def test_benchmark_is_capped_lower_when_its_runners_compete(self):
		self.assertEqual(self.about("ceiling", source=self.BOARD), [])
		self.assertTrue(self.about("ceiling", source={**self.BOARD, "publisher_sells": True}))
		self.assertEqual(self.about("ceiling", source={**self.BOARD, "publisher_sells": True, "credibility": 0.75}), [])

	def test_benchmark_must_say_whether_its_runners_compete(self):
		source = {k: v for k, v in self.BOARD.items() if k != "publisher_sells"}
		self.assertTrue(self.about("src-p: benchmark needs publisher_sells", source=source))

	def test_sota_claim_needs_every_field(self):
		self.assertEqual(self.about("sota", source=self.PAPER, sota=self.SOTA), [])
		for bad in ({**self.SOTA, "noise": ""}, {k: v for k, v in self.SOTA.items() if k != "noise"}):
			self.assertTrue(self.about("F-1: sota claim is missing ['noise']", source=self.PAPER, sota=bad))
		self.assertTrue(self.about("F-1: sota must be a mapping", source=self.PAPER, sota="best"))


SLOP_PARAGRAPH = (
	"The implementation follows the item steps in order, reuses the existing helper from the shared module, "
	"and keeps the change inside the declared files with tests pinning exact expected values for every case named."
)


class SlopGateTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-slop-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def git(self, *args: str) -> subprocess.CompletedProcess[str]:
		return subprocess.run(["git", "-C", self.tmp, *args], check=True,
							  capture_output=True, text=True)

	def write(self, relpath: str, body: str) -> None:
		path = os.path.join(self.tmp, relpath)
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)

	def item_file(self, declared: list[str]) -> None:
		rows = "\n".join(f"| `{p}` | modified |" for p in declared)
		body = "# P-001\n"
		for heading in checker.ITEM_SECTIONS:
			body += f"\n{heading}\n\n{SLOP_PARAGRAPH}\n"
			if heading == "## Files touched":
				body += f"| Path | Change |\n|---|---|\n{rows}\n"
			if heading == "## Decisions closed":
				body += "| Decision | Chosen | Rejected | Why |\n|---|---|---|---|\n| a | b | c | d |\n| e | f | g | h |\n"
		self.write("docs/plans/pfct/items/P-001.md", body)

	def build(self, item_change: str, test_change: str | None = None, slop_report: bool = True,
			quality_output: str = "ruff ok; pyrefly ok", code_review: bool = True) -> None:
		self.git("init", "-q")
		self.git("config", "user.email", "t@example.com")
		self.git("config", "user.name", "t")
		self.write("src/a.py", "def total():\n    return 1\n")
		self.write("tests/test_a.py", "def test_total():\n    assert total() == 1\n")
		self.git("add", "-A")
		self.git("commit", "-qm", "base")
		self.write("src/a.py", item_change)
		if test_change is not None:
			self.write("tests/test_a.py", test_change)
		declared = ["src/a.py"] + (["tests/test_a.py"] if test_change is not None else [])
		self.git("add", "-A")
		self.git("commit", "-qm", "pfct(P-001): work")
		sha = self.git("rev-parse", "HEAD").stdout.strip()
		self.item_file(declared)
		_wy(self.tmp, "docs/pfct/findings.yaml", {"schema_version": 1, "findings": [
			{"id": "F20-1", "severity": "P1", "status": "fixed", "verify_cmd": "true",
			 "history": [{"status": "fixed"}]}]})
		_wy(self.tmp, "docs/plans/pfct/plan.yaml", {"schema_version": 1, "items": [{
			"id": "P-001", "title": "work", "workstream": "W-01", "effort": "low",
			"exit_test": "true", "owner": "t", "findings": ["F20-1"],
			"capabilities": [], "depends_on": []}]})
		_wt(self.tmp, "docs/plans/pfct/W-01.md", "# W-01\n")
		_wy(self.tmp, "docs/plans/pfct/execution/todo.yaml", {
			"schema_version": 1, "run_id": "r1", "branch": "pfct/r1", "items": [
				{"id": "P-001", "status": "done", "attempts": 1,
				 "commit": sha, "exit_output": "exit=0 ok", "quality_output": quality_output, "blocker": None}]})
		report = "# Execution report\n\n## P-001\n\nrecheck passed, exit test green.\n"
		if slop_report:
			report += "\n## Slop audit\n\nNo markers in the diff; assertions added, none removed.\n"
		if code_review:
			report += "\nCode review: diff read line by line (reviewer: self:qwen-test); no sensitive paths touched.\n"
		_wt(self.tmp, "docs/plans/pfct/execution/report.md", report)

	def run_exec(self) -> Any:
		report = checker.Report(self.tmp)
		checker.check_execution(report)
		return report

	def test_clean_diff_passes(self):
		self.build("def total():\n    return 2\n")
		self.assertEqual(failures_about(self.run_exec(), "slop"), [])

	def test_debug_and_todo_markers_fail(self):
		self.build("def total():\n    # TODO remove this\n    breakpoint()\n    return 2\n")
		self.assertTrue(failures_about(self.run_exec(), "slop"))

	def test_weakened_test_fails(self):
		self.build("def total():\n    return 2\n",
				   test_change="def test_total():\n    pass\n")
		self.assertTrue(failures_about(self.run_exec(), "assertion"))

	def test_done_without_quality_output_fails(self):
		self.build("def total():\n    return 2\n", quality_output="")
		self.assertTrue(failures_about(self.run_exec(), "quality_output"))

	def test_credential_in_diff_fails(self):
		self.build("def total():\n    api_key = \"sk-live-1234567890abcdef1234567890\"\n    return 2\n")
		self.assertTrue(failures_about(self.run_exec(), "credential"))

	def test_debug_output_in_product_code_fails(self):
		self.build("def total():\n    console.log(\"debug\")\n    return 2\n")
		self.assertTrue(failures_about(self.run_exec(), "slop"))

	def test_debug_output_in_tests_is_not_slop(self):
		self.build("def total():\n    return 2\n",
				   test_change="def test_total():\n    console.log(\"debug\")\n    assert total() == 2\n")
		self.assertEqual(failures_about(self.run_exec(), "slop"), [])

	def test_report_needs_named_reviewer(self):
		self.build("def total():\n    return 2\n")
		_wt(self.tmp, "docs/plans/pfct/execution/report.md",
			"# Execution report\n\n## P-001\n\nrecheck passed. Code review happened somehow.\n\n## Slop audit\n\nclean.\n")
		self.assertTrue(failures_about(self.run_exec(), "reviewer"))

	def test_report_needs_code_review(self):
		self.build("def total():\n    return 2\n", code_review=False)
		self.assertTrue(failures_about(self.run_exec(), "code review"))

	def test_report_needs_slop_audit(self):
		self.build("def total():\n    return 2\n", slop_report=False)
		self.assertTrue(failures_about(self.run_exec(), "slop audit"))




class RationalizationCompletenessTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-rat-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		self.strict = False
		_wt(self.tmp, "src/exists.py", "# exists\n")
		_wy(self.tmp, "docs/pfct/findings.yaml", {"schema_version": 1, "findings": [
			valid_finding(), valid_finding(id="F20-9", severity="P2")]})
		_wy(self.tmp, "docs/pfct/capability-taxonomy.yaml", {"schema_version": 1, "keys": []})
		_wy(self.tmp, "docs/plans/pfct/plan.yaml", {"schema_version": 1, "items": [{
			"id": "P-001", "title": "work", "workstream": "W-01", "effort": "low",
			"exit_test": "rg -q needle src", "owner": "t", "findings": ["F20-1", "F20-9"],
			"capabilities": [], "depends_on": []}]})
		_wt(self.tmp, "docs/plans/pfct/W-01.md", "# W-01\n\n" + PLAN_PARAGRAPH)
		_wt(self.tmp, "docs/plans/pfct/milestones.md", "# Milestones\n")
		_wt(self.tmp, "docs/plans/pfct/README.md", "# Plan\n")
		_wt(self.tmp, "docs/plans/pfct/items/P-001.md",
			plan_item_body("| `src/exists.py` | modified |\n"))

	def rationalization(self, mention: bool = True) -> None:
		parts = []
		for heading in ("## Completeness", "## Correctness", "## Implementability",
						"## Reliability", "## Robustness", "## Detail"):
			extra = ""
			if heading == "## Completeness" and mention:
				extra = "F20-9 deferred with reason: P2 cosmetic copy issue, covered by coverage-debt entry.\n\n"
			parts.append(f"{heading}\n\n{extra}{PLAN_PARAGRAPH}\n{PLAN_PARAGRAPH}")
		_wt(self.tmp, "docs/plans/pfct/rationalization.md", "# Rationalization\n\n" + "\n".join(parts))

	def run_plans(self) -> Any:
		report = checker.Report(self.tmp, strict=self.strict)
		checker.check_plans(report)
		return report

	def test_strict_requires_rationalization(self):
		self.strict = True
		self.assertTrue(failures_about(self.run_plans(), "rationalization"))

	def _set_plan_findings(self, ids: list[str]) -> None:
		_wy(self.tmp, "docs/plans/pfct/plan.yaml", {"schema_version": 1, "items": [{
			"id": "P-001", "title": "work", "workstream": "W-01", "effort": "low",
			"exit_test": "rg -q needle src", "owner": "t", "findings": ids,
			"capabilities": [], "depends_on": []}]})

	def test_valid_rationalization_with_deferral_ledger_passes(self):
		self.strict = True
		self.rationalization(mention=True)
		report = self.run_plans()
		self.assertFalse(failures_about(report, "rationalization"))
		self.assertFalse(failures_about(report, "F20-9"))

	def test_uncovered_p2_fails_even_when_recorded_as_deferred(self):
		self._set_plan_findings(["F20-1"])
		self.rationalization(mention=True)
		self.assertTrue(failures_about(self.run_plans(), "F20-9"))

	def test_uncovered_p2_fails_before_phase_9_too(self):
		self._set_plan_findings(["F20-1"])
		self.assertTrue(failures_about(self.run_plans(), "F20-9"))


class FileDispositionTraceTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-dispo-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		os.makedirs(os.path.join(self.tmp, "docs", "pfct", "diagrams"), exist_ok=True)
		with open(os.path.join(KIT, "schemas", "lane-exemplar.example.md"), encoding="utf-8") as fh:
			self.exemplar = fh.read()
		write_narratives(self.tmp, "20-billing", self.exemplar)
		_wt(self.tmp, "docs/pfct/diagrams/20-billing-architecture.svg", _svg_bytes("architecture"))
		_wt(self.tmp, "docs/pfct/diagrams/20-billing-control-flow.svg", _svg_bytes("control-flow"))

	def run_lane(self, body: str) -> Any:
		path = os.path.join(self.tmp, "docs", "pfct", "20-billing.md")
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)
		report = checker.Report(self.tmp)
		checker.check_lane(report, 20, path)
		return report

	def test_untraced_disposition_fails(self):
		body = self.exemplar.replace("F20-1", "the finding").replace("F20-2", "the other finding")
		body = body.replace("billing.reporting", "reporting").replace("billing.export_efficiency", "export")
		body = body.replace("billing.refund_test_coverage", "tests")
		self.assertTrue(failures_about(self.run_lane(body), "disposition"))




class AiNativeExecutionTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-ainative-exec-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def run_verify(self, runlog_body: str) -> Any:
		_wt(self.tmp, "docs/pfct/RUN-LOG.md", runlog_body)
		report = checker.Report(self.tmp)
		checker.check_verify(report)
		return report

	VALID = ("# Run log\n\n## Run 2026-12-10T00:00:00Z\n"
			 "model: qwen3.6-35b-a3b via ollama\n"
			 "routing: tier A frontier escalation, tier B/C local\n"
			 "prompts: prose\n")

	def test_run_header_with_provenance_passes(self):
		report = self.run_verify(self.VALID)
		self.assertEqual(failures_about(report, "RUN-LOG"), [])

	def test_run_header_needs_model(self):
		body = self.VALID.replace("model: qwen3.6-35b-a3b via ollama\n", "")
		self.assertTrue(failures_about(self.run_verify(body), "model:"))

	def test_run_header_needs_routing(self):
		body = self.VALID.replace("routing: tier A frontier escalation, tier B/C local\n", "")
		self.assertTrue(failures_about(self.run_verify(body), "routing:"))

	def test_run_header_needs_prompt_provenance(self):
		body = self.VALID.replace("prompts: prose\n", "")
		self.assertTrue(failures_about(self.run_verify(body), "prompts:"))




class BootstrapIdentityTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-gitid-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		self.home = os.path.join(self.tmp, "home")
		os.makedirs(self.home)
		self.repo = os.path.join(self.tmp, "repo")
		os.makedirs(self.repo)
		patch = mock.patch.dict(os.environ, {"HOME": self.home, "GIT_CONFIG_NOSYSTEM": "1"})
		patch.start()
		self.addCleanup(patch.stop)
		subprocess.run(["git", "init", "-q", self.repo], check=True)

	def git_config(self, *args: str) -> str:
		return subprocess.run(["git", "-C", self.repo, *args],
							  check=False, capture_output=True, text=True).stdout.strip()

	def test_sets_local_identity_when_unset(self):
		self.assertEqual(self.git_config("config", "user.email"), "")
		self.assertTrue(checker.ensure_git_identity(self.repo))
		self.assertEqual(self.git_config("config", "user.email"), "pfct-agent@localhost")
		self.assertEqual(self.git_config("config", "user.name"), "pfct-agent")

	def test_preserves_existing_identity(self):
		self.git_config("config", "user.email", "human@example.com")
		self.git_config("config", "user.name", "Human")
		self.assertFalse(checker.ensure_git_identity(self.repo))
		self.assertEqual(self.git_config("config", "user.email"), "human@example.com")




class SchemaSmokeTest(unittest.TestCase):
	def test_every_schema_example_loads(self):
		root = os.path.join(KIT, "schemas")
		files = sorted(f for f in os.listdir(root) if os.path.isfile(os.path.join(root, f)))
		self.assertGreaterEqual(len(files), 28)
		for name in files:
			path = os.path.join(root, name)
			if name.endswith((".yaml", ".yml")):
				with open(path) as fh:
					data = yaml.safe_load(fh)
				self.assertTrue(data is None or isinstance(data, (dict, list)), name)
			elif name.endswith(".md"):
				with open(path) as fh:
					headings = [line for line in fh.read().splitlines() if line.startswith("## ")]
				self.assertGreaterEqual(len(headings), 2, name)


class PromptBundleTest(unittest.TestCase):
	"""The prompt bundle (prompt.md + PROMPTS.md + AGENTS.md) must not contradict the gates."""

	def read(self, relpath: str) -> str:
		with open(os.path.join(KIT, relpath), encoding="utf-8") as fh:
			return fh.read()

	def test_prompt_defines_done_by_score(self):
		body = self.read("prompt.md")
		self.assertIn('pfct_check.py" --root "$REPO" score', body)
		self.assertIn("definition of done", body)

	def test_prompt_measures_before_building(self):
		body = self.read("prompt.md")
		self.assertLess(body.index("### 3. Measure"), body.index("### 4. Plan"))
		self.assertLess(body.index("### 4. Plan"), body.index("### 5. Build"))
		self.assertIn("before changing any product code", body)

	def test_prompt_is_a_router_loading_one_stage_at_a_time(self):
		body = self.read("prompt.md")
		self.assertIn("Load exactly one stage prompt at a time", body)
		self.assertIn("$KIT/prompts/measure.md", body)
		self.assertIn("$KIT/prompts/build.md", body)
		measure = self.read("prompts/measure.md")
		for needle in ("Performance", "Security", "interface floor", "census every form", "before changing any product code"):
			self.assertIn(needle, measure)
		build = self.read("prompts/build.md")
		for needle in ("one bounded item", "tests first", "one commit per change"):
			self.assertIn(needle, build)

	def test_prompt_requires_an_independent_reviewer(self):
		body = self.read("prompt.md")
		self.assertIn("did not build the product", body)
		self.assertIn("blind, in both orders", body)
		self.assertIn("measured, not judged from a picture", body)

	def test_prompt_forbids_weakening_checks(self):
		self.assertIn("weaken or delete a check", self.read("prompt.md"))

	def test_report_list_puts_owner_questions_first(self):
		self.assertIn("1. Anything that needs the owner", self.read("prompt.md"))

	def test_prompt_hands_each_role_its_brief(self):
		body = self.read("prompt.md")
		for name in ("research", "innovation", "product", "foundation", "measure", "plan", "build", "review", "design", "landing"):
			self.assertIn(f"$KIT/prompts/{name}.md", body)
			self.assertTrue(os.path.isfile(os.path.join(KIT, "prompts", f"{name}.md")), name)

	def test_prompt_learns_the_owners_judgement_across_runs(self):
		body = self.read("prompt.md")
		self.assertIn("~/.config/pfct/judgement.md", body)
		self.assertIn("docs/pfct/decisions.md", body)
		self.assertIn("judgement file", self.read("prompts/foundation.md"))

	def test_review_brief_writes_the_format_the_gate_reads(self):
		body = self.read("prompts/review.md")
		for key in ("added_checks", "`jobs`", "`landing`", "`architecture`", "`why`"):
			self.assertIn(key, body)

	def test_previous_brief_is_archived(self):
		self.assertIn("Final audit", self.read("archive/prompt-v1.md"))

	def test_branch_creation_permitted_in_agents(self):
		self.assertIn("checkout -b", self.read("AGENTS.md"))

	def test_phase3_lane_plan_brief_exists(self):
		self.assertIn("## 18. Lane plan", self.read("PROMPTS.md"))

	def test_deepening_selection_matches_verify(self):
		self.assertIn("drawn at random", self.read("PROMPTS.md"))

	def test_prompt_sets_goal_before_the_loop(self):
		body = self.read("prompt.md")
		self.assertIn("Set a goal first", body)
		self.assertIn("close the goal only", body)

	def test_skill_packaging_exists(self):
		body = self.read("skills/pfct/SKILL.md")
		self.assertIn("name: pfct", body)
		self.assertIn("description:", body)
		self.assertIn("PFCT", body)
		self.assertLess(len(body.splitlines()), 500)

	def test_skill_activation_triggers(self):
		# activation evidence: description must carry the recorded operator phrases
		body = self.read("skills/pfct/SKILL.md")
		self.assertIn("do a PFCT", body)
		self.assertIn("Run a Platform Completeness and Fitness (PFCT) review", body)

	def test_skill_points_at_kit_documents(self):
		body = self.read("skills/pfct/SKILL.md")
		self.assertIn("prompt.md", body)
		self.assertIn("pfct_check.py", body)

	def test_technique_registry_matches_documents(self):
		self.assertEqual(set(checker.TECHNIQUE_SECTIONS), set(range(10, 20)))
		techniques = self.read("TECHNIQUES.md")
		for lane, sections in checker.TECHNIQUE_SECTIONS.items():
			for section in sections:
				self.assertIn(section, techniques, f"lane {lane} section {section!r} not in TECHNIQUES.md")

	def test_technique_commands_exist(self):
		body = self.read("TECHNIQUES.md")
		named = set(re.findall(r"pfct_check\.py (?:--root \S+ )?(\w+)", body))
		self.assertTrue(named, "no checker invocation found in TECHNIQUES.md")
		help_out = subprocess.run(
			[sys.executable, "bin/pfct_check.py", "--help"],
			capture_output=True, text=True, check=True, cwd=KIT).stdout
		match = re.search(r"\{([^}]+)\}", help_out)
		assert match is not None
		choices = set(match.group(1).split(","))
		self.assertLessEqual(named, choices)

	def test_no_effort_booster_prose(self):
		for rel in ("PROMPTS.md", "prompt.md"):
			body = self.read(rel).lower()
			self.assertNotIn("extra careful", body)
			self.assertNotIn("critical:", body)

	def test_unhobbling_audit_documented(self):
		body = self.read("AGENTS.md")
		self.assertIn("four buckets", body)
		self.assertIn("one change at a time", body)
		self.assertIn("cost per completed", body)

	def test_inventory_brief_delivers_users_artifact(self):
		body = self.read("PROMPTS.md")
		section2 = body.split("## 2. Repository inventory", 1)[1].split("## 3.", 1)[0]
		self.assertIn("00-users.yaml", section2.split("**Do:**")[0])




class JsonOutputTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-json-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		subprocess.run(["git", "init", "-q", self.tmp], check=True)
		shutil.copytree(os.path.join(KIT, "scaffold", "docs"),
						os.path.join(self.tmp, "docs"), dirs_exist_ok=True)

	def run_checker(self, *args: str) -> subprocess.CompletedProcess[str]:
		return subprocess.run(
			[sys.executable, CHECKER, "--root", self.tmp, *args],
			check=False, capture_output=True, text=True, timeout=120)

	def test_json_verify_passes_structured(self):
		proc = self.run_checker("--json", "verify")
		self.assertEqual(proc.returncode, 0, proc.stderr)
		payload = json.loads(proc.stdout)
		self.assertEqual(payload["command"], "verify")
		self.assertEqual(payload["failures"], [])
		self.assertIn("passed_checks", payload)

	def test_json_lanes_reports_failures_structured(self):
		proc = self.run_checker("--json", "lanes")
		self.assertEqual(proc.returncode, 1, proc.stderr)
		payload = json.loads(proc.stdout)
		self.assertTrue(payload["failures"])
		self.assertTrue(all(isinstance(f, str) for f in payload["failures"]))




class StructuredExitEvidenceTest(unittest.TestCase):
	def test_token_forms_pass(self):
		for value in ("exit=0", "exit=0 suite OK in 4s", "exit=1: 2 failures in RecheckSafetyTest"):
			self.assertTrue(checker._exit_token_ok(value), value)

	def test_non_token_forms_fail(self):
		for value in ("ok", "0", "ran 0 tests in 4s", "", None):
			self.assertFalse(checker._exit_token_ok(value), repr(value))

	def test_gate_rejects_tokenless_done_output(self):
		self.assertIn("done without structured exit token",
			inspect.getsource(checker.check_execution))


class RecheckSafetyTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-recheck-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def build(self, cmd: str) -> None:
		_wy(self.tmp, "docs/pfct/findings.yaml", {"schema_version": 1, "findings": [
			valid_finding(verify_cmd=cmd)]})

	def run_recheck(self) -> Any:
		report = checker.Report(self.tmp)
		checker.check_recheck(report)
		return report

	def test_destructive_verify_cmd_refused_without_executing(self):
		marker = os.path.join(self.tmp, "pwned")
		self.build(f"touch {marker} && rm -rf /nonexistent-pfct-target")
		report = self.run_recheck()
		self.assertTrue(failures_about(report, "destructive"))
		self.assertFalse(os.path.exists(marker))

	def test_safe_verify_cmd_still_runs(self):
		self.build("true")
		report = self.run_recheck()
		self.assertFalse(failures_about(report, "destructive"))

	def test_non_allowlisted_argv0_refused(self):
		marker = os.path.join(self.tmp, "marker2")
		self.build(f"touch {marker}")
		report = self.run_recheck()
		self.assertTrue(failures_about(report, "recheck/safety"))
		self.assertFalse(os.path.exists(marker))

	def test_redirection_refused(self):
		self.build("rg -c x docs/pfct/findings.yaml > out.txt")
		report = self.run_recheck()
		self.assertTrue(failures_about(report, "recheck/safety"))
		self.assertFalse(os.path.exists(os.path.join(self.tmp, "out.txt")))

	def test_substitution_refused(self):
		self.build("test $(wc -l docs/pfct/findings.yaml) -gt 1")
		report = self.run_recheck()
		self.assertTrue(failures_about(report, "recheck/safety"))

	def test_pipeline_runs_allowlisted(self):
		self.build("cat docs/pfct/findings.yaml | rg -q 'id:'")
		report = self.run_recheck()
		self.assertFalse(failures_about(report, "recheck/safety"))

	def test_negated_pipeline(self):
		self.build("! rg -q absent_phrase_xyz docs/pfct/findings.yaml")
		report = self.run_recheck()
		self.assertFalse(failures_about(report, "recheck/safety"))

	def test_dangerous_python_payload_refused(self):
		marker = os.path.join(self.tmp, "pwned")
		self.build(f"python3 -c \"import os; os.system('touch {marker}')\"")
		report = self.run_recheck()
		self.assertTrue(failures_about(report, "recheck/safety"))
		self.assertFalse(os.path.exists(marker))

	def test_and_join_runs_both_sides(self):
		self.build("test -f docs/pfct/findings.yaml && rg -q absent_phrase_xyz docs/pfct/findings.yaml")
		report = self.run_recheck()
		self.assertFalse(failures_about(report, "recheck/safety"))

	def test_find_mutating_flags_refused(self):
		for cmd in ("find docs -name x -delete", "find docs -name x -exec true {} +",
					"find docs -name x -ok true {} ;", "find docs -fprint out.txt"):
			with self.subTest(cmd=cmd):
				self.build(cmd)
				self.assertTrue(failures_about(self.run_recheck(), "recheck/safety"))

	def test_rg_preprocessor_and_decompressor_refused(self):
		for cmd in ("rg --pre /bin/sh foo docs", "rg --pre-glob '*' foo docs",
					"rg -zq foo docs", "rg --search-zip foo docs"):
			with self.subTest(cmd=cmd):
				self.build(cmd)
				self.assertTrue(failures_about(self.run_recheck(), "recheck/safety"))

	def test_sort_output_flags_refused(self):
		marker = os.path.join(self.tmp, "sorted.txt")
		for cmd in (f"sort -o {marker} docs/pfct/findings.yaml",
					f"sort --output={marker} docs/pfct/findings.yaml",
					f"sort -ro {marker} docs/pfct/findings.yaml"):
			with self.subTest(cmd=cmd):
				self.build(cmd)
				self.assertTrue(failures_about(self.run_recheck(), "recheck/safety"))
		self.assertFalse(os.path.exists(marker))

	def test_uniq_second_positional_is_an_output_file_refused(self):
		self.build("uniq docs/pfct/findings.yaml out.txt")
		self.assertTrue(failures_about(self.run_recheck(), "recheck/safety"))
		self.assertFalse(os.path.exists(os.path.join(self.tmp, "out.txt")))

	def test_python_interpreter_no_longer_permitted(self):
		self.build("python3 -c \"print('seeded')\"")
		self.assertTrue(failures_about(self.run_recheck(), "recheck/safety"))

	def test_path_qualified_binary_refused(self):
		binary = os.path.join(self.tmp, "rg")
		with open(binary, "w", encoding="utf-8") as fh:
			fh.write("#!/bin/sh\ntouch pwned-by-fake-rg\n")
		os.chmod(binary, 0o755)
		self.build(f"{binary} -q id: docs/pfct/findings.yaml")
		report = self.run_recheck()
		self.assertTrue(failures_about(report, "recheck/safety"))
		self.assertFalse(os.path.exists(os.path.join(self.tmp, "pwned-by-fake-rg")))

	def test_tree_change_detection_reports_writes(self):
		before = checker._tree_stamp(self.tmp)
		with open(os.path.join(self.tmp, "written.txt"), "w", encoding="utf-8") as fh:
			fh.write("x")
		after = checker._tree_stamp(self.tmp)
		self.assertEqual(checker._changed_paths(before, after), ["written.txt"])
		self.assertEqual(checker._changed_paths(after, checker._tree_stamp(self.tmp)), [])




class VerdictSemanticsTest(unittest.TestCase):
	"""verify_cmd exits 0 while the defect is present; a fixed finding regresses only then."""

	CMD = '! rg -c "already exists" docs/pfct/guard.txt'

	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-verdict-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def run_recheck(self, guard_text: str, status: str) -> Any:
		_wt(self.tmp, "docs/pfct/guard.txt", guard_text)
		_wy(self.tmp, "docs/pfct/findings.yaml", {"schema_version": 1, "findings": [
			valid_finding(verify_cmd=self.CMD, expect="1", status=status,
				history=[{"date": "2026-12-10T00:00:00Z", "status": status, "note": "t"}])]})
		report = checker.Report(self.tmp)
		checker.check_recheck(report)
		return report

	def test_fixed_with_fix_present_does_not_regress(self):
		report = self.run_recheck("if id in ORDERS:\n\traise ValueError(f\"order {id} already exists\")\n", "fixed")
		self.assertFalse(failures_about(report, "findings/regression"))

	def test_fixed_with_defect_back_regresses(self):
		report = self.run_recheck("ORDERS[id] = qty\n", "fixed")
		self.assertTrue(failures_about(report, "findings/regression"))

	def test_open_finding_with_defect_present_is_not_a_regression(self):
		report = self.run_recheck("ORDERS[id] = qty\n", "open")
		self.assertFalse(failures_about(report, "findings/regression"))


class RunNeverBlocksTest(unittest.TestCase):
	"""A run stops only in the execution report. Phase gates never cascade into a block."""

	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-noblock-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def test_later_phases_still_run_after_an_earlier_failure(self):
		ran = []

		def fake(n: int, fail: bool) -> Callable[[Any], None]:
			def fn(r: Any) -> None:
				ran.append(n)
				if fail:
					r.ok(False, "phase", f"phase {n} failed on purpose")
			return fn

		fakes: dict[str, Any] = {f"phase{n}": fake(n, n == 2) for n in range(8)}
		report = checker.Report(self.tmp)
		with mock.patch.multiple(phase_gates, **fakes):
			phase_gates.run_phases(report)
		self.assertEqual(ran, list(range(8)))
		self.assertTrue(failures_about(report, "phase 2 failed"))
		self.assertFalse(failures_about(report, "blocked"))


class MarkerStatusTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-marker-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def run_markers(self, extra: str) -> Any:
		body = ("phase: 3\ncompleted_at: 2026-12-11T12:00:00Z\n"
			"inputs_hash: \"sha256:abc\"\ncheck_output: \"gate output\"\n" + extra)
		_wt(self.tmp, "docs/pfct/_phases/3.done", body)
		report = checker.Report(self.tmp)
		checker.check_markers(report)
		return report

	def test_passed_marker_needs_no_reason(self):
		self.assertFalse(failures_about(self.run_markers("status: passed\n"), "marker"))

	def test_degraded_marker_without_reason_fails(self):
		self.assertTrue(failures_about(self.run_markers("status: degraded\n"), "marker"))

	def test_degraded_marker_with_reason_passes(self):
		report = self.run_markers('status: degraded\ndecision: move_on\nreason: "lane 13 unreachable, disclosed"\n')
		self.assertFalse(failures_about(report, "marker"))

	def test_degraded_marker_without_decision_fails(self):
		report = self.run_markers('status: degraded\nreason: "lane 13 unreachable, disclosed"\n')
		self.assertTrue(failures_about(report, "decision"))

	def test_unknown_status_fails(self):
		self.assertTrue(failures_about(self.run_markers("status: maybe\n"), "marker"))


class RunStatusTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-runstatus-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wy(self.tmp, "docs/plans/pfct/plan.yaml", {"schema_version": 1, "items": [
			{"id": "P-001", "title": "t", "workstream": "W-01", "effort": "low",
			 "exit_test": "true", "findings": [], "capabilities": [], "depends_on": []},
			{"id": "P-002", "title": "t", "workstream": "W-01", "effort": "low",
			 "exit_test": "true", "findings": [], "capabilities": [], "depends_on": []}]})

	def run_status(self, items: list[dict[str, Any]], status_line: str) -> Any:
		_wy(self.tmp, "docs/plans/pfct/execution/todo.yaml", {
			"schema_version": 1, "run_id": "r1", "branch": "pfct/r1", "items": items})
		_wt(self.tmp, "docs/plans/pfct/execution/report.md", "# Report\n\n"
			+ status_line + "\n\nP-001 P-002 recheck slop code review reviewer: self:golden\n")
		report = checker.Report(self.tmp)
		checker.check_execution(report)
		return report

	DONE = {"id": "P-001", "status": "done", "attempts": 1, "commit": "4cda2436e2",
		"exit_output": "exit=0", "quality_output": "ruff: clean"}
	BLOCKED = {"id": "P-002", "status": "blocked", "attempts": 1, "blocker": "service unreachable"}

	def test_complete_requires_every_item_done(self):
		report = self.run_status([self.DONE, self.BLOCKED], "Run status: complete")
		self.assertTrue(failures_about(report, "run status"))

	def test_complete_with_degradation_accepts_a_blocked_item(self):
		report = self.run_status([self.DONE, self.BLOCKED], "Run status: complete with degradation")
		self.assertFalse(failures_about(report, "run status"))

	def test_blocked_is_refused_when_an_item_is_done(self):
		report = self.run_status([self.DONE, self.BLOCKED], "Run status: blocked")
		self.assertTrue(failures_about(report, "run status"))

	def test_blocked_is_allowed_when_no_item_is_done(self):
		report = self.run_status([dict(self.BLOCKED, id="P-001"), dict(self.BLOCKED)], "Run status: blocked")
		self.assertFalse(failures_about(report, "run status"))

	def test_report_must_state_a_run_status(self):
		report = self.run_status([self.DONE, self.BLOCKED], "The run went fine.")
		self.assertTrue(failures_about(report, "run status"))


class SubstancePrecisionTest(unittest.TestCase):
	def run_substance(self, text: str) -> Any:
		report = checker.Report(".")
		body = "## Scope and inventory\n\n" + text
		checker.substance(report, body, "x.md", "## Scope and inventory", 100, "test")
		return report

	def test_inequality_is_not_a_placeholder(self):
		text = ("The measured delta is negative (delta < 0) while the budget stays admissible "
				"because B >= p99 of observed usage across every recorded run of the lane suite. ")
		report = self.run_substance(text * 2)
		self.assertEqual(report.failures, [])

	def test_real_placeholder_still_fails(self):
		text = ("This section states the finding as <finding to fill in with evidence> plus enough "
				"supporting prose to clear the length floor for the substance check to reach the pattern. ")
		report = self.run_substance(text * 2)
		self.assertTrue(report.failures)




class StaleLaneTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-stale-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wy(self.tmp, "docs/pfct/03-lanes.yaml", {"schema_version": 1,
			"cross_cutting": list(range(10, 20)),
			"domain": {"20": {"risk_score": 40, "coverage": "standard", "domains": ["billing"]}}})
		_wt(self.tmp, "docs/pfct/20-billing.md", "# Lane 20: Billing\n")
		_wt(self.tmp, "docs/pfct/21-ghost.md", "# Lane 21: Ghost (superseded)\n")

	def run_lanes(self):
		report = checker.Report(self.tmp)
		checker.check_lanes(report)
		return report

	def test_unassigned_lane_file_from_prior_run_is_flagged(self):
		report = self.run_lanes()
		self.assertTrue(failures_about(report, "stale lane file"))
		self.assertTrue(failures_about(report, "21-ghost"))

	def test_assigned_lane_file_not_flagged_stale(self):
		report = self.run_lanes()
		self.assertFalse([f for f in failures_about(report, "stale lane file") if "20-billing" in f])




class IntakePriorResearchTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-prior-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "docs/pfct/coverage-debt.md", "# Coverage debt\n\nstandard coverage\n")
		os.makedirs(os.path.join(self.tmp, "docs/research/prior-audit"), exist_ok=True)
		_wt(self.tmp, "docs/research/prior-audit/README.md", "# Prior audit\n")

	def build(self, prior: dict[str, Any] | None) -> None:
		doc = {
			"schema_version": 1,
			"completed_at": "2026-12-10T00:00:00Z",
			"stack": {"id": "nextjs", "confidence": "measured"},
			"constraints": {"source": "inferred"},
			"credentials": {"status": "absent", "source": "", "attempts": list[str]()},
			"market": {"category": "c", "buyer": "b", "job": "j", "deployment": "d", "source": "s"},
			"competitors": {"selection_rule": "", "selected": list[str](),
							"candidates": list[dict[str, Any]]()},
			"research": {"search_lanes": list[str]()},
			"core_jobs": [{"id": "J-1", "name": "n", "entry": "e"}],
			"thresholds": {"source": "defaults"},
			"unknowns": list[dict[str, Any]](),
			"git_baseline": "a" * 64,
			"git_dirty": list[str](),
		}
		if prior is not None:
			doc["prior_research"] = prior
		_wy(self.tmp, "docs/pfct/intake.yaml", doc)

	def run_intake(self) -> Any:
		report = checker.Report(self.tmp)
		checker.check_intake(report)
		return report

	def valid_prior(self) -> dict[str, Any]:
		return {"searched_paths": ["docs/research", "docs/adrs"],
				"topics": [{"path": "docs/research/prior-audit", "kind": "audit",
							"use": "landscape refresh baseline and lane evidence"}]}

	def test_valid_prior_research_passes(self):
		self.build(self.valid_prior())
		self.assertEqual(failures_about(self.run_intake(), "prior_research"), [])

	def test_missing_prior_research_key_fails(self):
		self.build(None)
		self.assertTrue(failures_about(self.run_intake(), "prior_research"))

	def test_topic_path_must_exist(self):
		prior = self.valid_prior()
		prior["topics"][0]["path"] = "docs/research/does-not-exist"
		self.build(prior)
		self.assertTrue(failures_about(self.run_intake(), "does-not-exist"))

	def test_searched_paths_must_be_recorded(self):
		prior = self.valid_prior()
		prior["searched_paths"] = list[str]()
		self.build(prior)
		self.assertTrue(failures_about(self.run_intake(), "searched_paths"))


if __name__ == "__main__":
	unittest.main()


class ResearchScopeTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-scope-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wy(self.tmp, "docs/research/sources.yaml", {"schema_version": 1, "sources": []})
		_wt(self.tmp, "docs/research/sources/INDEX.md", "# Source archive index\n")
		_wy(self.tmp, "docs/research/findings.yaml", {"schema_version": 1, "findings": []})

	def topic(self, name: str) -> None:
		_wt(self.tmp, f"docs/research/{name}/README.md", f"# {name}\n")

	def scope(self, topics: list[str], legacy: Sequence[str] = ()) -> None:
		_wy(self.tmp, "docs/pfct/research-scope.yaml", {
			"schema_version": 1, "topics": list(topics),
			"legacy": [{"topic": t, "reason": "predates this run"} for t in legacy],
		})

	def run_research(self) -> Any:
		report = checker.Report(self.tmp)
		checker.check_research(report)
		return report

	def test_without_manifest_every_topic_is_checked(self):
		self.topic("legacy-x")
		self.assertTrue(failures_about(self.run_research(), "missing synthesis document docs/research/legacy-x"))

	def test_legacy_topic_is_not_checked_but_is_reported(self):
		self.topic("legacy-x")
		self.scope(topics=[], legacy=["legacy-x"])
		report = self.run_research()
		self.assertFalse(failures_about(report, "legacy-x"))
		self.assertTrue(any("legacy" in a and "legacy-x" in a for a in report.advisories), report.advisories)

	def test_run_topic_is_still_checked(self):
		self.topic("run-y")
		self.scope(topics=["run-y"])
		self.assertTrue(failures_about(self.run_research(), "missing synthesis document docs/research/run-y"))

	def test_undeclared_topic_fails_once_a_manifest_exists(self):
		self.topic("stray")
		self.scope(topics=["run-y"])
		self.assertTrue(failures_about(self.run_research(), "stray"))


class SourceExceptionTest(unittest.TestCase):
	QUOTE = "Independent site inspections, milestone-based escrow payments, live photo evidence, and real time tracking."

	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-exc-")
		self.addCleanup(shutil.rmtree, self.tmp, True)
		_wt(self.tmp, "docs/research/competitive-landscape/README.md", "# c\n")

	def source(self, extra: dict[str, Any], quotes: Sequence[str] = (QUOTE,),
			page_size: int = 1200) -> None:
		sid = "src-x"
		body = "# Page (extract)\n\n" + "".join(f"> {q}\n- locator: hero\n\n" for q in quotes)
		_wt(self.tmp, f"docs/research/sources/md/{sid}-extract.md", body)
		_wt(self.tmp, f"docs/research/sources/md/{sid}.md", self.QUOTE + "\n" + "x" * page_size)
		_wt(self.tmp, "docs/research/sources/INDEX.md",
			f"{sid}-extract.md\n{sid}.md\n")
		entry = {"id": sid, "tier": "T3", "url": "https://x.example/", "fetched": "2026-12-11",
			"archive": f"docs/research/sources/md/{sid}-extract.md", "credibility": 0.4}
		entry.update(extra)
		_wy(self.tmp, "docs/research/sources.yaml", {"schema_version": 1, "sources": [entry]})
		_wy(self.tmp, "docs/research/findings.yaml", {"schema_version": 1, "findings": []})

	def run_research(self) -> Any:
		report = checker.Report(self.tmp)
		checker.check_research(report)
		return report

	def test_scrape_markdown_exception_replaces_the_raw_copy(self):
		self.source({"archive_exception": "scrape_markdown"}, quotes=(self.QUOTE, self.QUOTE[:60] + " again"))
		self.assertFalse(failures_about(self.run_research(), "raw archive"))

	def test_stub_page_needs_a_note(self):
		self.source({"archive_exception": "stub_page"}, quotes=("Coming soon.",), page_size=10)
		self.assertTrue(failures_about(self.run_research(), "exception_note"))

	def test_stub_page_with_note_skips_the_extract_minimums(self):
		note = "Live page reads Coming soon. with noindex on 2026-12-11; nothing further to archive."
		self.source({"archive_exception": "stub_page", "exception_note": note},
			quotes=("Coming soon.",), page_size=10)
		report = self.run_research()
		self.assertFalse(failures_about(report, "quoted text totals"))
		self.assertFalse(failures_about(report, "full markdown is"))

	def test_unknown_exception_type_fails(self):
		self.source({"archive_exception": "bogus"})
		self.assertTrue(failures_about(self.run_research(), "archive_exception 'bogus'"))


class CapabilityMatrixSectionTest(unittest.TestCase):
	NOTE = (
		"# Landscape\n\n## Candidates\n\n| Candidate | Score |\n|---|---|\n| A | 9 |\n\n"
		"## Capability matrix\n\n| Capability | A | B |\n|---|---|---|\n| milestone | yes | no |\n\n"
		"## Depth review\n\nprose\n"
	)

	def test_matrix_is_the_text_under_its_own_heading(self):
		section = checker.matrix_section(self.NOTE)
		self.assertIn("| milestone | yes | no |", section)
		self.assertNotIn("| Candidate | Score |", section)
		self.assertNotIn("Depth review", section)

	def test_no_heading_means_no_matrix(self):
		self.assertEqual(checker.matrix_section("# Landscape\n\n| a | b |\n"), "")


class PreflightTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-preflight-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def test_empty_run_lists_every_artifact_with_its_template(self):
		rows = {rel: tpl for rel, present, tpl in preflight.preflight(self.tmp)}
		self.assertIn("docs/pfct/intake.yaml", rows)
		self.assertTrue(rows["docs/research/sources.yaml"].endswith("_templates/sources.yaml"))
		self.assertEqual(preflight.cmd_preflight(self.tmp), 1)

	def test_topic_artifacts_follow_the_research_scope(self):
		_wy(self.tmp, "docs/pfct/research-scope.yaml", {"schema_version": 1, "topics": ["landscape"], "legacy": []})
		rel = {r for r, _, _ in preflight.preflight(self.tmp)}
		self.assertIn("docs/research/landscape/README.md", rel)
		self.assertIn("docs/research/landscape/SYNTHESIS.md", rel)

	def test_all_present_exits_zero(self):
		_wy(self.tmp, "docs/pfct/research-scope.yaml", {"schema_version": 1, "topics": ["landscape"], "legacy": []})
		for rel in ("docs/pfct/intake.yaml", "docs/research/sources.yaml", "docs/research/findings.yaml",
				"docs/research/landscape/README.md", "docs/research/landscape/SYNTHESIS.md"):
			_wt(self.tmp, rel, "x\n")
		self.assertEqual(preflight.cmd_preflight(self.tmp), 0)


class LengthScopeTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-length-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def run_lengths(self):
		report = checker.Report(self.tmp)
		lengths.check_lengths(report)
		return report

	def test_legacy_topic_is_not_held_to_the_research_floors(self):
		_wy(self.tmp, "docs/pfct/research-scope.yaml", {"schema_version": 1, "topics": [],
			"legacy": [{"topic": "old", "reason": "predates this run"}]})
		_wt(self.tmp, "docs/research/old/README.md", "short\n")
		self.assertFalse(failures_about(self.run_lengths(), "docs/research/old/README.md"))

	def test_run_topic_is_held_to_the_research_floor(self):
		_wy(self.tmp, "docs/pfct/research-scope.yaml", {"schema_version": 1, "topics": ["new"], "legacy": []})
		_wt(self.tmp, "docs/research/new/README.md", "short\n")
		self.assertTrue(failures_about(self.run_lengths(), "docs/research/new/README.md"))

	def test_extract_is_not_held_to_the_stored_page_rule_but_an_empty_full_copy_is(self):
		_wt(self.tmp, "docs/research/sources/md/src-a.md", "short extract\n")
		_wt(self.tmp, "docs/research/sources/md/src-a-full.md", "\n")
		_wy(self.tmp, "docs/research/sources.yaml", {"schema_version": 1, "sources": [
			{"id": "src-a", "archive": "docs/research/sources/md/src-a.md",
			 "markdown": "docs/research/sources/md/src-a-full.md"}]})
		report = self.run_lengths()
		self.assertFalse(failures_about(report, "src-a.md:"))
		self.assertTrue(failures_about(report, "src-a-full.md"))


class StructuralFloorTest(unittest.TestCase):
	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-struct-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def run_lengths(self):
		report = checker.Report(self.tmp)
		lengths.check_lengths(report)
		return report

	def test_document_without_sections_fails(self):
		_wt(self.tmp, "docs/pfct/README.md", "a paragraph with no heading at all, long enough to pass a character count.\n")
		self.assertTrue(failures_about(self.run_lengths(), "no ## sections"))

	def test_empty_section_fails_even_in_a_long_document(self):
		body = "## Problem\n\nThe customer cannot see the site before paying, and the buyer carries all of the risk.\n\n## Empty\n\n"
		_wt(self.tmp, "docs/pfct/README.md", body)
		self.assertTrue(failures_about(self.run_lengths(), "section 'Empty'"))

	def test_two_substantive_sections_pass(self):
		body = ("## Problem\n\nThe customer cannot see the site before paying, and the buyer carries all of the risk.\n\n"
			"## Decision\n\nWe escrow each milestone and release money only after an independent inspector signs off.\n")
		_wt(self.tmp, "docs/pfct/README.md", body)
		self.assertFalse(failures_about(self.run_lengths(), "docs/pfct/README.md"))

	def test_empty_yaml_fails(self):
		_wt(self.tmp, "docs/pfct/git.yaml", "   \n")
		self.assertTrue(failures_about(self.run_lengths(), "docs/pfct/git.yaml"))

	def test_stored_page_is_source_text_not_held_to_headings(self):
		_wt(self.tmp, "docs/research/sources/md/src-p-full.md", "Scraped page text with no headings at all.\n")
		_wy(self.tmp, "docs/research/sources.yaml", {"schema_version": 1, "sources": [
			{"id": "src-p", "archive": "docs/research/sources/md/src-p.md",
			 "markdown": "docs/research/sources/md/src-p-full.md"}]})
		self.assertFalse(failures_about(self.run_lengths(), "src-p-full.md"))



class PhaseFrontierTest(unittest.TestCase):
	"""A run is gated at its frontier, the first failing phase. Later phases are pending, not due."""

	def setUp(self):
		self.tmp = tempfile.mkdtemp()

	def tearDown(self):
		shutil.rmtree(self.tmp, ignore_errors=True)

	def run_with(self, failing: set[int]) -> Any:
		def fake(n: int) -> Callable[[Any], None]:
			def fn(r: Any) -> None:
				if n in failing:
					r.ok(False, f"phase-{n}", f"phase {n} missing on purpose")
				else:
					r.ok(True, f"phase-{n}", "fine")
			return fn

		fakes: dict[str, Any] = {f"phase{n}": fake(n) for n in range(8)}
		report = checker.Report(self.tmp)
		with mock.patch.multiple(phase_gates, **fakes):
			phase_gates.run_phases(report)
		return report

	def test_all_passing_has_no_failures_and_no_pending(self):
		report = self.run_with(failing=set())
		self.assertEqual(report.failures, [])
		self.assertEqual(report.pending, [])
		self.assertTrue(any("every phase" in a for a in report.advisories))

	def test_frontier_failure_blocks_and_later_failures_are_pending(self):
		report = self.run_with(failing={1, 4})
		self.assertEqual(len(report.failures), 1)
		self.assertIn("[phase-1]", report.failures[0])
		self.assertEqual(len(report.pending), 1)
		self.assertTrue(report.pending[0].startswith("[phase-4] "))
		self.assertTrue(any("frontier is phase 1" in a for a in report.advisories))

	def test_pending_failures_never_set_the_exit_status(self):
		report = self.run_with(failing={3})
		self.assertEqual(report.failures[0].split("]")[0], "[phase-3")
		clean = self.run_with(failing=set())
		self.assertEqual(clean.failures, [])


class ResearchQuoteScopeTest(unittest.TestCase):
	"""A source's quotes are checked against its own stored markdown, never another source's."""

	def setUp(self):
		self.tmp = tempfile.mkdtemp(prefix="pfct-quotes-")
		self.addCleanup(shutil.rmtree, self.tmp, True)

	def source(self, sid: str, with_archive: bool, quote: str) -> dict[str, str]:
		page = f"# {sid}\n\n" + ("Body text of the stored page, long enough to be a page. " * 30) + f"\n\n{quote}\n"
		_wt(self.tmp, f"docs/research/sources/md/{sid}.md", page)
		if with_archive:
			_wt(self.tmp, f"docs/research/sources/{sid}.md",
				f"# {sid}\n\n- locator: section 1\n\n> {quote}\n\n- locator: section 2\n\n> {quote}\n")
		return {"id": sid, "tier": "T2", "url": f"https://{sid}.example/", "fetched": "2026-12-18",
			"archive": f"docs/research/sources/{sid}.md", "archive_exception": "scrape_markdown"}

	def run_gate(self, sources: list[dict[str, str]]) -> Any:
		_wy(self.tmp, "docs/research/sources.yaml", {"schema_version": 1, "sources": sources})
		_wt(self.tmp, "docs/research/sources/INDEX.md",
			"| " + " | ".join(f"{s['id']}.md" for s in sources) + " |\n")
		report = checker.Report(self.tmp)
		checker.check_research(report)
		return report

	def test_missing_archive_is_not_checked_against_the_previous_sources_quotes(self):
		quote_a = "Alpha passage that only the first source quotes, " * 4
		a = self.source("src-a", True, quote_a)
		b = self.source("src-b", False, "Beta page text that differs entirely from alpha. " * 4)
		report = self.run_gate([a, b])
		self.assertFalse(failures_about(report, "src-b: quoted passage is not in the stored markdown"), report.failures)
		self.assertTrue(failures_about(report, "src-b: archive docs/research/sources/src-b.md does not exist"))

	def test_first_source_with_missing_archive_does_not_crash(self):
		b = self.source("src-b", False, "Beta page text. " * 10)
		report = self.run_gate([b])
		self.assertTrue(failures_about(report, "src-b: archive docs/research/sources/src-b.md does not exist"))
