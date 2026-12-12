# Federal Information Processing Standards Publication

- locator-scope: archived extract for src-pqc-q1-fips203-pdf
- url: https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: fe1f12f32a7e44ec9fdebbf400cda843a40b506dee676725234dc6f7923b6cac
- raw: docs/research/sources/raw/src-pqc-q1-fips203-pdf.pdf | markdown: docs/research/sources/md/src-pqc-q1-fips203-pdf.md

## Passage 1
- locator: "Table 2 parameter sets"

> At present, ML-KEM is believed to be secure, even against adversaries who possess a quantum computer. This standard specifies three parameter sets for ML-KEM. In order of increasing security strength and decreasing performance, these are ML-KEM-512, ML-KEM-768, and ML-KEM-1024. Keywords: computer security; cryptography; encryption; Federal Information Processing Standards; key-encapsulation mechanism; lattice-based cryptography; post-quantum; public-key cryptography. FIPS 203 MODULE-LATTICE-BASED KEY-ENCAPSULATION MECHANISM Federal Information Processing Standards Publication 203 Published: August 13, 2024 Effective: August 13, 2024 Announcing the Module-Lattice-Based Key-Encapsulation Mechanism Standard Federal Information Processing Standards (FIPS) publications are developed by the National Institute of Standards and Technology (NIST) under 15 U.S.C.

## Passage 2
- locator: "Table 3 sizes"

> Approved parameter sets for ML-KEM ML-KEM-512 ML-KEM-768 ML-KEM-1024 𝑛 256 256 256 𝑞 𝑘 3329 2 3329 3 3329 4 𝜂1 3 2 2 𝜂2 2 2 2 𝑑𝑢 10 10 11 𝑑𝑣 4 4 5 required RBG strength (bits) 128 192 256 Table 3. Sizes (in bytes) of keys and ciphertexts of ML-KEM ML-KEM-512 ML-KEM-768 ML-KEM-1024 encapsulation key 800 1184 1568 decapsulation key 1632 2400 3168 ciphertext 768 1088 1568 shared secret key 32 32 32 A parameter set name can also be said to denote a (parameter-free) KEM. Specifically, ML-KEM-𝑥 can be used to denote the parameter-free KEM that results from instantiating the scheme ML-KEM with the parameter set ML-KEM-𝑥. The three parameter sets included in Table 2 were designed to meet certain security strength categories defined by NIST in its original Call for Proposals [4, 22].

## Claim

At present, ML-KEM is believed to be secure, even against adversaries who possess a quantum computer. This standard specifies three parameter sets for ML-KEM. In order of increasing security strength and decreasing performance, these are ML-KEM-512, ML-KEM-768, and ML-KEM-1024. Keywords: computer security; cryptography

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
