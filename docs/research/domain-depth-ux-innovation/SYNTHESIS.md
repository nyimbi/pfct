# Synthesis: domain depth, users, UI/UX, innovation, reporting

## Executive synthesis

Per-domain analysis was the shallowest part of the protocol: lanes sampled code, asserted ergonomic verdicts with no user model, and proposed features with no innovation method. The corrective design has four load-bearing pieces. (1) Completeness by enumeration: every in-scope file read and dispositioned, reconciled by counts in the gate. (2) Users before verdicts: segments, jobs, and pains with evidence and strength, produced in Phase 0, so ergonomic and innovative claims trace to named humans. (3) UI/UX as a per-domain measured analysis (task flows, states, WCAG 2.2 AA, internationalization, token consistency, accommodations), with the platform rendered census as evidence, not substitute. (4) Innovation by method: pains formulated as TRIZ contradictions, resolved by named principles, classified by Kano, with reporting systems assessed under composition/editing/scheduling/distribution wherever a domain reports. Confidence is high on the audit mechanics, medium on heuristic-evaluation transfer to agent-performed review, and deliberately low, recorded as such, on any pain claim resting on inference.

## Problem framing

The decision this research informs: how deep a domain lane must go before its claims deserve trust, and what evidence each claim type requires. Rejected framings: "sample the code and extrapolate" (systematically misses the files nobody sampled), "personas from marketing copy" (unfalsifiable), and "innovation as brainstorming" (unrepeatable and unauditable). The chosen framing treats a lane as an engineering audit of a bounded part: enumerate it fully, understand who uses it and where it hurts, judge its interfaces against published criteria, and only then propose changes, each tied to a pain, a theory, or a measured defect.

## Historical context and evolution

Usability evaluation professionalized around Nielsen's heuristics (1994) and heuristic evaluation as a discount method, later joined by WCAG (1999 to 2.2 in 2023, now ISO/IEC 40500:2025) as the testable accessibility standard. Jobs-to-be-done (Christensen, popularized through the 2010s) reframed demand as progress against circumstance, and Kano modelling (1984, adopted widely since) separated basic, performance, and excitement qualities so feature lists stop conflating the three. TRIZ, developed by Altshuller from patent analysis, remained the most formalized invention method: contradictions, 40 principles, Ideal Final Result. Reporting systems evolved from static dumps to scheduled, delivered products (composition, editing, scheduling, distribution as separable concerns), which is why PFCT audits PFCT's own reports under the same four headings it applies to target platforms.

## Theoretical underpinnings

Heuristic evaluation rests on expert judgement against principles, which makes evaluator count and severity calibration part of the method, not decoration; WCAG success criteria supply the falsifiable floor heuristic scores lack. JTBD's claim is causal: people hire products for progress in a circumstance, so a job stated without circumstance and progress is not a JTBD claim. Kano's claim is asymmetric satisfaction: basic qualities dissatisfy when absent and go unnoticed when present, so sequencing features by Kano class is a value-ordering theorem, not a preference. TRIZ's claim is that inventive problems reduce to contradictions with generic resolutions, which is why PFCT requires the contradiction stated in parameter form before any principle is invoked. Completeness by enumeration rests on the coverage-ledger argument from the Lindela run: a surface not enumerated cannot be assigned, and an unassigned surface is an unreviewed one.

Formally: Kano classification is computable from paired functional/dysfunctional responses as CS⁺ = (A+O)/(A+O+M+D) and CS⁻ = −(O+M)/(A+O+M+D), where A/O/M/D count attractable, one-dimensional, must-be, and indifferent responses; Nielsen severity is rated ≈ frequency × impact × persistence on 0–4 scales per evaluator and aggregated; WCAG AA contrast requires (L1 + 0.05) / (L2 + 0.05) ≥ 4.5 for body text where L is relative luminance. A usability claim that cannot be put in one of these forms is recorded as qualitative with the observation that decided it, never dressed as a measurement.

## SOTA synthesis

Current practice converges on layered audits: heuristic evaluation plus WCAG 2.2 AA checks with severity, journey-based coverage (first impression, core task, recovery, retention paths), and rendered evidence at real viewports including 320px. Internationalization is audited as string externalization, locale/format handling, pluralization, and bidirectional layout, not as a translation checkbox. Design-system consistency is measured by token census (hardcoded values counted against the token system), the same census lane 19 runs at platform level. Innovation practice pairs JTBD pain discovery with a formal resolution method (TRIZ) and a classification scheme (Kano/ERRC) so proposals are comparable across domains and runs.

## Contested and open questions

Heuristic evaluation performed by an LLM rather than independent human evaluators: effect sizes and blind spots are unmeasured, which is why PFCT caps such verdicts and prefers rendered/tool evidence where available. Whether agent-enumerated file dispositions without human spot-checks suffice at very large domain sizes. Whether TRIZ principle selection by an agent is better than chance without domain experts. Evidence that would settle these: inter-rater comparisons against human audits on the same domains, which no PFCT run has yet produced; recorded here as an open question rather than assumed away.

## Implications for design

Domain lanes now require: `files_in_scope:` reconciled against the file-by-file disposition table; a UI/UX analysis table per segment/job (task flow, states, WCAG, i18n, CSS consistency, accommodations, reporting surfaces); an innovation analysis beginning from a named `00-users.yaml` pain in TRIZ form with Kano classification; and theoretical conformance rows. Phase 0 produces the users artifact the gate checks. PFCT's own reporting follows the RUNBOOK Report quality bar: verdict-led composition, read-back editing, recorded scheduling, single-entry distribution, with Phase 7 gates on the verdict heading and priority table.

## Gaps and next research

No human-evaluator calibration study exists for agent-performed heuristic review; the protocol's mitigation (tool evidence over impression, honest unproven verdicts) is a placeholder for that evidence. Reporting-system assessment inside target domains needs its first real run to calibrate depth. Re-review trigger: the first domain lane whose UI/UX verdict is overturned by rendered evidence from lane 19, which would show whether per-domain analysis and platform census disagree systematically.
