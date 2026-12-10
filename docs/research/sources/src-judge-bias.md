# Self-Preference Bias in LLM-as-a-Judge

- locator-scope: archived extract for src-judge-bias
- url: https://arxiv.org/html/2410.21819v1
- fetched: 2026-12-10
- tier: T2 | kind: review | credibility: 0.7
- sha256: 54ac265bcc9ddd7bf389642e11f917f502f87654711962a8356b0e703056225d
- raw: docs/research/sources/raw/src-judge-bias.html | markdown: docs/research/sources/md/src-judge-bias.md

## Passage 1
- locator: "Abstract"

> Automated evaluation leveraging large language models (LLMs), commonly referred to as LLM evaluators or LLM-as-a-judge, has been widely used in measuring the performance of dialogue systems. However, the self-preference bias in LLMs has posed significant risks, including promoting specific styles or policies intrinsic to the LLMs. Despite the importance of this issue, there is a lack of established methods to measure the self-preference bias quantitatively, and its underlying causes are poorly understood. In this paper, we introduce a novel quantitative metric to measure the self-preference bias. Our experimental results demonstrate that GPT-4 exhibits a significant degree of self-preference bias. To explore the causes, we hypothesize that LLMs may favor outputs that are more familiar to them, as indicated by lower perplexity. We analyze the relationship between LLM evaluations and the perplexities of outputs. Our findings reveal that LLMs assign significantly higher evaluations to outputs with lower perplexity than human evaluators, regardless of whether the outputs were self-generated. This suggests that the essence of the bias lies in perplexity and that the self-preference bias exists because LLMs prefer texts more familiar to them.

## Passage 2
- locator: "2 Related Work"

> The self-preference bias is only one of several limitations inherent in the LLM-as-a-judge paradigm. Zheng et al. (2024) identified other biases such as position bias, where specific positions within a prompt are preferentially selected, and verbosity bias, which favors longer responses. Position bias can be addressed relatively easily by rearranging the order of comparative options within the prompt, and alignment-based methods to mitigate the bias have also been proposed (Li et al., 2024). Additionally, Saito et al. (2023) investigated the presence of verbosity bias in GPT-4 and GPT-3.5-Turbo, focusing on the quantification of bias by examining the error rates associated with longer versus shorter text options.

## Claim

LLM judges exhibit self-preference, position, and verbosity biases that inflate scores for familiar, early-positioned, and longer outputs.

## Stop

Measured on dialogue-evaluation setups; effect sizes in coding-agent review are extrapolated, not measured there.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
