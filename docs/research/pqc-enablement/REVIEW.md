# Independent review: post-quantum cryptography enablement

Date: 2026-12-13. Reviewer: separate agent session (hostile spot-check; read-only, no files edited by the reviewer). Method: 18 load-bearing numeric claims checked against archived extracts and converted markdown; all 38 F-PQC ids resolved in `docs/research/findings.yaml`; every inline link in SYNTHESIS.md resolves in `sources.yaml`.

Verdict: **sound with repairs**. Core dated horizons and FIPS sizes survive hostile checking; defects were in extract support, citation mapping, and one quiet CNSA dependency — not in the headline dates.

## Verification counts

- 56/56 extract passages spot-checked appear verbatim (whitespace-normalized) in stored markdown.
- 18 numeric claims checked: 14 fully supported, 3 supported in markdown but absent from cited extract passages, 1 computed but presented as fetched (all repaired below).
- Registry integrity clean before repairs: every finding id resolves, every source id resolves, every inline SYNTHESIS link matches its registry URL.

## Defects found and repairs applied

1. **Grassl costing numbers were nowhere in the archive** (abstract-only capture; Table 5 numbers absent). **Repair:** full Grassl PDF re-archived, extract rebuilt around the T-gate costing passages, registry sha/bytes/ext updated. F-PQC-Q6-02 now traces to archived full text.
2. **RFC 10073 extract Passage 1 was table-of-contents**, not the SUF-CMA statement. **Repair:** passage relocated to the §9.2.2 body text ("none are SUF-CMA secure against a quantum adversary"), extract Claim corrected.
3. **BHT exponents were computed, presented as fetched.** **Repair:** relabelled derived arithmetic from the fetched bounds in F-PQC-Q6-03 and SYNTHESIS Theory 3.
4. **Google +4% cited to the wrong source.** The figure lives in the Chromium blog, not the Kyber blog. **Repair:** citation mapping corrected in synthesis executive (with defect 5).
5. **Executive latency citation scrambled** (Q2-01/Q4-03 attached to a Q4-04 number, mind-the-gap unlinked). **Repair:** exec now cites F-PQC-Q4-04 with the mind-the-gap link; Q2-01 removed from that sentence.
6. **"+9 kB ≈ +15%" sat in the wrong source.** **Repair:** `src-pqc-q4-cloudflare-pq2025` added to F-PQC-Q8-01's sources.
7. **CNSA dependence leaked beyond the one unresolved claim** (Q6 symmetric table via unarchived proxy fetch; synthesis said every threshold rests on fetched primaries). **Repair:** new claim F-PQC-Q6-06 registered `unresolved` for the CNSA symmetric table with explicit provenance; "CNSA-adjacent" struck from SYNTHESIS categories (defect 9); NSA primaries remain 403-blocked to coordinator lanes, so no threshold rests on them alone.
8. **measure.md horizons overstated hybrid specificity and 2028 convergence.** **Repair:** reworded to "PQC transition complete on the 2030-class horizon — hybrid key establishment first per F-PQC-Q4-03" and "2026–2028-class milestones (EU first steps 2026; NCSC discovery by 2028)".
9. **Synthesis categories line carried no source link and the uncited CNSA clause.** **Repair:** IR 8547 link added; clause removed.
10. **Timeline NCSC date pairing unsupported.** **Repair:** NCSC given its own row dated 2025-03-20 as read off the guidance page.
11. **Garbled derivation sentence** ("the1940s-first migration queue"). **Repair:** rewritten.

## Residual caveats (unchanged by repairs)

- CNSA 2.0 exact NSS dates remain snippet-verified only (`unresolved`, F-PQC-Q2-05/Q6-06); the 2030/2035 horizons in measure.md rest on fetched IR 8547/EU/NCSC primaries, not on CNSA.
- No fetched source measures actual adversary harvest archives, a complete quantum Argon2/scrypt circuit, or any pure-PQ TLS default deployment — recorded as gaps in the q-notes.
- Vendor self-measurements (Cloudflare/Google latency and traffic figures) are labelled as such everywhere they are used; the independent longitudinal study is the counterweight, kept distinct rather than averaged.
