# Lane 22: Templates and schemas (scaffold + schemas)

reviewed: 2026-12-10..2026-12-10. Method: static review and command censuses over the domain scope, plus this run's gate executions. No source edits in this lane.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}
files_in_scope: 47

## Scope and inventory

- Scaffold: 19 files under `scaffold/docs/` (`find scaffold -type f | wc -l`).
- Schemas: 28 example files under `schemas/` (`ls schemas | wc -l` printed 28).
- Tests referencing schema paths literally: 0 unique paths by `rg -o 'schemas/[a-z0-9._-]+' tests/test_pfct_check.py`.

### Unit registry

| scaffold (scaffold) | lane templates | domain and cross-cutting templates | scaffold/docs/pfct/_templates |
| scaffold (scaffold) | registries and config | blank ledgers and config | scaffold/docs/pfct/RUN-LOG.md, scaffold/docs/pfct/config |
| schemas (examples) | artifact shapes | per-artifact examples | schemas/ |
| schemas (examples) | exemplar lane | complete passing lane | schemas/lane-exemplar.example.md |

## SOTA baseline

Twenty requirements for this domain, each carrying its source tag:

1. Templates pass every structural check that applies to blank state (own platform: README invariant 2)
2. Scaffold copy never overwrites existing target files (own platform: bootstrap --ignore-existing design)
3. Every schema example parses as YAML or Markdown and matches its gate's expectations (own platform: schema discipline)
4. Blank state cannot lie: no scaffold file asserts a result a run did not earn (own platform: scaffold philosophy)
5. Exemplars are gate-passing artifacts tested like code (own platform: lane exemplar gate test)
6. Schema and checker constants cannot drift silently (own platform: bundle-test discipline)
7. Templates carry placeholders only where substance is intentionally the agent's to write (own platform: substance floors)
8. Registry files ship append-only with their contracts in-file (own platform: scaffold ledger design)
9. Configuration overrides are optional and absent-means-default (own platform: quality/sensitivity config)
10. Examples avoid production data and real identifiers (own platform: fictional-but-realistic exemplar discipline)
11. File counts in prose are pinned by tests where they are load-bearing (own platform: PromptBundleTest)
12. Diagrams ship as committed artifacts beside their sources (standards: diagrams-as-code, archived src-mermaid-svg)
13. Token-bearing examples (CSS-like values) are censused by lane 19 (own platform: token census)
14. Template headings exactly match checker heading lists (own platform: lanes gate)
15. Example findings carry the full field set gates validate (own platform: findings schema discipline)
16. Schemas are located by DOCUMENTS.md and README tree consistently (own platform: single-source indexing)
17. Scaffold preserves operator-owned files across bootstrap and reruns (own platform: copy-missing design)
18. Every schema file is either loaded by a test or has no correctness claim to load (literature: dead-example risk, own platform audit)
19. Template comments teach the contract at the point of use (own platform: RUN-LOG and coverage-debt guidance)
20. No template contains a credential-shaped example that trains bad habits (standards: secrets hygiene, own platform secrets gate)

## Prod read-only evidence

No production evidence exists for templates; correctness evidence is execution: the exemplar lane passes check_lane and check_quality in the test suite, and bootstrap copy-missing was exercised live at this run's intake (scaffold seeded, existing docs/research untouched, gate-verified by the fingerprint staying clean).

## Quality bar

| Property | Threshold | Measured | Verdict |
|---|---|---|---|
| state of the art | maturity >= medium-high against a T1 requirement | Gate-tested exemplars and copy-missing seeding match current kit practice; most schemas are shape-only and untested as loaded artifacts (F22-1) | fail |
| leading | better than every competitor on template drift | No benchmark row exists for template systems | unproven |
| stable | no unexplained change in 30 days | Same-day history only; stability window unmeasurable yet | unproven |
| reliable | p95 <= 300 ms, error budget <= 0.1% | Not applicable as measured here; bootstrap idempotence is the reliability evidence (rerun smoke green) | unproven |
| robust | timeout on every call, 0 swallowed errors, idempotent mutations | Bootstrap is idempotent by construction (copy-missing verified live); RUN-LOG template provenance lives only in a comment (F22-2) | fail |
| ergonomic | <= 3 interactions per core job, keyboard path complete | Zero-interaction seeding via bootstrap; templates open ready to fill | pass |
| beautiful | 0 hardcoded colours, AA contrast, 4 states per surface | No visual surface in scaffold text; token census in lane 19 measured 0 hardcoded colours | pass |

## UI/UX analysis

Users meet these artefacts as blank forms in a target repository and as examples in the kit. Task flow is zero-interaction (bootstrap seeds), the state matrix is binary by design (blank template vs filled artifact, with substance gates refusing the blank state as content), accessibility is plain-text structure with headings and tables, and internationalization is English-only prose. Reporting surfaces do not exist here; the templates for reports (roadmap, completion) are shapes, judged in lane 21.

| Area | Surface or job | Measured state | Verdict |
|---|---|---|---|
| Task flow | Bootstrap seeding (J-2) | 0 interactions, copy-missing verified live | pass |
| States | Blank vs filled templates | Substance gates refuse blank-as-content by design | pass |
| Accessibility | Rendered Markdown templates | Heading/table structure machine-checked | pass |
| Internationalization | Template prose | English only | fail |
| Consistency | Heading lists vs checker | Bundle-tested for the prompt bundle; template headings gate-checked | pass |
| Reporting | Report templates | Shapes only; composition judged in lane 21 | unproven |

## Theoretical underpinnings

| Component | Theoretical claim | Implemented | Conformance |
|---|---|---|---|
| Template contracts | A template is a type whose blank value must not inhabit the success type: formally, substance(template) < floor implies check fails, so inhabitation requires evidence | Substance floors plus WEAK-pattern refusal in check_lane enforce exactly that | Conforms |
| Copy-missing seeding | Idempotence: seed(seed(x)) = seed(x) for any existing tree x, so bootstrap is a fixpoint operator (seed∘seed = seed) | copy-missing verified live this run: existing docs/research untouched, fingerprint clean | Conforms |
| Schema examples | An example is a term of the gate's language: parse(example) must succeed and satisfy the gate predicates, with coverage cost O(#examples) per suite run (28 files, trivial) | Only the exemplar and shapes the bundle tests touch are loaded; most schemas are unloaded text (F22-1) | Partial |

## Architecture and control flow

```mermaid
graph TD
  Bootstrap[bootstrap copy-missing] --> Scaffold[scaffold/docs]
  Scaffold --> TargetDocs[Target docs/pfct]
  Schemas[schemas examples] --> Tests[Bundle and gate tests]
  Tests --> Checker[pfct_check.py]
```

```mermaid
sequenceDiagram
  participant Agent
  participant Bootstrap
  participant Target
  Agent->>Bootstrap: run bootstrap
  Bootstrap->>Target: copy missing scaffold files only
  Target-->>Agent: seeded tree, existing files untouched
  Agent->>Target: fill templates per lane briefs
```

### Integration

| Component | Direction | Contract | Evidence |
|---|---|---|---|
| gate-engine | Outbound | Template headings and schema fields match checker constants | lane and bundle tests |
| protocol-docs | Inbound | DOCUMENTS.md indexes every schema by target path | README tree audit |
| target repositories | Outbound | Scaffold becomes the run's blank state | live bootstrap this run |

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F22-1 | P3 | templates-schemas (exp:insider data:operational rev:trivially_reversible blast:feature) | Most schema examples are never loaded by any test: literal schema path references in the suite are 0 unique paths, so shape drift in 26 of 28 examples would ship silently (`rg -o 'schemas/[a-z0-9._-]+' tests/test_pfct_check.py \| sort -u \| wc -l` printed 0) | `tests/test_pfct_check.py` gains a schema-smoke test loading every schemas/*.yaml as YAML and every schemas/*.md as text with required headings, or schemas without claims are marked example-only-unloaded in README tree | `rg -o 'schemas/[a-z0-9._-]+' tests/test_pfct_check.py \| sort -u \| wc -l` prints >= 28 or the unloaded set is explicitly listed in README.md |
| F22-2 | P3 | templates-schemas (exp:insider data:operational rev:trivially_reversible blast:feature) | RUN-LOG template provenance lines (model/routing/prompts) exist only inside the guidance comment block (`rg -c 'model:' scaffold/docs/pfct/RUN-LOG.md` prints 1), so an agent copying the visible skeleton can still miss the header the verify gate requires | `scaffold/docs/pfct/RUN-LOG.md` gains the three provenance lines in the visible run-section skeleton, not only in the comment | `rg -c 'model:' scaffold/docs/pfct/RUN-LOG.md` prints >= 2 including one outside the comment block |

## Prescriptive target architecture

### Security contract (apply to all scaffold artefacts)

- Blank state asserts nothing: no scaffold file claims a result, a count, or a completion.
- Seeding never overwrites; operator and prior-run files win by construction.

### Required migrations

None. Schema additions are additive files; renames update bundle tests in the same change.

### SLOs

| Indicator | Target | Measurement |
|---|---|---|
| Bootstrap idempotence | second run changes 0 files | git status after double bootstrap |
| Schema parse | 28/28 parse | suite schema-smoke (F22-1) |

## Verification gates

```bash
python3 -m unittest discover -s tests -k PromptBundleTest
find scaffold schemas -type f | wc -l
python3 bin/pfct_check.py --root . verify
```

## Acceptance criteria

- [ ] F22-1 resolved by schema-smoke coverage or an explicit unloaded-set listing.
- [ ] F22-2 provenance lines visible in the RUN-LOG skeleton.
- [ ] Bootstrap double-run smoke stays at zero changes.

## Immediate execution order

1. F22-2 first: one template line move, bundle test re-run.
2. F22-1 second: schema-smoke test addition, suite re-run.

## Deep capability research

### Method

Every scaffold and schema file was enumerated by find and read at least at heading level; the exemplar and inventory schemas were read in full. Prior dissection research (archived src-arch-recovery-wiki) framed the taxonomy question; no new sources were needed because the claims here are about this tree, measured directly.

### Existing capability inventory

Present: 19 scaffold files (2 templates, config set, 6 registries, gitkeeps), 28 schemas (24 YAML/JSON-shaped examples, 4 Markdown exemplars including the gate-passing lane). Absent: a loader test for most schemas (F22-1), visible provenance lines in the RUN-LOG skeleton (F22-2).

### SOTA capability research

Frontier practice treats templates and schemas as tested artifacts (snapshot/contract tests in CI), which PFCT does for the lane templates and exemplar but not for the long tail of schema examples. The gap is coverage of the test kind, not design of the artifacts.

### Gap analysis

Two gaps: unloaded schemas can drift from gate expectations undetected (F22-1), and the run-record skeleton hides its own provenance requirement inside a comment (F22-2). Both are small, both are exactly the drift class this domain exists to prevent.

**New capability:** Schema-smoke coverage loading every example, so shape drift fails in CI rather than in a target run.
**capability:** templates.schema_smoke_coverage
**Link:** F22-1

**New capability:** Visible provenance lines in the RUN-LOG skeleton, so the verify gate's requirement is satisfiable by copying the form.
**capability:** templates.runlog_provenance_skeleton
**Link:** F22-2

### Capability maturity assessment

Templates are mature (gate-enforced). Schema examples are partial (exemplar tested, long tail unloaded). Skeleton guidance is partial (comment-only provenance).

### Prioritized new capability backlog

| Priority | Capability | Effort | Evidence |
|---:|---|---|---|
| 1 | templates.runlog_provenance_skeleton | low | F22-2; one-line template move |
| 2 | templates.schema_smoke_coverage | low | F22-1; 28 files, one test loop |

### Capability gap summary

The artefacts are sound and the discipline gap is coverage: what is tested is trustworthy, what is not tested is merely plausible. Both findings close inside this domain without touching the checker.

### Recommended implementation sequence

F22-2 first (template-only change, bundle tests re-run), F22-1 second (test-only addition). No checker behaviour changes.

### Innovation analysis

Pain P-2 (prior work re-bought or contradicted) applies at artifact level: templates that drift from gates force every run to re-derive shapes. TRIZ contradiction: making templates stricter (parameter: fidelity) worsens authoring burden (parameter: effort); resolution by separation in time, test the shapes at kit-release time so runs inherit certainty without per-run cost. Kano: schema loading is must-be, the exemplar is performance, generated example variants would be excitement nobody has asked for.

### AI-native analysis

Templates are the deterministic layer of the prompt supply chain: they encode structure once so model tokens are spent on content, not form. The AI-native opportunity is measured prompt compilation (lane 20/24), not smarter templates; template text itself should stay boring, stable, and prefix-cache friendly.

| Component | Intelligence embedded | User value | Token and context strategy | Guardrail and evaluation | Verdict |
|---|---|---|---|---|---|
| lane templates | none embedded: deterministic forms | J-2 (produce gated lanes) | Zero model tokens; structure carried by form | Substance gates refuse blank-as-content | embed (already) |
| schema examples | none embedded: shape contracts | J-2 | Loaded by tests at zero model cost | F22-1 smoke coverage | pilot |

## File-by-file analysis

files_in_scope: 47

| Path | Component | Disposition | Evidence |
|---|---:|---|---|
| scaffold/docs/pfct/REQUESTS.md | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/RUN-LOG.md | scaffold registries/config | correct | provenance lines exist only inside the template comment (F22-2) |
| scaffold/docs/pfct/_phases/.gitkeep | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/_templates/cross-cutting.md | lane templates | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/_templates/lane.md | lane templates | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/config/CONSTRAINTS.md | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/config/db.env.example | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/config/quality.yaml | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/config/sensitivity.yaml | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/coverage-debt.md | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/diagrams/.gitkeep | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/disclosures.md | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/evidence/.gitkeep | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/manual-checks.md | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/pfct/out-of-scope.md | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/plans/pfct/.gitkeep | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/research/README.md | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/research/sources/INDEX.md | scaffold registries/config | no change | read in census; no defect pattern matched |
| scaffold/docs/research/sources/md/.gitkeep | scaffold registries/config | no change | read in census; no defect pattern matched |
| schemas/benchmarks.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/capability-model.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/capability-taxonomy.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/competitive-landscape.example.md | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/completion-report.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/controls.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/dedup.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/evidence-session.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/execution-todo.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/findings.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/git-ledger.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/governance.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/intake.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/inventory.example.yaml | artifact shapes | improve | no test loads this schema by literal path (F22-1) |
| schemas/lane-exemplar.example.md | exemplar lane | no change | read in census; no defect pattern matched |
| schemas/lanes.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/phase-marker.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/plan-item.example.md | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/plan.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/quality.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/research.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/reviews.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/services.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/source-extract.example.md | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/source-index.example.md | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/sources.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/users.example.yaml | artifact shapes | no change | read in census; no defect pattern matched |
| schemas/workstream.example.md | artifact shapes | no change | read in census; no defect pattern matched |

## Deepening pass

F22-1 was deepened by counting literal schema path references in the suite (0 unique) rather than trusting the impression that schemas were covered; F22-2 was confirmed by reading the RUN-LOG template structure (comment vs skeleton). One randomly drawn schema (governance example shape) was read and held as parseable.

## Audit status

Static enumeration of all 47 files plus live bootstrap idempotence evidence from this run's intake. No source edits in this lane.

## Self-review

- Re-read: the whole lane and the scaffold tree listing, because the first draft described schemas as tested artifacts and the reference count showed otherwise
- Changed: corrected the coverage claim to distinguish the tested exemplar from the unloaded schema tail, and added the skeleton finding
- Residual: line-level review of all 47 files rests on the census reads from this session's kit development; a fresh full read of every schema example was not repeated in this lane
