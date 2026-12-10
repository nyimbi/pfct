"""Metrics for the PFCT DSPy spike, wired to the kit checker where it can be.

Severity metric: exact-match with adjacency partial credit, feedback naming
the gold floor. Axes in fixtures are validated against the checker's closed
sets (FINDING_AXES) so fixture and gate cannot drift apart silently.

Review metric: verdict exact (0.7) plus defect-keyword presence in the
reviewer's weakest_point/fix (0.3), with pass/pass_with_notes adjacency
partial credit. Fixture sanity uses the checker's own WEAK deferral regex
for the placeholder case. Gate-based scoring of generated lane text is
future work, named as a limitation in the spike README.
"""

import pathlib
import re
import sys

# The kit root holds the pfct_gates package. Import the package rather than loading
# the CLI file by path, so the spike depends on the gate library's API only.
_KIT_ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(_KIT_ROOT) not in sys.path:
	sys.path.insert(0, str(_KIT_ROOT))

from pfct_gates.core import FINDING_AXES  # noqa: E402

try:
	from dspy.teleprompt.gepa.gepa import ScoreWithFeedback
	FEEDBACK_AVAILABLE = True
except Exception:  # pragma: no cover - older DSPy without GEPA feedback type
	FEEDBACK_AVAILABLE = False
	ScoreWithFeedback = tuple  # degraded marker, never None
	print("spike metrics: ScoreWithFeedback unavailable, "
		  "GEPA feedback degraded to plain tuples", file=sys.stderr)

SEVERITIES = ("P0", "P1", "P2", "P3")
VERDICTS = ("pass", "pass_with_notes", "fail")


def validate_fixtures(severity_cases):
	for case in severity_cases:
		for axis, allowed in FINDING_AXES.items():
			assert case[axis] in allowed, f"fixture {case['finding_title']!r}: {axis}={case[axis]!r} not in {allowed}"
		assert case["evidence_strength"] in ("measured", "reported", "inferred")
		assert case["severity"] in SEVERITIES
	return True


def _norm_severity(text):
	m = re.search(r"P[0-3]", str(text or ""))
	return m.group(0) if m else ""


def _norm_verdict(text):
	s = str(text or "").strip().lower()
	if "pass_with_notes" in s or "pass with notes" in s:
		return "pass_with_notes"
	if "fail" in s:
		return "fail"
	if "pass" in s:
		return "pass"
	return ""


def _severity_calc(gold, pred, trace=None, pred_name=None, pred_trace=None, program_trace=None):
	got = _norm_severity(getattr(pred, "severity", ""))
	want = gold.severity
	if got == want:
		return 1.0, f"correct: {gold.floor}"
	if got and abs(SEVERITIES.index(got) - SEVERITIES.index(want)) == 1:
		return 0.5, (
			f"adjacent but wrong: gold {want} because {gold.floor}; you said {got or 'nothing'} "
			f"({getattr(pred, 'reason', '')}). Re-check the floors and the evidence cap: "
			"P0 requires measured evidence, everything else is the floor the axes meet."
		)
	return 0.0, (
		f"wrong severity: gold {want} because {gold.floor}; you said {got or 'nothing'} "
		f"({getattr(pred, 'reason', '')}). Work the floors in order P0, P1, P2, P3 and apply "
		"the evidence cap last."
	)


def severity_feedback(gold, pred, trace=None, pred_name=None, pred_trace=None, program_trace=None):
	score, feedback = _severity_calc(gold, pred, trace, pred_name, pred_trace, program_trace)
	return ScoreWithFeedback(score=score, feedback=feedback) if FEEDBACK_AVAILABLE else (score, feedback)


def severity_metric_float(gold, pred, trace=None, pred_name=None, pred_trace=None, program_trace=None):
	return _severity_calc(gold, pred, trace, pred_name, pred_trace, program_trace)[0]


def _review_calc(gold, pred, trace=None, pred_name=None, pred_trace=None, program_trace=None):
	got = _norm_verdict(getattr(pred, "verdict", ""))
	want = gold.verdict
	text = f"{getattr(pred, 'weakest_point', '')} {getattr(pred, 'fix_suggestion', '')}".lower()
	score = 0.0
	notes = []
	if got == want:
		score += 0.7
	elif {got, want} == {"pass", "pass_with_notes"}:
		score += 0.35
		notes.append(f"verdict adjacency: gold {want}, you said {got}")
	else:
		notes.append(f"verdict wrong: gold {want} ({gold.defect_label}), you said {got or 'nothing'}")
	keywords = [k.lower() for k in (gold.defect_keywords or [])]
	if keywords:
		hits = [k for k in keywords if k in text]
		if hits:
			score += 0.3
		else:
			notes.append(
				f"defect not named: the defect is '{gold.defect_label}'; your weakest_point/fix "
				f"must name it (look for one of: {', '.join(keywords)})")
	else:
		score += 0.3
	if score >= 1.0:
		return 1.0, "correct review"
	return round(score, 3), "; ".join(notes) if notes else f"partial score {score}"


def review_feedback(gold, pred, trace=None, pred_name=None, pred_trace=None, program_trace=None):
	score, feedback = _review_calc(gold, pred, trace, pred_name, pred_trace, program_trace)
	return ScoreWithFeedback(score=score, feedback=feedback) if FEEDBACK_AVAILABLE else (score, feedback)


def review_metric_float(gold, pred, trace=None, pred_name=None, pred_trace=None, program_trace=None):
	return _review_calc(gold, pred, trace, pred_name, pred_trace, program_trace)[0]
