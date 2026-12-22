# Dense Passage Retrieval for Open-Domain Question Answering

- locator-scope: archived extract for src-dr-dpr-full
- url: https://arxiv.org/html/2004.04906
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 008a9e2cb2af86a615c03c7c6a4205f9f66513baa597cb0a5b031ec0506fc96c
- raw: docs/research/sources/raw/src-dr-dpr-full.html | markdown: docs/research/sources/md/src-dr-dpr-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Vladimir Karpukhin ^(††)thanks: Equal contribution Barlas Oğuz^(††)footnotemark: Sewon Min^(†) Patrick Lewis Ledell Wu Sergey Edunov Danqi Chen^(‡) Wen-tau Yih Affiliation: Facebook AI ^(†)University of Washington ^(‡)Princeton University Affiliation: {vladk, barlaso, plewis, ledell, edunov, scottyih}@fb.com Email: sewon@cs.washington.edu Email: danqic@cs.princeton.edu

## Passage 2
- locator: "opening prose, paragraph 2"

> Open-domain question answering relies on efficient passage retrieval to select candidate contexts, where traditional sparse vector space models, such as TF-IDF or BM25, are the de facto method. In this work, we show that retrieval can be practically implemented using dense representations alone, where embeddings are learned from a small number of questions and passages by a simple dual-encoder framework. When evaluated on a wide range of open-domain QA datasets, our dense retriever outperforms a strong Lucene-BM25 system greatly by 9%-19% absolute in terms of top-20 passage retrieval accuracy, and helps our end-to-end QA system establish new state-of-the-art on multiple open-domain QA benchmarks.¹¹ 1 The code and trained models have been released at https://github.com/facebookresearch/DPR.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
