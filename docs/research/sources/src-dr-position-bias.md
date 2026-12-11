# Judging the Judges: A Systematic Investigation of Position Bias in Pairwise Comparative Assessments by LLMs

- locator-scope: archived extract for src-dr-position-bias
- url: https://arxiv.org/abs/2406.07791
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 3046ca921fd7c7ff91f001c631b2fb4d6c7b83e9b6f09c297b776be7afa66c72
- raw: docs/research/sources/raw/src-dr-position-bias.html | markdown: docs/research/sources/md/src-dr-position-bias.md

## Passage 1
- locator: "Position bias across judges"

> # Judging the Judges: A Systematic Investigation of Position Bias in Pairwise Comparative Assessments by LLMs ###### Abstract LLM-as-a-Judge offers a promising alternative to human judges across various tasks, yet inherent biases, particularly position bias—a systematic preference for answers based on their position in the prompt—compromise its effectiveness. Our study investigates this issue by developing a framework to systematically study and quantify position bias using metrics such as repetitional consistency, positional consistency, and positional fairness.

## Passage 2
- locator: "Abstract (assessment scale)"

> Our study investigates this issue by developing a framework to systematically study and quantify position bias using metrics such as repetitional consistency, positional consistency, and positional fairness. We conduct experiments with 9 judge models across 22 tasks from the MTBench and DevBench benchmarks and nearly 40 answer-generating models, generating approximately 80,000 evaluation instances. This comprehensive assessment reveals significant variations in bias across judges and tasks. Although GPT-4 often excels in positional consistency and fairness, some more cost-effective models perform comparably or even better in specific tasks, highlighting essential trade-offs between consistency, fairness, and cost. Our results also demonstrate high consistency of judgment across repetitions, confirming that position bias is not due to random variations.

## Claim

Position bias in LLM-as-judge is systematic across 15 judges over 150k+ instances: order flips change verdicts at rates that invalidate single-order pairwise judging.

## Stop

Preference-judging setting; magnitude varies by judge model and task.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
