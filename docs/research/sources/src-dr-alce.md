# Enabling Large Language Models to Generate Text with Citations

- locator-scope: archived extract for src-dr-alce
- url: https://arxiv.org/abs/2305.14627
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: ac8809fe3ca1d52a413f41ef97afd71c43924944d512c90477ec0c28f2ea3a4d
- raw: docs/research/sources/raw/src-dr-alce.pdf | markdown: docs/research/sources/md/src-dr-alce.md

## Passage 1
- locator: "Auto-vs-human agreement"

> Furthermore, the Cohen’s kappa coefficient between human and ALCE suggests substantial agreement for citation recall (0.698) and moderate agreement for citation precision (0.525). We also show in §G.5 that our automatic evaluation achieves high accuracy when treating human annotations as gold labels (85.1% for citation recall and 77.6% for citation precision). 7 Related Work Evaluating citations. Generating text with citations is closely related to attribution. Rashkin et al. (2023) define the “attributable to identified sources” (AIS) score to measure how faithful a generated text is to its sources. Bohnet et al. (2022) apply AIS scores on a single-document short-answer QA dataset. Honovich et al. (2022); Yue et al.

## Passage 2
- locator: "ELI5 support failure"

> Our experiments with state-of-the-art LLMs and novel prompting strategies show that current systems have considerable room for improvement—For example, on the ELI5 dataset, even the best models lack complete citation support 50% of the time. Our analyses further highlight promising future directions, including developing better retrievers, advancing long-context LLMs, and improving the ability to synthesize information from multiple sources.1 1 Introduction Large language models (LLMs; Brown et al., 2020; OpenAI, 2023) have gained increasing popularity as a tool for information seeking. While they generate engaging and coherent responses, their outputs are prone to hallucination and often contain factually incorrect information (Ji et al., 2023).

## Claim

ALCE citation checking: automatic recall/precision metrics agree with human judgement at 85.1%/77.6%; best models lacked complete citation support on ~50% of ELI5 generations.

## Stop

Sentence-level entailment against cited passages; support does not certify factual correctness against the world.

## Conversion

Stored markdown converted from the raw bytes with pdftotext (plain text converted to markdown) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
