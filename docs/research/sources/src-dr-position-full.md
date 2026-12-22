# Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge

- locator-scope: archived extract for src-dr-position-full
- url: https://arxiv.org/html/2406.07791
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: d7182afe2026c0c122b789b8411a6d74e0968f4d7f89e8ab2c5e568bd30297a3
- raw: docs/research/sources/raw/src-dr-position-full.html | markdown: docs/research/sources/md/src-dr-position-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> LLM-as-a-Judge has emerged as a promising alternative to human evaluators across various tasks, yet inherent biases—particularly position bias, the tendency to favor solutions based on their position within the prompt—compromise its reliability. This exploratory study evaluates position bias in LLM judges across pairwise and list-wise comparison settings, introducing three metrics: repetition stability, position consistency, and preference fairness. Our experiments, involving 15 LLM judges across MTBench and DevBench with 22 tasks and approximately 40 solution-generating models, result in over 150,000 evaluation instances. We identify Judge-Level, Candidate-Level, and Task-Level factors contributing to bias. The findings confirm that position bias is not due to random chance and varies significantly across judges and tasks. While position bias is weakly influenced by the length of prompt components, it is strongly affected by the quality gap between solutions. Our agreement and disagreement analysis among judges further provides insights into the distribution of judging difficulty across the dataset, and highlights the potential for dataset modifications.

## Passage 2
- locator: "opening prose, paragraph 2"

> Figure 1: Overview of our experiment settings: (a) Position bias is observed when LLM judges consistently favor a specific position rather than evaluating the content, with repeated trials ensuring the deviations are not due to random variations. (b) Preference fairness is defined and measured through the distribution of choice pairs to assess the fairness of judgments. (c) The settings are extended from pairwise comparisons to list-wise comparisons, involving evaluations of more than two candidate models.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
