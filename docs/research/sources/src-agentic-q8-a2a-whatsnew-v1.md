# [Skip to content](https://a2a-protocol.org/latest/whats-new-v1/#whats-new-in-a2a-protocol-v10)

- locator-scope: archived extract for src-agentic-q8-a2a-whatsnew-v1
- url: https://a2a-protocol.org/latest/whats-new-v1
- fetched: 2026-12-13
- tier: T2 | kind: oss | credibility: 0.7
- sha256: eac76e7def8d459032e2b51d7a947d6b4746b428ebd524d348daad2014de23b3
- raw: docs/research/sources/raw/src-agentic-q8-a2a-whatsnew-v1.html | markdown: docs/research/sources/md/src-agentic-q8-a2a-whatsnew-v1.md

## Passage 1
- locator: "Main text"

> - ⛔ **REMOVED:** Separate `TextPart`, `FilePart`, and `DataPart` types - ⛔ **REMOVED:** `kind` discriminator field - ⛔ **REMOVED:** Nested `file` object structure - ✅ **NEW:** Single unified `Part` message with `oneof content` field - ✅ **NEW:** Content type determined by which field is present: `text`, `raw`, `url`, or `data` - ✅ **NEW:** `mediaType` field (replaces `mimeType`) - available for all part types - ✅ **NEW:** `filename` field - available for all part types (not just files) - ✅ **NEW:** `raw` field for inline binary content (base64 in JSON) - ✅ **NEW:** `url` field for file references (replaces `file.fileWithUri`)

## Passage 2
- locator: "Detail passage"

> - Renamed operations for consistency and clarity - Reorganized Agent Card structure for better logical grouping - Enhanced extension mechanism with versioning and requirement declarations - More explicit service parameter handling (A2A-Version, A2A-Extensions headers) - **Simplified ID format** - Removed complex compound IDs (e.g., `tasks/{id}`) in favor of simple UUIDs - **Protocol versioning per interface** - Each AgentInterface specifies its own protocol version for better backward compatibility - **Multi-tenancy support** - Native tenant scoping in gRPC requests

## Claim

- ⛔ **REMOVED:** Separate `TextPart`, `FilePart`, and `DataPart` types - ⛔ **REMOVED:** `kind` discriminator field - ⛔ **REMOVED:** Nested `file` object structure - ✅ **NEW:** Single unified `Part` message with `oneof content` field - ✅ **NEW:** Content type determined by which field is present: `text`, `raw`, `url`, o

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
