# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q4-mrtr-2026
- url: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 9b2a242339525f9a8b37913fd8519b709d2b2bca90ac87c76336ed8bdd5f3039
- raw: docs/research/sources/raw/src-agentic-q4-mrtr-2026.md | markdown: docs/research/sources/md/src-agentic-q4-mrtr-2026.md

## Passage 1
- locator: "Main text"

> 1. If a client receives an `InputRequiredResult` that contains the `inputRequests` field, the client **MUST** construct the requested inputs before retrying the original request. If the `InputRequiredResult` does *not* contain the `inputRequests` field, the client **MAY** retry the original request immediately. 2. If an `InputRequiredResult` contains the `requestState` field, the client **MUST** echo back the exact value of that field when retrying the original request. Clients **MUST NOT** inspect, parse, modify, or make any assumptions about the `requestState` contents. If the `InputRequiredResult` does not contain a `requestState` field, the client **MUST NOT** include one in the retry. 3. The JSON-RPC `id` **MUST** be different between the initial request and the retry, as they are independent requests. 4. Both the `inputRequests` and `requestState` fields affect only the client's re

## Passage 2
- locator: "Detail passage"

> ```json theme={null} { "jsonrpc": "2.0", "id": 1, "result": { "resultType": "input_required", "inputRequests": { // Elicitation request. "github_login": { "method": "elicitation/create", "params": { "mode": "form", "message": "Please provide your GitHub username", "requestedSchema": { "type": "object", "properties": { "name": { "type": "string" } }, "required": ["name"] } } }, // Sampling request. "capital_of_france": { "method": "sampling/createMessage", "params": { "messages": [ { "role": "user", "content": { "type": "text", "text": "What is the capital of France?" } } ], "modelPreferences": { "hints": [{ "name": "claude-3-sonnet" }], "intelligencePriority": 0.8, "speedPriority": 0.5 }, "systemPrompt": "You are a helpful assistant.", "maxTokens": 100 } } }, "requestState": "AEAD-protected blob" } } ```

## Claim

1. If a client receives an `InputRequiredResult` that contains the `inputRequests` field, the client **MUST** construct the requested inputs before retrying the original request. If the `InputRequiredResult` does *not* contain the `inputRequests` field, the client **MAY** retry the original request immediately. 2. If a

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
