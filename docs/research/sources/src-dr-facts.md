# The FACTS Grounding Leaderboard:

- locator-scope: archived extract for src-dr-facts
- url: https://arxiv.org/abs/2501.03200
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 1636cb1321095c9020c39c8e789d498662037b10604fcae13e2e2258a3fbd1bf
- raw: docs/research/sources/raw/src-dr-facts.pdf | markdown: docs/research/sources/md/src-dr-facts.md

## Passage 1
- locator: "Self-preference measurement"

> double-check SimpleQA template 55.84 56.66 48.82 71.47 66.03 64.89 51.54 79.31 85.47 82.02 86.95 85.96 76.35 84.73 79.03 87.10 95.16 56.45 69.35 37.10 93.55 10.17 1.45 4.07 5.23 4.07 21.22 1.16 88.03 91.99 90.04 92.48 92.05 84.95 91.64 23.64 21.33 7.59 50.47 40.00 44.83 11.43 GPT-4o Span-level Implicit span-level Response-level JSON JSON (alt) JSON w. double-check SimpleQA template 63.08 55.43 51.54 69.68 66.78 57.62 47.04 81.53 83.99 84.73 80.54 82.02 64.04 83.74 64.52 87.10 93.55 32.26 53.23 17.74 98.39 10.17 3.20 1.16 17.15 11.63 39.24 1.45 89.18 91.11 91.64 87.83 89.28 74.11 91.13 36.97 19.75 11.43 51.53 44.27 41.13 2.94 3. Metrics The final factuality score in FACTS Grounding is calculated as an aggregation of factuality verdicts from multiple judge models after the disqualification of ineligible responses that do not sufficiently succeed at responding to the user request. 3.1. Unadjusted Factuality Score The principal component of our evaluation process is an unadjusted factuality score.

## Passage 2
- locator: "Judge ensemble design"

> We evaluate these two prompt templates on a separate test set which includes golden labels for instruction-following eligibility and assess whether the predicted ratings align with these golden labels (see Table 4 for results). For each LLM judge, we select the prompt with the highest Macro-F1 . Per response, eligibility classifications across the three judges are ensembled by consensus. A response is considered ineligible only if all three judges consider the response ineligible. Ensembling via consensus focuses this benchmark on evaluating grounding while still filtering out the worst quality responses. 6 The FACTS Grounding Leaderboard: Benchmarking LLMs’ Ability to Ground Responses to Long-Form Input Table 4 | Evaluation of prompt template for the eligible responses detection task on a private test-set (N=450; see §3.2).

## Claim

FACTS Grounding: judges rate their own outputs +3.23 points higher on average (self-preference bias), motivating multi-vendor judge ensembles; scoring is response-level all-claims-grounded.

## Stop

Provided-document grounding only: measures consistency with given context, not world truth; judge scores vary 8-15 points by judge model.

## Conversion

Stored markdown converted from the raw bytes with pdftotext (plain text converted to markdown) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
