# /* JSON-RPC types */

- locator-scope: archived extract for src-agentic-q1-schema-ts
- url: https://raw.githubusercontent.com/modelcontextprotocol/specification/main/schema/2025-11-25/schema.ts
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: e74b56e73b2e37bdb595f74ba22e428ad7f07aa3519355ba661d681298ed38ac
- raw: docs/research/sources/raw/src-agentic-q1-schema-ts.txt | markdown: docs/research/sources/md/src-agentic-q1-schema-ts.md

## Passage 1
- locator: "LATEST_PROTOCOL_VERSION"

> that can be decoded off the wire, or encoded to be sent. * * @category JSON-RPC */ export type JSONRPCMessage = JSONRPCRequest | JSONRPCNotification | JSONRPCResponse; /** @internal */ export const LATEST_PROTOCOL_VERSION = "2025-11-25"; /** @internal */ export const JSONRPC_VERSION = "2.0"; /** * A progress token, used to associate progress notifications with the original request. * * @category Common Types */ export type ProgressToken = string | number; /** * An opaque token used to represent a cursor for pagination. * * @category Common Types */ export type Cursor = string; /** * Common params for any task-augmented request.

## Passage 2
- locator: "Detail passage"

> /** * Capabilities that a server may support. Known capabilities are defined here, in this schema, but this is not a closed set: any server can define its own, additional capabilities. * * @category `initialize` */ export interface ServerCapabilities { /** * Experimental, non-standard capabilities that the server supports. */ experimental?: { [key: string]: object }; /** * Present if the server supports sending log messages to the client. */ logging?: object; /** * Present if the server supports argument autocompletion suggestions. */ completions?: object; /** * Present if the server offers any prompt templates. */ prompts?: { /** * Whether this server supports notifications for changes to the prompt list. */ listChanged?: boolean; }; /** * Present if the server offers any resources to read. */ resources?: { /** * Whether this server supports subscribing to resource updates. */ subscribe

## Claim

that can be decoded off the wire, or encoded to be sent. * * @category JSON-RPC */ export type JSONRPCMessage = JSONRPCRequest | JSONRPCNotification | JSONRPCResponse; /** @internal */ export const LATEST_PROTOCOL_VERSION = "2025-11-25"; /** @internal */ export const JSONRPC_VERSION = "2.0"; /** * A progress token, use

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
