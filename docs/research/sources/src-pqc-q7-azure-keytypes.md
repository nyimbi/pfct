# Access to this page requires authorization. You can try signing in or changing directories.

- locator-scope: archived extract for src-pqc-q7-azure-keytypes
- url: https://learn.microsoft.com/en-us/azure/key-vault/keys/about-keys-details
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: b09a962104545b05271d43b96fb87b7d09ce10e13bffe1518dc57f2504948e9d
- raw: docs/research/sources/raw/src-pqc-q7-azure-keytypes.html | markdown: docs/research/sources/md/src-pqc-q7-azure-keytypes.md

## Passage 1
- locator: "Supported key types"

> For full details on symmetric (oct-HSM / AES) algorithms and HMAC sign/verify, see Symmetric key algorithms. | Key types/sizes/curves | Encrypt/Decrypt (Wrap/Unwrap) | Sign/Verify | |---|---|---| | EC-P256, EC-P256K, EC-P384, EC-P521 | NA | ES256 ES256K ES384 ES512 | | RSA 2K, 3K, 4K | RSA-OAEP-256 [Not recommended] RSA1_5 [Not recommended] RSA-OAEP | PS256 PS384 PS512 RS256 RS384 RS512 RSNULL | | oct-HSM 128, 192, 256 (Premium) | AES-KW AES-GCM AES-CBC | HS256 HS384 HS512 | ## EC algorithms The following algorithm identifiers are supported with EC-HSM keys. ### Curve types **P-256**- The NIST curve P-256, defined at DSS FIPS PUB 186-4.**P-256K**- The SEC curve SECP256K1, defined at SEC 2: Recommended Elliptic Curve Domain Parameters.**P-384**- The NIST curve P-384, defined at DSS FIPS PUB 186-4.**P-521**- The NIST curve P-521, defined at DSS FIPS PUB 186-4.

## Passage 2
- locator: "EC keys"

> Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. This article describes key types, algorithms, attributes, and operations for Azure Key Vault (vaults). For the equivalent reference for Managed HSM, see Key types, algorithms, and operations (Managed HSM). For a summary of supported key types by resource, see About keys. The following table shows a summary of key types and supported algorithms in Key Vault.

## Claim

For full details on symmetric (oct-HSM / AES) algorithms and HMAC sign/verify, see Symmetric key algorithms. | Key types/sizes/curves | Encrypt/Decrypt (Wrap/Unwrap) | Sign/Verify | |---|---|---| | EC-P256, EC-P256K, EC-P384, EC-P521 | NA | ES256 ES256K ES384 ES512 | | RSA 2K, 3K, 4K | RSA-OAEP-256 [Not recommended] RS

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
