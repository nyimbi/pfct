# Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

- locator-scope: archived extract for src-dr-rag-full
- url: https://arxiv.org/html/2005.11401
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 6b9053c6a541646915e1b51b777a4536bd150b81cc19c2f22faf048252544b78
- raw: docs/research/sources/raw/src-dr-rag-full.html | markdown: docs/research/sources/md/src-dr-rag-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Large pre-trained language models have been shown to store factual knowledge in their parameters, and achieve state-of-the-art results when fine-tuned on downstream NLP tasks. However, their ability to access and precisely manipulate knowledge is still limited, and hence on knowledge-intensive tasks, their performance lags behind task-specific architectures. Additionally, providing provenance for their decisions and updating their world knowledge remain open research problems. Pre-trained models with a differentiable access mechanism to explicit non-parametric memory have so far been only investigated for extractive downstream tasks. We explore a general-purpose fine-tuning recipe for retrieval-augmented generation (RAG) — models which combine pre-trained parametric and non-parametric memory for language generation. We introduce RAG models where the parametric memory is a pre-trained seq2seq model and the non-parametric memory is a dense vector index of Wikipedia, accessed with a pre-trained neural retriever. We compare two RAG formulations, one which conditions on the same retrieved passages across the whole generated sequence, and another which can use different passages per token. We fine-tune and evaluate our models on a wide range of knowledge-intensive NLP tasks and set the state of the art on three open domain QA tasks, outperforming parametric seq2seq models and task-specific retrieve-and-extract architectures. For language generation tasks, we find that RAG models generate more specific, diverse and factual language than a state-of-the-art parametric-only seq2seq baseline.

## Passage 2
- locator: "opening prose, paragraph 2"

> Pre-trained neural language models have been shown to learn a substantial amount of in-depth knowledge from data \[47\]. They can do so without any access to an external memory, as a parameterized implicit knowledge base \[51, 52\]. While this development is exciting, such models do have downsides: They cannot easily expand or revise their memory, can’t straightforwardly provide insight into their predictions, and may produce “hallucinations” \[38\]. Hybrid models that combine parametric memory with non-parametric (i.e., retrieval-based) memories \[20, 26, 48\] can address some of these issues because knowledge can be directly revised and expanded, and accessed knowledge can be inspected and interpreted. REALM \[20\] and ORQA \[31\], two recently introduced models that combine masked language models \[8\] with a differentiable retriever, have shown promising results, but have only explored open-domain extractive question answering. Here, we bring hybrid parametric and non-parametric memory to the “workhorse of NLP,” i.e. sequence-to-sequence (seq2seq) models.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
