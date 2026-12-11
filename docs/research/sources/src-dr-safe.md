# Long-form factuality in large language models

- locator-scope: archived extract for src-dr-safe
- url: https://arxiv.org/abs/2403.18802
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 596b7d2965840a26bfb1d715c6e97d20ac93034d804cc53590cb52c3a9b1cfbe
- raw: docs/research/sources/raw/src-dr-safe.html | markdown: docs/research/sources/md/src-dr-safe.md

## Passage 1
- locator: "F1@K long-form evaluation"

> This means that in addition to outperforming human raters, SAFE is also more than 20 cheaper than crowdsourced human annotators. Overall, the superior performance of SAFE demonstrates that language models can be used as scalable autoraters that have the potential to outperform crowdsourced human annotators. ### 5 F1@K: Extending F1 with recall from human-preferred length In long-form factuality, model responses are ideally factual (measured by precision—the percentage of supported facts among all facts in the entire response) and long (measured by recall—the percentage of provided facts among all relevant facts that should appear in the response). Prior work such as Min et al. (2023) and Tian et al. (2023) focuses on factual precision since calculating precision is readily achieved by rating individual facts from a long-form response.

## Passage 2
- locator: "Abstract (SAFE method)"

> To benchmark a model’s long-form factuality in open domains, we first use GPT-4 to generate LongFact, a prompt set comprising thousands of questions spanning 38 topics. We then propose that LLM agents can be used as automated evaluators for long-form factuality through a method which we call Search-Augmented Factuality Evaluator (SAFE). SAFE utilizes an LLM to break down a long-form response into a set of individual facts and to evaluate the accuracy of each fact using a multi-step reasoning process comprising sending search queries to Google Search and determining whether a fact is supported by the search results. Furthermore, we propose extending F1 score as an aggregated metric for long-form factuality.

## Claim

SAFE: search-augmented claim checking for long-form factuality with F1@K (supported claims at a target count K) and an LLM judge validated against human annotators.

## Stop

Long-form factuality with search verification; judge-validator agreement is task-specific (see F-DEEPRES-Q2-04).

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
