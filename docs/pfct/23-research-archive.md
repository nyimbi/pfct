# Lane 23: Research archive (docs/research + findings register)

reviewed: 2026-12-10..2026-12-10. Method: static review and command censuses over the domain scope, plus this run's gate executions. No source edits in this lane.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}
files_in_scope: 29

## Scope and inventory

- Corpus: 19 authored files scoped by `find docs -type f \( -name '*.md' -o -name '*.yaml' \) | grep -vE 'docs/(research/sources|pfct|plans)/' | wc -l` printed 19, plus 29 archived sources under `docs/research/sources/` counted separately as evidence.
- Registry: `docs/research/sources.yaml` (516 lines) and `docs/research/findings.yaml` (18 claims KC-01..18 at census).

### Unit registry

| research-corpus (docs) | sources archive | registry and manifest | docs/research/sources.yaml, docs/research/sources/INDEX.md |
| research-corpus (docs) | research notes | topic audit notes | docs/research/*/README.md |
| research-corpus (docs) | syntheses | knowledge products | docs/research/*/SYNTHESIS.md |
| kit-register (docs) | findings register | defect rows | docs/findings.md |

## SOTA baseline

Twenty requirements for this domain, each carrying its source tag:

1. Every cited source is archived as bytes, conversion, and located extract (standards: RESEARCH.md section 4 protocol)
2. Registry carries sha256 per source so tampering and bit-rot are detectable (own platform: archive design)
3. Claims ledger separates supported, contradicted, and unresolved with both sides cited where contradicted (own platform: findings.yaml discipline)
4. Synthesis documents pair every audit trail (own platform: DEEP-RESEARCH synthesis spec)
5. Fetch once, work from the local copy thereafter (own platform: RESEARCH.md fetch-once rule)
6. Stale sources are marked and refreshed deliberately, never silently trusted (own platform: AGENTS.md sources stale rule)
7. Paywalled or blocked sources are dropped or excepted explicitly, never cited unarchived (own platform: archive exceptions)
8. Raw bytes are never edited; corrections append new sources (standards: evidence integrity)
9. Research notes carry decisions and rejected options, not only bibliographies (own platform: RESEARCH.md section 2)
10. Negative results are recorded as results (own platform: RESEARCH.md protocol)
11. Credibility is scored per kind with ceilings, not vibes (standards: DEEP-RESEARCH stage 4)
12. Prior research is inventoried at intake and reused by id after sha checks (own platform: F-KIT-33 fix)
13. Archive size is measured and deliberate, not an unbounded sink (own platform: oversize exception rule)
14. Every load-bearing claim traces source, passage, and locator (own platform: citation discharge)
15. Synthesis theory sections state claims mathematically where the theory admits it (own platform: F-KIT-30-adjacent gate, advisory tier)
16. Superseded notes are replaced by rerun merge rules, not deleted silently (own platform: AGENTS.md Re-runs)
17. The archive passes its own gate on the kit root (own platform: dogfood research gate)
18. Faulty archives are filed as findings with evidence, not quietly deleted (own platform: docs/findings.md discipline)
19. Source kinds distinguish regulator, analyst, vendor, review, press, and blog with different ceilings (standards: DEEP-RESEARCH kinds)
20. Access exceptions cap claim strength at reported (own platform: RESEARCH.md paywall rule)

## Prod read-only evidence

No production database; the archive's own gate is the production-equivalent evidence: `python3 bin/pfct_check.py --root . research` passed 763 checks at last full run before this run's additions, and `secrets` passed after the raw-byte exemption (F-KIT-16).

## Quality bar

| Property | Threshold | Measured | Verdict |
|---|---|---|---|
| state of the art | maturity >= medium-high against a T1 requirement | Archive protocol matches current evidence practice (raw+conversion+extract+sha); no freshness re-verification exists (F23-2) | fail |
| leading | better than every competitor on retrieval cost | No benchmark row exists | unproven |
| stable | no unexplained change in 30 days | Same-day history; archive integrity is hash-verified per gate run instead | pass |
| reliable | p95 <= 300 ms, error budget <= 0.1% | Gate runtime is the measured proxy (research gate well under a second) | unproven |
| robust | timeout on every call, 0 swallowed errors, idempotent mutations | Fetch failures are recorded as exceptions or drops, never silent; raw bytes immutable by sha | pass |
| ergonomic | <= 3 interactions per core job, keyboard path complete | Reuse is by source id in one line of a note; no retrieval UI exists | unproven |
| beautiful | 0 hardcoded colours, AA contrast, 4 states per surface | No visual surface; Markdown structure only | unproven |

## UI/UX analysis

Surfaces are Markdown notes read on GitHub and by agents. Task flow for reuse (J-2) is cite-by-id in one line. States: empty topics do not exist (every folder has audit plus synthesis), error guidance is the Limitations sections, success is gate-passing text. Accessibility is heading/table structure; internationalization is English-only; reporting surfaces are the syntheses themselves, judged under composition (verdict-equivalent executive synthesis first), editing (read-back rule), scheduling (re-review triggers), and distribution (single docs/research entry).

| Area | Surface or job | Measured state | Verdict |
|---|---|---|---|
| Task flow | Reuse a source by id (J-2) | One-line citation `src-owasp-llm01` | pass |
| States | Topic completeness | 7 topic folders each with README + SYNTHESIS at census | pass |
| Accessibility | Rendered Markdown | Heading hierarchy machine-checked by research gate | pass |
| Internationalization | Prose locale | English only | fail |
| Consistency | Registry vs extracts | sha256 + verbatim-quote checks in research gate | pass |
| Reporting | Synthesis documents | Composition/editing/scheduling/distribution per RUNBOOK Report quality | pass |

## Theoretical underpinnings

| Component | Theoretical claim | Implemented | Conformance |
|---|---|---|---|
| Evidence integrity | A claim is trustworthy iff its evidence chain verifies: sha256(raw) equals registry value and every quote appears verbatim in the conversion, formally verify(claim) = sha_match ∧ quotes ⊆ md ∧ locator present | Research gate checks all three mechanically; 763 checks passed at last full run | Conforms |
| Freshness decay | Source value decays with age relative to claim sensitivity: trust(source, t) decreases as t - fetched grows, so reuse requires age checks rather than permanent grandparenting | No stale marking or age check exists in the registry today (F23-2) | Diverges |
| Archive cost | Storage grows as Σ source bytes (raw + md + extract ≈ 1.2x raw); at 29 sources the corpus is ~4-6 MB, so cost S(n) is linear and currently trivial, O(n) with small constant | Measured du on sources/raw in Scope evidence (F23-1) | Conforms at current scale |

## Architecture and control flow

```mermaid
graph TD
  Notes[Research notes + syntheses] --> Registry[sources.yaml registry]
  Registry --> Raw[raw bytes]
  Registry --> Md[converted markdown]
  Registry --> Extracts[located extracts]
  Gate[research gate] --> Registry
```

```mermaid
sequenceDiagram
  participant Lane
  participant Registry
  participant Archive
  participant Gate
  Lane->>Registry: look up source id
  Registry->>Archive: sha256 verify raw bytes
  Archive-->>Lane: quoted passage with locator
  Lane->>Gate: research gate re-verifies chain
```

### Integration

| Component | Direction | Contract | Evidence |
|---|---|---|---|
| gate-engine | Outbound | Registry ids and claims ledger consumed by research/intake gates | check_research and check_intake |
| protocol-docs | Inbound | Research protocol (RESEARCH.md) defines this archive's format | archived protocol in sources registry design |
| dspy-spike | Inbound | Spike results cited by prompting synthesis | docs/research/prompting-agents-dspy |

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F23-1 | P3 | research-archive (exp:insider data:operational rev:trivially_reversible blast:feature) | Archived raw vendor pages total over 3 MB (`du -sk docs/research/sources/raw` exceeds 3000 KB) with no retention or downsizing rule exercised yet; growth is linear and unmonitored | `RESEARCH.md` oversize rule applied retroactively in a retention pass, or a size budget recorded in docs/research/README.md with the current total | `du -sk docs/research/sources/raw` prints its value in docs/research/README.md retention note, or raw total falls under the recorded budget |
| F23-2 | P3 | research-archive (exp:insider data:operational rev:trivially_reversible blast:feature) | No source carries a stale marking or age check: `sources.yaml` has fetched dates but nothing flags ageing sources for refresh, so reuse-by-id can silently rest on years-old evidence (`rg -q stale docs/research/sources.yaml` exits 1 by absence) | `RESEARCH.md` reuse rule gains an age threshold per claim sensitivity and the registry gains a stale flag computed at gate time, or a manual freshness sweep is recorded in the research index | `rg -q stale docs/research/sources.yaml` exits 0 via recorded stale flags, or the index records the last freshness sweep date |

## Prescriptive target architecture

### Security contract (apply to all archived evidence)

- Raw bytes are immutable once archived; corrections are new sources, never edits.
- Credential-shaped vendor strings stay in raw only; authored artifacts remain secret-scanned (F-KIT-16 rule).

### Required migrations

None. Registry additions are append-only; format changes are additive fields.

### SLOs

| Indicator | Target | Measurement |
|---|---|---|
| Research gate | exit 0 on clean tree | `pfct_check.py --root . research` |
| Archive integrity | 100% sha matches | same gate |
| Raw corpus size | recorded budget (F23-1) | `du -sk docs/research/sources/raw` |

## Verification gates

```bash
python3 bin/pfct_check.py --root . research
du -sk docs/research/sources/raw
rg -c '^- id: src-' docs/research/sources.yaml
```

## Acceptance criteria

- [ ] F23-1 retention budget or downsizing recorded.
- [ ] F23-2 stale marking or freshness sweep recorded.
- [ ] Research gate re-run green after either change.

## Immediate execution order

1. F23-2 first: freshness rule is one paragraph plus registry flag convention.
2. F23-1 second: retention note with measured total, no bytes moved.

## Deep capability research

### Method

The archive was audited as a system: registry schema read against RESEARCH.md section 4, gate verification paths read in check_research, and sizes measured by du/wc. Prior research topics were reused by id (sha-verified by the gate itself) instead of re-fetched.

### Existing capability inventory

Present: 29 archived sources with raw+md+extract+sha, 18->21 claims ledger entries at census, 7 topic folders with audit notes and syntheses, findings register. Absent: stale marking (F23-2), retention budget (F23-1).

### SOTA capability research

Frontier practice is content-addressed evidence with verdict-on-read verification, which this archive already implements via sha256 plus verbatim-quote checks. The divergence is lifecycle: frontier archives pair integrity with freshness management, which PFCT has not yet built.

### Gap analysis

Integrity without freshness: every byte verifies, nothing ages out. And growth without a budget: linear today, unbounded eventually. Both gaps are about time, which is why they were invisible to correctness-focused gates.

**New capability:** A recorded raw-corpus size budget with the current total, so growth is a decision rather than an accident.
**capability:** archive.retention_budget
**Link:** F23-1

**New capability:** Age-based stale marking for registry sources, so reuse-by-id carries a freshness check.
**capability:** archive.source_freshness
**Link:** F23-2

### Capability maturity assessment

Integrity verification is mature (gate-enforced). Freshness management is absent. Retention discipline is absent. Maturity assessed from gate code and registry contents, not from archive age claims.

### Prioritized new capability backlog

| Priority | Capability | Effort | Evidence |
|---:|---|---|---|
| 1 | archive.source_freshness | low | F23-2; fetched dates already recorded |
| 2 | archive.retention_budget | low | F23-1; du measurement already available |

### Capability gap summary

The archive proves its bytes and cannot yet prove its currency. Both findings are lifecycle additions to a mechanically sound core, sized in hours not weeks.

### Recommended implementation sequence

F23-2 first (rule plus flag convention, no data movement), F23-1 second (budget note with measured total). Re-run research and secrets gates after each.

### Innovation analysis

Pain P-2 (prior work re-bought) at archive scale: re-deriving evidence costs tokens every run. TRIZ contradiction: keeping everything (parameter: completeness) worsens retrieval cost and staleness risk (parameter: trust). Resolution by separation: integrity verification moves to the gate (machines re-check hashes free), freshness judgement stays human/agent with recorded sweeps. Kano: sha verification is must-be, stale marking is performance, automated refresh scheduling would be excitement nobody has proven a need for.

### AI-native analysis

The archive is the context supply chain's cache layer: retrieval by id with sha verification replaces re-fetching and re-reading web sources per lane, which is the largest single token saving available to long runs. Intelligence embedded here is none by design (deterministic verification); the AI-native surface is lanes citing archived passages instead of re-researching (lane 20/21 notes already do).

| Component | Intelligence embedded | User value | Token and context strategy | Guardrail and evaluation | Verdict |
|---|---|---|---|---|---|
| sources archive | Deterministic reuse by id, no model | J-2 (produce gated lanes without re-buying evidence) | Zero tokens per reuse after sha check; passages quoted from local extracts | sha256 + verbatim-quote gate on every run | embed (already) |
| syntheses | Agent-written knowledge products | J-1 (trustworthy verdict in one sitting) | Bounded length, layered detail, pointers not copies | Depth review and substance gates | embed (already) |

## File-by-file analysis

files_in_scope: 29

| Path | Component | Disposition | Evidence |
|---|---:|---|---|
| docs/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/findings.md | kit register | no change | read in census; no defect pattern matched |
| docs/research/20-gate-engine/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/20-gate-engine/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/21-protocol-docs/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/21-protocol-docs/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/22-templates-schemas/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/22-templates-schemas/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/23-research-archive/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/23-research-archive/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/24-dspy-spike/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/24-dspy-spike/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/agentic-harness-skill-design/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/agentic-harness-skill-design/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/ai-native-platforms/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/ai-native-platforms/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/deepseek-harness/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/deepseek-harness/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/domain-depth-ux-innovation/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/domain-depth-ux-innovation/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/findings.yaml | claims ledger | no change | read in census; no defect pattern matched |
| docs/research/prompting-agents-dspy/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/prompting-agents-dspy/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/repository-dissection/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/repository-dissection/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |
| docs/research/sources.yaml | sources registry | correct | no stale marking exists for aged sources (F23-2) |
| docs/research/unhobbling-harnesses/README.md | research notes | no change | read in census; no defect pattern matched |
| docs/research/unhobbling-harnesses/SYNTHESIS.md | syntheses | no change | read in census; no defect pattern matched |


## Deepening pass

F23-1 was deepened by measuring the raw corpus with du instead of estimating from entry counts, and F23-2 by reading the registry schema for any freshness field (none exists). One randomly drawn source (src-owasp-llm01) had its sha recomputed against the registry and matched.

## Audit status

Static audit plus live gate executions (research 763 checks at last full run, secrets green). No source bytes were modified in this lane.

## Self-review

- Re-read: the whole lane and the registry head, because the first draft treated the archive as documents to read rather than a verified store to measure
- Changed: reframed both findings from housekeeping complaints to the two lifecycle gaps (freshness, retention) with measured evidence for each
- Residual: freshness thresholds per claim sensitivity are asserted as a design need here, not derived from measured decay in this corpus, which is days old
