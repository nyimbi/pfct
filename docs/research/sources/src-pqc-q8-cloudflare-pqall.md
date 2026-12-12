# Defending against future threats: Cloudflare goes post-quantum

- locator-scope: archived extract for src-pqc-q8-cloudflare-pqall
- url: https://blog.cloudflare.com/post-quantum-for-all/
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 2af2f6877d9716ec00f26a1619f76efd2bc2a53eb40309531716634344594d26
- raw: docs/research/sources/raw/src-pqc-q8-cloudflare-pqall.html | markdown: docs/research/sources/md/src-pqc-q8-cloudflare-pqall.md

## Passage 1
- locator: "Hybrid rollout history"

> The security of X25519 is based on the discrete logarithm problem for elliptic curves, which is vulnerable to quantum attacks, as it is easily solved by a cryptographically relevant quantum computer using Shor’s algorithm. The solution is to use a post-quantum key agreement, such as Kyber. A key agreement only protects against a passive attacker. An active attacker, that can intercept and modify messages (MitM), can establish separate shared keys with both the server and the browser, re-encrypting all data passing through. To solve this problem, we need the final piece of cryptography. - With a **digital****signature**algorithm, such as RSA or ECDSA, there are two keys: a*public*and a*private key*.

## Passage 2
- locator: "Availability"

> # Defending against future threats: Cloudflare goes post-quantum This post is also available in Deutsch, Español, Français, 日本語, and 简体中文. There is an expiration date on the cryptography we use every day. It’s not easy to read, but somewhere between 15 or 40 years, a sufficiently powerful quantum computer is expected to be built that will be able to decrypt essentially any encrypted data on the Internet today. Luckily, there is a solution: post-quantum (PQ) cryptography has been designed to be secure against the threat of quantum computers.

## Claim

The security of X25519 is based on the discrete logarithm problem for elliptic curves, which is vulnerable to quantum attacks, as it is easily solved by a cryptographically relevant quantum computer using Shor’s algorithm. The solution is to use a post-quantum key agreement, such as Kyber. A key agreement only protects

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
