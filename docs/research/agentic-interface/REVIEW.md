# Independent review: agentic interface fitness

Date: 2026-12-13. Reviewer: separate agent session (hostile spot-check; read-only, no files edited by the reviewer). Method: 20 claim-to-source pairs checked extract-first, then markdown, then raw where needed; npm September 2026 re-summed independently from the archived daily JSON; all 79 `F-AGENTIC-*` ids and all 129 `src-agentic-*` ids resolved in the registries.

Verdict: **sound with repairs**. No fabricated numbers; the spec core (OPTIONAL auth, RFC 8707 MUST-both-requests, two transports, 2025-11-25 stable vs 2026-07-28 stateless) survives hostile checking. 16 of 20 spot-checked claims fully verified; defects were extract support, two claims outrunning their archive, and two cluster mappings stated broader than their evidence.

## Verification counts

- Fully verified in extract + markdown: MCP-Universe 43.72/33.33/29.44, MCPTox 72.8% and refusal <3%, tau-bench pass^k/pass^8, two transports, auth OPTIONAL, adaptive shortlist 7 vs 50 with 90.3/90.8 and 93.1 vs 87.1, REST-to-MCP 92% wrappers and 76-to-94.2% repair, registry secondary figures 47,879/47,267/166,511/11,869, npm Sep 2026 re-summed exactly (269,930,250), PyPI last_month, Glama/PulseMCP live counts, error-message 949/3,001, elicitation two-mode and secrets boundary, tools/list pagination.
- Registry integrity clean: every finding id resolves, every source entry resolves, synthesis shorthand ranges all exist.

## Defects found and repairs applied

1. **Implicit-poisoning extract was arXiv chrome + base64 SVG** (84.2% absent). **Repair:** both passages replaced with the abstract ASR/MDR sentences, verbatim from stored markdown.
2. **MCP-Bench claim outran its abstract-only archive** (104 tasks, >98%, two-tier oracle unfetchable). **Repair:** full-text PDF archived (2.0 MB), extract rebuilt with two-tier, 98% and 104-task passages; registry sha/bytes/ext updated. Claim stands as written now.
3. **Registry-enumeration attribution** ("Coordinator/Q7", "measured lower bound" inviting comparison with the full-registry count). **Repair:** statement reworded to Q7 researcher-session sourcing with the archived snapshot's proven scope (API shape only) and non-comparability stated; stays `reported`.
4. **npm ancillary months not in the archived series.** **Repair:** statement reworded — Dec 2024 / Sep 2025 labelled researcher-session readings; Sep 2026 remains coordinator-recomputed from the archived series.
5. **Four extracts truncated normative passages present in markdown** (RFC 8707 MUST, token-passthrough/confused-deputy MUSTs, MRTR changelog item, 84%/88% recovery). **Repair:** a Passage 3 (two for security-best-practices) appended to each extract from the stored markdown.
6. **mcp.so Q1/Q7 contradiction unreconciled.** Archive states 21,189 (2026-12-12) vs Q1 curl 21,181 (2026-12-11); **repair:** numbers added to F-AGENTIC-Q7-08 and the reconciliation recorded in README Negative results (Q7 scrape negative superseded as artifact).
7. **Cluster mapping narrowed two clusters silently.** `audit_attribution` evidence covers audit-loss anatomy + the OWASP audit class, not exportability; `agent_ergonomics` evidence covers pagination/error recovery, not idempotent retries or discoverable versions. **Repair:** Implications state both mappings as partial; gaps section names audit exportability and idempotency/versioning as the next evidence target. Clusters unchanged.
8. **Revocability bar softened without saying so.** **Repair:** one Implications sentence cites the README decision (revocation/introspection = differentiator, spec does not require them) and its reversal trigger; synthesis frontier wording kept distinct from the parity bar.
9. **DigitalApplied grading generous + junk extract.** **Repair:** extract rebuilt around the 47,267 summary card; `sources.yaml` note now defends `publisher_sells: false` (sells transformation services adjacent to, not into, the assessed capability) — reviewer accepted the grading with the note recorded.
10. **Depth review mis-calibrated** (Completeness 2s, wrong weakest claim). **Repair:** re-scored (Corroboration 1 and Completeness 1 on synthesis where single-source load-bearers and the defect-7 gaps apply) with reasons; weakest claim re-nominated post-repair to Q7-02 with Q5-09/Q6-01 recorded as repaired.
11. **Theory section purely qualitative** (gate advisory). **Repair:** worked-instances paragraph added — pass^k as multi-trial probability with tau-bench numbers, confused-deputy conjunction as boolean formula with conjunct-deleting mitigations.
12. **Discovery SOTA row blended spec eras.** **Repair:** era tags added (2025-11-25 PRM/pagination vs 2026-07-28 server/discover).

## Post-review addendum (2026-12-13)

The Q7-02 residual below was closed the same day by a full coordinator enumeration of the official registry API (348,118 entries / 90,908 unique names incl. c+i shards; `fragments/registry-enumeration-2026-12-13.json`), superseding the researcher-session count. The other residuals stand.

## Residual caveats (unchanged by repairs)

- Registry totals were session-sourced at review time (`reported`, Q7-02) — closed post-review by full enumeration (see addendum above); the API itself still exposes no total field.
- Salesforce Hosted MCP primary remains excluded (403 on every lane); vendor-program coverage rests on fetched Google/Cloudflare/AWS/Stripe primaries.
- VS Code archived page supports input-request existence only; Q4's Autopilot specifics rest on the researcher session log.
- Single-source load-bearers remain (Q3-01 shortlist study, Q5-08/09 attack benchmarks, Q7-01 secondary registry synthesis) — corroboration scored 1 accordingly; the claims are honestly labelled `reported`.
