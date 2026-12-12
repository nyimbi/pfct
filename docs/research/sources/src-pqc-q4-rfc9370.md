# Internet Engineering Task Force (IETF)                         CJ. Tjhai

- locator-scope: archived extract for src-pqc-q4-rfc9370
- url: https://www.rfc-editor.org/rfc/rfc9370.txt
- fetched: 2026-12-13
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 16160fa320dc06b75a759cc06a21d138bf126ec4c129b2193a8f413c190b1904
- raw: docs/research/sources/raw/src-pqc-q4-rfc9370.txt | markdown: docs/research/sources/md/src-pqc-q4-rfc9370.md

## Passage 1
- locator: "Title/scope (IKEv2)"

> Tomlinson Updates: 7296 Post-Quantum Category: Standards Track G. Bartlett ISSN: 2070-1721 Quantum Secret S. Fluhrer Cisco Systems D. Van Geest ISARA Corporation O. Garcia-Morchon Philips V. Smyslov ELVIS-PLUS May 2023 Multiple Key Exchanges in the Internet Key Exchange Protocol Version 2 (IKEv2) Abstract This document describes how to extend the Internet Key Exchange Protocol Version 2 (IKEv2) to allow multiple key exchanges to take place while computing a shared secret during a Security Association (SA) setup. This document utilizes the IKE_INTERMEDIATE exchange, where multiple key exchanges are performed when an IKE SA is being established. It also introduces a new IKEv2 exchange, IKE_FOLLOWUP_KE, which is used for the same purpose when the IKE SA is being rekeyed or is creating additional Child SAs.

## Passage 2
- locator: "Hybrid construction"

> This approach allows any combination of the defined key exchange methods to take place. This also allows IKE peers to perform a single post-quantum key exchange in the IKE_SA_INIT without additional key exchanges, provided that the IP fragmentation is not an issue and that hybrid key exchange is not needed. The SA payload in the IKE_SA_INIT message includes one or more newly defined transforms that represent the extra key exchange policy required by the initiator. The responder follows the usual IKEv2 negotiation rules: it selects a single transform of each type and returns all of them in the IKE_SA_INIT response message. Then, provided that additional key exchanges are negotiated, the initiator and the responder perform one or more IKE_INTERMEDIATE exchanges.

## Claim

Tomlinson Updates: 7296 Post-Quantum Category: Standards Track G. Bartlett ISSN: 2070-1721 Quantum Secret S. Fluhrer Cisco Systems D. Van Geest ISARA Corporation O. Garcia-Morchon Philips V. Smyslov ELVIS-PLUS May 2023 Multiple Key Exchanges in the Internet Key Exchange Protocol Version 2 (IKEv2) Abstract This document

## Stop

See the citing q-note in docs/research/pqc-enablement/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext/firecrawl-local per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
