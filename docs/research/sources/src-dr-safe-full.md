# Long-form factuality in large language models

- locator-scope: archived extract for src-dr-safe-full
- url: https://arxiv.org/html/2403.18802
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 7c398bb3de2fd71d55e82c1f9ec1b0fb3ccb62551b1042f671dada90558cb163
- raw: docs/research/sources/raw/src-dr-safe-full.html | markdown: docs/research/sources/md/src-dr-safe-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Jerry Wei ^(††)thanks: Lead contributors. Author contributions listed at the end of the paper. Chengrun Yang Xinying Song Yifeng Lu Nathan Hu Affiliation: Affiliation: Google DeepMind Affiliation: Stanford University Jie Huang Dustin Tran Daiyi Peng Ruibo Liu Da Huang Affiliation: Affiliation: Google DeepMind Affiliation: University of Illinois at Urbana-Champaign Cosmo Du Quoc V. Le Affiliation: Affiliation: Google DeepMind

## Passage 2
- locator: "opening prose, paragraph 2"

> Large language models (LLMs) often generate content that contains factual errors when responding to fact-seeking prompts on open-ended topics. To benchmark a model’s long-form factuality in open domains, we first use GPT-4 to generate LongFact, a prompt set comprising thousands of questions spanning 38 topics. We then propose that LLM agents can be used as automated evaluators for long-form factuality through a method which we call Search-Augmented Factuality Evaluator (SAFE). SAFE utilizes an LLM to break down a long-form response into a set of individual facts and to evaluate the accuracy of each fact using a multi-step reasoning process comprising sending search queries to Google Search and determining whether a fact is supported by the search results. Furthermore, we propose extending F1 score as an aggregated metric for long-form factuality. To do so, we balance the percentage of supported facts in a response (precision) with the percentage of provided facts relative to a hyperparameter representing a user’s preferred response length (recall).

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
