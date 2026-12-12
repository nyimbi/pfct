# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-tools
- url: https://modelcontextprotocol.io/specification/2025-11-25/server/tools.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: b2e4e012bec488e48858c36609ac9c449c6e3030a2a7aecd8a1c29795b6e1516
- raw: docs/research/sources/raw/src-agentic-q1-tools.md | markdown: docs/research/sources/md/src-agentic-q1-tools.md

## Passage 1
- locator: "Main text"

> * `name`: Unique identifier for the tool * `title`: Optional human-readable name of the tool for display purposes. * `description`: Human-readable description of functionality * `icons`: Optional array of icons for display in user interfaces * `inputSchema`: JSON Schema defining expected parameters * Follows the [JSON Schema usage guidelines](https://modelcontextprotocol.io/specification/2025-11-25/basic.md#json-schema-usage) * Defaults to 2020-12 if no `$schema` field is present * **MUST** be a valid JSON Schema object (not `null`) * For tools with no parameters, use one of these valid approaches: * `{ "type": "object", "additionalProperties": false }` - **Recommended**: explicitly accepts only empty objects * `{ "type": "object" }` - accepts any object (including with properties) * `outputSchema`: Optional JSON Schema defining expected output structure * Follows the [JSON Schema usage 

## Passage 2
- locator: "Detail passage"

> ```json theme={null} { "jsonrpc": "2.0", "id": 1, "result": { "tools": [ { "name": "get_weather", "title": "Weather Information Provider", "description": "Get current weather information for a location", "inputSchema": { "type": "object", "properties": { "location": { "type": "string", "description": "City name or zip code" } }, "required": ["location"] }, "icons": [ { "src": "https://example.com/weather-icon.png", "mimeType": "image/png", "sizes": ["48x48"] } ], "execution": { "taskSupport": "optional" } } ], "nextCursor": "next-page-cursor" } } ```

## Claim

* `name`: Unique identifier for the tool * `title`: Optional human-readable name of the tool for display purposes. * `description`: Human-readable description of functionality * `icons`: Optional array of icons for display in user interfaces * `inputSchema`: JSON Schema defining expected parameters * Follows the [JSON 

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
