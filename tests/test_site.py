"""The Pages site is generated from the kit's own lens registry."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pfct_gates.lanes import GENERATOR_LENSES  # noqa: E402


def build(*args: str) -> subprocess.CompletedProcess[str]:
	return subprocess.run([sys.executable, str(ROOT / "site" / "build.py"), *args],
		check=False, capture_output=True, text=True)


class SiteTest(unittest.TestCase):
	def test_the_page_is_current(self):
		result = build("--check")
		self.assertEqual(result.returncode, 0, result.stderr)

	def test_every_registered_lens_has_a_card(self):
		page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
		self.assertEqual(page.count('class="lens"'), len(GENERATOR_LENSES))
		for lens_id, _ in GENERATOR_LENSES:
			self.assertIn(f'id="lens-{lens_id}"', page, lens_id)

	def test_the_process_and_its_diagrams_are_on_the_page(self):
		page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
		self.assertEqual(page.count('<figure class="diagram">'), 4)
		for phase in range(8):
			self.assertIn(f"Phase {phase}", page)
		self.assertIn("Phase 10", page)
		self.assertEqual(page.count("@@"), 0, "an unfilled placeholder shipped")

	def test_the_page_uses_no_dashed_punctuation(self):
		page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
		self.assertNotIn("\u2014", page)
		self.assertNotIn("\u2013", page)


if __name__ == "__main__":
	unittest.main()
