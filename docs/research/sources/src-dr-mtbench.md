# Judging LLM-as-a-judge

- locator-scope: archived extract for src-dr-mtbench
- url: https://arxiv.org/abs/2306.05685
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 1bdd247d26956f3cba12e92934dfd60dcf67e5a357c4ff1e1f3db63e9a4a5590
- raw: docs/research/sources/raw/src-dr-mtbench.html | markdown: docs/research/sources/md/src-dr-mtbench.md

## Passage 1
- locator: "Judge-human agreement"

> ### 4.2 High agreement between GPT-4 and humans We compute agreement on MT-bench data. In Table 5(b), GPT-4 with both pairwise comparison and single answer grading show very high agreements with human experts. The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%). This means GPT-4’s judgments closely align with the majority of humans. We also show that GPT-4’s judgments may help humans make better judgments. During our data collection, when a human’s choice deviated from GPT-4, we presented GPT-4’s judgments to humans and ask if they are reasonable (details in Section C.1). Despite different views, humans deemed GPT-4’s judgments reasonable in 75% of cases and are even willing to change their choices in 34% of cases.

## Passage 2
- locator: "Abstract (judge biases)"

> In this paper, we study the LLM-as-a-judge approach by comparing it to the gold standard of human evaluation. We examine several potential limitations of the LLM-as-a-judge approach including position bias, verbosity bias, self-enhancement bias, and limited reasoning ability. We show that some of the biases are minor or can be mitigated. Once addressed, our results from 3K controlled expert votes and 3K crowdsourced human votes in the wild verify that GPT-4 judge match human evaluations at an agreement rate exceeding 80%, achieving the same level of human-human agreement (§4.2, Table 4). Consequently, this suggests LLM-as-a-judge is a scalable method to swiftly evaluate human preference, serving as a promising alternative to traditional human evaluations.

## Claim

MT-Bench: GPT-4 judge agrees with human judgements over 80% on pairwise chat preference (above the ~81% human-human rate in their setup), with position/verbosity/self-enhancement biases documented.

## Stop

Pairwise chat preference judging; agreement does not transfer to claim-level citation checking (see LongCite/FACTS contrasts).

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
