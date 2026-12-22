# The Probabilistic Relevance Framework: BM25 and Beyond

- locator-scope: archived extract for src-dr-bm25-full
- url: https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 11a9ef825dfd3fe50c8621273d02ea26b6f502b60379db9519d6c5c10de4fd25
- raw: docs/research/sources/raw/src-dr-bm25-full.pdf | markdown: docs/research/sources/md/src-dr-bm25-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Abstract The Probabilistic Relevance Framework (PRF) is a formal framework for document retrieval, grounded in work done in the 1970–1980s, which led to the development of one of the most successful text-retrieval algo- rithms, BM25. In recent years, research in the PRF has yielded new retrieval models capable of taking into account document meta-data (especially structure and link-graph information). Again, this has led to one of the most successful Web-search and corporate-search algo- rithms, BM25F. This work presents the PRF from a conceptual point of view, describing the probabilistic modelling assumptions behind the framework and the diﬀerent ranking algorithms that result from its application: the binary independence model, relevance feedback mod- els, BM25 and BM25F. It also discusses the relation between the PRF and other statistical models for IR, and covers some related topics, such as the use of non-textual features, and parameter optimisation for models with free parameters. 1 Introduction

## Passage 2
- locator: "opening prose, paragraph 2"

> This monograph addresses the classical probabilistic model of informa- tion retrieval. The model is characterised by including a speciﬁc notion of relevance, an explicit variable associated with a query–document pair, normally hidden in the sense of not observable. The model revolves around the notion of estimating a probability of relevance for each pair, and ranking documents in relation to a given query in descending order of probability of relevance. The best-known instantiation of the model is the BM25 term-weighting and document-scoring function. The model has been developed in stages over a period of about 30 years, with a precursor in 1960. A few of the main references are as follows: [30, 44, 46, 50, 52, 53, 58]; other surveys of a range of proba- bilistic approaches include [14, 17]. Some more detailed references are given below. There are a number of later developments of IR models which are also probabilistic but which diﬀer considerably from the models developed here — speciﬁcally and notably the language model (LM) approach [24, 26, 33] and the divergence from randomness (DFR) mod- els [2]. For this reason we refer to the family of models developed here as the Probabilistic Relevance Framework (PRF), emphasising the

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
