# Rerank Before You Reason: Analyzing Reranking Tradeoffs through Effective Token Cost in Deep Search Agents

- locator-scope: archived extract for src-dr-rerankreason-full
- url: https://arxiv.org/html/2601.14224
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 4b4cf5cf76b6ac4c24bfd9b425a939f126fd80842f93de2634fc32f47bb61560
- raw: docs/research/sources/raw/src-dr-rerankreason-full.html | markdown: docs/research/sources/md/src-dr-rerankreason-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Deep research agents rely on iterative retrieval and reasoning to answer complex queries, but scaling test-time computation raises significant efficiency concerns. We study how to allocate reasoning budget in deep search pipelines, focusing on the role of listwise reranking. Using the BrowseComp-Plus benchmark, we analyze tradeoffs between model scale, reasoning effort, reranking depth, and total token cost via a novel effective token cost (ETC) metric. Our results show that reranking consistently improves retrieval and end-to-end accuracy, and that moderate reranking often yields larger gains than increasing search-time reasoning, achieving comparable accuracy at substantially lower cost. All our code is available at https://github.com/sahel-sh/DeepHone.

## Passage 2
- locator: "opening prose, paragraph 2"

> Deep research agents Huang et al. (2025); Asai et al. (2024) combine large language models (LLMs) with iterative retrieval and reasoning to answer complex, multi-hop queries that exceed the scope of single-round retrieval-augmented generation (RAG) Lewis et al. (2020); Ram et al. (2023). By decomposing queries into sequences of search actions and reasoning over intermediate evidence, such agents achieve strong performance on reasoning-intensive benchmarks Huang et al. (2025); Xi et al. (2025). However, scaling test-time computation in this manner introduces substantial overhead, making deep search increasingly constrained by efficiency rather than accuracy alone Wang et al. (2025).

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
