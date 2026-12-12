# Key spec reference

- locator-scope: archived extract for src-pqc-q5-aws-kms-specs
- url: https://docs.aws.amazon.com/kms/latest/developerguide/asymmetric-key-specs.html
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 6cae000ad550d13e3112b13c9b5bd663778cb5a89952d2eaa8ad0c5027dd4548
- raw: docs/research/sources/raw/src-pqc-q5-aws-kms-specs.html | markdown: docs/research/sources/md/src-pqc-q5-aws-kms-specs.md

## Passage 1
- locator: "ML-DSA key specs"

> - - - SM2 key spec (encryption and decryption -or- signing and verification -or- deriving shared secrets) - - SM2 (China Regions only) - - HMAC key specs - - HMAC_224 - HMAC_256 - HMAC_384 - HMAC_512 - - ML-DSA key specs - - ML_DSA_44 - ML_DSA_65 - ML_DSA_87 - - ML-KEM key specs - - ML_KEM_512 - ML_KEM_768 - ML_KEM_1024 - ## SYMMETRIC_DEFAULT key spec The default key spec, SYMMETRIC_DEFAULT, is the key spec for symmetric encryption KMS keys. When you select the **Symmetric** key type and the **Encrypt and decrypt** key usage in the AWS KMS console, it selects the `SYMMETRIC_DEFAULT` key spec. In the CreateKey operation, if you don't specify a `KeySpec` value, SYMMETRIC_DEFAULT is selected.

## Passage 2
- locator: "SHAKE variant"

> You can use the public key to verify signatures within AWS KMS, or download the public key for use outside of AWS KMS. AWS KMS supports the following ML-DSA key specs for asymmetric KMS keys: - ML_DSA_44 - ML_DSA_65 - ML_DSA_87 AWS KMS supports the ML_DSA_SHAKE_256 signing algorithm for all of the ML-DSA key specs. ## ML-KEM key specs An ML-KEM key is a cryptographic key used in the Module-Lattice-Based Key Encapsulation Mechanism (ML-KEM), which is designed for post-quantum cryptography. This mechanism is part of the NIST (National Institute of Standards and Technology) standardization effort, specifically outlined in Federal Information Processing Standards (FIPS) 203 An ML-KEM key pair establishes a shared secret between two parties.

## Claim

- - - SM2 key spec (encryption and decryption -or- signing and verification -or- deriving shared secrets) - - SM2 (China Regions only) - - HMAC key specs - - HMAC_224 - HMAC_256 - HMAC_384 - HMAC_512 - - ML-DSA key specs - - ML_DSA_44 - ML_DSA_65 - ML_DSA_87 - - ML-KEM key specs - - ML_KEM_512 - ML_KEM_768 - ML_KEM_102

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
