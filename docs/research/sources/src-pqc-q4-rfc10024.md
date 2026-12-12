# Internet Engineering Task Force (IETF)                    K. Kwiatkowski

- locator-scope: archived extract for src-pqc-q4-rfc10024
- url: https://www.rfc-editor.org/rfc/rfc10024.txt
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 5efcfacef53549ec4ff57450dfec28085b34cf3f34d829c541c0ddbe19230dfe
- raw: docs/research/sources/raw/src-pqc-q4-rfc10024.txt | markdown: docs/research/sources/md/src-pqc-q4-rfc10024.md

## Passage 1
- locator: "X25519MLKEM768 codepoint"

> IANA Considerations Per this document, IANA has registered three new entries in the "TLS Supported Groups" registry (https://www.iana.org/assignments/tls- parameters), according to the procedures in Section 6 of [RFC9847]. These identifiers are to be used with the final version of ML-KEM ratified by NIST, which is specified in [NIST-FIPS-203]. 7.1. X25519MLKEM768 Value: 4588 (0x11EC) Description: X25519MLKEM768 DTLS-OK: Y Recommended: Y Reference: RFC 10024 Comment: Combining X25519 ECDH with ML-KEM-768 7.2. SecP256r1MLKEM768 Value: 4587 (0x11EB) Description: SecP256r1MLKEM768 DTLS-OK: Y Recommended: N Reference: RFC 10024 Comment: Combining secp256r1 ECDH with ML-KEM-768 7.3. SecP384r1MLKEM1024 Value: 4589 (0x11ED) Description: SecP384r1MLKEM1024 DTLS-OK: Y Recommended: N Reference: RFC 10024 Comment: Combining secp384r1 ECDH with ML-KEM-1024 7.4.

## Passage 2
- locator: "Status"

> [RFC9954] also defines a "hybrid" key exchange as the simultaneous use of multiple key exchange algorithms, with their outputs combined to provide security as long as at least one of the component algorithms remains secure, even if the others are compromised. This document uses the term "hybrid" with the same meaning. The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14 [RFC2119] [RFC8174] when, and only when, they appear in all capitals, as shown here. 4. Negotiated Groups 4.1. Client Share When the X25519MLKEM768 group is negotiated, the client's key_exchange value is the concatenation of the client's ML-KEM-768 encapsulation key and the client's X25519 ephemeral share.

## Claim

IANA Considerations Per this document, IANA has registered three new entries in the "TLS Supported Groups" registry (https://www.iana.org/assignments/tls- parameters), according to the procedures in Section 6 of [RFC9847]. These identifiers are to be used with the final version of ML-KEM ratified by NIST, which is spec

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
