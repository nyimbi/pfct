import os
import tomllib
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _read(rel: str) -> str:
	with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
		return fh.read()


class PackagingTest(unittest.TestCase):
	def test_gates_package_is_installable_with_entry_point(self):
		with open(os.path.join(ROOT, "pyproject.toml"), "rb") as fh:
			proj = tomllib.load(fh)
		self.assertEqual(proj["project"]["scripts"]["pfct-check"], "pfct_gates.cli:main")
		self.assertIn("pyyaml", proj["project"]["dependencies"])
		self.assertEqual(proj["tool"]["setuptools"]["packages"], ["pfct_gates"])

	def test_llocal_ci_is_vendored(self):
		with open(os.path.join(ROOT, "tools", "llocal-ci", "pyproject.toml"), "rb") as fh:
			proj = tomllib.load(fh)
		self.assertEqual(proj["project"]["name"], "llocal-ci")
		self.assertTrue(os.path.isfile(os.path.join(ROOT, "tools", "llocal-ci", "LICENSE")))
		self.assertTrue(os.path.isfile(os.path.join(ROOT, "tools", "llocal-ci", "src", "llocal_ci", "cli.py")))
		self.assertTrue(os.path.isfile(os.path.join(ROOT, "tools", "llocal-ci", "VENDORED.md")))

	def test_installer_exists_and_is_executable(self):
		path = os.path.join(ROOT, "scripts", "install.sh")
		self.assertTrue(os.path.isfile(path))
		self.assertTrue(os.access(path, os.X_OK))

	def test_no_machine_absolute_paths_in_shipped_text(self):
		for rel in ("README.md", "ci.toml", "pyproject.toml",
					"scripts/install.sh", "integrations/opencode/AGENTS.snippet.md",
					"tools/llocal-ci/VENDORED.md"):
			self.assertNotIn("/Users/", _read(rel), rel)
			self.assertNotIn("~/src/pjs", _read(rel), rel)

	def test_agents_snippet_uses_env_resolution_not_laptop_path(self):
		text = _read("integrations/opencode/AGENTS.snippet.md")
		self.assertIn("$PFCT_KIT", text)
		self.assertIn("pfct-deep-research:start", text)


if __name__ == "__main__":
	unittest.main()
