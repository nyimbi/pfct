# Transport Layer Security                                     D. Connolly

- locator-scope: archived extract for src-pqc-q4-draft-tls-mlkem
- url: https://www.ietf.org/archive/id/draft-ietf-tls-mlkem-11.txt
- fetched: 2026-12-13
- tier: T2 | kind: regulator | credibility: 0.8
- sha256: 4c4882d49acb16e3a997c83e5845f51c2211c39b80f3d44c803825031e1bf5cc
- raw: docs/research/sources/raw/src-pqc-q4-draft-tls-mlkem.txt | markdown: docs/research/sources/md/src-pqc-q4-draft-tls-mlkem.md

## Passage 1
- locator: "Pure ML-KEM groups"

> Negotiation Each parameter set of ML-KEM is assigned an identifier, registered by IANA in the TLS Supported Groups registry: Connolly Expires 21 March 2027 [Page 3] Internet-Draft ietf-tls-mlkem September 2026 enum { ..., /* ML-KEM Key Establishment Methods */ mlkem512(0x0200), mlkem768(0x0201), mlkem1024(0x0202) ..., } NamedGroup; 4.2. Transmitting encapsulation keys and ciphertexts The public encapsulation key and ciphertext values are each directly encoded with fixed lengths as in [FIPS203]. In TLS 1.3 a KEM public encapsulation key pk or ciphertext ct is represented as a KeyShareEntry as specified in Section 4.3.8 of [RFC9846]. These are transmitted in the extension_data fields of KeyShareClientHello and KeyShareServerHello extensions.

## Passage 2
- locator: "Draft status"

> Transport Layer Security D. Connolly Internet-Draft Selkie Cryptography Intended status: Informational 17 September 2026 Expires: 21 March 2027 ML-KEM Post-Quantum Key Agreement for TLS 1.3 draft-ietf-tls-mlkem-11 Abstract This memo defines ML-KEM-512, ML-KEM-768, and ML-KEM-1024 as NamedGroups and registers IANA values in the TLS Supported Groups registry for use in TLS 1.3 to achieve post-quantum (PQ) key establishment. About This Document This note is to be removed before publishing as an RFC. Status information for this document may be found at https://datatracker.ietf.org/doc/draft-ietf-tls-mlkem/. Discussion of this document takes place on the Transport Layer Security Working Group mailing list (mailto:tls@ietf.org), which is archived at https://mailarchive.ietf.org/arch/browse/tls/.

## Claim

Negotiation Each parameter set of ML-KEM is assigned an identifier, registered by IANA in the TLS Supported Groups registry: Connolly Expires 21 March 2027 [Page 3] Internet-Draft ietf-tls-mlkem September 2026 enum { ..., /* ML-KEM Key Establishment Methods */ mlkem512(0x0200), mlkem768(0x0201), mlkem1024(0x0202) ..., 

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
