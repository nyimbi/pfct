# Tavily Search

- locator-scope: archived extract for src-dr-tavily-search
- url: https://docs.tavily.com/documentation/api-reference/endpoint/search.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 162b299e4dd8ea2401815a7e246ca6f8d6ab968410a97d0d55c15a3f0f6d7229
- raw: docs/research/sources/raw/src-dr-tavily-search.md | markdown: docs/research/sources/md/src-dr-tavily-search.md

## Passage 1
- locator: "Search depth"

> operationId: search requestBody: description: Parameters for the Tavily Search request. required: true content: application/json: schema: type: object properties: query: type: string description: The search query to execute with Tavily. example: who is Leo Messi? search_depth: type: string description: >- Controls the latency vs. relevance tradeoff and how `results[].content` is generated: - `advanced`: Highest relevance with increased latency. Best for detailed, high-precision queries. Returns multiple semantically relevant snippets per URL (configurable via `chunks_per_source`). - `basic`: A balanced option for relevance and latency. Ideal for general-purpose searches. Returns multiple semantically relevant snippets per URL (configurable via `chunks_per_source`).

## Passage 2
- locator: "Include domains"

> default: false include_image_descriptions: type: boolean description: >- When `include_images` is `true`, also add a descriptive text for each image. default: false include_favicon: type: boolean description: Whether to include the favicon URL for each result. default: false include_domains: type: array description: >- A list of domains to specifically include in the search results. Maximum 300 domains. items: type: string default: [] exclude_domains: type: array description: >- A list of domains to specifically exclude from the search results. Maximum 150 domains. items: type: string default: [] include_domains_mode: type: string description: >- Controls how `include_domains` is applied.

## Claim

operationId: search requestBody: description: Parameters for the Tavily Search request. required: true content: application/json: schema: type: object properties: query: type: string description: The search query to execute with Tavily. example: who is Leo Messi? search_depth: type: string descripti

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
