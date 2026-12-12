# Next steps in preparing for post-quantum cryptography

- locator-scope: archived extract for src-pqc-q3-ncsc-whitepaper
- url: https://www.ncsc.gov.uk/whitepaper/next-steps-preparing-for-post-quantum-cryptography
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 64fe8d0f3960bc76e34eef5540753724431fafc9be8649d24a20b9c6d234a7b7
- raw: docs/research/sources/raw/src-pqc-q3-ncsc-whitepaper.html | markdown: docs/research/sources/md/src-pqc-q3-ncsc-whitepaper.md

## Passage 1
- locator: "Recording risk"

> These algorithms are primarily used for: - key establishment (used to agree a shared cryptographic key for secure communication) - digital signatures (used to underpin proof-of-identity and trust on a network) For **key establishment and encryption**, there is a risk from an attacker collecting and storing data today and decrypting it at some point in the future. Given the cost of storing vast amounts of old data for decades, such an attack is only likely to be worthwhile for very high-value information. This means that for organisations that need to provide long-term cryptographic protection of very high-value data, the possibility of a CRQC in the future is a relevant threat now. The threat to **digital signatures** is that an adversary in possession of a CRQC could forge signatures to impersonate the legitimate private key owner, or tamper with information whose authenticity is protected by a digital signature.

## Passage 2
- locator: "Lifetime duty"

> The threat to **digital signatures** is that an adversary in possession of a CRQC could forge signatures to impersonate the legitimate private key owner, or tamper with information whose authenticity is protected by a digital signature. This attack should be considered before a CRQC exists, particularly when deploying keys for high-value trust anchors that are intended to have a long operational lifetime. In contrast with PKC, the security of symmetric cryptography is not significantly impacted by quantum computers, and existing symmetric algorithms with at least 128-bit keys (such as AES) can continue to be used. The security of hash functions such as SHA-256 is also not significantly affected, and secure hash functions can also continue to be used. The best mitigation against the threat of quantum computers to traditional PKC is post-quantum cryptography (PQC).

## Claim

These algorithms are primarily used for: - key establishment (used to agree a shared cryptographic key for secure communication) - digital signatures (used to underpin proof-of-identity and trust on a network) For **key establishment and encryption**, there is a risk from an attacker collecting and storing data today a

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
