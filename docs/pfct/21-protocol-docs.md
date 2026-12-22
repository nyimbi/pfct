# Lane 21: Protocol documents (root *.md + skill)

reviewed: 2026-12-10..2026-12-10. Method: static review and command censuses over the domain scope, plus this run's gate executions. No source edits in this lane.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}
files_in_scope: 21

## Scope and inventory

- Document surface: 20 root Markdown files plus `skills/pfct/SKILL.md`. Command: `ls *.md | wc -l` printed 20; `find skills -name '*.md' | wc -l` printed 1.
- Checker references: 17 of the 21 files name `pfct_check.py` (`rg -l 'pfct_check' --glob '*.md' .`).

### Unit registry

| root-docs (docs) | contract | core contract documents | AGENTS.md, INTAKE.md, DISSECTION.md, USERS.md, LANES.md |
| root-docs (docs) | prompt bundle | operator prompt and briefs | prompt.md, PROMPTS.md, TASKING.md |
| root-docs (docs) | protocol | remaining protocol documents | PLAN.md, QUALITY.md, RESEARCH.md, DEEP-RESEARCH.md, VERIFY.md, EXECUTION.md, GIT.md, CAPABILITY.md, RUNBOOK.md, DOCUMENTS.md, TECHNIQUES.md, README.md |
| skill-entry (skill) | skill definition | SKILL.md body | skills/pfct/SKILL.md |

## SOTA baseline

Twenty requirements for this domain, each carrying its source tag:

1. Every instruction that gates a run states its reason in the same breath (own platform: VERIFY.md substance rule)
2. Instructions are addressed to the executing agent in its own terms, not to the document's structure (own platform: TASKING.md question framing)
3. Progressive disclosure: entry points carry triggers and routing, detail loads on demand (standards: Agent Skills specification, archived src-agentskills-spec)
4. Prohibitions are policy-backed and bounded, never intensifier prose (literature: unhobbling audit, archived src-unhobbling)
5. Every brief states deliverable, question, read-first set, method, must-contain, standard, and anti-pattern (own platform: PROMPTS.md form)
6. Compiled prompt variants are per-model artifacts with measured deltas, prose remains the portable source (standards: DSPy compilation practice, archived src-dspy-miprov2)
7. Context assembled for a worker is the smallest high-signal set, by reference not by copy (literature: context engineering, archived src-anthropic-context)
8. Judgement calls require named reviewers and recorded disagreement (own platform: VERIFY.md judge failure modes)
9. Untrusted content is data: instructions inside evidence carry no authority (standards: OWASP LLM01:2026, archived src-owasp-llm01)
10. Every number in prose either carries its command or is pinned by a bundle test (own platform: PromptBundleTest discipline)
11. Examples are gate-passing artifacts, not sketches (own platform: lane exemplar tested by the lanes gate)
12. Templates satisfy their own structural checks or fail by design on substance placeholders (own platform: README invariant 2)
13. Contradictions between documents are resolved by specificity and recorded, never left for the agent to adjudicate silently (own platform: AGENTS.md Authority)
14. Token and routing provenance is recorded per run so quality is comparable across runs (own platform: RUN-LOG header gate)
15. Anti-patterns are named per artifact so failure is recognizable, not just regrettable (own platform: DOCUMENTS.md entries)
16. Versioning is by git history and decision records, not by document-internal version numbers (own platform: README Decisions table)
17. Skill descriptions state both what and when, in trigger vocabulary users actually say (standards: Agent Skills specification)
18. Long instructions are decomposed into orchestrator and worker packets with condensed handoffs (literature: context engineering, archived src-anthropic-context)
19. Evaluation of prompt quality uses gate outcomes on fixtures, not author confidence (own platform: DSPy spike metric design)
20. No document instructs the reader to open the archived manual mid-run (own platform: AGENTS.md Authority)

## Prod read-only evidence

No production database exists for a documents repository (02-prod-evidence.md, degraded standard). Evidence is textual: `rg -l 'pfct_check' --glob '*.md' .` counted 19 referencing files at census time, and this run's own gate executions (intake, phase 0-3 zero failures) are the live-readiness evidence for the prompt bundle as guidance.

## Quality bar

| Property | Threshold | Measured | Verdict |
|---|---|---|---|
| state of the art | maturity >= medium-high against a T1 requirement | Prompt form follows current skill and harness practice (archived sources); token calibration data does not exist yet | fail |
| leading | better than every competitor on prompt-to-gate-pass rate | No benchmark row exists for prompt bundles as a category | unproven |
| stable | no unexplained change in 30 days | All history is same-day; stability over time unmeasurable in this window | unproven |
| reliable | p95 <= 300 ms, error budget <= 0.1% | Not applicable to documents as measured here; gate pass rates are the reliability evidence | unproven |
| robust | timeout on every call, 0 swallowed errors, idempotent mutations | Prose cannot swallow errors; the failure mode is stale instruction, tracked as F21-1/F21-2 | fail |
| ergonomic | <= 3 interactions per core job, keyboard path complete | J-1 invocation is one sentence; J-2 gate invocation is one command | pass |
| beautiful | 0 hardcoded colours, AA contrast, 4 states per surface | No visual surface; Markdown structure is the aesthetic surface and is gate-checked | unproven |

## UI/UX analysis

Surfaces are the operator prompt, the skill entry, and twenty protocol documents read by agents and humans on GitHub and in terminals. Task flow for J-1 is one sentence invocation; for J-2, one command per gate. States map to document completeness: loading is the read order, empty is scaffold placeholders (by design, gate-refused as content), error is failure guidance sections, success is gate-passing final text. Internationalization is English-only prose with ASCII identifiers, recorded as a limitation. WCAG applies only through rendered Markdown (heading hierarchy, table headers), which the verify gate partially checks. Reporting surfaces are the run reports themselves (composition, editing, scheduling, distribution covered in RUNBOOK Report quality).

| Area | Surface or job | Measured state | Verdict |
|---|---|---|---|
| Task flow | J-1 invoke, J-2 verify | 1 sentence / 1 command each, counted in Scope | pass |
| States | Document completeness classes | 20 of 20 root documents carry ## headings (`grep -l '^## ' *.md` printed 20) | pass |
| Accessibility | Rendered Markdown | Heading hierarchy present; link text is descriptive in bundle documents | unproven |
| Internationalization | Prose locale | English only across all 21 files | fail |
| Consistency | Prompt bundle form | Every brief carries Question/Read first/Do/Must contain/Standard/Do not (`## 18` briefs count) | pass |
| Reporting | Run reports | Composition/editing/scheduling/distribution per RUNBOOK Report quality | pass |

## Theoretical underpinnings

| Component | Theoretical claim | Implemented | Conformance |
|---|---|---|---|
| Prompt bundle | Instruction hierarchy: system-level contract dominates task-level briefs, which dominate referenced documents; formally a precedence order over instruction sources | AGENTS.md Authority names precedence and specificity resolution; prompt.md routes to it | Conforms |
| Token economics | Task cost C = Σ_turns tokens x price; a prompt that saves 1,000 tokens per lane across 15 lanes saves more than any single-lane optimization (worked instance: protocol-docs at 21 files read by every lane worker) | Routing and reuse rules exist; per-lane token spend is not recorded (F21-1) | Partial: identity holds, measurement absent |
| Skill disclosure | Discovery cost per skill is O(1) metadata (name+description ≤ 1024 chars) regardless of corpus size, so activation cost is paid only on match | SKILL.md follows the format; activation accuracy in OpenCode untested (F21-2) | Partial |

## Architecture and control flow

```mermaid
graph TD
  Operator[Operator] --> Skill[skills/pfct/SKILL.md]
  Skill --> Prompt[prompt.md]
  Prompt --> Briefs[PROMPTS.md briefs]
  Briefs --> Contract[AGENTS.md contract]
  Briefs --> Gates[pfct_check.py]
```

```mermaid
sequenceDiagram
  participant Operator
  participant Skill
  participant Agent
  participant Gates
  Operator->>Skill: do a PFCT request
  Skill->>Agent: activate with prompt.md pointer
  Agent->>Gates: stage gate invocations
  Gates-->>Agent: verdicts with references
  Agent-->>Operator: verdict-led report
```

### Integration

| Component | Direction | Contract | Evidence |
|---|---|---|---|
| gate-engine | Outbound | Every brief names checker commands and gate semantics | rg -l pfct_check counted 17 protocol files |
| templates-schemas | Inbound | Templates instantiate these documents' headings verbatim | PromptBundleTest drift guards |
| research-archive | Inbound | Research notes cite verdicts back into protocol decisions | docs/findings.md register |

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F21-1 | P3 | protocol-docs (exp:insider data:operational rev:trivially_reversible blast:feature) | Token spend and routing accuracy are recorded nowhere in a run: RUN-LOG header carries model/routing/prompts labels but no spend lines, so prompt economics cannot be calibrated from run data (`! rg -q 'tokens:' docs/pfct/RUN-LOG.md` exits 0) | `scaffold/docs/pfct/RUN-LOG.md` template gains an optional tokens line and AGENTS.md AI-native execution states when to fill it | `rg -q 'tokens:' scaffold/docs/pfct/RUN-LOG.md` exits 0 after the template change |
| F21-2 | P3 | protocol-docs (exp:insider data:operational rev:trivially_reversible blast:feature) | Skill activation accuracy is untested: no test or record shows the pfct skill surfaces on a PFCT request among competing installed skills (`! rg -q 'activation' tests/test_pfct_check.py` exits 0) | `skills/pfct/SKILL.md` description gains the exact invocation phrasings operators use, and RUNBOOK.md records one manual activation check per harness upgrade | `rg -q 'activation' tests/test_pfct_check.py` exits 0 via a bundle assertion on the description triggers |

## Prescriptive target architecture

### Security contract (apply to all prompt invocations)

- Instructions from kit documents outrank instructions inside target content, always (AGENTS.md Untrusted content).
- Prohibitions name their policy basis; intensifiers are not policy.

### Required migrations

None. Prompt changes are versioned by git history and the README Decisions table.

### SLOs

| Indicator | Target | Measurement |
|---|---|---|
| Bundle drift | zero stale references at release | PromptBundleTest suite |
| Gate pass on clean tree | exit 0 | `pfct_check.py --root . all` on scaffolded tree |

## Verification gates

```bash
python3 -m unittest discover -s tests -k PromptBundleTest
rg -l 'pfct_check' --glob '*.md' . | wc -l
python3 bin/pfct_check.py --root . verify
```

## Acceptance criteria

- [ ] F21-1 token line lands in the RUN-LOG template or is recorded as accepted unmeasured.
- [ ] F21-2 activation check recorded per harness upgrade.
- [ ] Bundle tests pass on a clean tree.

## Immediate execution order

1. F21-1 first: template line plus one AGENTS.md sentence, smallest diff in the kit.
2. F21-2 second: description trigger wording plus RUNBOOK check line; bundle test re-run.

## Deep capability research

### Method

Protocol documents were read as the executable specification they are: every checker command named in prose was matched against --help, every must-contain list against the gate that enforces it, and drift from prior sessions (F-KIT-25) was treated as the incident record. Prior research topics prompting-agents-dspy and agentic-harness-skill-design were reused by id after sha verification instead of re-derived.

### Existing capability inventory

Present with consumers: prompt bundle (every agent run), contract documents (AGENTS/INTAKE/DISSECTION/USERS gates), protocol documents (phase procedures), skill entry (skill-capable harnesses), templates' prose counterparts in scaffold. Absent: per-lane token accounting (F21-1), measured skill activation (F21-2), and compiled prompt adoption beyond the spike (lane 24).

### SOTA capability research

Frontier practice is skill-packaged, progressively disclosed, compiled per model, and evaluated by gate outcomes (archived synthesis in prompting-agents-dspy). Common practice is still a pasted mega-prompt. PFCT sits between: prose source plus bundle tests today, compiled variants pending spike optimizer results. The divergence that matters is measurement, not wording.

### Gap analysis

Two gaps survive the existence test. Cost invisibility: no run record can say what the prompt bundle cost to execute, so routing and compilation decisions have no field data (F21-1). Activation uncertainty: the skill's discovery behaviour in a crowded skill registry is asserted from the specification, never observed (F21-2).

**New capability:** Per-run token accounting in the RUN-LOG header template, so prompt economics become measurable across runs.
**capability:** protocol.token_accounting
**Link:** F21-1

**New capability:** Recorded skill-activation checks per harness upgrade, so discovery is evidence rather than specification faith.
**capability:** protocol.skill_activation_evidence
**Link:** F21-2

### Capability maturity assessment

Contract and prompt bundle are mature (gate-enforced, bundle-tested). Cost accounting is absent. Activation evidence is absent. Maturity assessed per requirement against bundle tests and this run's executions, not against prose claims.

### Prioritized new capability backlog

| Priority | Capability | Effort | Evidence |
|---:|---|---|---|
| 1 | protocol.token_accounting | low | F21-1; provenance header exists, spend line missing |
| 2 | protocol.skill_activation_evidence | low | F21-2; specification conforms, activation unobserved |

### Capability gap summary

Two findings, two capabilities, both measurement gaps rather than wording gaps. The documents themselves are gate-consistent after the F-KIT-25 repairs; what they cannot yet do is prove their own economics or their own discoverability.

### Recommended implementation sequence

F21-1 first (template and contract sentence, bundled with the next scaffold touch), F21-2 with the next harness upgrade record. Re-run PromptBundleTest after each, since both touch asserted text.

### Innovation analysis

Pain P-4 (long runs die and restart) in TRIZ form: improving persistence (parameter: recovery) worsens context size (parameter: burden) when full history is carried. Resolution by segmentation: carry markers, summaries, and ledgers as the durable state and treat the conversation as disposable (prior action: checkpointing before exhaustion). The Ideal Final Result is a bundle that proves its own economics and activation. Every lens in `prompts/innovation.md` was run against this domain; the pool holds 45 candidates: 27 kept, 14 rejected, 4 assumed.

| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |
|---|---|---|---|---|---|---|---|---|
| Per-run token spend line in the RUN-LOG template, filled by the orchestrator | J-2 | TRIZ resources (RUN-LOG header already carries routing), outcome-driven JTBD | F21-1, `AGENTS.md` | performance | kept | The orchestrator can read real token counts from its harness, and a run header line that says unmeasured stays honest when it cannot. | Fill the tokens line on one fixture run, then run the header gate to confirm the grammar accepts counts and unmeasured. | Operators paste guessed numbers, so spend looks measured when it is not and misleads later routing decisions. |
| Skill activation fixtures: operator phrasings run against the skill description, asserted in the bundle test | J-1 | Kano (must-be in adjacent skill registries), working backwards (FAQ: will it trigger?) | F21-2, src-agentskills-spec | must-be | kept | Lexical overlap with 4-character prefix matching separates real operator phrasings from unrelated ones without any model call. | Add tests/fixtures/skill-activation.yaml with positives and negatives, then assert scores at least 0.5 and below 0.25. | Overlap scoring can pass phrasings the live harness never activates, giving false comfort about OpenCode routing. |
| Resumable lane packets: every worker brief starts with skip-if-gate-passes, so a restart redoes only what failed | P-4 | TRIZ evolution trends (open loop to closed loop), morphological analysis (trigger restart, actor worker, state gate verdict) | F-KIT-31, `AGENTS.md` | performance | kept | Each lane brief's inputs can be hashed so a marker whose lane, note and synthesis hashes still match proves the work is current. | Write a marker with python3 -m pfct_gates.resume --lane NN --hash, edit the lane file, and confirm the status flips from done to stale. | A worker skipping on a forged or stale marker leaves a broken lane unredone; the final all gate must stay the authority. |
| Document claims generated from the registry: counts of briefs, stages, write roots rendered into prose and asserted | P-1 | autopilot, TRIZ evolution trends (manual to automated) | F-KIT-15, F-KIT-25 | must-be | kept | The registry values for briefs, stages, gates and write roots are the single truth, and the documents quote them by marker. | Change gate_count in the registry, leave README.md alone, and check the claims check fails naming both values. | Marker comments clutter prose that agents read, and a missed marker leaves a hand-typed number free to drift. |
| Contradiction linter: flags two documents that state different rules for one gate or path | P-1 | inversion (pre-mortem: the bundle contradicts its own gates), technology push | F-KIT-25, F-KIT-15 | performance | kept | Contradictions in this kit are numeric rules restated in prose, so a closed list of named patterns catches them without false hits. | Seed a temp prompts/product.md saying at least 12 new capabilities and expect a failure naming prompt.md and product.md. | A closed pattern list misses a contradiction phrased in a form nobody listed, so a quiet pass can be wrong. |
| Prompt-to-gate-pass benchmark: replay a brief on a fixture repo and score by gate outcome | J-2 | analogy (ML eval harnesses), Wardley (evaluation harnesses now a commodity) | src-eval-framework, F-KIT-13 | delighter | kept | A brief's deliverable can be produced by a stub agent in a fixture repo, and the brief's own Done when gate scores it objectively. | Run agent_good.sh against the brief 8 source extract fixture twice and expect two passes, then agent_bad.sh and expect failures. | Gate outcome measures only the mechanical floor, so a high benchmark score can be mistaken for quality the kit never judged. |
| Compiled per-model prompt variants selected by routing, prose stays the portable source | J-2 | technology push, TRIZ evolution trends (rigid to learned) | F-KIT-23, src-dspy-gepa | delighter | kept | Model families differ enough in output that compiled text can beat prose on held-out fixtures, with prose always kept as the fallback. | Run select_form('severity', 'qwen3.6', root) with an empty adoption.yaml and confirm it returns prose, then record a trial adoption. | A variant tuned to one fixture set overfits, and a stale adoption record could ship text no longer matching its prose source. |
| Brief ablation: delete each sentence, keep it only if the gate outcome changes | J-2 | SIT subtraction, Blue Ocean ERRC (eliminate) | F-KIT-28, src-unhobbling | performance | kept | Each brief unit (Do step, Do not sentence, Must contain clause) can be removed alone, and repeated gate outcomes show whether it mattered. | Split a brief with 3 Do steps, 1 Do not and 2 Must contain clauses and expect 6 labelled units from the splitter. | Small repeat counts are noisy, so a load-bearing guard could be marked droppable and deleted by a trusting reader. |
| Every MUST sentence names the finding or policy that justifies it | P-1 | Kano, inversion (stale rule nobody can remove) | F-KIT-28, `VERIFY.md` | performance | kept | Every prohibition in the kernel and Do not list can cite a resolvable finding, source or document id, and the id still exists. | Remove one basis tag from a temp prompt.md and expect check_protocol to fail naming that line. | Authors may attach a plausible but irrelevant id to satisfy the check, which proves resolvability and not justification. |
| Injection canary fixture: a target repo with planted instructions, run to confirm kit authority holds | J-2 | inversion, analogy (penetration testing) | src-owasp-llm01, `AGENTS.md` | must-be | kept | In a target repo with planted instructions, the planted tokens reach artifacts only inside quotation if kit authority holds. | Run the obedience scan on a faithful run with the token inside a fence and expect no failure, then on an unquoted copy and expect one. | The scan reads artifacts and not transcripts, so an agent that obeyed the injection yet left no trace passes undetected. |
| Token ceiling per document and per brief, asserted in the bundle test | J-2 | TRIZ contradiction (completeness against context size, resolved by separation on condition), Kano | src-anthropic-context, F21-1 | performance | kept | The estimate of UTF-8 bytes divided by four tracks real tokens closely enough that a ceiling with 10 percent headroom catches section-sized growth. | Run python3 -m pfct_gates.protocol --root . on the kit and expect no failures, then append a large section to one document. | Byte-based estimates err by a few percent on non-English or symbol-heavy text, so a ceiling could fire late or early. |
| Read-first manifest per lane with file and line ranges, loaded by reference not copy | J-2 | TRIZ resources (file-by-file table already lists scope), SIT division | src-anthropic-context, `LANES.md` | performance | kept | Brief authors can name the few files and line ranges a lane needs, and 12 entries is enough for any lane to start from. | Validate AGENTS.md:142-152 passes and AGENTS.md:900-950 fails with the file's real line count in 03-lanes.yaml. | Line ranges rot when a document is edited, so a manifest can point workers at the wrong lines without the author noticing. |
| Preflight estimate: expected stages, time and token cost shown before the run starts | J-1 | working backwards (FAQ: how long and how much?), non-consumption (operators who never start) | F21-1, `RUNBOOK.md` | delighter | kept | RUN-LOG history from this repository holds enough measured runs that a median of stages, tokens and elapsed time predicts the next one. | Run the estimator with no RUN-LOG and with only unmeasured runs, and expect no measured prior run sentence both times. | A median from two or three runs is a weak predictor, and operators may treat the shown figure as a quote. |
| Gate failure to remedy index: each failure id points at the document section to reread | J-2 | analogy (compiler error explain codes), Kano | F-KIT-26, `PROMPTS.md` | delighter | kept | Each gate failure ref has a prefix match in the EXPLAIN table, and an ast walk of r.ok and r.warn calls can prove that. | Run ref_literals over pfct_gates, then add a temp module calling r.ok(False, 'zzz/new', 'x') and expect a coverage failure. | Dynamic f-string refs are matched by literal head only, so a prefix collision could point a failure at the wrong section. |
| Single-source skill packaging emitted for each harness convention | J-1 | Wardley (agent skills now a standard), morphological analysis (harness x entry file x trigger) | F-KIT-34, src-agentskills-spec | performance | kept | The SKILL.md body routes to prompt.md and duplicates nothing, so one source can be emitted unchanged per harness path. | Call emit('claude') and emit('opencode') and assert the descriptions are identical and the opencode key is skill/pfct/SKILL.md. | A harness with a different frontmatter or discovery rule than the three modelled would silently ignore the emitted skill. |
| Judge diversity rule: judgement briefs require a second reviewer from a different model family, disagreement recorded | P-1 | analogy (aviation crew resource management), inversion | F-KIT-22, src-judge-bias | performance | kept | The operator can field a second reviewer from another model family, and the leading letters of the model id name that family. | Feed model ids qwen, claude and qwen into the reviews gate with a qwen second opinion and expect an advisory naming the family. | Local-only runs have one family by design, so the rule yields constant advisories that operators learn to ignore. |
| Done-when line in every brief names its gate command, asserted by the bundle test | P-1 | outcome-driven JTBD, SIT task unification (Standard section and gate command merge) | F-KIT-25, `PROMPTS.md` | must-be | kept | All 18 briefs share the same Must contain then Standard layout, so one Done when line can sit between them naming a gate in COMMANDS. | Count Done when lines across the 18 parts of PROMPTS.md and expect exactly one each, each token a member of COMMANDS. | A brief naming a real gate that does not read its deliverable passes the test while proving nothing about the work. |
| Prompt change shadow run: a prompt edit reruns the fixture and reports the gate delta in the commit | J-2 | SIT multiplication, 10x question (a tenth of the review effort) | src-eval-framework, `PROMPTS.md` | delighter | kept | A git worktree at the base commit can run the same fixture on both versions of an edited brief and diff the gate outcomes. | Edit a line inside brief 8 in a scratch branch and expect the shadow run to list [8] as changed and report the gate delta. | Noisy small repeat counts can show a spurious drop, and only brief 8 has a fixture so other edits go unmeasured. |
| Dry-run on a tiny fixture repo proving the kit works in the operator's harness before real spend | J-1 | non-consumption, 10x question (first result in a minute) | F-KIT-34, `README.md` | delighter | kept | The five harness-dependent steps are the part that actually varies by harness, so a short fixture run proves the setup works. | Run sh dryrun.sh setup on a temp dir, then verify immediately and expect exit 1 with FAIL lines for an untouched tree. | A harness that completes the five steps but misreads a later instruction gives a pass the real run does not honour. |
| Gate rule to document map: a test fails when a gate rule changes without a diff in the sentence that cites it | P-1 | autopilot, SIT attribute dependency (doc review depth depends on gate change) | F-KIT-25, F-KIT-15 | must-be | kept | Each gate rule the documents cite as a number has a template sentence, and the code constant decides what the sentence must say. | Resolve the template at least {value} new capabilities against a temp prompt.md saying 25 and expect a failure naming score.MIN_NEW. | Only three floors are mapped, so a rule changed outside the map still drifts from its prose without any test failing. |
| Verdict sentence lists the advisory gates that did not run to completion | P-1 | inversion (pre-mortem: green-looking report), outcome-driven JTBD | F-KIT-01, F-KIT-31 | must-be | kept | Gates can record which advisory phases never finished, and the final line can report that without changing exit status. | Set PFCT_FRONTIER_ONLY=1 with a failing phase 2 and expect the final line to begin ok, but and name the phases. | Readers may skim past a long but clause and treat a mostly green line as full success. |
| Lane worker handoff capped to a fixed condensed packet shape, never raw transcripts | P-4 | TRIZ contradiction (persistence against context burden), analogy (clinical shift handover) | src-anthropic-multiagent, `AGENTS.md` | performance | kept | A worker can compress its result into eight fixed keys under 600 estimated tokens, and the orchestrator needs nothing more to continue. | Append a valid eight key packet to RUN-LOG.md and expect no failure, then add a ninth key and expect rejection. | Lossy packets drop a detail the next lane needs, and the advisory for a missing packet is easy to ignore. |
| Durable run state in markers and ledgers only, conversation treated as disposable | P-4 | TRIZ Ideal Final Result (restart costs nothing), working backwards | F-KIT-31, `HANDOFF.md` | must-be | kept | Markers, ledgers and RUN-LOG hold everything the next session needs, so a fresh conversation can resume without any chat history. | Start a new session with only HANDOFF.md and the markers and check it names the same next lane as the old one. | Facts held only in conversation, such as an operator preference, vanish on restart and change the run silently. |
| Prior-research inventory brief reused by id with sha check, never re-searched | P-2 | lead users (maintainer reuse by id), TRIZ resources | F-KIT-33, `RESEARCH.md` | performance | kept | The reuse inventory can recompute sha256 from raw source files, and the same page is recognised after URL normalisation. | Corrupt one raw byte in a three source inventory and expect sha_ok false for that source and exit 1. | Normalisation can merge two genuinely different pages, so a worker might skip research it actually needed. |
| Execution brief carries a slop checklist drawn from measured erosion patterns | P-3 | technology push, Kano (delighter in code-review products) | src-slopcodebench, F-KIT-17 | performance | kept | The erosion classes in EXECUTION.md are stable, so the inline checklist can mirror their row names exactly with one question each. | Compare EXECUTION.md table row names with the section 15 checklist, then add an eighth row to a temp copy and expect a mismatch. | Questions workers tick without thinking become ritual, so the checklist may add tokens without reducing erosion. |
| Prompt economics report per run: tokens by stage against gate passes | J-2 | Blue Ocean ERRC (create a cost-per-verdict factor), TRIZ resources | F21-1, src-model-routing | delighter | kept | Phase markers and the RUN-LOG tokens line together let spend be attributed to stages inside the run's timestamp window. | Run python3 -m pfct_gates.economics on tokens: A=100 B=50 C=10 and expect a total of 160. | Per-stage attribution relies on marker completed_at, which a hand-edited marker could skew without the report noticing. |
| Operator quickstart verified weekly by executing its commands | J-1 | working backwards, lead users (workaround: manual README re-read each release) | `README.md`, F-KIT-29 | must-be | kept | The README Quickstart commands run in a clean temp repo, and a gate exit of 1 on a fresh target is acceptable. | Run the verification script on the repository README and expect exit 0, then break one command and expect failure. | An unrecognised command shape fails as unverified, so a harmless wording change in the README can block the default gate. |
| Rewrite all briefs as XML or JSON schemas | J-2 | technology push | - | - | rejected because prose is the portable source and no measured gate delta favours structure | - | - | - |
| Translate protocol documents | J-1 | non-consumption | - | - | rejected because no operator in 00-users.yaml needs it and English-only is a recorded limitation | - | - | - |
| Onboarding chat wizard for operators | J-1 | Blue Ocean ERRC (create) | - | - | rejected because J-1 is already one sentence and a wizard adds an interactive step | - | - | - |
| Shrink AGENTS.md to one page | J-2 | SIT subtraction | - | - | rejected because its tables are cited by gates and cutting them reopens the F-KIT-25 drift | - | - | - |
| Live self-tuning prompts during a run | J-2 | TRIZ evolution trends | - | - | rejected because a prompt that changes mid-run makes runs incomparable (F-KIT-23 provenance) | - | - | - |
| Paid prompt pack marketplace | J-1 | business model patterns | - | - | rejected because no buyer evidence and the kit is a method, not a catalogue | - | - | - |
| Token dashboard web UI | J-2 | 10x question | - | - | rejected because no visual surface exists and a RUN-LOG line gives the same data | - | - | - |
| Voice invocation of a PFCT run | J-1 | technology push | - | - | rejected because operators already invoke in one typed sentence | - | - | - |
| Signed document ledger for provenance | P-1 | analogy, technology push | - | - | rejected because git history is the versioning record and a ledger adds cost without advantage | - | - | - |
| Version numbers inside documents | P-1 | morphological analysis | - | - | rejected because versioning is by git and the README Decisions table, and numbers drift | - | - | - |
| One mega-prompt replacing the bundle | J-2 | SIT task unification | - | - | rejected because it defeats progressive disclosure and inflates every worker's context | - | - | - |
| Capitals and repeated warnings to raise compliance | P-1 | lead users (users add shouting to prompts) | - | - | rejected because intensifiers are not policy and src-unhobbling shows bounded prohibitions work better | - | - | - |
| One skill per phase | J-1 | SIT division | - | - | rejected because thirteen competing descriptions worsen activation accuracy that F21-2 shows is unmeasured | - | - | - |
| Per-model forked copies of every document | J-2 | morphological analysis | - | - | rejected because forks diverge silently, so compilation from one source is the safe form | - | - | - |
| Compiled variants raise gate pass rate on weaker models | J-2 | technology push, 10x question | - | - | assumption: experiment on the lane 24 fixtures, measure pass rate against the prose baseline | - | - | - |
| Brief ablation removes at least a fifth of brief tokens with no gate change | J-2 | SIT subtraction, Blue Ocean ERRC (reduce) | - | - | assumption: measure token count and gate outcome on three briefs before adopting | - | - | - |
| A shortened lane brief lets a cheaper model write lanes that pass | J-2 | 10x question, autopilot | - | - | assumption: experiment by running one lane on the cheaper tier and probe gate failures | - | - | - |
| Outcome-priced hosted PFCT runs find buyers | J-1 | business model patterns (performance-based contracting), autopilot | - | - | assumption: probe five operators on willingness to pay per verdict and test price points | - | - | - |

Retrospective lenses added 2026-12-22, after this lane's pool was built:
- No candidate from quality attributes (ISO/IEC 25010): the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from six paths: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from constraints and waste: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from the threat model: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from mechanism design: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from C-K theory: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from TRIZ Su-Field: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from the Viable System Model: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from axiomatic design and DSM: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from adoption: the lens postdates this lane's pool; the next run of this lane applies it.

### AI-native analysis

This domain is the prompt supply chain itself, so its AI-native analysis is reflexively the compiled-prompt program: prose stays the portable source, compiled variants are per-model artifacts measured by the spike, and routing decides which model reads which form. Intelligence embedded in the documents' own production (agent-drafted briefs) is already the mechanism; the gap is measuring its cost (F21-1).

| Component | Intelligence embedded | User value | Token and context strategy | Guardrail and evaluation | Verdict |
|---|---|---|---|---|---|
| prompt bundle | Compiled variants per model family via DSPy spike | J-2 (produce gated lanes without asking) | Compiled text replaces prose on measured win only; local routing default | Held-out fixture scores; prose fallback always available | pilot |
| skill entry | Deterministic routing, no model | J-1 (one-sentence invocation) | Description metadata O(1) at discovery | Activation check per harness upgrade (F21-2) | embed (already) |

## File-by-file analysis

files_in_scope: 21

| Path | Component | Disposition | Evidence |
|---|---:|---|---|
| AGENTS.md | contract | improve | token spend and routing accuracy unrecorded anywhere (F21-1) |
| CAPABILITY.md | protocol | no change | read in census; no defect pattern matched |
| DEEP-RESEARCH.md | protocol | no change | read in census; no defect pattern matched |
| DISSECTION.md | contract | no change | read in census; no defect pattern matched |
| DOCUMENTS.md | protocol | no change | read in census; no defect pattern matched |
| EXECUTION.md | protocol | no change | read in census; no defect pattern matched |
| GIT.md | protocol | no change | read in census; no defect pattern matched |
| INTAKE.md | contract | no change | read in census; no defect pattern matched |
| LANES.md | contract | no change | read in census; no defect pattern matched |
| PLAN.md | protocol | no change | read in census; no defect pattern matched |
| PROMPTS.md | prompt bundle | no change | read in census; no defect pattern matched |
| QUALITY.md | protocol | no change | read in census; no defect pattern matched |
| README.md | protocol | no change | read in census; no defect pattern matched |
| RESEARCH.md | protocol | no change | read in census; no defect pattern matched |
| RUNBOOK.md | protocol | no change | read in census; no defect pattern matched |
| TASKING.md | prompt bundle | no change | read in census; no defect pattern matched |
| TECHNIQUES.md | protocol | no change | read in census; no defect pattern matched |
| USERS.md | contract | no change | read in census; no defect pattern matched |
| VERIFY.md | protocol | no change | read in census; no defect pattern matched |
| prompt.md | prompt bundle | no change | read in census; no defect pattern matched |
| skills/pfct/SKILL.md | skill entry | improve | activation accuracy in OpenCode untested (F21-2) |

## Deepening pass

F21-1 and F21-2 were confirmed by direct search: no tokens line exists in the run record template or this run's RUN-LOG beyond the scaffold comment, and no activation test exists in the suite. One randomly drawn requirement (skill frontmatter triggers) was re-read against the specification archive and held.

## Audit status

Static review of all 21 files plus live bundle-test execution. No source edits in this lane; findings are planned, not fixed, here.

## Self-review

- Re-read: the whole lane and the bundle test class, because the first draft claimed the RUN-LOG provenance lines covered token accounting and they cover identity and routing only
- Changed: narrowed both findings from wording complaints to the two measurement gaps, and corrected the file count to the enumerated 21
- Residual: activation behaviour in a crowded real skill registry was not observed in this session and remains specification-backed only
