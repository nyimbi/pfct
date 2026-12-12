# Automatic Key Exchange: faster, post-quantum secure origin handshakes for 45 billion daily connections (and counting)

- locator-scope: archived extract for src-pqc-q4-cloudflare-autokex
- url: https://blog.cloudflare.com/automatic-key-exchange-for-origins
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 790a66cfa456f1addd5a55b12252442b3bfd8ebd7288b1a32494df115e3f5e1d
- raw: docs/research/sources/raw/src-pqc-q4-cloudflare-autokex.html | markdown: docs/research/sources/md/src-pqc-q4-cloudflare-autokex.md

## Passage 1
- locator: "HRR reduction"

> packet we send, before the origin has told us anything about itself or what it can support. If we guess right, the handshake completes in one round trip. Guess wrong, and the origin replies with a __HelloRetryRequest__, we start over, and the connection costs two round trips. For years, our guess was the same for every origin on the Internet: __X25519__. Widely supported, but as it turns out, **suboptimal for roughly 30%** of the origin connections we've since measured. Today we're announcing __Automatic Key Exchange__, an extension of __Automatic SSL/TLS__ that replaces the guess with a measurement. We probe each origin to learn which key agreement algorithms it supports and prefers, then lead with that algorithm on the first try, preferring the **post-quantum hybrid** __X25519MLKEM768__ wherever the origin can speak it.

## Passage 2
- locator: "Latency improvement"

> We probe each origin to learn which key agreement algorithms it supports and prefers, then lead with that algorithm on the first try, preferring the **post-quantum hybrid** __X25519MLKEM768__ wherever the origin can speak it. With the ongoing rollout of Automatic Key Exchange across origin connections, HelloRetryRequests fell from roughly 52% to 3.7%, cutting more than 150 ms off connection handshake latency at p90. In addition, as part of our ongoing rollout, hundreds of thousands of domains now have post-quantum origin connections that nobody had to configure, with that number growing daily. While the milliseconds are important, that second part may matter more. Somewhere right now, an adversary is recording encrypted traffic it can't read yet, betting that it will be able to in the future (an attack known as __harvest-now, decrypt-later__).

## Claim

packet we send, before the origin has told us anything about itself or what it can support. If we guess right, the handshake completes in one round trip. Guess wrong, and the origin replies with a __HelloRetryRequest__, we start over, and the connection costs two round trips. For years, our guess was the same for every

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
