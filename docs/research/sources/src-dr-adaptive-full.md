# adaptive

- locator-scope: archived extract for src-dr-adaptive-full
- url: https://arxiv.org/html/2403.14403
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 88a13ad3486546eedc8e71e8dc4659f273bd0ac77a2884e1df659cdc6302e836
- raw: docs/research/sources/raw/src-dr-adaptive-full.html | markdown: docs/research/sources/md/src-dr-adaptive-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Retrieval-Augmented Large Language Models (LLMs), which incorporate the non-parametric knowledge from external knowledge bases into LLMs, have emerged as a promising approach to enhancing response accuracy in several tasks, such as Question-Answering (QA). However, even though there are various approaches dealing with queries of different complexities, they either handle simple queries with unnecessary computational overhead or fail to adequately address complex multi-step queries; yet, not all user requests fall into only one of the simple or complex categories. In this work, we propose a novel adaptive QA framework that can dynamically select the most suitable strategy for (retrieval-augmented) LLMs from the simplest to the most sophisticated ones based on the query complexity. Also, this selection process is operationalized with a classifier, which is a smaller LM trained to predict the complexity level of incoming queries with automatically collected labels, obtained from actual predicted outcomes of models and inherent inductive biases in datasets. This approach offers a balanced strategy, seamlessly adapting between the iterative and single-step retrieval-augmented LLMs, as well as the no-retrieval methods, in response to a range of query complexities. We validate our model on a set of open-domain QA datasets, covering multiple query complexities, and show that ours enhances the overall efficiency and accuracy of QA systems, compared to relevant baselines including the adaptive retrieval approaches. Code is available at: https://github.com/starsuzi/Adaptive-RAG.

## Passage 2
- locator: "opening prose, paragraph 2"

> Recent Large Language Models (LLMs) Brown et al. (2020); OpenAI (2023); Touvron et al. (2023); Anil et al. (2023) have shown overwhelming performances across diverse tasks, including question-answering (QA) Yang et al. (2018); Kwiatkowski et al. (2019). However, they still generate factually incorrect answers since their knowledge solely relies on their parametric memory Kasai et al. (2022); Mallen et al. (2023). Meanwhile, memorizing all the (ever-changing) world knowledge may not be possible. To address this problem, retrieval-augmented LLMs Borgeaud et al. (2022); Izacard et al. (2023); Shi et al. (2023), which incorporate non-parametric knowledge into LLMs with additional retrieval modules, have gained much increasing attention. Specifically, these models access a knowledge base, which serves as an extensive repository of information across various subjects and disciplines, to retrieve information relevant to the given input, and then incorporate the retrieved information into LLMs, which enables them to stay accurate and current with the world knowledge.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
