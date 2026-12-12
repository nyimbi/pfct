# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-sampling
- url: https://modelcontextprotocol.io/specification/2025-11-25/client/sampling.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 821559547d868a73dfd5df0c9d625799e7978b64edf693446f5e8f68e52a5462
- raw: docs/research/sources/raw/src-agentic-q1-sampling.md | markdown: docs/research/sources/md/src-agentic-q1-sampling.md

## Passage 1
- locator: "Main text"

> ```json theme={null} { "jsonrpc": "2.0", "id": 2, "method": "sampling/createMessage", "params": { "messages": [ { "role": "user", "content": { "type": "text", "text": "What's the weather like in Paris and London?" } }, { "role": "assistant", "content": [ { "type": "tool_use", "id": "call_abc123", "name": "get_weather", "input": { "city": "Paris" } }, { "type": "tool_use", "id": "call_def456", "name": "get_weather", "input": { "city": "London" } } ] }, { "role": "user", "content": [ { "type": "tool_result", "toolUseId": "call_abc123", "content": [ { "type": "text", "text": "Weather in Paris: 18°C, partly cloudy" } ] }, { "type": "tool_result", "toolUseId": "call_def456", "content": [ { "type": "text", "text": "Weather in London: 15°C, rainy" } ] } ] } ], "tools": [ { "name": "get_weather", "description": "Get current weather for a city", "inputSchema": { "type": "object", "properties": { 

## Passage 2
- locator: "Detail passage"

> ```json theme={null} { "jsonrpc": "2.0", "id": 1, "method": "sampling/createMessage", "params": { "messages": [ { "role": "user", "content": { "type": "text", "text": "What's the weather like in Paris and London?" } } ], "tools": [ { "name": "get_weather", "description": "Get current weather for a city", "inputSchema": { "type": "object", "properties": { "city": { "type": "string", "description": "City name" } }, "required": ["city"] } } ], "toolChoice": { "mode": "auto" }, "maxTokens": 1000 } } ```

## Claim

```json theme={null} { "jsonrpc": "2.0", "id": 2, "method": "sampling/createMessage", "params": { "messages": [ { "role": "user", "content": { "type": "text", "text": "What's the weather like in Paris and London?" } }, { "role": "assistant", "content": [ { "type": "tool_use", "id": "call_abc123", "name": "get_weather",

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
