# Advancing Our Amazing Bet on Asymmetric Cryptography

- locator-scope: archived extract for src-pqc-q4-chromium-amazing-bet
- url: https://blog.chromium.org/2024/05/advancing-our-amazing-bet-on-asymmetric.html
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: f60d3ad0682a6807fc145af1c1b4eec77b22792b9c2560c30f9cc765b0244d59
- raw: docs/research/sources/raw/src-pqc-q4-chromium-amazing-bet.html | markdown: docs/research/sources/md/src-pqc-q4-chromium-amazing-bet.md

## Passage 1
- locator: "Latency measurement"

> A Kyber key exchange is ~1KB transmitted per peer, whereas an X25519 key exchange is only 32 bytes per peer, an over 30x increase. The actual key exchange operation in Kyber is quite fast. Transmitting Kyber keys is quite slow. The extra size from Kyber causes the TLS ClientHello to be split into two packets, resulting in a 4% median latency increase to all TLS handshakes in Chrome on desktop. On desktop platforms, this, with HTTP/2 and HTTP/3 connection reuse, is not large enough to be noticeable in Core Web Vitals. Unfortunately, it is noticeable on Android, where Internet connections are often lower bandwidth and higher latency, and so we have not yet launched on Android. The size issues are even worse for authentication. ML-DSA (Dilithium) keys and signatures are ~40X the size of ECDSA keys and signatures.

## Passage 2
- locator: "Android delay"

> The extra size from Kyber causes the TLS ClientHello to be split into two packets, resulting in a 4% median latency increase to all TLS handshakes in Chrome on desktop. On desktop platforms, this, with HTTP/2 and HTTP/3 connection reuse, is not large enough to be noticeable in Core Web Vitals. Unfortunately, it is noticeable on Android, where Internet connections are often lower bandwidth and higher latency, and so we have not yet launched on Android. The size issues are even worse for authentication. ML-DSA (Dilithium) keys and signatures are ~40X the size of ECDSA keys and signatures. A typical TLS connection today uses two public keys and five signatures to fulfill all of the authentication requirements. A naive swap to ML-DSA would add ~14KB to the TLS handshake.

## Claim

A Kyber key exchange is ~1KB transmitted per peer, whereas an X25519 key exchange is only 32 bytes per peer, an over 30x increase. The actual key exchange operation in Kyber is quite fast. Transmitting Kyber keys is quite slow. The extra size from Kyber causes the TLS ClientHello to be split into two packets, resulting

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
