# instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are r

- locator-scope: archived extract for src-agentic-q1-tasks
- url: https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks.md
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 5ddb05da195b2d7e3f90e9cb6b9c744bb36fc62d0be5f42d3cc406c6489e3311
- raw: docs/research/sources/raw/src-agentic-q1-tasks.md | markdown: docs/research/sources/md/src-agentic-q1-tasks.md

## Passage 1
- locator: "Main text"

> > [!NOTE] > > With the Streamable HTTP (SSE) transport, servers often close SSE streams after delivering a response message, which can lead to ambiguity regarding the stream used for subsequent task messages. > > Servers can handle this by enqueueing messages to the client to side-channel task-related messages alongside other responses. > > Servers have flexibility in how they manage SSE streams during task polling and result retrieval, and clients **SHOULD** expect messages to be delivered on any SSE stream, including the HTTP GET stream. > One possible approach is maintaining an SSE stream on `tasks/result` (see notes on the `input_required` status). > Where possible, servers **SHOULD NOT** upgrade to an SSE stream in response to a `tasks/get` request, as the client has indicated it wishes to poll for a result. > > While this note is not prescriptive regarding the specific usage of SSE

## Passage 2
- locator: "Detail passage"

> 1. All requests, notifications, and responses related to a task **MUST** include the `io.modelcontextprotocol/related-task` key in their `_meta` field, with the value set to an object with a `taskId` matching the associated task ID. 1. For example, an elicitation that a task-augmented tool call depends on **MUST** share the same related task ID with that tool call's task. 2. For the `tasks/get`, `tasks/result`, and `tasks/cancel` operations, the `taskId` parameter in the request **MUST** be used as the source of truth for identifying the target task. Requestors **SHOULD NOT** include `io.modelcontextprotocol/related-task` metadata in these requests, and receivers **MUST** ignore such metadata if present in favor of the RPC method parameter. Similarly, for the `tasks/get`, `tasks/list`, and `tasks/cancel` operations, receivers **SHOULD NOT** include `io.modelcontextprotocol/related-task` 

## Claim

> [!NOTE] > > With the Streamable HTTP (SSE) transport, servers often close SSE streams after delivering a response message, which can lead to ambiguity regarding the stream used for subsequent task messages. > > Servers can handle this by enqueueing messages to the client to side-channel task-related messages alongsid

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
