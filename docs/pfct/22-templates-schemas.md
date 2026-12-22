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

Pain P-2 (prior work re-bought or contradicted) applies at artifact level: templates that drift from gates force every run to re-derive shapes. TRIZ contradiction: making templates stricter (parameter: fidelity) worsens authoring burden (parameter: effort); resolution by separation in time, test the shapes at kit-release time so runs inherit certainty without per-run cost. The Ideal Final Result is a template that cannot be filled wrongly. Kano: schema loading is must-be, the exemplar is performance, generated example variants are a delighter. Every lens in `prompts/innovation.md` was run against this domain. The pool below holds 46 candidates: 29 kept, 13 rejected with reasons, 4 kept as assumptions with a test.

| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |
|---|---|---|---|---|---|---|---|---|
| Schema-smoke test loading all 28 schema examples, YAML parsed and Markdown heading-checked | P-1 | TRIZ resources (the suite already loads the exemplar), Kano (must-be in adjacent tools: fixtures are contract-tested) | F22-1 | must-be | kept | The 28 examples keep a stable top-level kind and heading list, so an exact contract table can pin each one. | Delete one example in a scratch copy and run the new tests/test_schema_examples.py; it must fail naming the file. | A hand-kept table drifts from the directory, or the docs-qa fallback scan passes where the real tool would fail. |
| Each schemas/*.example.yaml fed to the gate that owns it, so an example is proven to pass its own checker | P-1 | TRIZ Ideal Final Result (examples that cannot drift), analogy (golden-file tests) | F22-1, F-KIT-04 | must-be | kept | Each example maps cleanly to a spec or gate in pfct_gates, and any failure it raises can be attributed to the copied file. | Run tests/test_example_gate_binding.py over quality.example.yaml copied to docs/pfct/quality.yaml; it must pass the quality gate. | Examples proven to pass may hide a lenient gate, and fixing a drifted example could mask a real gate defect. |
| Provenance lines (model, routing, prompts) visible in the RUN-LOG run skeleton, not only in the comment | P-1 | Blue Ocean ERRC (eliminate comment-only guidance), lead users (agents copy the visible skeleton) | F22-2 | must-be | kept | Agents read the visible Run section, so model, routing and prompts lines can be required there instead of in a comment. | Blank the model: line in a scratch RUN-LOG and run pfct-check verify; the failure must name model. | Repositories whose RUN-LOG kept labels only in the comment start failing verify, which may surprise existing operators. |
| Gate heading and column constants exported once and rendered into templates and exemplar headers at release | P-1 | TRIZ evolution trends (static text to generated artifact), Wardley (hand-synced templates are custom, generation is commodity), TRIZ contradiction (strict templates vs authoring effort, separation in time) | F-KIT-25, F-KIT-15 | performance | kept | A single shapes.py tuple can feed the gate, templates and exemplar without any gate holding a divergent private copy of the header. | Edit one column name in shapes.py and run scripts/render_templates.py --check; it must exit 1 with a diff. | Land order matters: other items edit lanes.py and plans.py imports, so a late merge produces conflicts or a stale header. |
| Innovation pool table skeleton (exact header, one row per lens) in `scaffold/docs/pfct/_templates/lane.md` so the pool is born in gate shape | J-2 | outcome-driven JTBD (minimize time to a gate-shaped pool), working backwards (FAQ: why did my pool fail on columns?) | `scaffold/docs/pfct/_templates/lane.md`, `prompts/innovation.md` | performance | kept | Authors fill a pre-shaped table faster than they write one, and one row per generator lens still yields rows worth keeping. | Seed the template into a temp tree and run pfct-check lanes; it must fail naming an unfilled lens row, not a column error. | Skeleton rows left half filled could be counted toward the 40-row pool and inflate it with empty candidates. |
| Blank-state canary: run every scaffold template through its gate and require the expected failure, never a pass | P-1 | inversion (pre-mortem: blank file reads as success), Kano | F-KIT-37, F-KIT-30 | must-be | kept | Every scaffold template has a gate that reads it, and a blank copy trips that gate rather than slipping through as a pass. | Run tests/test_blank_state_canary.py after bootstrap into a temp repo; each blank template must fail with its expected pattern. | A template that passes blank exposes a gate hole, so the first run may force an unplanned gate fix in the same commit. |
| One grep-able placeholder sentinel for every fill-in field, refused by every gate | P-1 | TRIZ Ideal Final Result (a template that cannot be submitted unfilled), inversion | F-KIT-37 | must-be | kept | Authors keep to one {{fill: ...}} token, and the refusing gate scans every docs tree the templates seed into. | Seed lane.md unfilled into a temp tree and run the new placeholders gate; it must fail quoting the first sentinel hits. | Repositories seeded earlier keep angle-bracket templates, so two placeholder conventions coexist and a gate may miss the old one. |
| Exemplar mutation test: delete each required section or column in turn and assert the gate fails for that reason | P-1 | inversion (pre-mortem: gate that never fails), analogy (mutation testing in software) | `schemas/lane-exemplar.example.md`, F-KIT-30 | must-be | kept | Each required part of the exemplar is individually load-bearing, so removing it leaves some gate rule with a named failure to raise. | Run tests/test_exemplar_mutation.py; the reported mutation score must be 1.0 with every dropped section naming its heading. | A surviving mutant means a dead rule, forcing gate edits mid item, and the mutation set may lag new sections added later. |
| Exemplar variants across target type and coverage tier (service, library, document set; light, standard, deep) | J-2 | morphological analysis (target type x coverage tier), SIT multiplication | F-KIT-35, F-KIT-08 | performance | kept | A library or document set can pass the same lane gate as the service exemplar without carrying prod evidence or UI claims. | Copy lane-exemplar-docset.example.md into a temp tree with diagram stubs and run check_lane; it must report no failure. | Two more exemplars multiply upkeep, and fictional names or ids that overlap the service exemplar would trip the leakage detector. |
| Lane template sections vary with the declared coverage tier, so light lanes skip deep-only sections | J-2 | SIT attribute dependency (sections depend on coverage:), outcome-driven JTBD | F-KIT-08, F-KIT-12 | performance | kept | The coverage: line is already read by the gate, and light or standard lanes can legitimately omit deep-only headings without losing rigor. | Declare coverage: light on a lane lacking Theoretical underpinnings and run check_lane; it must pass, while the same omission at deep fails. | Authors could declare light to dodge required sections, so relaxation must stay limited to the closed optional-heading map. |
| schema_version field on every example and scaffold registry, gates report a version mismatch by name | P-4 | analogy (database migration versioning), TRIZ contradiction (stable shape vs evolving kit) | F-KIT-25 | performance | kept | Every gate can read a schema_version key from YAML artifacts, and a constant in schemas.py is the one source for bootstrap and gates. | Set schema_version: 2 in a scratch findings file and run validate_shape; the message must name the label, found and expected values. | A version bump could strand older target repos, and an absent key stays only an advisory so mistakes pass quietly. |
| Bootstrap dry-run manifest listing files that would be seeded and files that would be left alone | J-2 | working backwards (FAQ: what will bootstrap touch in my repo?), 10x question (a tenth of the doubt before seeding) | F-KIT-33 | performance | kept | copy_missing can compute its seed or keep decisions without writing, so a dry run reports exactly what the real run will do. | Run pfct-check bootstrap --dry-run on a repo with existing docs and confirm git status shows no change and a seed or keep count. | The dry run and real run could diverge, and the hash manifest adds a file a repository may not want committed. |
| Template upgrade report: show where a target's seeded templates diverge from the kit's, never overwrite | P-2 | working backwards, lead users (maintainers diff templates by hand), SIT task unification (one command serves seed check and drift check) | F-KIT-32, F22-2 | delighter | kept | The seed hash in scaffold-manifest.yaml records what was copied, so edited versus kit-newer files are distinguishable from the target alone. | Edit one seeded template in a temp target and run pfct-check templates; it must print edited for that file and same for the others. | Repositories bootstrapped before the manifest report unknown-seed, which gives them little signal and may read as noise. |
| Schema scaffold command printing the minimal gate-passing example for any artifact name | J-2 | outcome-driven JTBD, autopilot (agent fetches shape instead of reading prose) | `schemas/lanes.example.yaml` | performance | kept | The example stem is a stable artifact name and each example already passes its owning gate, so printing it gives a valid starting point. | Run pfct-check schema lanes and pipe it into a temp docs/pfct/lanes.yaml; the lanes gate must then pass. | A printed example carries fictional values that an author might commit unedited, passing the shape check with false content. |
| RUN-LOG skeleton gains a resume pointer block: last green gate, next action, open lane | P-4 | SIT task unification (log doubles as restart state), lead users (operators paste notes to resume) | F-KIT-31, `scaffold/docs/pfct/RUN-LOG.md` | must-be | kept | Operators resume a run from RUN-LOG, so a last green gate, next action and open lane line is something they would keep current. | Run pfct-check verify on a RUN-LOG missing next_action:; it must warn, and fail only once the block is made mandatory. | Pointer lines go stale when nobody updates them mid run, sending a resuming agent to a lane already finished. |
| Seeded prior-research index skeleton so intake lists existing landscapes and ADRs before any search | P-2 | non-consumption (runs that never inventory prior work), TRIZ resources (existing docs/research tree) | F-KIT-33 | performance | kept | Runs skip prior work because nothing lists it, and docs/research plus ADR folders hold files a one command discovery can enumerate. | Seed PRIOR.md, add an intake topic with no matching row, and run pfct-check intake; the advisory must name the missing path. | The index may go stale after new research, and an advisory only nudges, so a run can still ignore prior landscapes. |
| Findings example set with one row per status and disposition so agents copy the right shape | P-1 | outcome-driven JTBD, Kano (basic in tracker templates) | F-KIT-04, `schemas/findings.example.yaml` | performance | kept | Agents copy the nearest example, and every findings status and disposition can be shown in one coherent row without breaking the shape gate. | Run validate_shape('findings') on the extended example; it must report no violation and the status set must equal STATUSES. | Fictional findings added to the example might be copied into real runs, so ids must stay clearly disjoint from live families. |
| Plan-item exemplar with exact algorithm, acceptance command and context citation filled to the PLAN gate floor | J-3 | working backwards (FAQ: what does a done-ready item look like?), outcome-driven JTBD | F-KIT-05, `schemas/plan-item.example.md` | performance | kept | The plan gate's own floor is satisfiable by one small exemplar built from the real example paths, algorithm and acceptance command. | Run plans._plans_items on a temp tree holding the exemplar as P-005 with its stand-in files; it must return no failure. | Making the exemplar pass may bloat it past the token ceiling, or pin it to a repo layout the gate later changes. |
| Byte-size and token ceiling per template, enforced by test | J-2 | 10x question (template cost a tenth of lane content), TRIZ contradiction (teach in-line vs token cost) | F-KIT-23 | performance | kept | A bytes divided by four estimate tracks real token cost closely enough to flag a template that has grown by a lot. | Run tests/test_template_budget.py after adding a paragraph to lane.md; it must fail printing file, size, ceiling and estimated tokens. | Tight ceilings force a commit edit on every legitimate template growth, and the divisor is a heuristic that may mislead for non-English text. |
| Stable-prefix ordering: invariant instructions first, run-specific fields last, so prompt caches hit | J-2 | technology push (prompt caching), TRIZ evolution trends (static prefix to cached prefix) | F-KIT-23, src-anthropic-context | delighter | kept | Moving invariant instruction prose into one top preamble leaves run-specific sentinels last without hurting how readable each section is. | Compute prefix_ratio on lane.md in StablePrefixTest; it must be at least 0.6, and fail on the current layout first. | Cache gain is unmeasured in this kit, and a preamble separated from its section may lead authors to ignore the pointer lines. |
| Each schema header names the gate function that validates it, giving a traceable schema-to-checker index | P-1 | TRIZ resources (headers already exist), autopilot (index generated from headers) | F-KIT-15, F22-1 | performance | kept | A header line of validated by: MODULE.FUNC is parseable in YAML and Markdown, and each named function exists and is callable. | Run SchemaHeaderIndexTest after renaming check_quality in a scratch copy; it must fail naming the example whose validator vanished. | Headers are comments, so a stale name passes every gate until the test runs, and the none rows may hide unvalidated examples. |
| Exemplar leakage detector: refuse exemplar ids and fictional names inside a real run's docs | P-1 | inversion (pre-mortem: exemplar content passes as evidence), lead users (copying exemplar rows: assumed, not observed) | `schemas/lane-exemplar.example.md` | must-be | kept | Real lanes differ from the fictional exemplar, and fingerprints of at least 30 characters rarely collide with honest findings text. | Paste one exemplar finding row into a scratch real lane and run check_lane; it must fail quoting the fragment and source file. | Short or paraphrased copies slip under the 30 character floor, and a missing exemplar file could silently disable the rule. |
| Research topic README template whose execution sections cannot hold placeholder prose | P-1 | inversion, Blue Ocean ERRC (eliminate stub text above the floor) | F-KIT-37 | must-be | kept | Topic READMEs can hold the seven RESEARCH_SECTIONS with only sentinel fill-ins, so the template alone cannot satisfy the lengths gate. | Install research-topic.md unfilled as a topic with a SYNTHESIS.md stub and run the lengths and placeholders gates; both must fail. | Generated floors drift if scripts/render_templates.py is skipped, and an unused template adds seeded files that repositories never read. |
| Mermaid sources shipped with rendered SVG beside them, checked by the scaffold gate | J-1 | analogy (diagrams-as-code with committed render), Wardley | src-mermaid-svg | performance | kept | The mermaid-cli command in DISSECTION.md renders reproducibly, so a source digest stamped in the SVG detects a stale render. | Edit a lane's mermaid block without re-rendering and run check_lane; it must fail naming the stale SVG or mmd file. | Rendering needs a Node tool absent on many machines, so the gate must stay advisory when the .mmd files are missing. |
| Config files (quality.yaml, sensitivity.yaml) reject unknown keys with a did-you-mean hint | P-1 | SIT subtraction (remove silent ignoring), inversion (pre-mortem: typo disables a gate) | F-KIT-27, `schemas/quality.example.yaml` | must-be | kept | The allowed key sets cover every legitimate override in the three config examples, so unknown keys are always typos. | Run check_quality on quality.yaml with competitor_cout; the failure must suggest competitor_count, and each example key must pass. | A real but unlisted key gets refused, so the allowed set can block a legitimate override until the sets are extended. |
| Gate error messages quote the offending template line and the example line to copy | J-2 | TRIZ resources (exemplar text already in repo), outcome-driven JTBD | `schemas/lane-exemplar.example.md`, F-KIT-30 | performance | kept | The kit's template and exemplar files are findable from the checker, so the gate can quote their matching line verbatim at a cap. | Delete the Findings header from a scratch lane and run pfct-check lanes; the failure must quote both the template and example lines. | Tests asserting exact old message text break, and quoted lines near the 120 character cut may read as truncated or misleading. |
| Lane template ships a self-check footer listing the gate commands that must pass before signoff | J-2 | working backwards, SIT task unification | F-KIT-31, `docs/pfct/22-templates-schemas.md` | performance | kept | Authors run the listed gates before signoff, and the exemplar can honestly record exit 0 for each of the five commands. | Run SelfCheckFooterTest; the footer must equal the render_templates rendering and name only commands present in pfct_gates.cli.COMMANDS. | A recorded exit 0 claim could be pasted without running the command, so the footer lists gates without proving they ran. |
| Scaffold hash manifest so bootstrap proves copy-missing left every existing file byte-identical | P-1 | analogy (lockfile integrity), autopilot | F-KIT-32 | delighter | kept | copy_missing never rewrites an existing file, so sha256 values taken before and after bootstrap match for every kept path. | Bootstrap into a repo with a hand-edited template and compare scaffold-manifest.yaml kept hashes to a fresh sha256 of each file. | Recording hashes of operator files in the manifest could leak content fingerprints, and a manifest left stale looks like proof. |
| Template and schema prose pass kept to the docs-qa gate in the schema-smoke test | P-1 | TRIZ resources (docs-qa already exists), inversion | F-KIT-39 | must-be | kept | The docs-qa tool or its in-repo fallback runs over schemas and templates in the same test as loading them without noisy false errors. | Run the schema smoke test after adding an em dash to one example in a scratch copy; it must fail naming that file. | The user-global docs-qa binary is absent on CI, so the fallback scan could pass where the real tool flags more. |
| Model-drafted target-specific template tailoring from the intake | J-2 | technology push, 10x question | - | - | assumption: probe on three target repos and measure first-pass lane gate failures against the stock template; keep only if failures fall by half | - | - | - |
| Measured first-pass gate pass rate for a lane filled from the skeleton alone | J-2 | 10x question, outcome-driven JTBD | - | - | assumption: measure over five runs how many gate attempts a lane needs; target one attempt | - | - | - |
| Config unknown-key refusal costs no legitimate override | P-1 | inversion | - | - | assumption: test by feeding every key in the three config examples through the loader and probing for false refusals | - | - | - |
| Rendered-diagram check does not break light-coverage lanes | J-2 | non-consumption (runs that skip diagrams), morphological analysis | - | - | assumption: probe a light-tier lane with diagrams absent and confirm the gate stays quiet | - | - | - |
| Template marketplace of community lane templates | J-2 | business model patterns (platform) | - | - | rejected because the kit's gates are the contract and third-party templates fork it with no demand shown | - | - | - |
| Per-template paid tier or licence key | J-1 | business model patterns | - | - | rejected because PFCT is an internal kit and no user job asks for it | - | - | - |
| JSON Schema files generated alongside every example | P-1 | technology push, Wardley | - | - | rejected because a second parallel schema source drifts; generated headers from gate constants cover it | - | - | - |
| Jinja or cookiecutter engine for scaffold rendering | J-2 | Wardley (templating is commodity), analogy (project generators) | - | - | rejected because copy-missing plain files need no dependency and a rendering engine adds failure modes | - | - | - |
| Delete the lane exemplar and rely on the checker's errors | P-1 | SIT subtraction | - | - | rejected because the exemplar is the gate-tested teaching artifact and errors alone lose the worked pool | - | - | - |
| Translated templates in other languages | J-2 | non-consumption (non-English operators) | - | - | rejected because no job in 00-users.yaml needs it and gates match English headings | - | - | - |
| Agent edits the templates per run to fit the repo | J-2 | autopilot, technology push | - | - | rejected because blank state must stay constant; edited templates break the canary and the drift report | - | - | - |
| Overwriting upgrade of seeded templates in targets | P-2 | SIT task unification | - | - | rejected because it violates copy-missing and destroys operator and prior-run files | - | - | - |
| Interactive template wizard UI | J-1 | Blue Ocean ERRC (create) | - | - | rejected because J-1 wants nothing to fill in and agents read files, not wizards | - | - | - |
| Signed ledger of template hashes on a blockchain | P-1 | technology push, analogy | - | - | rejected because a committed hash manifest in git gives the same proof for free | - | - | - |
| One-line curl installer for the scaffold | J-2 | non-consumption (teams that never install) | - | - | rejected because F-KIT-34 already shipped packaging and install, so it duplicates a fixed capability | - | - | - |
| Secret-pattern scan over all schema examples | P-1 | lead users | - | - | rejected because the secrets gate already scans the tree (F-KIT-16, F-KIT-20) and adds no coverage | - | - | - |
| Real-time dashboard of template drift across targets | J-1 | TRIZ evolution trends | - | - | rejected because runs are episodic and the drift report on demand answers the question | - | - | - |

Retrospective lenses added 2026-12-22, after this lane's pool was built:
- No candidate from quality attributes (ISO/IEC 25010): the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from six paths: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from constraints and waste: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from the threat model: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from mechanism design: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from C-K theory: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from adoption: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from TRIZ Su-Field: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from the Viable System Model: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from axiomatic design and DSM: the lens postdates this lane's pool; the next run of this lane applies it.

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
