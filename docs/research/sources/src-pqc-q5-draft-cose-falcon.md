# CBOR Object Signing and Encryption                            M. Prorock

- locator-scope: archived extract for src-pqc-q5-draft-cose-falcon
- url: https://www.ietf.org/archive/id/draft-ietf-cose-falcon-07.txt
- fetched: 2026-12-13
- tier: T2 | kind: regulator | credibility: 0.8
- sha256: 190f9181cd3b45ae9a30bbcdd3e3f3240ba9faed180dff2492876bd17eadafbb
- raw: docs/research/sources/raw/src-pqc-q5-draft-cose-falcon.txt | markdown: docs/research/sources/md/src-pqc-q5-draft-cose-falcon.md

## Passage 1
- locator: "FALCON in COSE"

> M. Prorock Internet-Draft mesur.io Intended status: Standards Track O. Steele Expires: 14 June 2027 Tradeverifyd H. Tschofenig UniBw M. 11 December 2026 FN-DSA for JOSE and COSE draft-ietf-cose-falcon-07 Abstract This document specifies JSON Object Signing and Encryption (JOSE) and CBOR Object Signing and Encryption (COSE) serializations for FFT (fast-Fourier transform) over NTRU-Lattice-Based Digital Signature Algorithm (FN-DSA), a Post-Quantum Cryptography (PQC) digital signature scheme that US NIST is standardizing as FIPS 206. It does not define new cryptographic primitives; rather, it specifies how existing FN-DSA mechanisms are serialized for use in JOSE and COSE.

## Passage 2
- locator: "Signature sizes"

> Expires 14 June 2027 [Page 3] Internet-Draft FN-DSA for JOSE and COSE December 2026 +===============+==============+==============+==============+ | Parameter Set | Signature | Public Key | Private Key | | | size (bytes) | size (bytes) | size (bytes) | +===============+==============+==============+==============+ | FN-DSA-512 | 666 | 897 | 1281 | +---------------+--------------+--------------+--------------+ | FN-DSA-1024 | 1280 | 1793 | 2305 | +---------------+--------------+--------------+--------------+ Table 1: Key Sizes for FN-DSA For a detailed comparison of FN-DSA with ML-DSA [USNIST.FIPS.204] and SLH-DSA [USNIST.FIPS.205] see Section 11.3 of [I-D.draft-ietf-pquip-pqc-engineers]. This document defines how FN-DSA is used with JSON Object Signing and Encryption (JOSE) [RFC7515] and CBOR Object Signing and Encryption (COSE) [RFC9052] [RFC9053].

## Claim

M. Prorock Internet-Draft mesur.io Intended status: Standards Track O. Steele Expires: 14 June 2027 Tradeverifyd H. Tschofenig UniBw M. 11 December 2026 FN-DSA for JOSE and COSE draft-ietf-cose-falcon-07 Abstract This document specifies JSON Object Signing and Encryption (JOSE) and CBOR Object Signing and Encryption (C

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
