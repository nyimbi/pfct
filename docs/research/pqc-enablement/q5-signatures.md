# Q5 — Signatures and certificates: ML-DSA, SLH-DSA, FN-DSA, composite and alternative X.509 profiles, TLS chain size, signing lifetimes, HSM/KMS status

Research dates: 2026-12-13 (fetches). Repository: `/Users/nyimbiodero/src/pjs/tooling/pfct`.
Scope note: this note does not write to `docs/research/sources/` or any registry; the coordinator archives centrally.

## Question and framing

**Question (topic README Q5):** What is the state for signatures and certificates (ML-DSA vs SLH-DSA vs forthcoming FN-DSA trade-offs: sizes, speed; X.509 composite vs alternative-signature profiles in IETF LAMPS drafts; certificate-chain size impact on TLS; code/document signing lifetime problem; HSM/KMS support status from vendor docs labelled vendor)?

**Framings considered**

1. *Standards catalogue only* — list FIPS 204/205 parameters and stop. Rejected: it cannot answer TLS impact, composite-vs-alternative choice, or HSM readiness, which are the decisions a migration sequence turns on.
2. *Size/speed trade-off table only* — rank schemes by bytes and milliseconds. Rejected as sole framing: sizes decide feasibility, but the security-property difference (composite EUF-CMA vs pure SUF-CMA) and the profile restrictions (HashML-DSA disallowed in X.509) change what may be deployed where sizes look fine.
3. *Chosen: deployment-profile framing* — for each scheme: (a) normative sizes/security categories from FIPS/RFC primaries, (b) the X.509/TLS profile that actually governs use (RFC 9881, RFC 9909, RFC 10073, TLS drafts), (c) measured local speed, (d) vendor HSM/KMS availability labelled `vendor`. This matches the topic README's chosen order (risk/lifetime → standards → deployment evidence) applied to signatures.

**Hidden assumptions made explicit**

- "Certificate-chain impact" is computed for a TLS 1.3 server sending leaf + one intermediate (root is trust-store resident and normally not sent). Longer chains scale linearly per certificate.
- Baseline for deltas is Ed25519-class traditional sizes (public key 32 B, signature 64 B), derived from RFC 10073 Appendix A differences (see Quantities), not from an ECDSA P-256 baseline; using P-256/Ecdsa-with-SHA512 would change deltas by only tens of bytes per certificate.
- FN-DSA numbers are *provisional*: FIPS 206 is in development and the LAMPS certificate draft is `-00` with TODO markers (see Findings). They are recorded to show the expected order of magnitude, never as final parameters.
- Speed numbers are single-machine measurements (Apple M2 Max, OpenSSL 4.1.1 CLI / Python `cryptography` 49.0.0), labelled `measured` for that machine only; they calibrate ratios, not universal performance claims.

## Search lanes

Lane 1 (direct known-URL fetch), per topic README. All fetches verbatim:

```
curl -sL -o /tmp/pqcq5/fips204.pdf -w "204 %{http_code} %{size_download}\n" "https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf"
  -> 204 200 3291746
curl -sL -o /tmp/pqcq5/fips205.pdf -w "205 %{http_code} %{size_download}\n" "https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf"
  -> 205 200 1055752
pdftotext -layout fips204.pdf / pdfinfo: FIPS 204, 65 pages, CreationDate 2024-07-26, "[8/22/24 minor corrections]"; FIPS 205, 61 pages, 2024-07-25
curl -sI https://csrc.nist.gov/pubs/fips/204/final -> HTTP/2 503 (Cloudflare bot wall); bypassed via nvlpubs.nist.gov PDF above
firecrawl-local scrape "https://csrc.nist.gov/news/2025/nist-standardizes-falcon"
  -> {"success":false,"code":"SCRAPE_TIMEOUT","error":"The scrape timed out."} (after 120 s timeout, moved to background, completed with timeout)
curl -sL -A "Mozilla/5.0" "https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization" -o nist-pqc.html
  -> 200 56357; text extract: "FALCON was also selected and will be published in FIPS 206 (in development)."
curl -sL "https://www.rfc-editor.org/rfc/rfc9881.txt"  -> 200 229857   (ML-DSA in X.509, Oct 2025)
curl -sL "https://www.rfc-editor.org/rfc/rfc10073.txt" -> 200 661708   (Composite ML-DSA, Nov 2026)
curl -sL "https://www.rfc-editor.org/rfc/rfc9909.txt"  -> 200 98131    (SLH-DSA in X.509, Dec 2025)
curl -sL "https://www.rfc-editor.org/rfc/rfc9814.txt"  -> 200 37396    (SLH-DSA in CMS, Jul 2025)
curl -sL "https://www.ietf.org/archive/id/draft-ietf-lamps-fn-dsa-certificates-00.txt" -> 200 34028 (20 May 2026)
curl -sL "https://www.ietf.org/archive/id/draft-ietf-cose-falcon-07.txt"               -> 200 51873 (11 Dec 2026)
curl -sL "https://www.ietf.org/archive/id/draft-ietf-lamps-x509-slhdsa-09.txt"         -> 200 106759 (30 Jun 2025, predecessor of RFC 9909)
curl -sL "https://www.ietf.org/archive/id/draft-ietf-lamps-cert-binding-for-multi-auth-06.txt" -> 200 31899 (10 Dec 2024)
curl -sL "https://www.ietf.org/archive/id/draft-ietf-tls-mldsa-06.txt"                 -> 200 12243 (11 Sep 2026)
curl -sL "https://www.ietf.org/archive/id/draft-reddy-tls-composite-mldsa-12.txt"      -> 200 36024
curl -s "https://datatracker.ietf.org/api/v1/doc/document/?name__contains=<q>&format=json&limit=50"
  for q in slhdsa falcon alternative composite mldsa pq- cert-binding cms-composite
  and title__contains=SLH-DSA / FN-DSA / Alternative Signature / alternate
  -> key hits: draft-ietf-lamps-x509-slhdsa (rev 09, superseded by RFC 9909), draft-ietf-lamps-fn-dsa-certificates rev 00,
     draft-ietf-cose-falcon rev 07, draft-ietf-lamps-cert-binding-for-multi-auth rev 06, draft-ietf-tls-mldsa rev 06;
     title__contains="Alternative Signature" returned no LAMPS draft (see Negative results)
curl -sL -A "Mozilla/5.0" "https://docs.aws.amazon.com/kms/latest/developerguide/asymmetric-key-specs.html"
  -> 200 58252 (redirected to .../symm-asymm-choose-key-spec.html); ML-DSA key specs present, SLH/FN-DSA absent
curl -sL -A "Mozilla/5.0" "https://cloud.google.com/kms/docs/algorithms" -> 200 266384; PQ_SIGN_* table present
curl -sL -A "Mozilla/5.0" "https://www.openssl.org/news/openssl-3.5-notes.html" -> 200 57232 (ML-DSA/SLH-DSA mentioned)
openssl version -> OpenSSL 4.1.1 1 Dec 2026 (local); openssl list shows ML-DSA + SLH-DSA algorithms @ default provider
```

Failed guessed URLs (recorded, not retried in loops): `draft-ietf-lamps-slhdsa-certificates`, `draft-ietf-lamps-sphincs-certificates`, `draft-ietf-lamps-falcon-certificates`, `draft-ietf-lamps-pq-alternative-signature-00` → datatracker "Error: Page Not Found". Vendor guesses: `https://cloud.google.com/kms/docs/pqc` → 404; `https://learn.microsoft.com/en-us/azure/key-vault/managed-hsm/pqc` → 404; `https://cpl.thalesgroup.com/software-protection/post-quantum-cryptography` → 404; `https://www.entrust.com/products/hsm/nshield-hsm` → 403.

## Findings

Kind = coordinator-assigned guess. `regulator` = NIST/IETF standards primary; `vendor` = self-reported provider docs (never independent); `oss` = local library measurement.

| # | Claim (with numbers) | Source title | Exact URL | Kind guess | Locator |
|---|---|---|---|---|---|
| F1 | ML-DSA sizes: 44 pk 1312 B / sk 2560 B / sig 2420 B; 65 pk 1952 / sk 4032 / sig 3309; 87 pk 2592 / sk 4896 / sig 4627. Categories 2/3/5 resp.; expected sign repetitions 4.25 / 5.1 / 3.85 | FIPS 204, Module-Lattice-Based Digital Signature Standard | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf | regulator | §4 Table 1 (parameters, categories) and Table 2 (sizes), pp.15–16 |
| F2 | ML-DSA private key may be stored as 32-byte seed ξ; expanded forms 2560/4032/4896 B. RFC 9881 makes seed format RECOMMENDED, allows both in OneAsymmetricKey, and requires seed-consistency check on receipt | RFC 9881, Algorithm Identifiers for ML-DSA | https://www.rfc-editor.org/rfc/rfc9881.txt | regulator | §4 (SIZE 1312/1952/2592), §6 (seed [0] SIZE(32) vs expandedKey), §8.1–8.2 |
| F3 | HashML-DSA (pre-hash mode, FIPS 204 §5.4) MUST NOT be used in X.509 certificates/CRLs/OCSP; same-OID key-type commitment is the interoperability rationale; external-μ mode (App. D) avoids it | RFC 9881 | https://www.rfc-editor.org/rfc/rfc9881.txt | regulator | §8.3, quoted below in Theory |
| F4 | SLH-DSA has 12 approved sets (SHA2/SHAKE × 128/192/256 × s/f). Public keys tiny: 32/48/64 B (=2n). Signatures: 128s 7856 B, 128f 17088 B, 192s 16224 B, 192f 35664 B, 256s 29792 B, 256f 49856 B. Categories 1/3/5 resp. | FIPS 205, Stateless Hash-Based Digital Signature Standard | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf | regulator | §11 Table 2, p.43 |
| F5 | SLH-DSA "fast" (f) sets are optimized for keygen/signing speed but are *slower at verification* than "small" (s) sets; s sets optimized for signature size | RFC 9909, Algorithm Identifiers for SLH-DSA | https://www.rfc-editor.org/rfc/rfc9909.txt | regulator | §1, para. 2 |
| F6 | RFC 9909 specifies both Pure and Hash SLH-DSA in PKIX (unlike ML-DSA), empty context string only; same OID identifies public key and signature algorithm, so a key is committed to pure xor pre-hash at issuance | RFC 9909 | https://www.rfc-editor.org/rfc/rfc9909.txt | regulator | §1, §8 |
| F7 | SLH-DSA signing performs two passes over internal message M′ which must be held in memory; whole certificate/CRL must be held in memory for verification (cannot stream, because randomizer R precedes M′); large CRLs / many-SAN certs may exceed HSM signing size limits; HashSLH-DSA mitigates | RFC 9909 | https://www.rfc-editor.org/rfc/rfc9909.txt | regulator | §8 Operational Considerations, bullets 1–4 |
| F8 | Composite ML-DSA (RFC 10073) presented as single atomic algorithm at protocol level ("protocol backwards compatibility"); instantiations pair ML-DSA-44/65/87 with RSA-PSS/PKCS#1, ECDSA (P-256/P-384/P-521, brainpool), Ed25519/Ed448. No mandatory-to-implement algorithm; §10.4 recommends profiling down: default id-MLDSA65-ECDSA-P256-SHA512; RSA case id-MLDSA65-RSA3072-PSS-SHA512; perf/bandwidth id-MLDSA44-ECDSA-P256-SHA256 or id-MLDSA44-Ed25519-SHA512; Level-5-only id-MLDSA87-ECDSA-P384-SHA512 | RFC 10073, Composite ML-DSA for Use in X.509 PKI (Nov 2026) | https://www.rfc-editor.org/rfc/rfc10073.txt | regulator | Abstract; §1 (instantiations, jurisdiction motivation BSI/ANSSI); §10.4 |
| F9 | Composite size premium over pure ML-DSA is small: MLDSA44+Ed25519 sig 2484 B (vs 2420), pk 1344 (vs 1312); MLDSA65+ECDSA-P256 sig 3381* (vs 3309), pk 2017 (vs 1952); MLDSA65+RSA3072-PSS sig 3693, pk 2350*; MLDSA87+RSA4096-PSS sig 5139, pk 3118* (* = maximum, variable DER) | RFC 10073 | https://www.rfc-editor.org/rfc/rfc10073.txt | regulator | Appendix A, Table 6 |
| F10 | Composite ML-DSA does NOT offer SUF-CMA against a quantum adversary; replacing ML-DSA with composite is a security reduction; NOT RECOMMENDED where EUF-CMA acceptability is unshown. EUF-CMA holds if ≥1 component is EUF-CMA secure and pre-hash representative PH is collision resistant | RFC 10073 | https://www.rfc-editor.org/rfc/rfc10073.txt | regulator | §1.3; Abstract ("where EUF-CMA is acceptable") |
| F11 | Composites explicitly do NOT provide application backwards compatibility; only upgraded systems understand the OIDs. Migration must be thought through per protocol: TLS 1.3/IKEv2 (negotiated) vs S/MIME, eIDAS document signing, publicly-trusted code signing, CMS (non-negotiated) | RFC 10073 | https://www.rfc-editor.org/rfc/rfc10073.txt | regulator | §10.3 |
| F12 | Non-composite alternative: related-certificates mechanism binds two ordinary certificates (traditional + PQ) to the same entity via CSR attribute `relatedCertRequest` + `RelatedCertificate` extension, for "non-composite hybrid authentication"; minimizes changes to certificate format/RFC 5280 | draft-ietf-lamps-cert-binding-for-multi-auth-06, Related Certificates for Use in Multiple Authentications | https://www.ietf.org/archive/id/draft-ietf-lamps-cert-binding-for-multi-auth-06.txt | regulator | Abstract; §1 |
| F13 | FN-DSA status: NIST CSRC PQC page states FALCON selected, to be published in FIPS 206 "(in development)". LAMPS cert draft -00 (20 May 2026, expires 21 Nov 2026) specifies "the forthcoming FIPS 206", FN-DSA-512/1024, OIDs TBD, explicit TODOs ("Include key sizes below", "Hope the following is true!" on 32-octet seed, "TODO: Get section reference for HashFN-DSA"); HashFN-DSA mode MUST NOT be used in PKIX | NIST CSRC PQC Standardization page; draft-ietf-lamps-fn-dsa-certificates-00 | https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization ; https://www.ietf.org/archive/id/draft-ietf-lamps-fn-dsa-certificates-00.txt | regulator | CSRC page text; draft Abstract, §2 (TBD OIDs), §4 (TODO), §6 (seed note), §8.1 |
| F14 | FN-DSA provisional sizes (COSE draft Table 1, fixed-length padded sig): FN-DSA-512 sig 666 B / pk 897 B / sk 1281 B; FN-DSA-1024 sig 1280 B / pk 1793 B / sk 2305 B. LAMPS draft agrees on pk sizes (897 / 1793) but specifies private key as 32-octet seed — encoding difference, not yet reconciled in final FIPS | draft-ietf-cose-falcon-07, FN-DSA for JOSE and COSE (11 Dec 2026) | https://www.ietf.org/archive/id/draft-ietf-cose-falcon-07.txt | regulator | §1 Table 1; LAMPS draft §4 (SIZE 897/1793, SIZE(32) seed) |
| F15 | TLS 1.3 ML-DSA profile: SignatureScheme mldsa44 0x0904 / mldsa65 0x0905 / mldsa87 0x0906 mapping to RFC 9881 AlgorithmIdentifiers; CertificateVerify MUST use FIPS 204 Sign/Verify with empty ctx; EE cert SPKI must use corresponding AlgorithmIdentifier; HashML-DSA not used; IANA "Recommended: N" (no IETF consensus statement) | draft-ietf-tls-mldsa-06, Use of ML-DSA in TLS 1.3 (11 Sep 2026) | https://www.ietf.org/archive/id/draft-ietf-tls-mldsa-06.txt | regulator | §3 Table 1, §3.2, §5 Table 2 |
| F16 | Local speed, OpenSSL 4.1.1 CLI on Apple M2 Max, median of 20 (ML-DSA) / 5 / 5 / 3 (SLH): process-spawn floor ≈9 ms dominates verify; sign medians ML-DSA-44 9.6 ms, ML-DSA-65 9.4 ms, SLH-128s 99.4 ms, SLH-128f 13.5 ms, SLH-256s 196.1 ms; verify medians all ≈8.6–9.2 ms (at floor, differences unresolved). Python in-process ML-DSA averages (n=50): sign 3.4/5.6/5.4 ms, verify 0.53/0.77/1.17 ms for 44/65/87 | Local measurement (this machine, 2026-12-13) | (local: openssl 4.1.1, python cryptography 49.0.0; no URL) | oss | Bench in /tmp/pqcq5/bench during research; sig lengths cross-check F1/F4 exactly (2420/3309/7856/17088/29792 B) |
| F17 | AWS KMS (vendor): ML-DSA key specs ML_DSA_44 / ML_DSA_65 / ML_DSA_87 only; supports ML_DSA_SHAKE_256 signing algorithm for all specs; private key never leaves KMS unencrypted; public key downloadable. No SLH-DSA or FN-DSA in the key-spec page as fetched | AWS KMS Developer Guide, Key specs (vendor) | https://docs.aws.amazon.com/kms/latest/developerguide/asymmetric-key-specs.html | vendor | "ML-DSA key specs" section |
| F18 | Google Cloud KMS (vendor): PQC signing algorithms PQ_SIGN_ML_DSA_44/65/87 (pure) + *_EXTERNAL_MU variants, PQ_SIGN_SLH_DSA_SHA2_128S (pure) + PQ_SIGN_HASH_SLH_DSA_SHA2_128S_SHA256 (pre-hash); table placed under "software" protection level heading (no PQ_SIGN rows extracted under hsm/hsm-single-tenant/external headings); no FN-DSA/FALCON found on page | Cloud KMS Algorithms (vendor) | https://cloud.google.com/kms/docs/algorithms | vendor | PQC signing table (9 rows incl. header); protection-level section structure |
| F19 | OpenSSL project release notes for 3.5 list ML-DSA and SLH-DSA support (vendor-adjacent project primary); local OpenSSL 4.1.1 `openssl list` shows all ML-DSA and SLH-DSA-SHA2/SHAKE OIDs @ default provider | OpenSSL 3.5 release notes; local openssl list (2026-12-13) | https://www.openssl.org/news/openssl-3.5-notes.html | vendor / oss | Release-notes text; local command output |

## Theory

**Security categories, not bit counts.** FIPS 204 §4 and FIPS 205 §11 both define strength categorically: a parameter set in category *c* ≤ resources to break a generic block cipher/hash at the category's prescribed size. ML-DSA-44/65/87 → categories 2/3/5; SLH-DSA n=16/24/32 → categories 1/3/5. A PFCT check must therefore record the *set name*, not a paraphrased "128-bit security".

**Pure vs pre-hash is a profile decision, not a detail.** ML-DSA pure signing prepends `tr = SHAKE256(pk)` to the message representative (FIPS 204 Alg. 7 line 6), giving public-key-specific collision resistance; HashML-DSA signs `H(m)` directly and loses it (RFC 9881 §8.3: "in the unlikely discovery of a collision attack against the SHA-3 family, an attacker would have to perform a public-key-specific collision search… HashML-DSA removes this enhanced security property"). RFC 9881 nevertheless disallows HashML-DSA in PKIX *primarily for interoperability* (same OID for key and sign algorithm forces commitment at certificate-creation time, §8.3) and points to external-μ (Appendix D) for large-payload cases. SLH-DSA makes the opposite profile choice: RFC 9909 *specifies both* pure and pre-hash with distinct OIDs (§1, §8), accepting the commitment cost because pure SLH-DSA forces whole-message memory residency (F7). Boundary condition: the two schemes' X.509 profiles are not interchangeable patterns to copy.

**Composite combiner security (formal core).** Let components be A₁ (ML-DSA) and A₂ (traditional), message representative `PH = H("CompositeAlgorithmSignatures2025" ‖ label ‖ M)` (RFC 10073 §2.1–2.2). Then (RFC 10073 §1.3):

```
EUF-CMA(composite)  ⇐  EUF-CMA(A₁) ∨ EUF-CMA(A₂)  ∧  collision-resistant(PH)
SUF-CMA(composite)  :  ✗ against quantum adversary, for every instantiation defined
```

Worked consequence: against a CRQC adversary, A₂ (RSA/ECDSA/Ed) is assumed broken, so composite security rests entirely on A₁ — yet the *combination* still fails SUF-CMA (an attacker who can break A₂ can maul the A₂ component signature of a valid composite signature into a second valid signature on the same message without knowing the ML-DSA key). Hence F10: composite is a *hedge against classical breakage of ML-DSA* (e.g., an implementation bug) and a *re-certification stepping stone* (F8), purchased by surrendering strong unforgeability. Applications needing SUF-CMA (e.g., where a second valid signature on the same signed object is itself a forgery — firmware/code-signing manifests, transparency logs) must not read "hybrid" as "strictly stronger".

**Non-composite alternative (related certificates).** Two independent certificates `C_trad`, `C_pq` bound by extension (F12): verifier checks both signatures *and* the RelatedCertificate linkage assurance that both keys belong to the same entity. Security is conjunctive at protocol level (both authentications required) but there is no single combiner proof obligation as above; the cost is protocol changes (verifier must negotiate/require both, §4.2 of the draft) and doubled certificate management. As fetched, the draft is rev 06 dated 10 Dec 2024 with expiry 13 Jun 2025 and no newer revision in the datatracker API results — status must be re-checked before normative citation.

**Long-lived signature lifetime model.** A classical signature created at `t₀` is verifiable at `t_v > t₀` under algorithm A. If A falls to a CRQC at `t_b`, then for any `t_v > t_b` an attacker can produce signatures indistinguishable from the signer's on arbitrary messages — including backdated code/document signatures. A trusted timestamp (RFC 3161-style, cf. Search lanes fetch) at `t_s < t_b` proves existence before the break but does not restore signer attribution after it unless the signature chain is migrated (re-signed/re-timestamped with a PQ scheme) before `t_b`. Formally, PQ-safety of a long-lived signature population requires a migration completion time `t_mig < t_b` for *every* signature whose verification lifetime extends past `t_b`. This is why code-signing and document-signing roots are the natural SLH-DSA candidates despite size (F7 costs are paid once at signing/issuance, verification is comparatively cheap and infrequent), whereas TLS ephemeral handshake signatures need only be unbroken at handshake time plus the usual forward-secrecy caveats handled by Q4. RFC 10073 §10.3 names exactly these non-negotiated cases (eIDAS document signing, publicly-trusted code signing, CMS) as where composites simplify protocol design but do not solve lifetime migration — the lifetime problem survives any algorithm choice and must be scheduled.

**Chain-size identity (worked instance in Quantities).** For a sent chain of *k* certificates (leaf + intermediates; root excluded), TLS authentication bytes ≈ Σᵢ (|pkᵢ| + |sigᵢ|) + |CertificateVerify.sig|. Substituting verified sizes gives the deltas tabulated below; the identity is exact for fixed-size schemes and a maximum for composite/RSA-variable encodings (RFC 10073 App. A caveat, F9).

## Contradictions

1. **RFC 9881 internal inconsistency (real, unresolved).** §4 and Appendix B Table give ML-DSA-87 public key = 2592 B (and FIPS 204 Table 2 agrees), but the Appendix A ASN.1 module reproduced in the same RFC reads `ML-DSA-87-PublicKey ::= OCTET STRING (SIZE (2602))` (line 834 of fetched text; §4 line 300 has 2592). Any implementer coding from Appendix A alone gets a wrong size constraint. Coordinator should check against RFC errata before archiving; this note cites 2592 B (two sources agree).
2. **"Fast" SLH-DSA is slower to verify than "small"** (F5) — the `f` suffix optimizes signing/keygen only. A PFCT check that assumes `f` = uniformly faster (or picks `f` for a verify-heavy CA/CRL context) inverts the actual trade-off; signature size also grows 2.2× (128) to 1.7× (256).
3. **Composite recommended for performance/bandwidth (RFC 10073 §10.4: MLDSA44+Ed25519) vs composite = security reduction (same RFC §1.3, F10).** Both statements are the RFC's; the contradiction is only apparent if "performance recommendation" is read as a general endorsement. It is scoped to deployments already committed to composite for regulatory/legacy reasons.
4. **Vendor profile narrowing vs FIPS generality.** FIPS 204 defines pure + HashML-DSA + external-μ; RFC 9881 forbids HashML-DSA in PKIX; AWS KMS offers ML-DSA with `ML_DSA_SHAKE_256` signing only (F17); Google offers pure + external-μ ML-DSA and pure + pre-hash SLH-128s at software protection level (F18). "Supports ML-DSA" therefore does not imply support for the mode a given protocol profile requires — procurement checks must name the mode.
5. **FN-DSA private-key size disagreement (provisional).** COSE draft Table 1: expanded private keys 1281/2305 B (F14). LAMPS draft §6: private key is a 32-octet seed ("Hope the following is true!"). Both can be true under different encodings (cf. ML-DSA seed vs expanded, F2), but with FIPS 206 unpublished, neither is final (F13).

## Gaps

- **FIPS 206 not published** as of fetch (2026-12-13): FN-DSA has no normative parameter document; LAMPS cert draft is `-00` with TBD OIDs and TODOs (F13). Any FN-DSA size/date claim in PFCT artifacts must be marked provisional.
- **No fetched measurement of TLS handshake failure/latency under PQC *signature* certificates** (fragmentation, middlebox drops, ClientHello/ServerHello sizing) — Q8's remit; Q5 supplies byte deltas only.
- **HSM vendor coverage incomplete:** Thales and Entrust primary docs not retrieved (404/403, see Search lanes); Azure Managed HSM PQC page not located (404 on guessed URL). AWS/Google statements are `vendor` kind and fetched 2026-12-13 only; HSM (not software) protection for SLH-DSA specifically could not be confirmed from Google's page structure (F18).
- **Code-signing PQC profile:** CA/Browser Forum code-signing WG page fetched (200) confirms the WG exists but no PQC code-signing requirements text was fetched; lifetime argument in Theory is derived, not standards-cited.
- **No independent (non-vendor, non-IETF) benchmark** of ML-DSA vs SLH-DSA signing speed was fetched; F16 is a local measurement (single machine, CLI spawn floor ~9 ms unresolved verify differences).

## Quantities

Component sizes (bytes), all from F1/F4/F9/F14:

| Scheme | Public key | Private key | Signature |
|---|---|---|---|
| ML-DSA-44 | 1312 | 2560 (seed 32) | 2420 |
| ML-DSA-65 | 1952 | 4032 (seed 32) | 3309 |
| ML-DSA-87 | 2592 | 4896 (seed 32) | 4627 |
| SLH-DSA-128s | 32 | 64 | 7856 |
| SLH-DSA-128f | 32 | 64 | 17088 |
| SLH-DSA-192s | 48 | 96 | 16224 |
| SLH-DSA-192f | 48 | 96 | 35664 |
| SLH-DSA-256s | 64 | 128 | 29792 |
| SLH-DSA-256f | 64 | 128 | 49856 |
| FN-DSA-512 (provisional) | 897 | 1281 expanded / 32 seed (drafts disagree) | 666 |
| FN-DSA-1024 (provisional) | 1793 | 2305 / 32 | 1280 |
| Composite MLDSA44+Ed25519 | 1344 | 64 | 2484 |
| Composite MLDSA65+ECDSA-P256 | 2017 | 83 | 3381* |
| Composite MLDSA65+RSA3072-PSS | 2350* | 1802* | 3693 |

Derived TLS deltas (identity in Theory; baseline Ed25519 pk 32 + sig 64 = 96 B/cert, derived from RFC 10073 App. A differences 2484−2420=64 and 1344−1312=32; chain = leaf + 1 intermediate sent; CV = CertificateVerify signature):

| Scheme | Δ per cert | Δ 2-cert chain | Δ CertificateVerify | Δ TLS auth total |
|---|---|---|---|---|
| ML-DSA-44 | +3636 | +7272 | +2356 | +9628 |
| ML-DSA-65 | +5165 | +10330 | +3245 | +13575 |
| ML-DSA-87 | +7123 | +14246 | +4563 | +18809 |
| SLH-DSA-128s | +7792 | +15584 | +7792 | +23376 |
| SLH-DSA-128f | +17024 | +34048 | +17024 | +51072 |
| SLH-DSA-192s | +16176 | +32352 | +16160 | +48512 |
| SLH-DSA-256s | +29760 | +59520 | +29728 | +89248 |
| FN-DSA-512 (prov.) | +1467 | +2934 | +602 | +3536 |
| FN-DSA-1024 (prov.) | +2977 | +5954 | +1216 | +7170 |
| Composite MLDSA65+Ed25519 | +5261 | +10522 | +3309 | +13831 |

Reading: even the smallest ML-DSA set adds ≈9.6 kB to a TLS server authentication flight vs Ed25519; FN-DSA-512 (when finalized) would add ≈3.5 kB, roughly one-third of ML-DSA-44; SLH-DSA-256s adds ≈89 kB and is not a plausible TLS handshake signature, whatever its merits for offline roots. Composite over pure ML-DSA costs only +64…+96 B/cert for Ed25519/ECDSA-P256 pairings (F9) — size is not the composite objection; SUF-CMA loss (F10) is.

Speed (F16, M2 Max, OpenSSL 4.1.1): sign median above spawn floor ≈ ML-DSA ~0–1 ms (44/65), SLH-128f ~4 ms, SLH-128s ~90 ms, SLH-256s ~187 ms. Ratios, not absolutes, are the transportable claim: SLH-128s signing is ~2 orders of magnitude slower than ML-DSA signing; verify differences were below the ~9 ms CLI floor (in-process Python verify: ML-DSA 0.53–1.17 ms).

Research cost: single session, direct fetches only; no token/dollar accounting available in this harness (`unmeasured`).

## Decisions

- **Cite 2592 B for ML-DSA-87 public key**, noting RFC 9881 Appendix A's 2602 as an internal inconsistency (Contradiction 1), because FIPS 204 Table 2, RFC 9881 §4, RFC 9881 App. B and RFC 10073 App. A all agree on 2592.
- **Treat RFC 9881 / 9909 / 9814 / 10073 as the governing profiles** (published Standards Track), and drafts (`-tls-mldsa-06`, `-fn-dsa-certificates-00`, `-cose-falcon-07`, `-cert-binding-06`) as work-in-progress evidence of direction, with expiry/revision recorded.
- **Record FN-DSA sizes as provisional** (F13/F14); decision trigger to revise: publication of FIPS 206 or a `-01` LAMPS FN-DSA draft removing TODOs.
- **Use derived Ed25519 baseline for chain deltas** and show the derivation, rather than importing an unverified "typical cert ≈ 1 kB" figure.
- **Sequence implication for synthesis (not a PFCT requirement yet):** ML-DSA-65-class as default signature target; SLH-DSA reserved for conservative/offline/long-lived signing (roots, code-signing authorities) where its size/slowness is paid rarely; FN-DSA tracked for size-constrained TLS certificates once FIPS 206 lands; composite only where jurisdiction/re-certification demands it and EUF-CMA is shown acceptable (F8/F10).

## Rejected options

- **Vendor/authored comparison tables as ranking sources** — excluded per protocol; AWS/Google pages used only for their own support statements (`vendor`).
- **Guessed datatracker drafts** (`-slhdsa-certificates`, `-falcon-certificates`, `-pq-alternative-signature-00`) — all 404; replaced by API-discovered actual names (RFC 9909 lineage, `draft-ietf-lamps-fn-dsa-certificates-00`, related-certificates draft for the non-composite alternative).
- **Treating FN-DSA COSE-draft sizes as normative** — rejected; FIPS 206 unpublished (F13).
- **Recommending composite as default "hybrid = stronger"** — rejected on F10 (SUF-CMA loss); composite's documented motivations are regulatory exclusivity (BSI/ANSSI-style) and re-certification stepping-stone (F8).
- **Firecrawl-cloud / built-in websearch lanes** — unavailable per topic README (2026-12-12/13); `firecrawl-local scrape` timed out on CSRC (Search lanes) and was not retried in a loop.

## Negative results

- `firecrawl-local scrape https://csrc.nist.gov/news/2025/nist-standardizes-falcon` → `SCRAPE_TIMEOUT` (no content). CSRC project page fetched by curl instead (F13).
- `curl -sI https://csrc.nist.gov/pubs/fips/204/final` → HTTP 503 (Cloudflare). nvlpubs PDF used (F1).
- Datatracker `title__contains="Alternative Signature"` → no LAMPS draft; `name__contains=alternative` filtered to LAMPS → none. The non-composite alternative actually present in LAMPS is the related-certificates draft (F12); no draft under an "alternative-signature" name was found in the API responses as fetched. (Searches: `name__contains` for `slhdsa falcon alternative composite mldsa pq- alt-sig cert-binding cms-composite`, `title__contains` for `SLH-DSA FN-DSA alternate "Alternative Signature"`.)
- Vendor pages not retrieved: Google Cloud KMS `/kms/docs/pqc` 404; Azure Managed HSM `/pqc` 404; Thales PQC page 404; Entrust nShield page 403. No HSM claim is made for Thales/Entrust/Azure from this note.
- AWS KMS key-spec page contains no SLH-DSA/FN-DSA (string search on fetched HTML: `SLH` absent, `FN-DSA`/`FALCON` absent) — recorded as negative evidence *for that page/date*, not as proof AWS offers neither anywhere.
- Local verify timing below CLI spawn floor (~9 ms): ML-DSA vs SLH-DSA verify-time difference unresolved by CLI method (F16); in-process Python resolved ML-DSA only (no SLH-DSA in `cryptography` 49.0.0 asymmetric namespace as imported).

## Depth review

Scores 0–3 per DEEP-RESEARCH.md stage 9, judged by this researcher (self-review; no second pass available in this subagent session — named bias: single-judge, position bias toward standards primaries).

- **Specificity: 3** — every load-bearing claim carries bytes/categories/dates/URLs (F1–F19); deltas are computed and shown, not asserted.
- **Independence: 2** — standards primaries (NIST/IETF) are independent of vendors, and two vendor HSM/KMS statements (AWS, Google) are included and labelled; but there is no independent benchmark or analyst source, and the one disagreement found (RFC 9881 App. A) is intra-source. Score capped at 2 for that reason.
- **Corroboration: 2** — ML-DSA/SLH-DSA sizes are corroborated across FIPS + RFC profile + RFC 10073 App. A + local OpenSSL sig-length checks (F16); FN-DSA sizes rest on two drafts that disagree on private-key encoding (F14) and are flagged provisional. HSM claims are single-source vendor each (F17, F18).
- **Contradiction: 3** — five contradictions recorded with both sides cited, including one load-bearing internal RFC inconsistency (2592 vs 2602) that changes a size constraint if miscopied.
- **Completeness: 2** — covers sizes, speed, composite vs non-composite/related-cert, TLS chain arithmetic, code/document lifetime model, and three provider evidences; misses retrieved Thales/Entrust/Azure HSM primaries (404/403 negatives recorded) and any CA/B Forum PQC code-signing text beyond the WG page.
- **Actionability: 3** — Decisions name the default target, the SLH-DSA niche, the FN-DSA re-review trigger (FIPS 206 / LAMPS -01), and the composite condition (EUF-CMA must be shown acceptable).

**Weakest claim:** F18's protection-level reading of Google Cloud KMS (PQ_SIGN table under "software" heading) rests on flattened HTML table/heading structure extracted by script; if the page's visual grouping differs, the software-vs-HSM conclusion could invert. What would change it: a human-readable rendering or Google docs stating HSM protection for PQ_SIGN algorithms explicitly. Repair attempted: parsed tables with heading ancestry (BeautifulSoup `find_previous`) — the PQ table follows the `software` h3 and no PQ_SIGN table appears under `hsm`/`hsm-single-tenant`/`external` headings; still marked `vendor`/`reported` accordingly.

**What was not checked, and why:** Thales/Entrust/Azure HSM primaries (fetch failures recorded; not retried in loops); CA/B Forum code-signing PQC requirements text (only WG page fetched — lifetime argument left as derived model); TLS middlebox/fragmentation measurements (Q8 remit); FIPS 206 (unpublished as of fetch).

**What was fixed after asking:** initial FN-DSA size claim would have rested on the COSE draft alone; cross-check against the LAMPS draft exposed the seed-vs-expanded private-key discrepancy and the `-00`/TODO status, downgrading F14 to provisional and adding Contradiction 5. Initial chain-delta baseline ("typical cert") was replaced by the derived Ed25519 baseline (64/32 B from RFC 10073 differences) with the derivation shown in Quantities.
