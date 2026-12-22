# Hybrid Deep Searcher: Scalable Parallel and Sequential Search Reasoning

- locator-scope: archived extract for src-dr-hybrid-full
- url: https://arxiv.org/html/2508.19113
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: cdb4cd8fd371f3d07634e17fb9ad497a8a3ebe404d7b09ccfb496c5468e0534a
- raw: docs/research/sources/raw/src-dr-hybrid-full.html | markdown: docs/research/sources/md/src-dr-hybrid-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Dayoon Ko Jihyuk Kim Haeju Park Sohyeon Kim Dahyun Lee Yongrae Jo ^(††)thanks: Work was done during internship at LG AI Research. ^(†)Corresponding author. Affiliation: Seoul National University Affiliation: LG AI Research Gunhee Kim Moontae Lee Kyungjae Lee Email: dayoon.ko@vision.snu.ac.kr![\[Uncaptioned image\]](2508.19113v3/img/content.png) https://hybriddeepsearcher.github.io/ Affiliation: Seoul National University Affiliation: LG AI Research Affiliation: University of Illinois Chicago Affiliation: University of Seoul

## Passage 2
- locator: "opening prose, paragraph 2"

> Large reasoning models (LRMs) combined with retrieval-augmented generation (RAG) have enabled deep research agents capable of multi-step reasoning with external knowledge retrieval. However, we find that existing approaches rarely demonstrate test-time search scaling. Methods that extend reasoning through single-query sequential search suffer from limited evidence coverage, while approaches that generate multiple independent queries per step often lack structured aggregation, hindering deeper sequential reasoning. We propose a hybrid search strategy to address these limitations. We introduce HybridDeepSearcher, a structured search agent that integrates parallel query expansion with explicit evidence aggregation before advancing to deeper sequential reasoning. To supervise this behavior, we introduce HDS-QA, a novel dataset that guides models to combine broad parallel search with structured aggregation through supervised reasoning–query–retrieval trajectories containing parallel sub-queries. Across five benchmarks, HybridDeepSearcher significantly outperforms the state-of-the-art, improving F1 scores by +15.9 on FanOutQA and +9.2 on BrowseComp^(†). Further analysis shows its consistent test-time search scaling: performance improves as additional search turns or calls are allowed, while competing methods plateau.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
