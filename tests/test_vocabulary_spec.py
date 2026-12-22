"""The spec and the gates must name the same closed vocabularies.

Each spec document pins a vocabulary with an HTML comment of the form
`<!-- vocab: NAME value value ... -->`. The code constant NAME is the
enforcement; the comment is the human-readable statement of it. This test
fails when either side changes alone.
"""

import os
import re
import sys
import unittest

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT)

from pfct_gates import capability, core, execution, research  # noqa: E402

MARKER = re.compile(r"<!-- vocab: (\w+) ([^>]*?) -->")
SPEC_DOCS = ("AGENTS.md", "CAPABILITY.md", "EXECUTION.md", "DEEP-RESEARCH.md", "RESEARCH.md", "INTAKE.md")
CODE = {
	"STATUSES": core.STATUSES,
	"CAP_CLASSES": capability.CAP_CLASSES,
	"CAP_IMPORTANCE": capability.CAP_IMPORTANCE,
	"EXEC_STATUS": execution.EXEC_STATUS,
	"SOURCE_KINDS": set(core.SOURCE_CEILINGS),
	"ARCHIVE_EXCEPTIONS": set(research.EXCEPTIONS),
	"SEARCH_LANES": set(core.SEARCH_LANES),
	"EVIDENCE_GRADES": set(core.PAPER_CEILINGS),
}


def spec_markers():
	found = {}
	for name in SPEC_DOCS:
		with open(os.path.join(KIT, name), encoding="utf-8") as fh:
			for match in MARKER.finditer(fh.read()):
				if match.group(1) in found:
					raise AssertionError(f"vocabulary {match.group(1)} pinned twice")
				found[match.group(1)] = set(match.group(2).split())
	return found


class SpecVocabularyTest(unittest.TestCase):
	def test_every_code_vocabulary_is_pinned_in_the_spec(self):
		self.assertEqual(set(spec_markers()), set(CODE))

	def test_pinned_values_match_the_code_constants(self):
		found = spec_markers()
		for name, values in CODE.items():
			with self.subTest(vocabulary=name):
				self.assertEqual(found.get(name), set(values))
