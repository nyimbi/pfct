# NIST Special Publication 800-57 Part 1

- locator-scope: archived extract for src-pqc-q6-sp800-57
- url: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: cc32391022c1382ac7c91490f6bcc8838e0f889925270da23ef4e800e2ecb7ad
- raw: docs/research/sources/raw/src-pqc-q6-sp800-57.pdf | markdown: docs/research/sources/md/src-pqc-q6-sp800-57.md

## Passage 1
- locator: "Comparable strengths"

> The use of a deprecated algorithm means that the algorithm or key length may be used if the risk of doing so is acceptable. 54 NIST SP 800-57 PART 1 REV. 5 Symmetric Security Key Strength Algorithms This publication is available free of charge from: https://doi.org/10.6028/NIST.SP.800-57pt1r5 128 AES-128 192 AES-192 256 AES-256 RECOMMENDATION FOR KEY MANAGEMENT: PART 1 – GENERAL FFC (DSA, DH, MQV) L = 3072 N = 256 L = 7680 N = 384 L = 15360 N = 512 IFC* (RSA) ECC* (ECDSA, EdDSA, DH, MQV) k = 3072 f = 256-383 k = 7680 f = 384-511 k = 15360 f = 512+ * The security-strength estimates will be significantly affected when quantum computing becomes a practical consideration. Note that for the FFC and IFC algorithms, the listed key sizes do not necessarily match the key sizes approved in the source documents (e.g., FIPS 186, SP 800-56A, and SP 800-56B).

## Passage 2
- locator: "SHA-1 collision strength"

> (Collision-resistant) It is computationally infeasible to find any two distinct inputs that map to the same output. The security strength of a hash function is determined by the properties required by the application in which it is used. See SP 800-107 for discussions about SHA-1 and the SHA-2 family of hash functions and FIPS 202 for discussions about the SHA-3 hash functions. Appropriate hash functions that may be employed will be determined by the algorithm, scheme or application in which the hash function is used and by the minimum security-strength to be 69 IG 7.5: Implementation Guidance for FIPS 140-2 and the Cryptographic Module Validation Program (CMVP), Section 7.5, Strength of Key Establishment Methods.

## Claim

The use of a deprecated algorithm means that the algorithm or key length may be used if the risk of doing so is acceptable. 54 NIST SP 800-57 PART 1 REV. 5 Symmetric Security Key Strength Algorithms This publication is available free of charge from: https://doi.org/10.6028/NIST.SP.800-57pt1r5 128 AES-128 192 AES-192 25

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
