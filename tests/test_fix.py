import os
import tempfile
import unittest
from typing import Any

import yaml

from pfct_gates.cli import _main
from pfct_gates.fix import fix_artifacts


class FixArtifactsTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		os.makedirs(os.path.join(self.root, "docs", "pfct"))
		os.makedirs(os.path.join(self.root, "docs", "research"))

	def write(self, rel: str, text: str) -> str:
		path = os.path.join(self.root, rel)
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(text)
		return path

	def load(self, rel: str) -> Any:
		with open(os.path.join(self.root, rel), encoding="utf-8") as fh:
			return yaml.safe_load(fh)

	def test_scalar_findings_becomes_skeleton_with_backup(self):
		path = self.write("docs/pfct/findings.yaml", "42\n")
		repairs = fix_artifacts(self.root)
		self.assertTrue(any("findings.yaml" in r for r in repairs), repairs)
		self.assertEqual(self.load("docs/pfct/findings.yaml"), {"findings": []})
		self.assertTrue(os.path.isfile(path + ".pfct-bak"))
		self.assertTrue(os.path.isfile(os.path.join(self.root, "docs", "pfct", "fix-log.yaml")))

	def test_list_shaped_sources_is_wrapped_not_discarded(self):
		self.write("docs/research/sources.yaml", "- id: src-x-1\n  tier: T1\n")
		fix_artifacts(self.root)
		data = self.load("docs/research/sources.yaml")
		self.assertEqual(data["sources"][0]["id"], "src-x-1")

	def test_missing_entry_keys_filled_and_bad_entries_dropped(self):
		self.write("docs/pfct/invariants.yaml",
			"invariants:\n  - id: I1\n  - 7\n  - id: I2\n    statement: s\n    run: 'true'\n    severity: P1\n")
		fix_artifacts(self.root)
		entries = self.load("docs/pfct/invariants.yaml")["invariants"]
		self.assertEqual(len(entries), 2)
		self.assertEqual(entries[0]["id"], "I1")
		self.assertIsNone(entries[0]["statement"])

	def test_unparseable_yaml_becomes_skeleton(self):
		self.write("docs/pfct/invariants.yaml", "invariants: [unclosed\n")
		fix_artifacts(self.root)
		self.assertEqual(self.load("docs/pfct/invariants.yaml"), {"invariants": []})

	def test_well_formed_file_untouched(self):
		path = self.write("docs/pfct/findings.yaml",
			"findings:\n  - id: F1\n    severity: P1\n    verify_cmd: 'true'\n    status: open\n")
		before = open(path, encoding="utf-8").read()
		repairs = fix_artifacts(self.root)
		self.assertEqual(repairs, [])
		self.assertEqual(open(path, encoding="utf-8").read(), before)
		self.assertFalse(os.path.exists(path + ".pfct-bak"))

	def test_fix_command_then_validate_passes(self):
		self.write("docs/pfct/findings.yaml", "42\n")
		self.assertEqual(_main(["fix", "--root", self.root]), 0)
		self.assertEqual(_main(["validate", "--root", self.root]), 0)


if __name__ == "__main__":
	unittest.main()
