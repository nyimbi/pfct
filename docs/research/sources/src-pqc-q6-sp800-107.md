# NIST Special Publication 800-107

- locator-scope: archived extract for src-pqc-q6-sp800-107
- url: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-107r1.pdf
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 2b691bd8895cbc6793e442b1e5a45398f5ca777edc2a79072469ad05405b093b
- raw: docs/research/sources/raw/src-pqc-q6-sp800-107.pdf | markdown: docs/research/sources/md/src-pqc-q6-sp800-107.md

## Passage 1
- locator: "Scope/security strengths"

> Blank, Acting Secretary National Institute of Standards and Technology Patrick Gallagher, Under Secretary of Commerce for Standards and Technology and Director Abstract Hash functions that compute a fixed-length message digest from arbitrary length messages are widely used for many purposes in information security. This document provides security guidelines for achieving the required or desired security strengths when using cryptographic applications that employ the approved hash functions specified in Federal Information Processing Standard (FIPS) 180-4. These include functions such as digital signatures, Keyed-hash Message Authentication Codes (HMACs) and Hash-based Key Derivation Functions (Hash-based KDFs). KEY WORDS: digital signatures, hash algorithm, hash function, hash-based key derivation algorithms, hash value, HMAC, message digest, randomized hashing, random number generation, SHA, truncated hash values.

## Passage 2
- locator: "Key length"

> Therefore, SHA-1 shall not be used in any new digital signature applications that require at least 80 bits of security strength. Furthermore, SHA-1 shall not be used for the generation of digital signatures after the end of 2013 (see SP 800131A [SP 800-131A] for information about the required key lengths for digital signature applications). More information on the security strengths of digital signature applications using the approved hash algorithms and the recommended lifetimes of cryptographic algorithm usage can be found in SP 800-57, Part 1. There are several ways to use hash functions with digital signature algorithms as described below. 5.2.1 Full-length Message Digests When the untruncated output of an approved hash function (as specified in FIPS 180-4) is used by an approved digital signature algorithm (as specified in FIPS 186-3), the resulting full-length message digests can support security strengths up to those given in Table 1 of Section 4.2 (for collision resistance).

## Claim

Blank, Acting Secretary National Institute of Standards and Technology Patrick Gallagher, Under Secretary of Commerce for Standards and Technology and Director Abstract Hash functions that compute a fixed-length message digest from arbitrary length messages are widely used for many purposes in information security. Thi

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
