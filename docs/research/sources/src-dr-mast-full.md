# Why Do Multi-Agent LLM Systems Fail?

- locator-scope: archived extract for src-dr-mast-full
- url: https://arxiv.org/html/2503.13657
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 252e1c7721675e902c6ebd8f757134830ff99ef4258898935923e6164fb80183
- raw: docs/research/sources/raw/src-dr-mast-full.html | markdown: docs/research/sources/md/src-dr-mast-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Mert Cemri Melissa Z. Pan Shuyi Yang Lakshya A Agrawal Affiliation: UC Berkeley Bhavya Chopra Affiliation: UC Berkeley Rishabh Tiwari Affiliation: UC Berkeley Kurt Keutzer Affiliation: UC Berkeley Aditya Parameswaran Affiliation: UC Berkeley Dan Klein Affiliation: UC Berkeley Kannan Ramchandran Affiliation: UC Berkeley Matei Zaharia Affiliation: UC Berkeley Joseph E. Gonzalez Affiliation: UC Berkeley Ion Stoica Affiliation: UC Berkeley Affiliation: Intesa Sanpaolo\*Equal Contribution

## Passage 2
- locator: "opening prose, paragraph 2"

> Despite enthusiasm for Multi-Agent LLM Systems (MAS), their performance gains on popular benchmarks are often minimal. This gap highlights a critical need for a principled understanding of why MAS fail. Addressing this question requires systematic identification and analysis of failure patterns. We introduce MAST-Data, a comprehensive dataset of 1600+ annotated traces collected across 7 popular MAS frameworks. MAST-Data is the first multi-agent system dataset to outline the failure dynamics in MAS for guiding the development of better future systems. To enable systematic classification of failures for MAST-Data, we build the first Multi-Agent System Failure Taxonomy (MAST). We develop MAST through rigorous analysis of 150 traces, guided closely by expert human annotators and validated by high inter-annotator agreement ( \$\kappa=0.88{}\$ ). This process identifies 14 unique modes, clustered into 3 categories: (i) system design issues, (ii) inter-agent misalignment, and (iii) task verification. To enable scalable annotation, we develop an LLM-as-a-Judge pipeline with high agreement with human annotations. We leverage MAST and MAST-Data to analyze failure patterns across models (GPT4, Claude 3, Qwen2.5, CodeLlama) and tasks (coding, math, general agent), demonstrating opportunities for improvement through better MAS design. Our analysis provides insights revealing that identified failures require more sophisticated solutions, highlighting a clear roadmap for future research. We publicly release our comprehensive dataset (MAST-Data), the MAST, and our LLM annotator to facilitate widespread research and development in MAS.¹¹ 1 https://github.com/multi-agent-systems-failure-taxonomy/MAST²² 2 https://huggingface.co/datasets/mcemri/MAST-Data

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
