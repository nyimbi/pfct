# LongCite: Enabling LLMs to Generate Fine-grained Citations in Long-Context QA

- locator-scope: archived extract for src-dr-longcite-full
- url: https://arxiv.org/html/2409.02897
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: c88e469253404df9339e8e8b13f52cbf9164fb5e7d59d06361a04a297fc341f9
- raw: docs/research/sources/raw/src-dr-longcite-full.html | markdown: docs/research/sources/md/src-dr-longcite-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Jiajie Zhang Yushi Bai Xin Lv Affiliation: Zhipu AI Wanjun Gu Affiliation: Tsinghua University Danqing Liu Affiliation: Tsinghua University Minhao Zou Affiliation: Tsinghua University Shulin Cao Affiliation: Zhipu AI Lei Hou Affiliation: Tsinghua University Yuxiao Dong Affiliation: Tsinghua University Ling Feng Affiliation: Tsinghua University Juanzi Li Affiliation: Tsinghua University

## Passage 2
- locator: "opening prose, paragraph 2"

> Though current long-context large language models (LLMs) have demonstrated impressive capacities in answering user questions based on extensive text, the lack of citations in their responses makes user verification difficult, leading to concerns about their trustworthiness due to their potential hallucinations. In this work, we aim to enable long-context LLMs to generate responses with fine-grained sentence-level citations, improving their faithfulness and verifiability. We first introduce LongBench-Cite, an automated benchmark for assessing current LLMs’ performance in Long-Context Question Answering with Citations (LQAC), revealing considerable room for improvement. To this end, we propose CoF (Coarse to Fine), a novel pipeline that utilizes off-the-shelf LLMs to automatically generate long-context QA instances with precise sentence-level citations, and leverage this pipeline to construct LongCite-45k, a large-scale SFT dataset for LQAC. Finally, we train LongCite-8B and LongCite-9B using the LongCite-45k dataset, successfully enabling their generation of accurate responses and fine-grained sentence-level citations in a single output. The evaluation results on LongBench-Cite show that our trained models achieve state-of-the-art citation quality, surpassing advanced proprietary models including GPT-4o. We also discover that SFT with citation information effectively reduces hallucinations and enables a more uniform utilization of context. Our code & models are at: https://github.com/THUDM/LongCite.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
