# Internet Engineering Task Force (IETF)                          M. Jones

- locator-scope: archived extract for src-agentic-q2-rfc8693
- url: https://www.rfc-editor.org/rfc/rfc8693.txt
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 358d658014738bf4dc56c8aae2094ce716ede23b6d5a80488a7dc8e8d72da609
- raw: docs/research/sources/raw/src-agentic-q2-rfc8693.txt | markdown: docs/research/sources/md/src-agentic-q2-rfc8693.md

## Passage 1
- locator: "Main text"

> resource OPTIONAL. A URI that indicates the target service or resource where the client intends to use the requested security token. This enables the authorization server to apply policy as appropriate for the target, such as determining the type and content of the token to be issued or if and how the token is to be encrypted. In many cases, a client will not have knowledge of the logical organization of the systems with which it interacts and will only know a URI of the service where it intends to use the token. The "resource" parameter allows the client to indicate to the authorization server where it intends to use the issued token by providing the location, typically as an https URL, in the token exchange request in the same form that will be used to access that resource. The authorization server will typically have the capability to map from a resource URI value to an appropriate po

## Passage 2
- locator: "Detail passage"

> 1. Introduction 1.1. Delegation vs. Impersonation Semantics 1.2. Requirements Notation and Conventions 1.3. Terminology 2. Token Exchange Request and Response 2.1. Request 2.1.1. Relationship between Resource, Audience, and Scope 2.2. Response 2.2.1. Successful Response 2.2.2. Error Response 2.3. Example Token Exchange 3. Token Type Identifiers 4. JSON Web Token Claims and Introspection Response Parameters 4.1. "act" (Actor) Claim 4.2. "scope" (Scopes) Claim 4.3. "client_id" (Client Identifier) Claim 4.4. "may_act" (Authorized Actor) Claim 5. Security Considerations 6. Privacy Considerations 7. IANA Considerations 7.1. OAuth URI Registration 7.2. OAuth Parameters Registration 7.3. OAuth Access Token Type Registration 7.4. JSON Web Token Claims Registration 7.5. OAuth Token Introspection Response Registration 8. References 8.1. Normative References 8.2. Informative References Appendix A. 

## Claim

resource OPTIONAL. A URI that indicates the target service or resource where the client intends to use the requested security token. This enables the authorization server to apply policy as appropriate for the target, such as determining the type and content of the token to be issued or if and how the token is to be en

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
