import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT)

from pfct_gates.cli import main
from pfct_gates.core import Report
from pfct_gates.score import _rounds_only_appended


class ResetTest(unittest.TestCase):
	def setUp(self):
		tmp = tempfile.TemporaryDirectory()
		self.addCleanup(tmp.cleanup)
		self.root = tmp.name
		self.git("init", "-q")
		self.git("config", "user.name", "t")
		self.git("config", "user.email", "t@t")
		self.write("app.py", "v1")
		self.write(".gitignore", "*.log\n")
		self.write("docs/research/source.md", "kept")
		self.write("docs/pfct/review.yaml", "rounds:\n- {reviewer: a, verdict: theirs}\n")
		self.commit("first run")
		self.write("docs/pfct/run.log", "ignored but not lost")

	def git(self, *args: str) -> str:
		return subprocess.run(["git", "-C", self.root, *args], capture_output=True, text=True, check=True).stdout.strip()

	def write(self, rel: str, body: str) -> None:
		path = os.path.join(self.root, rel)
		os.makedirs(os.path.dirname(path), exist_ok=True)
		with open(path, "w", encoding="utf-8") as fh:
			fh.write(body)

	def commit(self, message: str) -> None:
		self.git("add", "-A")
		self.git("commit", "-q", "-m", message)

	def has(self, rel: str) -> bool:
		return os.path.exists(os.path.join(self.root, rel))

	def reset(self, *extra: str, root: str | None = None) -> tuple[int | str, str]:
		out = io.StringIO()
		with contextlib.redirect_stdout(out):
			try:
				code = main(["reset", "--root", root or self.root, *extra])
			except SystemExit as exc:
				return str(exc.code), out.getvalue()
		return code, out.getvalue()

	def archive(self):
		(stamp,) = os.listdir(os.path.join(self.root, "docs", "pfct-runs"))
		return f"docs/pfct-runs/{stamp}"

	def rounds_failures(self):
		report = Report(self.root)
		_rounds_only_appended(report, os.path.join(self.root, "docs", "pfct", "review.yaml"))
		return report.failures

	def test_without_yes_nothing_changes(self):
		head = self.git("rev-parse", "HEAD")
		code, out = self.reset()
		self.assertEqual(code, 1)
		self.assertIn("--yes", out)
		self.assertTrue(self.has("docs/pfct/review.yaml"))
		self.assertFalse(self.has("docs/pfct-runs"))
		self.assertEqual(self.git("rev-parse", "HEAD"), head)

	def test_the_run_is_archived_and_everything_else_stays(self):
		self.write("app.py", "uncommitted work")
		self.write("staged.py", "staged work")
		self.git("add", "staged.py")
		code, _ = self.reset("--yes")
		self.assertEqual(code, 0)
		self.assertFalse(self.has("docs/pfct"))
		self.assertTrue(self.has(f"{self.archive()}/review.yaml"))
		self.assertTrue(self.has(f"{self.archive()}/run.log"))
		self.assertTrue(self.has("docs/research/source.md"))
		changed = self.git("show", "--name-only", "--no-renames", "--format=", "HEAD").split()
		self.assertTrue(all(p.startswith("docs/pfct") for p in changed), changed)
		self.assertEqual(self.git("status", "--porcelain", "app.py", "staged.py").splitlines(), ["M app.py", "A  staged.py"])

	def test_a_new_run_can_write_its_own_first_review(self):
		self.reset("--yes")
		self.write("docs/pfct/review.yaml", "rounds:\n- {reviewer: b, verdict: ours}\n")
		self.commit("second run")
		self.assertEqual(self.rounds_failures(), [])

	def test_deleting_the_review_by_hand_does_not_clear_it(self):
		os.remove(os.path.join(self.root, "docs/pfct/review.yaml"))
		self.commit("delete")
		self.write("docs/pfct/review.yaml", "rounds:\n- {reviewer: a, verdict: ours}\n")
		self.commit("rewrite")
		self.assertTrue(any("differs from the reviewer's original" in f for f in self.rounds_failures()))

	def test_refuses_the_kit_a_subdirectory_and_a_repo_without_a_run(self):
		code, _ = self.reset("--yes", root=KIT)
		self.assertIn("kit", str(code))
		code, _ = self.reset("--yes", root=os.path.join(self.root, "docs"))
		self.assertIn("top of a git repository", str(code))
		self.reset("--yes")
		code, _ = self.reset("--yes")
		self.assertIn("nothing to reset", str(code))

	def test_a_failed_commit_puts_the_files_back(self):
		hook = os.path.join(self.root, ".git", "hooks", "pre-commit")
		self.write(".git/hooks/pre-commit", "#!/bin/sh\nexit 1\n")
		os.chmod(hook, 0o755)
		code, _ = self.reset("--yes")
		self.assertIn("commit failed", str(code))
		self.assertTrue(self.has("docs/pfct/review.yaml"))
		self.assertFalse(self.has("docs/pfct-runs"))
		self.assertEqual(self.git("status", "--porcelain"), "")


if __name__ == "__main__":
	unittest.main()
