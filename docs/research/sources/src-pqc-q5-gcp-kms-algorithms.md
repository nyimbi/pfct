# The function of a Cloud KMS key is determined by the following parameters:

- locator-scope: archived extract for src-pqc-q5-gcp-kms-algorithms
- url: https://cloud.google.com/kms/docs/algorithms
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 13b0e647bc489e97621054a9bdca2fcbf53de3930a447fc7eac8a0b2dc593920
- raw: docs/research/sources/raw/src-pqc-q5-gcp-kms-algorithms.html | markdown: docs/research/sources/md/src-pqc-q5-gcp-kms-algorithms.md

## Passage 1
- locator: "ML-DSA algorithms"

> The pure algorithms take raw data as input, while the pre-hash and external-μ (external-mu) algorithms accept a hash value derived from the data. You can use the algorithms in this table with the following protection levels: `software` ### Any | Algorithm | Description | Quantum-safe | |---|---|---| SDK: `pq-sign-ml-dsa-44` REST: `PQ_SIGN_ML_DSA_44` | Pure module-lattice-based digital signature algorithm using the ML-DSA-44 parameter set (FIPS 204), where the dimensions of the matrix A are (4,4). | Yes | SDK: `pq-sign-ml-dsa-44-external-mu` REST: `PQ_SIGN_ML_DSA_44_EXTERNAL_MU` | External-μ module-lattice-based digital signature algorithm using the ML-DSA-44 parameter set (FIPS 204), where the dimensions of the matrix A are (4,4). | Yes | SDK: `pq-sign-ml-dsa-65` REST: `PQ_SIGN_ML_DSA_65` | Pure module-lattice-based digital signature algorithm using the ML-DSA-65 parameter set (FIPS 204), where the dimensions of the matrix A are (6,5).

## Passage 2
- locator: "SLH-DSA algorithms"

> | Yes | SDK: `pq-sign-ml-dsa-87-external-mu` REST: `PQ_SIGN_ML_DSA_87_EXTERNAL_MU` | External-μ module-lattice-based digital signature algorithm using the ML-DSA-87 parameter set (FIPS 204), where the dimensions of the matrix A are (8,7). | Yes | SDK: `pq-sign-slh-dsa-sha2-128s` REST: `PQ_SIGN_SLH_DSA_SHA2_128S` | Pure stateless hash-based digital signature algorithm. | Yes | SDK: `pq-sign-hash-slh-dsa-sha2-128s-sha256` REST: `PQ_SIGN_HASH_SLH_DSA_SHA2_128S_SHA256` | Pre-hash stateless hash-based digital signature algorithm. | Yes | ### software | Algorithm | Description | Quantum-safe | |---|---|---| SDK: `pq-sign-ml-dsa-44` REST: `PQ_SIGN_ML_DSA_44` | Pure module-lattice-based digital signature algorithm using the ML-DSA-44 parameter set (FIPS 204), where the dimensions of the matrix A are (4,4).

## Claim

The pure algorithms take raw data as input, while the pre-hash and external-μ (external-mu) algorithms accept a hash value derived from the data. You can use the algorithms in this table with the following protection levels: `software` ### Any | Algorithm | Description | Quantum-safe | |---|---|---| SDK: `pq-sign-ml-ds

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
