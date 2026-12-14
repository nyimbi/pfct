import json
import os
import subprocess
import tempfile
import unittest

from pfct_gates.bootstrap import cmd_bootstrap
from pfct_gates.cli import _main
from pfct_gates.core import Report
from pfct_gates.schemas import SPECS, json_schema, spec_for_path, validate_shape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class SchemaContractTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name

	def test_committed_json_schemas_match_specs(self):
		for name in SPECS:
			path = os.path.join(ROOT, "schemas", f"{name}.schema.json")
			self.assertTrue(os.path.isfile(path), f"missing committed schema for {name}")
			with open(path, encoding="utf-8") as fh:
				self.assertEqual(json.load(fh), json_schema(name), name)

	def test_spec_for_path_disambiguates_findings(self):
		self.assertEqual(spec_for_path("/x/docs/pfct/findings.yaml"), "findings")
		self.assertEqual(spec_for_path("/x/docs/research/findings.yaml"), "research-findings")
		self.assertEqual(spec_for_path("/x/docs/pfct/invariants.yaml"), "invariants")
		self.assertIsNone(spec_for_path("/x/docs/pfct/run-log.yaml"))

	def test_validate_shape_catches_wrong_types(self):
		report = Report(self.root)
		self.assertFalse(validate_shape(report, "findings", 42, "findings.yaml"))
		report2 = Report(self.root)
		self.assertFalse(validate_shape(report2, "findings", {"findings": 7}, "findings.yaml"))
		report3 = Report(self.root)
		self.assertFalse(validate_shape(report3, "findings",
			{"findings": [{"id": "F1"}]}, "findings.yaml"))
		report4 = Report(self.root)
		self.assertTrue(validate_shape(report4, "findings",
			{"findings": [{"id": "F1", "severity": "P1", "verify_cmd": "true", "status": "open"}]},
			"findings.yaml"))

	def test_validate_command_exit_codes(self):
		good = os.path.join(self.root, "findings.yaml")
		with open(good, "w", encoding="utf-8") as fh:
			fh.write("findings:\n  - id: F1\n    severity: P1\n    verify_cmd: 'true'\n    status: open\n")
		self.assertEqual(_main(["validate", "--root", self.root, "--file", good]), 0)
		with open(good, "w", encoding="utf-8") as fh:
			fh.write("findings: 7\n")
		self.assertEqual(_main(["validate", "--root", self.root, "--file", good]), 1)


class BootstrapPreventionTest(unittest.TestCase):
	def test_bootstrap_installs_schemas_editor_and_hook(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		root = tmp.name
		subprocess.run(["git", "init", "-q", root], check=True)
		self.assertEqual(cmd_bootstrap(root, False), 0)
		self.assertTrue(os.path.isfile(os.path.join(root, "docs", "pfct", "schemas", "findings.schema.json")))
		self.assertTrue(os.path.isfile(os.path.join(root, ".vscode", "settings.json")))
		hook = os.path.join(root, ".githooks", "pre-commit")
		self.assertTrue(os.path.isfile(hook))
		self.assertTrue(os.access(hook, os.X_OK))
		out = subprocess.run(["git", "-C", root, "config", "--get", "core.hooksPath"],
			capture_output=True, text=True, check=False)
		self.assertEqual(out.stdout.strip(), ".githooks")


if __name__ == "__main__":
	unittest.main()
