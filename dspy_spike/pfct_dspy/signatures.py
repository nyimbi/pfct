"""PFCT modules as DSPy Signatures.

The docstring of each Signature is the hand-written baseline instruction
(condensed from AGENTS.md severity floors and VERIFY.md). DSPy optimizers
replace it by compiling against the metrics in metrics.py. Keeping the
baseline as the docstring means the uncompiled module IS the current
hand-tuned prompt, so baseline-vs-compiled comparisons need no extra code.
"""

import dspy

SEVERITY_BASELINE = (
	"Adjudicate a finding's severity from its four axes and evidence strength. "
	"Axes: exploitability (anonymous, authenticated, insider, none), data_class "
	"(identity, sensitive, operational, public), reversibility (irreversible, "
	"recoverable_with_effort, trivially_reversible), blast_radius (platform, "
	"tenant, domain, feature). Floors (any one suffices, take the maximum that "
	"applies): P0 = anonymous or authenticated exploitation against identity or "
	"sensitive data at platform or tenant blast, or identity data with "
	"irreversible loss. P1 = authenticated against operational data at tenant "
	"blast, insider access to sensitive data, or irreversible loss at domain "
	"blast. P2 = insider access to operational data at domain blast, or "
	"recoverable-with-effort loss at feature blast. P3 = residual hygiene with "
	"trivially reversible effect and no data exposure. Measured blast and damage "
	"evidence can raise severity above a floor. Hard cap: P0 requires "
	"evidence_strength measured; a P0 combination with weaker evidence is P1. "
	"Exploitability none with data loss is still scored on the other axes. "
	"Reply with exactly one severity token P0, P1, P2, or P3, and one sentence "
	"naming the floor that decided it."
)

REVIEW_BASELINE = (
	"Review a lane excerpt and the gate output for it. Judge substance, not "
	"shape: gates already prove headings, counts, and tables. A review ends in "
	"verdict pass (no defect found and the checks were close enough to justify "
	"that), pass_with_notes (minor weakness named, residual stated), or fail "
	"(a placeholder, a missing required element, an unproved claim, or padded "
	"filler presented as measurement). Name the single weakest point in "
	"weakest_point, quoting or paraphrasing the exact defect (for example a "
	"placeholder token, a finding with no verify command, repeated filler "
	"sentences, a P0 resting on inferred evidence, a missing self-review). "
	"fix_suggestion states the concrete edit that resolves it. Length is not "
	"evidence: repeated text is padding, not depth."
)


class SeveritySignature(dspy.Signature):
	"""Adjudicate a finding's severity from its four axes and evidence strength."""

	finding_title: str = dspy.InputField(desc="short finding title")
	exploitability: str = dspy.InputField()
	data_class: str = dspy.InputField()
	reversibility: str = dspy.InputField()
	blast_radius: str = dspy.InputField()
	evidence_strength: str = dspy.InputField(desc="measured, reported, or inferred")
	severity: str = dspy.OutputField(desc="exactly one of P0, P1, P2, P3")
	reason: str = dspy.OutputField(desc="one sentence naming the deciding floor")


class LaneReviewSignature(dspy.Signature):
	"""Review a lane excerpt against gate output; judge substance, name the weakest point."""

	lane_excerpt: str = dspy.InputField(desc="lane markdown excerpt under review")
	gate_output: str = dspy.InputField(desc="pfct_check output for this lane, may be empty")
	verdict: str = dspy.OutputField(desc="exactly one of pass, pass_with_notes, fail")
	weakest_point: str = dspy.OutputField(desc="the single weakest point, naming the exact defect")
	fix_suggestion: str = dspy.OutputField(desc="the concrete edit that resolves it")


def _set_baseline(signature_cls, baseline):
	signature_cls.__doc__ = baseline


_set_baseline(SeveritySignature, SEVERITY_BASELINE)
_set_baseline(LaneReviewSignature, REVIEW_BASELINE)


class SeverityModule(dspy.Module):
	def __init__(self):
		super().__init__()
		self.adjudicate = dspy.Predict(SeveritySignature)

	def forward(self, finding_title, exploitability, data_class, reversibility,
				blast_radius, evidence_strength):
		return self.adjudicate(
			finding_title=finding_title,
			exploitability=exploitability,
			data_class=data_class,
			reversibility=reversibility,
			blast_radius=blast_radius,
			evidence_strength=evidence_strength,
		)


class ReviewModule(dspy.Module):
	def __init__(self):
		super().__init__()
		self.review = dspy.Predict(LaneReviewSignature)

	def forward(self, lane_excerpt, gate_output):
		return self.review(lane_excerpt=lane_excerpt, gate_output=gate_output)


class BacktrackReviewer(dspy.Module):
	"""Manual assert-and-backtrack wrapper (the pre-3.0 dspy.Assert pattern).

	DSPy 3.5 removed dspy.Assert; dspy.Refine is the supported best-of-N
	alternative. This wrapper is kept deliberately transparent for the spike:
	run the reviewer, check invariants (verdict in the closed set, weakest
	point non-empty), and on failure retry once with the violation appended
	to the gate input. It demonstrates the loop PFCT currently performs by
	agent discipline (pre-verify, self-review, fix, re-run).
	"""

	VERDICTS = ("pass", "pass_with_notes", "fail")

	def __init__(self, inner=None):
		super().__init__()
		self.inner = inner or ReviewModule()
		self.last_retries = 0

	def forward(self, lane_excerpt, gate_output):
		pred = self.inner(lane_excerpt=lane_excerpt, gate_output=gate_output)
		problems = []
		if str(getattr(pred, "verdict", "")).strip() not in self.VERDICTS:
			problems.append(f"verdict {pred.verdict!r} is not one of {self.VERDICTS}")
		if not str(getattr(pred, "weakest_point", "") or "").strip():
			problems.append("weakest_point is empty; name the exact defect")
		self.last_retries = 0
		if problems:
			self.last_retries = 1
			retry_note = "PREVIOUS OUTPUT REJECTED: " + "; ".join(problems) + ". Fix exactly that."
			pred = self.inner(
				lane_excerpt=lane_excerpt,
				gate_output=(gate_output + "\n" + retry_note).strip(),
			)
		return pred
