# Search

- locator-scope: archived extract for src-dr-exa-search
- url: https://exa.ai/docs/reference/search.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 4f6b83255cca73fd7598f464c6f3928f6e3f3c0534413e7df2a60d3418b4bb40
- raw: docs/research/sources/raw/src-dr-exa-search.md | markdown: docs/research/sources/md/src-dr-exa-search.md

## Passage 1
- locator: "Search types"

> - type: 'null' query: type: string minLength: 1 description: The query string for the search. additionalQueries: anyOf: - minItems: 1 maxItems: 10 type: array items: type: string description: >- Additional query variations for deep-search variants. Only works with a deep-search type. When provided, these queries are used alongside the main query for broader results. - type: 'null' type: anyOf: - type: string const: auto description: >- The default. A balanced mode that optimizes for both quality and speed and is recommended for most applications. title: auto - type: string const: lite description: >- Low-cost, low-latency search for real-time and interactive experiences such as chat, voice agents, and autocomplete.

## Passage 2
- locator: "Filters"

> headers: x-request-id: $ref: '#/components/headers/XRequestId' content: application/json: schema: oneOf: - $ref: '#/components/schemas/ErrorResponse' - $ref: '#/components/schemas/X402PaymentChallenge' '403': $ref: '#/components/responses/ForbiddenResponse' '429': $ref: '#/components/responses/TooManyRequestsResponse' '500': $ref: '#/components/responses/InternalServerErrorResponse' '503': $ref: '#/components/responses/ServiceUnavailableResponse' x-codeSamples: - lang: bash source: |- curl -X POST https://api.exa.ai/search \ -H "x-api-key: $EXA_API_KEY" \ -H "Content-Type: application/json" \ -d '{ "query": "<query>", "type": "auto", "contents": { "highlights": true } }' - lang: javascript source: |- import Exa from "exa-js"; const exa = new Exa(process.env.EXA_API_KEY); const result = await exa.search("<query>", { type: "auto", contents: { highlights: true }, }); - lang: python source: |- from exa_py import Exa exa = Exa(api_key="YOUR_API_KEY") result = exa.search( "<query>", type="auto", contents={"highlights": True}, ) components: schemas: SearchRequest: type: object properties: includeDomains: anyOf: - maxItems: 1200 type: array items: type: string description: >- List of domains or domain paths to include in the search. Each entry can be a hostname (for example, `example.com`), a hostname with a path prefix (for example, `example.com/docs`), or a wildcard subdomain (for example, `*.example.com`). If specified, results will only come from the matching domains or paths. Use this parameter for domain or path filtering instead of adding a `site:` operator to the query.

## Claim

- type: 'null' query: type: string minLength: 1 description: The query string for the search. additionalQueries: anyOf: - minItems: 1 maxItems: 10 type: array items: type: string description: >- Additional query variations for deep-search variants. Only works with a deep-search type. When provided, 

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
