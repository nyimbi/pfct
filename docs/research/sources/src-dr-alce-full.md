# Enabling Large Language Models to Generate Text with Citations

- locator-scope: archived extract for src-dr-alce-full
- url: https://arxiv.org/html/2305.14627
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 7653e6151599b3bacaec005c975a904bfc5cb8560167bbdea7c7a56a437cf2fd
- raw: docs/research/sources/raw/src-dr-alce-full.html | markdown: docs/research/sources/md/src-dr-alce-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Large language models (LLMs) have emerged as a widely-used tool for information seeking, but their generated outputs are prone to hallucination. In this work, our aim is to allow LLMs to generate text with citations, improving their factual correctness and verifiability. Existing work mainly relies on commercial search engines and human evaluation, making it challenging to reproduce and compare different modeling approaches. We propose ALCE, the first benchmark for Automatic LLMs’ Citation Evaluation. ALCE collects a diverse set of questions and retrieval corpora and requires building end-to-end systems to retrieve supporting evidence and generate answers with citations. We develop automatic metrics along three dimensions---fluency, correctness, and citation quality---and demonstrate their strong correlation with human judgements. Our experiments with state-of-the-art LLMs and novel prompting strategies show that current systems have considerable room for improvement---For example, on the ELI5 dataset, even the best models lack complete citation support 50% of the time. Our analyses further highlight promising future directions, including developing better retrievers, advancing long-context LLMs, and improving the ability to synthesize information from multiple sources.¹¹ 1 Our code and data are available at https://github.com/princeton-nlp/ALCE.

## Passage 2
- locator: "opening prose, paragraph 2"

> Large language models (LLMs; Brown et al., 2020; OpenAI, 2023) have gained increasing popularity as a tool for information seeking. While they generate engaging and coherent responses, their outputs are prone to hallucination and often contain factually incorrect information Ji et al. (2023). This makes it harder for users to trust and verify LLM-generated outputs without any supporting evidence.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
