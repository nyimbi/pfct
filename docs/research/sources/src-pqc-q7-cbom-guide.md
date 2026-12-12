# Implement Cryptography Bill of Materials

- locator-scope: archived extract for src-pqc-q7-cbom-guide
- url: https://cyclonedx.org/guides/OWASP_CycloneDX-Authoritative-Guide-to-CBOM-en.pdf
- fetched: 2026-12-13
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: 77d94047e6085580226e3268f54f5bfff7cce0bba08f874499cb5edf2e3018ff
- raw: docs/research/sources/raw/src-pqc-q7-cbom-guide.pdf | markdown: docs/research/sources/md/src-pqc-q7-cbom-guide.md

## Passage 1
- locator: "CBOM asset model"

> The examples below list the algorithm AES-128-GCM-128-12 and RSA-PKCS1-1.5-SHA-512-2048. "components": [ { "type": "cryptographic-asset", "name": "AES-128-GCM-128-12", "cryptoProperties": { "assetType": "algorithm", "algorithmProperties": { "algorithmFamily": "AES", "primitive": "ae", "parameterSetIdentifier": "128", "mode": "gcm", "executionEnvironment": "software-plain-ram", "implementationPlatform": "x86_64", "certificationLevel": [ "none" ], "cryptoFunctions": [ "keygen", "encrypt", "decrypt", "tag" ], "classicalSecurityLevel": 128, "nistQuantumSecurityLevel": 1 }, "oid": "2.16.840.1.101.3.4.1.6" } }, { "name": "RSA-PKCS1-1.5-SHA-512-2048", "type": "cryptographic-asset", "cryptoProperties": { "assetType": "algorithm", "algorithmProperties": { "algorithmFamily": "RSASSA-PKCS1", "primitive": "signature", "parameterSetIdentifier": "512", "executionEnvironment": "software-plain-ram", "implementationPlatform": "x86_64", "certificationLevel": [ "none" ], "cryptoFunctions": [ "sign", "verify" ], "nistQuantumSecurityLevel": 0 }, "oid": "1.2.840.113549.1.1.13" } } ] 16 A complete example can be found at https://cyclonedx.org/shortcut/example/algorithm An example with the QSC Signature algorithm ML-DSA-44 is listed below.

## Passage 2
- locator: "provides vs uses"

> Capturing crypto asset dependencies To understand the impact of a cryptographic asset, it is important to capture its dependencies. Cryptographic libraries 'implement' certain algorithms and protocols, but their implementation alone does not reflect their usage by applications. CBOM, therefore, differentiates between 'provides' and 'uses' dependencies. It is possible to model algorithms or protocols that use other algorithms (e.g., TLS 1.3 uses ECDH/secp256r1), libraries that implement algorithms, and applications that 'use' algorithms from a library. 4. Applicability to various software components CycloneDX supports various components such as applications, frameworks, libraries, containers, operating systems, devices, firmware, and files.

## Claim

The examples below list the algorithm AES-128-GCM-128-12 and RSA-PKCS1-1.5-SHA-512-2048. "components": [ { "type": "cryptographic-asset", "name": "AES-128-GCM-128-12", "cryptoProperties": { "assetType": "algorithm", "algorithmProperties": { "algorithmFamily": "AES", "primitive": "ae", "parameterSetIdentifier": "128", "

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
