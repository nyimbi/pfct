# SOARS: System One Assisted Reranking for Agentic Search

- locator-scope: archived extract for src-dr-soars-full
- url: https://arxiv.org/html/2611.32917
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: f85b090172c6cd3c150a599b03e9c18bc729f046bef2537da8ff4f3efb9cd7c7
- raw: docs/research/sources/raw/src-dr-soars-full.html | markdown: docs/research/sources/md/src-dr-soars-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Amin Bigdeli Affiliation: University of Waterloo email: abigdeli@uwaterloo.ca , Liye Fu Affiliation: Thomson Reuters Labs email: liye.fu@thomsonreuters.com , Fattane Zarrinkalam Affiliation: University of Guelph email: fzarrink@uoguelph.ca , Joel Stremmel Affiliation: Thomson Reuters Labs email: joel.stremmel@thomsonreuters.com and Elizabeth Lingg Affiliation: Thomson Reuters Labs email: elizabeth.lingg@thomsonreuters.com

## Passage 2
- locator: "opening prose, paragraph 2"

> Deep search agents address complex information needs through iterative retrieval and reasoning, where the relevance of retrieved evidence influences downstream performance. Existing rerankers improve retrieval effectiveness but introduce substantial latency and cost when invoked throughout the search trajectory. We introduce SOARS, a training-free framework leveraging a System One model for fast, calibrated relevance estimation. At each search step, SOARS selects query-relevant passages from long documents and reranks candidates in a single call, jointly considering the original question and agent-generated sub-query. Across six LLM backbones on BrowseComp-Plus and WebShaper, SOARS consistently improves answer accuracy and evidence recall while reducing search calls, end-to-end latency, and inference cost. On BrowseComp-Plus, it improves GPT-5.4 Mini’s accuracy from 73.9% to 84.7% while reducing search calls from 23 to 14, demonstrating the potential of System One reranking for more effective and efficient deep search.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
