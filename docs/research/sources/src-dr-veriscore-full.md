# veriscore

- locator-scope: archived extract for src-dr-veriscore-full
- url: https://arxiv.org/html/2406.19276
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 038b8ba0a796c0e4199199fd63bd0678bd365158c66d38b721c74161917dcadb
- raw: docs/research/sources/raw/src-dr-veriscore-full.html | markdown: docs/research/sources/md/src-dr-veriscore-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Yixiao Song Affiliation: Manning College of Information and Computer Sciences, UMass Amherst Affiliation: Department of Linguistics, UMass Amherst Email: yixiaosong@umass.edu Yekyung Kim Affiliation: Manning College of Information and Computer Sciences, UMass Amherst Email: yekyungkim@umass.edu Mohit Iyyer Affiliation: Manning College of Information and Computer Sciences, UMass Amherst Email: miyyer@umass.edu

## Passage 2
- locator: "opening prose, paragraph 2"

> Existing metrics for evaluating the factuality of long-form text, such as FActScore (Min et al., 2023) and Safe (Wei et al., 2024), decompose an input text into “atomic claims” and verify each against a knowledge base like Wikipedia. These metrics are not suitable for most generation tasks because they assume that every claim is verifiable (i.e., can plausibly be proven true or false). We address this issue with VeriScore,¹¹ 1 Code and data are available at https://github.com/Yixiao-Song/VeriScore. a metric for diverse long-form generation tasks that contain both verifiable and unverifiable content. VeriScore can be effectively implemented with either closed or fine-tuned open-weight language models, and human evaluation confirms that VeriScore’s extracted claims are more sensible than those from competing methods across eight different long-form tasks. We use VeriScore to evaluate generations from 16 different models across multiple long-form tasks and find that while GPT-4o is the best-performing model overall, open-weight models such as Mixtral- \$8\times 22\$ are closing the gap. We show that an LM’s VeriScore on one task (e.g., biography generation) does not necessarily correlate to its VeriScore on a different task (e.g., long-form QA), highlighting the need for expanding factuality evaluation across tasks with varying fact density.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
