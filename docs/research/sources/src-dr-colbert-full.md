# ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT

- locator-scope: archived extract for src-dr-colbert-full
- url: https://arxiv.org/html/2004.12832
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 0973b111690b0edc0a9c26349bfe318da481c57493d03417272c5579766d2a6c
- raw: docs/research/sources/raw/src-dr-colbert-full.html | markdown: docs/research/sources/md/src-dr-colbert-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Conference: Proceedings of the 43rd International ACM SIGIR Conference on Research and Development in Information Retrieval; July 25–30, 2020; Virtual Event, ChinaPrice: 15.00DOI: 10.1145/3397271.3401075ISBN: 978-1-4503-8016-4/20/07 Omar Khattab Affiliation: Stanford University email: okhattab@stanford.edu and Matei Zaharia Affiliation: Stanford University email: matei@cs.stanford.edu © acmlicensed

## Passage 2
- locator: "opening prose, paragraph 2"

> Recent progress in Natural Language Understanding (NLU) is driving fast-paced advances in Information Retrieval (IR), largely owed to fine-tuning deep language models (LMs) for document ranking. While remarkably effective, the ranking models based on these LMs increase computational cost by orders of magnitude over prior approaches, particularly as they must feed each query–document pair through a massive neural network to compute a single relevance score. To tackle this, we present ColBERT, a novel ranking model that adapts deep LMs (in particular, BERT) for efficient retrieval. ColBERT introduces a late interaction architecture that independently encodes the query and the document using BERT and then employs a cheap yet powerful interaction step that models their fine-grained similarity. By delaying and yet retaining this fine-granular interaction, ColBERT can leverage the expressiveness of deep LMs while simultaneously gaining the ability to pre-compute document representations offline, considerably speeding up query processing. Beyond reducing the cost of re-ranking the documents retrieved by a traditional model, ColBERT’s pruning-friendly interaction mechanism enables leveraging vector-similarity indexes for end-to-end retrieval directly from a large document collection. We extensively evaluate ColBERT using two recent passage search datasets. Results show that ColBERT’s effectiveness is competitive with existing BERT-based models (and outperforms every non-BERT baseline), while executing two orders-of-magnitude faster and requiring four orders-of-magnitude fewer FLOPs per query.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
