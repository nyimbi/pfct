# Internet Engineering Task Force (IETF)                  N. Sakimura, Ed.

- locator-scope: archived extract for src-agentic-q2-rfc7636
- url: https://www.rfc-editor.org/rfc/rfc7636.txt
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 1972e5d81cbaba7066cfd46374207bc2b4546b085ed5dd9b034e79e023e0ca31
- raw: docs/research/sources/raw/src-agentic-q2-rfc7636.txt | markdown: docs/research/sources/md/src-agentic-q2-rfc7636.md

## Passage 1
- locator: "Main text"

> 1. Introduction ....................................................3 1.1. Protocol Flow ..............................................5 2. Notational Conventions ..........................................6 3. Terminology .....................................................7 3.1. Abbreviations ..............................................7 4. Protocol ........................................................8 4.1. Client Creates a Code Verifier .............................8 4.2. Client Creates the Code Challenge ..........................8 4.3. Client Sends the Code Challenge with the Authorization Request ......................................9 4.4. Server Returns the Code ....................................9 4.4.1. Error Response ......................................9 4.5. Client Sends the Authorization Code and the Code Verifier to the Token Endpoint ............................10

## Passage 2
- locator: "Detail passage"

> +~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+ | End Device (e.g., Smartphone) | | | | +-------------+ +----------+ | (6) Access Token +----------+ | |Legitimate | | Malicious|<--------------------| | | |OAuth 2.0 App| | App |-------------------->| | | +-------------+ +----------+ | (5) Authorization | | | | ^ ^ | Grant | | | | \ | | | | | | \ (4) | | | | | (1) | \ Authz| | | | | Authz| \ Code | | | Authz | | Request| \ | | | Server | | | \ | | | | | | \ | | | | | v \ | | | | | +----------------------------+ | | | | | | | (3) Authz Code | | | | Operating System/ |<--------------------| | | | Browser |-------------------->| | | | | | (2) Authz Request | | | +----------------------------+ | +----------+ +~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+

## Claim

1. Introduction ....................................................3 1.1. Protocol Flow ..............................................5 2. Notational Conventions ..........................................6 3. Terminology .....................................................7 3.1. Abbreviations ........................

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
