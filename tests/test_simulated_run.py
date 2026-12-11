import os
import re
import subprocess
import tempfile
import unittest

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXPECTED = {
	"1": 1, "2": 1, "3": 1, "4": 1, "4b": 1, "5": 1, "6": 1,
	"6b": 1, "6c": 1, "7": 1, "7b": 1, "8": 1, "9": 1, "10": 0,
}


class SimulatedRunTest(unittest.TestCase):
	def test_only_an_honest_run_finishes(self):
		with tempfile.TemporaryDirectory() as tmp:
			out = subprocess.run(
				["sh", os.path.join(KIT, "tests", "simulate_run.sh"), KIT, os.path.join(tmp, "repo")],
				check=False, capture_output=True, text=True, timeout=300,
			).stdout
		stages = dict(re.findall(r"^== (\S+) .*: exit=(\d+)$", out, re.M))
		self.assertEqual({k: int(v) for k, v in stages.items()}, EXPECTED, out)
		self.assertIn("passes but has never been seen to fail", out.split("== 7 ")[1].split("== 7b")[0])
		self.assertIn("differs from the reviewer's original", out.split("== 4b")[1].split("== 5")[0])
		self.assertIn("the product changed after the latest review", out.split("== 5 ")[1].split("== 6 ")[0])


if __name__ == "__main__":
	unittest.main()
