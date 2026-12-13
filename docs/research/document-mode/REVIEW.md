# Independent review: document mode

Date: 2026-12-14. Reviewer: separate agent session (hostile spot-check; read-only, probes against duplicated fixtures in temp dirs, no repo files modified). Method: 14 claim checks extract-first then markdown; 17/17 extract passages verbatim in md; dimension lists counted across gate/brief/schema (11/11/11); five gate bypasses confirmed empirically against the shipped tests' blind spots.

Verdict: **not sound as shipped (repairable without redoing the research)**. The archived markdown supports most substance, but two flagship counts were false against the archive, the §4a pass condition had no claim behind it, and the gate let pass-equivalent records through with zero failures.

## Defects found and repairs applied

Research layer:
1. **CFI "ten-section" count fabricated** (9 contents items incl. title page; template 8 sections). Corrected in F-DOC-Q1-01, q1-genre.md, SYNTHESIS.md; convergence re-derived on the real counts.
2. **SBA appendix/ninth section invented** (8 enumerated headings; "appendix" occurs 0 times; prose says "nine"). Appendix dropped from both lists; the 9-vs-8 discrepancy registered as a contradiction in q1-genre.md/README depth review; SYNTHESIS worked instance rewritten (missing financial projections section, not risks/use-of-funds-under-SBA).
3. **Extracts did not support their claims** (SBA headings/financial passage mislocated, validator duplicates identical, NSF P2 a subset of P1, tier/lean-band rules md-only). SBA, validator, and NSF extracts rebuilt with distinct located passages; skill extract gained tier-list and lean-band passages (4 and 5). Duplicate passages eliminated.
4. **Three checklist counts coexisted** (README discharge 5, q1 note 9, brief ~11). Canonicalised: SBA 8 headings; operations plan (CFI §6), risks (Q4 catalogue), milestones labelled PFCT additions/judgement in prompts/document.md §2.

Trace gaps:
5. **§4a had no finding.** Registered F-DOC-Q5-01 as an explicit PFCT design derivation partially grounded in F-DOC-Q4-04/05; §4a now labels itself a design derivation in the brief.
6. **Q4-05 overclaimed the source** ("through-line", "summary promises", "register matched" occur 0 times in the skill). F-DOC-Q4-05 statement amended to mark those as PFCT extensions.
7. **Unsourced protocol rules labelled**: funder-emphasis matrix and cancellation-equivalent traps marked protocol judgement; sentence/paragraph metrics marked heuristic protocol judgement.
8. **Heuristic-to-gate upgrades reconciled**: scenario-presence labelled heuristic-derived in measure.md; §6 lint wording now distinguishes load-bearing defects (verdict-relevant) from review flags; tier vocabulary noted as gate-validated form, not evidence, in §Record.

Gate bypasses (all were green before repair):
9. Bogus verdict word (`banana`) passed — verdict now whitelisted `pass|defect` with a regression test.
10. Empty `{}` evaluations file passed — empty/missing documents list now fails.
11. Empty claims ledger and missing sources registry passed with invented citations — claims must be non-empty; a missing/malformed registry on a declared target now fails instead of skipping resolution.
12. NA padding on completeness passed a pass verdict; missing path/genre passed; defect verdict with empty defects list passed — NA now forbidden on completeness/claim_traceability/honesty, path+genre required, evidence-vs-reason enforced per verdict, every defect dimension requires a defects entry, and defect entries require tier + finding key.
13. Contradiction-register games (identical pair statements, classless entries, standing contradiction masked by an unrelated defect) passed — entries now require a class (numeric/factual/means_end/assumption), distinct pair statements, resolution for consistent pairs, and standing contradictions must coincide with a defect verdict on the mapped dimension.
14. Declaration bypasses (target_type only in aim prose, capitalised `Document`, root-level target.yaml) passed; list-shaped sources.yaml crashed the gate — aim prose now declares, case normalised, root target.yaml recognised, and registry/target parsing is isinstance-guarded with recorded failures.
15. Census rows were parsed for ids only — pipe fields now parsed and cross-checked against record path/genre.

Internal consistency:
16. Schema example violated §4a (numeric standing contradiction with internal_consistency: pass and no defects entry). Example fixed: internal_consistency defect + matching critical defects entry, contradiction classes added.
17. Stale framing refreshed: SYNTHESIS header claim list and dimension list (11), README depth review rescored (Specificity 2, Independence 1, Corroboration 1, Contradiction 2, Completeness 1, Actionability 2), schema example's churn claim replaced with one its cited SBA source supports, F-KIT-35 test count corrected.

## Residual caveats

- Q4 thresholds (ratios, scenario percentages, page bands) remain single-source heuristics, capped credibility; protocol labels them heuristics and gates only their presence/form, never their numeric truth.
- NSF criteria generalization (F-DOC-Q3-01) remains single-funder; NIH criteria page was reached via browser lane 2026-12-14 (standardized NOFO criteria, 9-point scale) but full-fidelity archival deferred — no claim rests on it.
- No benchmark exemplar documents archived yet, so both-orders document review has no corpus; recorded as next research step in SYNTHESIS gaps.
- Census cross-checks path/genre only for pipe rows that carry them; free-text census rows are review-checked (gate docstring behaviour unchanged for id-only rows).
