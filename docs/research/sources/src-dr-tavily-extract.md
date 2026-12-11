# Tavily Extract

- locator-scope: archived extract for src-dr-tavily-extract
- url: https://docs.tavily.com/documentation/api-reference/endpoint/extract.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 1c37f3f532cf25d85a75679bbb7da2966c030eefc895b592124ccfce4ab85f5f
- raw: docs/research/sources/raw/src-dr-tavily-extract.md | markdown: docs/research/sources/md/src-dr-tavily-extract.md

## Passage 1
- locator: "Extract"

> example: - https://en.wikipedia.org/wiki/Artificial_intelligence - https://en.wikipedia.org/wiki/Machine_learning - https://en.wikipedia.org/wiki/Data_science minItems: 1 maxItems: 20 query: type: string description: >- User intent for reranking extracted content chunks. When provided, chunks are reranked based on relevance to this query. chunks_per_source: type: integer description: >- Chunks are short content snippets (about 800 characters each) pulled directly from the source. Use `chunks_per_source` to define the maximum number of relevant chunks returned per source and to control the `raw_content` length. Chunks will appear in the `raw_content` field as: `<chunk 1> [...] <chunk 2> [...] <chunk 3>`. If a page splits into no more chunks than `chunks_per_source`, its full content is returned.

## Passage 2
- locator: "Reranking"

> example: - https://en.wikipedia.org/wiki/Artificial_intelligence - https://en.wikipedia.org/wiki/Machine_learning - https://en.wikipedia.org/wiki/Data_science minItems: 1 maxItems: 20 query: type: string description: >- User intent for reranking extracted content chunks. When provided, chunks are reranked based on relevance to this query. chunks_per_source: type: integer description: >- Chunks are short content snippets (about 800 characters each) pulled directly from the source. Use `chunks_per_source` to define the maximum number of relevant chunks returned per source and to control the `raw_content` length. Chunks will appear in the `raw_content` field as: `<chunk 1> [...] <chunk 2> [...] <chunk 3>`.

## Claim

example: - https://en.wikipedia.org/wiki/Artificial_intelligence - https://en.wikipedia.org/wiki/Machine_learning - https://en.wikipedia.org/wiki/Data_science minItems: 1 maxItems: 20 query: type: string description: >- User intent for reranking extracted content chunks. When provided, chunks are re

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
