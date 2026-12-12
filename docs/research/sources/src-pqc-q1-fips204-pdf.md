# Federal Information Processing Standards Publication

- locator-scope: archived extract for src-pqc-q1-fips204-pdf
- url: https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 57239b9f84c03227eda3ca0991204dc7764c79af9ce2e6824eda774918d46b6b
- raw: docs/research/sources/raw/src-pqc-q1-fips204-pdf.pdf | markdown: docs/research/sources/md/src-pqc-q1-fips204-pdf.md

## Passage 1
- locator: "Table 1 parameter sets"

> • To ensure that 𝐰1 can be reconstructed by the verifier from 𝐳 and the compressed value 𝐭1 , the signature must also include a hint 𝐡 ∈ 𝑅2𝑘 computed by the signer using the signer’s private key. • Additionally, to ensure correctness, a second stage of rejection sampling must be included (Line 28 of Algorithm 7) In this document, the abbreviations ML-DSA-44, ML-DSA-65, and ML-DSA-87 are used to refer to ML-DSA with the parameter choices given in Table 1. In these abbreviations, the numerical suffix refers to the dimension of the matrix 𝐀. For example, in ML-DSA-65, the matrix 𝐀 is a 6 × 5 matrix over 𝑅𝑞 . 3.4 Hedged and Deterministic Signing For ML-DSA to be secure, the signer’s commitment value 𝐲 must not be used to sign more than one message, and it must not be easily guessed by an attacker.

## Passage 2
- locator: "Table 2 sizes"

> Alternatively, if one wants to reduce 15 FIPS 204 MODULE-LATTICE-BASED DIGITAL SIGNATURE STANDARD the space needed for the private key, one can store only the 32-byte seed 𝜉, which is sufficient to generate the other parts of the private key. For additional details, see Section 3.1 in [6]. Table 2. Sizes (in bytes) of keys and signatures of ML-DSA Private Key ML-DSA-44 2560 ML-DSA-65 4032 ML-DSA-87 4896 Public Key 1312 1952 2592 16 Signature Size 2420 3309 4627 FIPS 204 5. MODULE-LATTICE-BASED DIGITAL SIGNATURE STANDARD External Functions The signing, verifying, and key generation functions can be split into “external” and “internal” components to simplify APIs and Cryptographic Algorithm Validation Program (CAVP) testing. The external components generate randomness and perform various checks before calling their internal counterparts. The internal components are deterministic and can assume that the external components did not encounter error conditions.

## Claim

• To ensure that 𝐰1 can be reconstructed by the verifier from 𝐳 and the compressed value 𝐭1 , the signature must also include a hint 𝐡 ∈ 𝑅2𝑘 computed by the signer using the signer’s private key. • Additionally, to ensure correctness, a second stage of rejection sampling must be included (Line 28 of Algorithm 7) In thi

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
