# Internet Engineering Task Force (IETF)                        J. Massimo

- locator-scope: archived extract for src-pqc-q5-rfc9881
- url: https://www.rfc-editor.org/rfc/rfc9881.txt
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 20ae3b519bc69e32989fa6e625ab8746453eddf457e20ddbfd79d841a44237a2
- raw: docs/research/sources/raw/src-pqc-q5-rfc9881.txt | markdown: docs/research/sources/md/src-pqc-q5-rfc9881.md

## Passage 1
- locator: "HashML-DSA prohibition"

> ML-DSA Public Keys in PKIX 5. Key Usage Bits 6. Private Key Format 7. IANA Considerations 8. Operational Considerations 8.1. Private Key Format 8.2. Private Key Consistency Testing 8.3. Rationale for Disallowing HashML-DSA 9. Security Considerations 10. References 10.1. Normative References 10.2. Informative References Appendix A. ASN.1 Module Appendix B. Security Strengths Appendix C. Examples C.1. Example Private Keys C.1.1. ML-DSA-44 Private Key Examples C.1.2. ML-DSA-65 Private Key Examples C.1.3. ML-DSA-87 Private Key Examples C.2. Example Public Keys C.3. Example Certificates C.4. Example Inconsistent Seed and Expanded Private Keys Appendix D.

## Passage 2
- locator: "ML-DSA-87 size inconsistency"

> } -- -- ML-DSA Public Keys -- pk-ml-dsa-44 PUBLIC-KEY ::= { IDENTIFIER id-ml-dsa-44 -- KEY no ASN.1 wrapping; 1312 octets -- PARAMS ARE absent CERT-KEY-USAGE { digitalSignature, nonRepudiation, keyCertSign, cRLSign } PRIVATE-KEY ML-DSA-44-PrivateKey } ML-DSA-44-PrivateKey ::= CHOICE { seed [0] OCTET STRING (SIZE (32)), expandedKey OCTET STRING (SIZE (2560)), both SEQUENCE { seed OCTET STRING (SIZE (32)), expandedKey OCTET STRING (SIZE (2560)) } } pk-ml-dsa-65 PUBLIC-KEY ::= { IDENTIFIER id-ml-dsa-65 -- KEY no ASN.1 wrapping; 1952 octets -- PARAMS ARE absent CERT-KEY-USAGE { digitalSignature, nonRepudiation, keyCertSign, cRLSign } PRIVATE-KEY ML-DSA-65-PrivateKey } ML-DSA-65-PrivateKey ::= CHOICE { seed [0] OCTET STRING (SIZE (32)), expandedKey OCTET STRING (SIZE (4032)), both SEQUENCE { seed OCTET STRING (SIZE (32)), expandedKey OCTET STRING (SIZE (4032)) } } pk-ml-dsa-87 PUBLIC-KEY ::= { IDENTIFIER id-ml-dsa-87 -- KEY no ASN.1 wrapping; 2592 octets -- PARAMS ARE absent CERT-KEY-USAGE { digitalSignature, nonRepudiation, keyCertSign, cRLSign } PRIVATE-KEY ML-DSA-87-PrivateKey } ML-DSA-87-PrivateKey ::= CHOICE { seed [0] OCTET STRING (SIZE (32)), expandedKey OCTET STRING (SIZE (4896)), both SEQUENCE { seed OCTET STRING (SIZE (32)), expandedKey OCTET STRING (SIZE (4896)) } } ML-DSA-44-PublicKey ::= OCTET STRING (SIZE (1312)) ML-DSA-65-PublicKey ::= OCTET STRING (SIZE (1952)) ML-DSA-87-PublicKey ::= OCTET STRING (SIZE (2602)) -- -- Signature Algorithms -- SignatureAlgorithms SIGNATURE-ALGORITHM ::= { -- This expands SignatureAlgorithms from [RFC 5912] sa-ml-dsa-44 | sa-ml-dsa-65 | sa-ml-dsa-87, ... } -- -- ML-DSA Signature Algorithm Identifiers -- sa-ml-dsa-44 SIGNATURE-ALGORITHM ::= { IDENTIFIER id-ml-dsa-44 PARAMS ARE absent PUBLIC-KEYS { pk-ml-dsa-44 } SMIME-CAPS { IDENTIFIED BY id-ml-dsa-44 } } sa-ml-dsa-65 SIGNATURE-ALGORITHM ::= { IDENTIFIER id-ml-dsa-65 PARAMS ARE absent PUBLIC-KEYS { pk-ml-dsa-65 } SMIME-CAPS { IDENTIFIED BY id-ml-dsa-65 } } sa-ml-dsa-87 SIGNATURE-ALGORITHM ::= { IDENTIFIER id-ml-dsa-87 PARAMS ARE absent PUBLIC-KEYS { pk-ml-dsa-87 } SMIME-CAPS { IDENTIFIED BY id-ml-dsa-87 } } END <CODE ENDS> Appendix B.

## Claim

ML-DSA Public Keys in PKIX 5. Key Usage Bits 6. Private Key Format 7. IANA Considerations 8. Operational Considerations 8.1. Private Key Format 8.2. Private Key Consistency Testing 8.3. Rationale for Disallowing HashML-DSA 9. Security Considerations 10. References 10.1. Normative References 10.2. Informative References

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
