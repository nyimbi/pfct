# Cloudflare now uses post-quantum cryptography to talk to your origin server

- locator-scope: archived extract for src-pqc-q4-cloudflare-origins-2023
- url: https://blog.cloudflare.com/post-quantum-to-origins
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: ae0fbc3e66a33e0d3b2498613a39066b55ad2a44fbc55bbf0c808394749e4f76
- raw: docs/research/sources/raw/src-pqc-q4-cloudflare-origins-2023.html | markdown: docs/research/sources/md/src-pqc-q4-cloudflare-origins-2023.md

## Passage 1
- locator: "HelloRetryRequest method"

> By the way, this guessing of keyshares is a new feature of TLS 1.3, and it is the main reason why it’s faster than TLS 1.2. *Protocol flow for server-authenticated TLS 1.3 with a supported client keyshare on the left and a* HelloRetryRequest *on the right.* In both cases the client sends a *client keyshare* to the server. From this client keyshare the server generates the *shared key*. The server then returns a *server keyshare* with which the client can also compute the shared key. This shared key is used to protect the rest of the connection using symmetric cryptography, such as AES. Today X25519 is used as the key agreement in the vast majority of connections.

## Passage 2
- locator: "Keyshare handling"

> The browser (client) starts by sending a *ClientHello* message that contains among other things, the hostname (SNI) and the list of key agreement methods it supports. To remove a round trip, the client is allowed to make a guess of what the server supports and start the key agreement by sending one or more *client keyshares*. That guess might be correct (on the left in the diagram below) or the client has to retry (on the right). By the way, this guessing of keyshares is a new feature of TLS 1.3, and it is the main reason why it’s faster than TLS 1.2. *Protocol flow for server-authenticated TLS 1.3 with a supported client keyshare on the left and a* HelloRetryRequest *on the right.* In both cases the client sends a *client keyshare* to the server.

## Claim

By the way, this guessing of keyshares is a new feature of TLS 1.3, and it is the main reason why it’s faster than TLS 1.2. *Protocol flow for server-authenticated TLS 1.3 with a supported client keyshare on the left and a* HelloRetryRequest *on the right.* In both cases the client sends a *client keyshare* to the serv

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
