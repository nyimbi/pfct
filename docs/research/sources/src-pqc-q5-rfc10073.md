# Internet Engineering Task Force (IETF)                      M. Ounsworth

- locator-scope: archived extract for src-pqc-q5-rfc10073
- url: https://www.rfc-editor.org/rfc/rfc10073.txt
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: f3c1a1e2499eec60c54a6334281b3341307214c41938230a65dbb711dafb43c0
- raw: docs/research/sources/raw/src-pqc-q5-rfc10073.txt | markdown: docs/research/sources/md/src-pqc-q5-rfc10073.md

## Passage 1
- locator: "9.2.2 SUF-CMA (body text)"

> nd the pre-hashed message representative PH is collision resistant. SUF-CMA security of Composite ML-DSA is more complicated. While some of the algorithm combinations defined in this specification are likely to be SUF-CMA secure against classical adversaries, none are SUF-CMA secure against a quantum adversary. This means that replacing an ML-DSA signature with a Composite ML-DSA signature is a reduction in security and should not be used in applications sensitive to the difference between SUF-CMA and EUF-CMA security. Composite ML-DSA is NOT RECOMMENDED for use in applications where it has not been shown that EU

## Passage 2
- locator: "Composite construction"

> (IETF) M. Ounsworth Request for Comments: 10073 J. Gray Category: Standards Track Entrust ISSN: 2070-1721 M. Pala OpenCA Labs J. Klaußner Bundesdruckerei GmbH S. Fluhrer Cisco Systems November 2026 Composite Module-Lattice-Based Digital Signature Algorithm (ML-DSA) for Use in X.509 Public Key Infrastructure Abstract This document defines a PQ/T hybrid scheme with concrete instantiations that combine the US NIST Module-Lattice-Based Digital Signature Algorithm (ML-DSA) with traditional algorithms RSASSA- PKCS1-v1_5, RSASSA-PSS, ECDSA, Ed25519, and Ed448. These combinations are tailored to meet regulatory guidelines in certain regions.

## Claim

Composite ML-DSA offers EUF-CMA but is not SUF-CMA secure against a quantum adversary in any defined combination — a reduction in security vs pure ML-DSA (RFC 10073 section 9.2.2).

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
