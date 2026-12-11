# Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge

- locator-scope: archived extract for src-uiux-q3-position-bias
- url: https://arxiv.org/html/2406.07791v9
- fetched: 2026-12-11
- published: 2024-06 (v9 later)
- tier: T2 | kind: review | credibility: 0.8
- models and dates: 15 LLM judges across GPT, Claude, Gemini and Llama families; about 150,000 evaluation instances
- sha256: d7182afe2026c0c122b789b8411a6d74e0968f4d7f89e8ab2c5e568bd30297a3
- raw: docs/research/sources/raw/src-uiux-q3-position-bias.html | markdown: docs/research/sources/md/src-uiux-q3-position-bias.md

## Passage 1
- locator: "Abstract"

> LLM-as-a-Judge has emerged as a promising alternative to human evaluators across various tasks, yet inherent biases—particularly position bias, the tendency to favor solutions based on their position within the prompt—compromise its reliability. This exploratory study evaluates position bias in LLM judges across pairwise and list-wise comparison settings, introducing three metrics: repetition stability, position consistency, and preference fairness. Our experiments, involving 15 LLM judges across MTBench and DevBench with 22 tasks and approximately 40 solution-generating models, result in over 150,000 evaluation instances. We identify Judge-Level, Candidate-Level, and Task-Level factors contributing to bias. The findings confirm that position bias is not due to random chance and varies significantly across judges and tasks. While position bias is weakly influenced by the length of prompt components, it is strongly affected by the quality gap between solutions. Our agreement and disagreement analysis among judges further provides insights into the distribution of judging difficulty across the dataset, and highlights the potential for dataset modifications.

## Passage 2
- locator: "§1 Introduction, first paragraph"

> Position bias refers to the tendency of LLM judges to favor certain positions within prompt components rather than evaluating content objectively, as shown in Fig. 1 (a). This bias has been observed across various types of LLM judges Qin et al. (2024); Li et al. (2023c), raising concerns about their reliability. Prior studies have identified position bias alongside other biases and assessed its impact Zheng et al. (2024a); Zheng et al. (2024b); Zeng et al. (2023), but these investigations remain largely preliminary and lack a focused, systematic exploration. Although mitigation strategies have been proposed, they often suffer from incomplete bias removal Guo et al. (2024), added complexity Li et al. (2024b); Khan et al. (2024); Chua et al. (2024), the introduction of new biases Ohi et al. (2024), inconsistent effectiveness Gallegos et al. (2024), or impracticality for closed-source models requiring access to model internals Wang et al. (2025); Yu et al. (2025). Moreover, most empirical studies primarily examine position bias in pairwise settings Wang et al. (2023); Zheng et al. (2024b), leaving its underlying factors and behavior in more complex list-wise paradigms underexplored. These gaps underscore the need for a more systematic, in-depth exploratory analysis of position bias to better understand its origins, manifestations, and implications.

## Claim

Position bias is systematic, differs by judge and task, and is driven mostly by how close the two candidates are in quality, not by prompt length.

## Stop

Text and code tasks, not interfaces; judges up to 2024.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
