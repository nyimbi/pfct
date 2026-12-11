# Q2: Expert long-term use — scanning, muscle memory, and testing experts

## Question and framing

What does research and expert practice say about expert long-term use: scan patterns, glanceability, muscle memory, keyboard and speed, state persistence, error recovery, and first-use vs routine use of the same screen? Framing 3 (expert workflows) from the topic README.

## Search lanes

- Direct fetch (2026-12-12): NN/g F-pattern revisit (2006 finding corrected); NN/g expert user testing (recruiting experts, smaller expected gains).
- Prior corpus reuse: ui-ux Q2/Q3 sources on Fitts, memory, and AI-judge limits (sha-verified); keyboard-accessibility NN/g slug located via sitemap but not needed once testing-experts and ui-ux keyboard evidence were in hand — recorded as not fetched, not as negative.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-DENSITY-Q2-01 | Scanning takes multiple patterns; the F-pattern is a failure signal good design prevents, not a layout to accommodate | src-uidensity-q2-nng-f-pattern |
| F-DENSITY-Q2-02 | Expert testing is hard because participants begin as novices; expert gains are smaller than first-test website gains | src-uidensity-q2-nng-testing-experts |

## Theory

Expertise converts search into recognition and movement into muscle memory: with practice, task time improves along a power law of practice in the skill-acquisition literature (T_n = T_1 * n^-alpha) — used here qualitatively as an author rule by analogy: no fetched primary in this corpus states the law or its exponent, and ui-ux Q2 does not supply one. Interface stability is what lets practice compound — every layout change resets n toward 1. Scanning patterns are the perceptual side of the same coin: F-pattern reading is satisficing under poor information scent; layered/spotted patterns emerge when headings and structure reward them (F-DENSITY-Q2-01: the F is "bad for users and businesses" and preventable by design). Testing implication (F-DENSITY-Q2-02): a usability session with first-time users measures the n=1 point of the power law, which systematically overstates both problems and improvement headroom for expert surfaces — hence smaller expected gains and the need for training/docs-inclusive sessions. Boundary: power-law parameters are task-specific; the brief uses the law qualitatively (stability + order preservation), not as a fitted constant.

## Contradictions

"Design for the first impression" (ui-ux Persuade surfaces) vs "design for the thousandth hour" (Operate): resolved by surface mode — first-contact optimization applies to landing/onboarding (ui-ux Q5), routine-use optimization to Operate; a single screen serving both must degrade gracefully (Q3).

## Gaps

No fetched primary on keyboard-accelerator throughput or error-recovery time for experts; muscle-memory claims rest on the practice law as summarised in ui-ux plus NN/g testing guidance. State persistence (drafts, filters, sort memory) not separately fetched — carried as a brief rule by analogy to stability, flagged in Q4/Q5 and labelled an author rule wherever it appears downstream.

## Quantities

The doubling rule-of-thumb for first website tests is NN/g practitioner folklore quoted in the source; no corpus-fitted power-law exponent is claimed.

## Decisions

- Operate surfaces: layout stability is a requirement (no reorder-by-default, persistent filters/sorts/columns as user state), headings/labels designed to induce layered scanning, expert testing via the Q2 methods (trained participants, docs-inclusive variants) with smaller expected gains. Evidence: F-DENSITY-Q2-01, F-DENSITY-Q2-02.

## Rejected options

- Accommodating the F-pattern with F-shaped layouts: rejected — NN/g's revisit frames it as a failure signal to prevent (F-DENSITY-Q2-01).
- Judging expert surfaces by first-use sessions alone: rejected (F-DENSITY-Q2-02); first-use scores measure learnability, not routine performance.

## Negative results

None new in Q2 fetches. The NN/g keyboard-accessibility article was located (sitemap) but not fetched — not needed for the claims made; recorded so the omission reads as scoping, not oversight.

## Depth review

Specificity 2; Independence 2 (NN/g practice + ui-ux reuse); Corroboration 2; Contradiction 3 (first-use vs routine resolved by mode); Completeness 2 (keyboard-throughput primary absent); Actionability 3. Weakest claim: power-law parameters are imported qualitatively. What would change it: fitted exponents for the specific task class. Fixed during this pass: none.
