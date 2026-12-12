# We previously posted about experimenting with a hybrid post-quantum key exchange, and enabling it for 100% of Chrome Desktop clients. The hybrid key exchange used both th

- locator-scope: archived extract for src-pqc-q4-google-kyber-blog
- url: https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: fe04f6b5893995223ae8a638a6715472821f97ae1fef3bd40e22fb91b1d389ac
- raw: docs/research/sources/raw/src-pqc-q4-google-kyber-blog.html | markdown: docs/research/sources/md/src-pqc-q4-google-kyber-blog.md

## Passage 1
- locator: "Chrome 131 switch"

> As a result, the codepoint in TLS for hybrid post-quantum key exchange is changing from 0x6399 for Kyber768+X25519, to 0x11EC for ML-KEM768+X25519. To handle this, we will be making the following changes in Chrome 1311: Chrome will not support Kyber and ML-KEM at the same time. We made this decision for several reasons: We do not want to regress any clients’ post-quantum security, so we are waiting until Chrome 131 to make this change so that server operators have a chance to update their implementations. Longer term, we hope to avoid the chicken-and-egg problem for post-quantum key share predictions through our emerging IETF draft for key share prediction.

## Passage 2
- locator: "Standardized ML-KEM"

> At the time, the NIST standardization process for Kyber had not yet finished. Since then, the Kyber algorithm has been standardized with minor technical changes and renamed to the Module Lattice Key Encapsulation Mechanism (ML-KEM). We have implemented ML-KEM in Google’s cryptography library, BoringSSL, which allows for it to be deployed and utilized by services that depend on this library. The changes to the final version of ML-KEM make it incompatible with the previously deployed version of Kyber. As a result, the codepoint in TLS for hybrid post-quantum key exchange is changing from 0x6399 for Kyber768+X25519, to 0x11EC for ML-KEM768+X25519.

## Claim

As a result, the codepoint in TLS for hybrid post-quantum key exchange is changing from 0x6399 for Kyber768+X25519, to 0x11EC for ML-KEM768+X25519. To handle this, we will be making the following changes in Chrome 1311: Chrome will not support Kyber and ML-KEM at the same time. We made this decision for several reasons

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
