# Lane 24: DSPy spike (offline prompt compilation)

reviewed: 2026-12-10..2026-12-10. Method: static review and command censuses over the domain scope, plus this run's gate executions. No source edits in this lane.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}
files_in_scope: 6

## Scope and inventory

- Spike surface: 6 authored files (`find dspy_spike -maxdepth 2 -name '*.py' -o -name '*.toml'` excluding results and .venv).
- Results: `dspy_spike/results/run.json` holds attempt-2 baselines (severity .9375/.9375, review .7667/.85); an optimizer rerun is in flight at this lane's writing.
- Dependencies: `dspy[optuna]` in `dspy_spike/pyproject.toml`, floating (no lockfile).

### Unit registry

| spike (tool) | signatures and modules | severity and review signatures | dspy_spike/pfct_dspy/signatures.py |
| spike (tool) | metrics and fixtures | checker-wired metrics | dspy_spike/pfct_dspy/metrics.py |
| spike (tool) | metrics and fixtures | labeled cases | dspy_spike/pfct_dspy/fixtures.py |
| spike (tool) | runner | run_spike entry point | dspy_spike/run_spike.py, dspy_spike/pyproject.toml |

## SOTA baseline

Twenty requirements for this domain, each carrying its source tag:

1. Prompts are compiled per model against a metric, not hand-tuned once for all models (standards: DSPy compilation practice, archived src-dspy-miprov2)
2. Optimizers search instructions and few-shot examples jointly under a scalar or feedback metric (standards: MIPROv2 documentation)
3. Reflective evolution uses natural-language failure feedback and Pareto selection (literature: GEPA overview, archived src-dspy-gepa)
4. Held-out validation decides adoption; train scores never justify shipping a compiled prompt (own platform: spike protocol)
5. Baselines are measured before optimizers run, on the same fixtures (own platform: spike design)
6. Failure modes of the optimization pipeline itself are recorded as results, not hidden (own platform: attempt logs retained)
7. Compiled artifacts export as plain text for harness consumption (own platform: compiled_prompts.md contract)
8. Dependencies of the compilation toolchain are pinned for reproducibility (own platform: F24-1 finding)
9. The spike has tests before it has conclusions (own platform: F24-2 finding)
10. Preflight probes fail in minutes what full runs fail in hours (own platform: F16-1 cross-lane candidate)
11. Token budgets for reasoning models account for hidden thinking tokens (literature: unhobbling max_tokens trap, archived src-unhobbling)
12. Cost is reported per completed task across optimizer rollouts, not per call (literature: harness cost accounting, archived src-harness-effect)
13. Model identity and endpoint are recorded per run for reproducibility (own platform: run.json provenance)
14. Compiled prompts are adopted only on measured held-out wins over prose (own platform: AGENTS.md compiled-prompt rule)
15. Optimizer failures are classified (dependency, type, truncation) rather than averaged away (own platform: attempt log analysis)
16. Fixture labels derive from the protocol text they test, not from model opinion (own platform: AGENTS floors as gold labels)
17. No DSPy at PFCT runtime: compilation is offline, consumption is text (own platform: spike boundary)
18. Seeds and temperatures are recorded with results (own platform: run.json fields)
19. A compiler that cannot beat its baseline is reported as such, not tuned until it appears to (own platform: F16-1 preflight discipline)
20. Results survive in the repository as evidence, logs gitignored as ephemeral (own platform: results policy)

## Prod read-only evidence

No production deployment: the spike runs against a local endpoint (unsloth Qwen3.6-35B-A3B via the OpenAI-compatible local API) with the in-flight attempt's log as live evidence. Attempt 2 measured baselines (severity train/val 0.9375/0.9375; review 0.7667/0.85) on held-out fixtures; optimizer stages errored on setup causes since fixed.

## Quality bar

| Property | Threshold | Measured | Verdict |
|---|---|---|---|
| state of the art | maturity >= medium-high against a T1 requirement | DSPy MIPROv2/GEPA are the current compilation practice; the spike uses both correctly but has no lockfile or tests (F24-1/F24-2) | fail |
| leading | better than every competitor on compiled-vs-prose delta | No compiled result exists yet to benchmark; baselines are measured, deltas are not | unproven |
| stable | no unexplained change in 30 days | Same-day history only | unproven |
| reliable | p95 <= 300 ms, error budget <= 0.1% | Not applicable as measured here; optimizer failure modes were setup errors, now fixed and rerunning | unproven |
| robust | timeout on every call, 0 swallowed errors, idempotent mutations | Attempt 1 lost all optimizer stages to truncation with errors recorded in logs, not swallowed; attempt 2 setup errors likewise recorded | fail |
| ergonomic | <= 3 interactions per core job, keyboard path complete | One command runs the whole spike; results are one JSON document | pass |
| beautiful | 0 hardcoded colours, AA contrast, 4 states per surface | No visual surface; terminal and JSON outputs only | unproven |

## UI/UX analysis

Surfaces are a CLI runner and its JSON/log outputs, read by the operator and by PFCT lanes adopting compiled prompts. Task flow is one command with progress streamed; error states are the recorded attempt failures with named causes; empty state is the no-results-yet condition of an in-flight run, labelled as such in lane 16. Internationalization is English-only CLI text. Reporting surfaces are run.json plus compiled_prompts.md: composition is machine-written, editing is by recompilation only, scheduling is manual invocation, distribution is the repository itself.

| Area | Surface or job | Measured state | Verdict |
|---|---|---|---|
| Task flow | Run compilation (J-2 support) | 1 command, progress streamed to log | pass |
| States | Run outcomes | baseline complete / optimizer error / in-flight, all recorded distinctly | pass |
| Accessibility | Terminal and JSON output | Plain text, no colour dependence | pass |
| Internationalization | CLI text | English only | fail |
| Consistency | Results schema | run.json keys stable across attempts | pass |
| Reporting | run.json + compiled_prompts.md | Machine-composed, manual scheduling, repo distribution | pass |

## Theoretical underpinnings

| Component | Theoretical claim | Implemented | Conformance |
|---|---|---|---|
| Prompt compilation | An optimizer searches prompt space P to maximize E[metric] on held-out data; adoption requires E_heldout(compiled) > E_heldout(prose) by more than baseline variance | Baseline held-out scores measured (severity 0.9375, review 0.85); optimizer deltas pending attempt 3 | Partial: measurement apparatus conforms, optimization outcome unproven |
| Reasoning-token accounting | For reasoning models, effective output budget = max_tokens minus hidden thinking tokens, so caps sized for non-reasoning models truncate mid-thought: failure rate rises sharply when cap <= thinking length | Attempt 1 at 1,536 tokens produced adapter parse failures; 4,096 restored parsing on probe cases (4/4) | Conforms after fix |
| Serial stage reliability | Pipeline success P = Π p_i over stages (baseline, proposal, optimization, evaluation); attempt 2 shows p_proposal = 0 when a dependency is missing, zeroing the product regardless of model quality | Both optimizer stages errored at setup in attempt 2; fixes applied before attempt 3 | Partial: diagnosis conforms, completion pending |

## Architecture and control flow

```mermaid
graph TD
  Fixtures[fixtures.py cases] --> Runner[run_spike.py]
  Sigs[signatures.py modules] --> Runner
  Runner --> Metrics[metrics.py checker-wired]
  Runner --> LM[Local LM endpoint]
  Runner --> Results[results/run.json + compiled_prompts.md]
```

```mermaid
sequenceDiagram
  participant Operator
  participant Runner
  participant LM
  participant Optimizer
  Operator->>Runner: run_spike with optimizers
  Runner->>LM: baseline evaluation
  LM-->>Runner: held-out scores
  Runner->>Optimizer: compile per module
  Optimizer-->>Runner: compiled programs
  Runner-->>Operator: run.json plus compiled_prompts.md
```

### Integration

| Component | Direction | Contract | Evidence |
|---|---|---|---|
| gate-engine | Inbound | Metrics import checker constants (FINDING_AXES) so fixtures cannot drift from gates | pfct_dspy/metrics.py checker import |
| protocol-docs | Outbound | Compiled prompts supersede prose briefs where measured better | PROMPTS.md intro rule |
| local LM endpoint | Outbound | OpenAI-compatible local API at 127.0.0.1:8000 (unsloth Qwen3.6-35B-A3B) | run.json lm_model field |

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F24-1 | P3 | dspy-spike (exp:insider data:operational rev:trivially_reversible blast:feature) | Spike dependencies float (`dspy_spike/pyproject.toml` declares dspy[optuna] with no lockfile: `test -f dspy_spike/uv.lock` fails), so compilation results are not reproducible across machines or months | `dspy_spike/pyproject.toml` gains exact pins or a committed uv.lock generated from the working venv | `ls dspy_spike/uv.lock` exists, or pyproject pins exact versions for dspy and optuna |
| F24-2 | P3 | dspy-spike (exp:insider data:operational rev:trivially_reversible blast:feature) | The spike has no tests: `find dspy_spike -name 'test_*.py'` outside the venv prints 0 files, so fixture-label or metric regressions would silently invalidate compiler comparisons | `dspy_spike/tests/test_spike.py` covers fixture validity against checker axes and metric wrapper behaviour without calling the LM | `find dspy_spike -name 'test_*.py' -not -path '*/.venv/*' \| wc -l` prints >= 1 and the suite passes offline |

## Prescriptive target architecture

### Security contract (apply to all spike runs)

- No DSPy at PFCT runtime: compiled artifacts are text; the spike never runs inside a target run.
- Local endpoint only by default; hosted escalation is an explicit operator choice recorded in run.json.

### Required migrations

None. Fixture schema changes are additive fields with the suite updated in the same change.

### SLOs

| Indicator | Target | Measurement |
|---|---|---|
| Baseline reproducibility | identical scores on unchanged fixtures | run.json comparison across attempts |
| Compiler preflight | setup failures surface in minutes | F16-1 preflight (spike lane 16) |

## Verification gates

```bash
ls dspy_spike/uv.lock 2>&1
find dspy_spike -name 'test_*.py' -not -path '*/.venv/*' | wc -l
python3 -c "import json; d=json.load(open('dspy_spike/results/run.json')); print({m: list(e) for m, e in d['modules'].items()})"
```

## Acceptance criteria

- [ ] F24-1 lockfile or exact pins committed.
- [ ] F24-2 offline spike tests exist and pass.
- [ ] Attempt 3 optimizer scores recorded in run.json (this lane re-reads them).

## Immediate execution order

1. F24-2 first: offline tests protect the measurement apparatus before more runs spend tokens.
2. F24-1 second: lockfile from the working venv, then re-verify the spike still imports clean.

## Deep capability research

### Method

Spike code was read against the DSPy documentation archived in docs/research (MIPROv2 and GEPA overviews) and attempt logs were mined for failure classification. Fixture gold labels derive from AGENTS.md severity floors and VERIFY.md review criteria, not from model opinion, which is what makes the comparison honest.

### Existing capability inventory

Present: signatures for severity and lane review, backtrack wrapper, checker-wired metrics, 24 severity + 8 review fixtures, runner exporting JSON and compiled prompts, measured baselines on held-out data. Absent: optimizer completions (attempt 3 in flight), lockfile (F24-1), tests (F24-2), REAME-level runbook inside the spike directory.

### SOTA capability research

Frontier practice is compile-per-model with held-out adoption decisions (archived DSPy docs). The spike implements that loop faithfully at small scale; its divergence from frontier practice is operational maturity (no lockfile, no tests, no preflight), which is exactly what F24-1/F24-2 and lane 16's F16-1 record.

### Gap analysis

Two gaps, both maturity rather than method: reproducibility (F24-1) and self-testing (F24-2). The method itself (compile against checker-wired metrics, adopt only on held-out wins) is complete and already produced the baseline evidence base.

**New capability:** A committed dependency lock for the spike environment, so compiled prompts are reproducible artifacts.
**capability:** spike.reproducible_compilation
**Link:** F24-1

**New capability:** Offline tests for fixtures and metric wrappers, so measurement drift fails fast without spending model calls.
**capability:** spike.measurement_tests
**Link:** F24-2

### Capability maturity assessment

Method mature (baselines measured, failures classified). Operations absent (no lock, no tests, no preflight). Maturity assessed from attempt logs and repository contents.

### Prioritized new capability backlog

| Priority | Capability | Effort | Evidence |
|---:|---|---|---|
| 1 | spike.measurement_tests | low | F24-2; offline, no LM calls needed |
| 2 | spike.reproducible_compilation | low | F24-1; uv lock from working venv |

### Capability gap summary

The spike proves compilation can be measured honestly here (baselines on held-out data, failures classified by cause) and has not yet proven compilation wins. Its two findings are about trusting future runs of itself.

### Recommended implementation sequence

F24-2 first (protects the metric), F24-1 second (pins the toolchain), then attempt 3 results are read into lane 20's pilot verdicts.

### Innovation analysis

Pain P-1 (success on weak evidence) at prompt level: TRIZ contradiction between prompt stability (parameter: consistency) and model turnover (parameter: adaptability) resolves by separation in time: compile per model generation, keep prose as the portable source. Every lens in `prompts/innovation.md` was run against this domain. The pool holds 42 candidates: 27 kept, 10 rejected with reasons, 5 assumptions with a test. Kano: held-out adoption criteria are must-be, compiled prompts are performance where measured, self-maintaining harnesses are delighters the spike does not yet claim.

| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |
|---|---|---|---|---|---|---|---|---|
| Preflight probe: three cases through each optimizer at tiny budget before a full run | P-4 | TRIZ Ideal Final Result (the failure costs nothing), inversion | F-KIT-13, `dspy_spike/run_spike.py` | must-be | kept | A 3-case compile at minimum budget exposes the same truncation and typing failures a full MIPROv2 run hits hours later. | Run the probe against attempt 1's 4096 max_tokens setting and confirm it reports the truncation that run_attempt1.log shows. | Probe cost grows with optimizer count, and a tiny budget may pass on cases that still fail at full scale. |
| Lockfile hash and dspy version written into run.json provenance | P-1 | TRIZ resources (uv.lock already exists) | F24-1, `dspy_spike/uv.lock` | must-be | kept | uv.lock stays committed and unchanged between lock edits, so its sha256 identifies the exact resolved dependency set of a run. | Hash dspy_spike/uv.lock twice, edit one pin, hash again, and assert the digest in run.json changes only after the edit. | A stale or hand-edited lock gives a confident hash for an environment that never ran, so provenance misleads. |
| Adoption gate: pfct_check refuses a compiled prompt in PROMPTS.md unless held-out delta exceeds measured variance | P-1 | TRIZ contradiction (separation on condition), Kano | F-KIT-13, `PROMPTS.md` | must-be | kept | pfct_check can tell a compiled-prompt claim from a prose one by reading the RUN-LOG header prompts line and a committed adoption record. | Add a fixture RUN-LOG claiming compiled(model) with no adoption.json and confirm the new gate fails, then passes with a record. | Gate false positives block legitimate runs, and a forged adoption.json satisfies a check that only tests for file presence. |
| Bootstrap confidence interval on held-out deltas, because an 8-case val set ties at its ceiling | P-1 | SIT multiplication (resample the val set) | F-KIT-13, `dspy_spike/results/heldout-eval.json` | must-be | kept | Per-case 0/1 hits are paired by case and exchangeable, so resampling cases gives an interval that honestly reflects n=12 review cases. | Replay heldout-eval.json through paired_bootstrap and confirm the review interval at 0.583 against 0.500 straddles zero. | A bootstrap on 12 cases is still wide and noisy, and a narrow interval could be read as more certainty than exists. |
| Grow the review val set from mined candidates, operator-confirmed | P-1 | lead users (hand-labelled cases are the workaround), morphological analysis | `dspy_spike/mine_cases.py`, `dspy_spike/results/mined-candidates.json` | performance | kept | The 21 mined candidates, once an operator confirms them, are labelled correctly enough to train and score without contaminating the held-out set. | Run mine_cases.py against reviews.yaml and confirm it yields review-kind candidates, where today none exist because added_checks never appears. | Operator labels may be inconsistent, and confirmed cases can leak into training if the split is not fixed first. |
| Metric labels derived from lanes.py floors so fixtures cannot drift from gates | P-1 | TRIZ resources (gate constants already imported) | `dspy_spike/pfct_dspy/metrics.py`, F24-2 | must-be | kept | The severity floor table in AGENTS.md can be encoded once as data so the oracle and the documented rules cannot diverge. | Edit one floor clause in AGENTS.md and confirm FixtureIntegrityTest fails because the clause text no longer matches the FLOORS entry. | Verbatim clause matching breaks on harmless prose rewording, and a wrong predicate would silently relabel every generated severity gold. |
| Per-model compiled prompt registry keyed by model id, prose as fallback | J-2 | Wardley (models commoditise, prompts are the custom layer), TRIZ evolution trends (one prompt to per-model prompts) | F-KIT-23, src-model-routing | performance | kept | A compiled prompt is valid only for the model family it was measured on, and family names parse reliably from model ids. | Call family on unsloth--Qwen3.6-35B-A3B-UD-MLX-4bit and assert it returns qwen3.6-35b-a3b, then resolve an unknown family to prose. | Quantisation token lists miss new naming schemes, so two builds may collide on one key or one model split across two. |
| Routing table measured: cheapest model tier meeting the held-out floor per role | J-2 | outcome-driven JTBD (minimise cost to reach a trusted verdict) | src-model-routing, F-KIT-23 | performance | kept | At least two models of different size are available locally, and held-out scores on the two spike roles differ measurably between tiers. | Run the prose program for the one measured model through routing.py and confirm routing.json reproduces exact 0.807 on severity, n=31. | Small held-out sets give wide intervals, so the cheapest passing tier may be a sampling accident and routing could degrade quality. |
| Cost per completed compiled prompt across all rollouts in run.json | J-2 | Blue Ocean ERRC (raise cost visibility) | src-harness-effect, `dspy_spike/results/run.json` | performance | kept | The LM client exposes token usage per call, so history snapshots around each compile give a trustworthy cost without proxy-side metering. | Wrap one baseline evaluation in TokenMeter and check its completion token total equals the sum of usage fields in lm.history. | Local endpoints may omit or misreport usage, and a thinking model's hidden tokens could undercount real compute spend. |
| Reasoning-token budget calibrator: probe measures thinking length and sets max_tokens | P-4 | analogy (TCP slow start), inversion (pre-mortem: truncation again) | src-unhobbling, `dspy_spike/results/run_attempt1.log` | must-be | kept | Observed peak completion tokens from three probe cases predict the thinking length of full-run cases within a 1.5 times margin. | Run the probe on the Qwen3.6 model, set max_tokens to the rounded budget, and confirm no truncated response in a 20-case evaluation. | Heavy-tailed reasoning lengths can exceed the margin on rare cases, and a generous budget raises spend on every call. |
| Cross-family judge for rubric-graded prompt quality, with position-swap | P-1 | technology push (cheap local judges), Kano | src-judge-bias, src-eval-framework | performance | kept | A judge from a different model family exists locally or on an endpoint, and its preference order is stable under presentation swap. | Feed compare() identical outputs in both orders and assert it returns tie, then feed a clear defect miss and assert the better output wins. | Judge bias is only reduced, not removed, and an operator with one local model cannot satisfy the cross-family check at all. |
| Compile more roles: source credibility classifier and candidate-evidence checker | J-2 | non-consumption (roles never compiled), morphological analysis (role by optimizer by model) | F-KIT-13, `pfct_gates/lanes.py` | performance | kept | Source kind and evidence support are closed label sets with deterministic gold, so a compiler can learn them from a few dozen examples. | Sample 30 entries from docs/research/sources.yaml, confirm kinds by hand, and score a prose SourceKindSignature baseline for exact accuracy. | The registry's own kind field is not independent gold, and prose may already be near ceiling, leaving no room for a compiler gain. |
| GEPA feedback strings built from real gate failure messages | P-1 | analogy (compiler diagnostics as training signal), TRIZ resources | src-dspy-gepa, src-gepa-compare | delighter | kept | The gate failure text from check_lane differs by defect kind, so quoting it gives the reflection model signal that hand-written strings lack. | Run gate_observation over the 12 distinct excerpt kinds and count how many produce a non-empty checker message versus the judgement-only note. | Most defects fire no pattern gate, so feedback often falls back to the generic note, and quoting the checker could teach pattern dodging. |
| Nightly recompilation on kit change, delivered as a diff the operator accepts | J-2 | autopilot, working backwards (FAQ: who reviews the new prompt?) | src-gepa-compare, F-KIT-28 | delighter | kept | The inputs that decide prompt validity (PROMPTS.md, severity floors, fixture version, model family, lock digest) can all be hashed deterministically. | Edit one line of PROMPTS.md and confirm recompile.py check exits 1 naming that input, then exits 0 on an unchanged tree. | A six-hour compile run is expensive, and a proposal diff could be accepted without reading, which reintroduces auto-merge by habit. |
| Compiled artifact header carries a hash of its source prose brief; stale on mismatch | P-2 | SIT attribute dependency (validity depends on the brief), inversion | F-KIT-25, `PROMPTS.md` | must-be | kept | A compiled prompt's validity depends on the exact prose brief it was compiled from, which can be hashed and stored in its header. | Change one word in the severity brief in PROMPTS.md and confirm the compiled header's stored hash no longer matches and the gate flags it stale. | Hashing whole-file bytes flags irrelevant edits as stale and trains operators to ignore or bypass the warning. |
| Prose-wins ledger: when baseline ties or beats a compiler, delete the compiled variant | P-3 | SIT subtraction, Blue Ocean ERRC (eliminate unproven scaffolding) | F-KIT-28, F-KIT-13 | performance | kept | Tied or lower held-out scores mean the compiled variant adds only cost, so deleting it loses nothing the operator would want. | Feed ledger.decide the expanded-run review numbers (1856 versus 759 characters, 0.614 against 0.664) and confirm it returns delete. | An 8-case val set may hide a real gain, so deleting on a tie could discard a variant that a larger set would favour. |
| Offline replay of recorded LM responses so adapter parsing is tested in seconds | P-4 | 10x question (a run in seconds not hours) | F24-2, `dspy_spike/tests/test_spike.py` | must-be | kept | Recorded request and response pairs reproduce DSPy adapter behaviour exactly, including truncated and bare-score outputs, without a live model. | Record one truncated response with finish_reason length, replay it through ReviewModule, and assert the adapter raises its parse error in under a second. | Recordings go stale when DSPy changes prompt formatting, and a replay hit may hide drift that a live model would reveal. |
| One verify command: baseline, preflight, held-out eval, report | J-2 | SIT task unification | `dspy_spike/run_spike.py`, `dspy_spike/eval_heldout.py` | performance | kept | Each existing stage can run from one entry point with shared arguments and still stop at the first failure with a readable reason. | Run verify_spike.py with the offline stage only and confirm it exits 0 on a clean tree and nonzero when one unit test is broken. | Refactoring a 150-line main into run(args) can change behaviour, and a long single command hides which stage consumed the hours. |
| Few-shot bank drawn from PFCT's own past lane failures | P-3 | lead users (maintainers already paste failures into briefs), analogy (bug-trained linters) | `dspy_spike/results/mined-candidates.json`, F-KIT-22 | delighter | kept | Past review findings in reviews.yaml describe real defects precisely enough to serve as demonstrations that improve a reviewer beyond templated cases. | Build a 4-case bank from confirmed cases and compare held-out review accuracy with and without it against the 0.583 prose baseline. | Demonstrations drawn from failures that were then fixed may not generalise, and a few-shot bank lengthens every review prompt. |
| Contamination guard: near-duplicate train and val cases fail the fixture test | P-1 | inversion (pre-mortem: val leaks into train) | F24-2, `dspy_spike/pfct_dspy/fixtures.py` | must-be | kept | Identical lane text and constants cannot appear in both splits, which holds only if keys and titles are checked for overlap. | Run the contamination check on the current fixtures and confirm it flags the 5 of 40 validation cases that share an axes key with training. | A shingle similarity threshold set too tight rejects valid distinct cases and too loose lets paraphrased leaks pass. |
| Seed, temperature and endpoint validated by schema before a run is accepted | P-1 | Kano | `dspy_spike/results/run.json`, F-KIT-23 | must-be | kept | Seed, both temperatures, max_tokens and the endpoint can be captured in a frozen config object before any LM call is made. | Pass a base_url without a scheme and a temperature of 3.0 and confirm validate lists both violations in one ConfigError. | Over-strict validation rejects legitimate local endpoints such as unix sockets or bare host names, blocking a run that would have worked. |
| Compile provenance linked to the RUN-LOG model record of each target run | P-4 | business model patterns (local-first with metered hosted escalation) | F-KIT-23, `AGENTS.md` | performance | kept | The RUN-LOG model line and the spike family key can be matched, so a run's compiled prompt is traceable to the model that ran it. | Resolve the registry for a RUN-LOG header naming muse-ember-1 and confirm it returns prose when no family entry matches. | Free-text model names in RUN-LOG vary by hand, so matching can silently pick the wrong family or fall back to prose unnoticed. |
| Failure taxonomy auto-assigned in run.json: dependency, type, truncation | P-4 | morphological analysis, working backwards | `dspy_spike/results/run.json`, `dspy_spike/results/run_attempt1.log` | performance | kept | Error text and exception classes fall into a few stable categories that rules can separate without a model call. | Feed classify_failure the three real attempt failures (truncation, missing optuna import, metric typing error) and confirm each maps to its own class. | Keyword rules misfile new error wording as other, and an over-confident label could send the operator after the wrong cause. |
| Prompt-size metric: reject compiled prompts that grow context with no held-out gain | P-4 | TRIZ contradiction (accuracy against context cost), 10x question | src-harness-effect, F-KIT-28 | performance | kept | Compiled instruction length is a usable proxy for context cost, and a 1.5 times growth threshold separates real bloat from useful detail. | Run ledger.decide on severity (1186 against 1186 characters, equal scores) and review (759 against 1856) and confirm the growth rule fires only on review. | Character counts ignore tokenisation and demonstrations, and the 1.5 and 0.05 thresholds are guesses that may reject a genuinely useful long prompt. |
| Shadow run: compiled reviewer beside prose reviewer on a real lane, findings diffed | P-1 | working backwards, SIT multiplication | `VERIFY.md`, F-KIT-13 | delighter | kept | The reviewer output on a real 290-line lane is comparable enough between prose and compiled modules to diff by an operator in minutes. | Run shadow.py on docs/pfct/24-dspy-spike.md against its real lanes output and check both reviews return a verdict and a named weakest point. | Capping excerpts at 6000 characters can cut the defect out, and one lane's diff says little about reviewer quality overall. |
| Rotating held-out set refreshed from new PFCT runs against overfitting | P-1 | TRIZ evolution trends (static to dynamic), Wardley | `dspy_spike/mine_cases.py`, F-KIT-13 | performance | kept | New held-out cases from later PFCT runs are fresh enough that the compiler cannot have trained on them, and arrive at a useful rate. | Mine confirmed cases from the current reviews.yaml, assign them by cohort date, and confirm none appear in the training fixtures. | Cohort sizes may stay tiny so each rotation has a wider interval than the fixed set, and rotating the set complicates comparison between runs. |
| Metamorphic tests: paraphrased fixtures must keep their verdict | P-1 | analogy (metamorphic testing), 10x question | src-eval-framework, F24-2 | delighter | kept | The verdict on a fixture is a function of its defect, not of surface wording, so rewording leaves the gold label unchanged. | Apply swap_surface and reword_title to all 40 severity validation cases and count verdict changes in the oracle, which must be zero. | Review paraphrases may alter the defect itself, so a flip could reflect a broken transform rather than a brittle model. |
| Compile and ship a sub-1B local model for reviewer duty | J-2 | technology push | - | - | rejected because 32 labelled fixtures cannot train or validate a model that small and the held-out set is already near ceiling | - | - | - |
| DSPy inside PFCT target runs | J-3 | autopilot | - | - | rejected because the lane security contract forbids DSPy at runtime and it would add a dependency to every target repository | - | - | - |
| Hosted frontier model as default compiler | J-2 | business model patterns | - | - | rejected because local-first is the stated default and spend plus data egress need an explicit operator choice | - | - | - |
| Joint optimisation of all 19 prompt briefs | J-2 | 10x question | - | - | rejected because most briefs have no checker-wired metric, so the search would optimise noise | - | - | - |
| LLM judge as the only review-quality metric | P-1 | technology push | - | - | rejected because the judge-bias literature in src-judge-bias shows position and self-preference effects that a deterministic checker metric avoids | - | - | - |
| Auto-merge compiled prompts when held-out wins | P-1 | autopilot | - | - | rejected because eight-case val sets are too small to trust without an operator reading the diff | - | - | - |
| Temperature as an optimiser search dimension | J-2 | morphological analysis | - | - | rejected because temperature is a recorded constant for reproducibility and no measurement shows a gain | - | - | - |
| Embedding similarity replaces exact metrics | P-1 | analogy (retrieval evaluation) | - | - | rejected because checker-wired metrics are deterministic and free while embeddings add noise and a model dependency | - | - | - |
| Prompt-evolution dashboard for the spike | J-1 | non-consumption | - | - | rejected because one operator reads run.json directly and no source shows another consumer | - | - | - |
| Sell compiled prompt packs per model | J-2 | business model patterns | - | - | rejected because PFCT ships as a repository and no source shows buyers for prompts | - | - | - |
| Compiled severity prompt transfers across model generations | P-1 | TRIZ contradiction, Wardley | - | - | assumption: test by recompiling on a second local model and measure the held-out delta against the first | - | - | - |
| GEPA review tie comes from the 8-case val ceiling, not the method | P-1 | inversion | - | - | assumption: experiment with an expanded 24-case val set and measure whether GEPA separates from baseline | - | - | - |
| Mined candidate labels are clean against the AGENTS.md floors | P-1 | lead users | - | - | assumption: probe 20 mined cases by hand against the floors and measure the disagreement rate | - | - | - |
| A compiled small model matches a larger model on prose | J-2 | 10x question, technology push | - | - | assumption: measure held-out scores of the smaller compiled model against the larger prose baseline | - | - | - |
| Verdicts survive paraphrase of the fixture text | P-1 | analogy (field testing) | - | - | assumption: test ten paraphrases per fixture and measure the verdict flip rate | - | - | - |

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

This domain is the AI-native machinery itself: signatures are the intelligence contract, metrics are the guardrail, and the runner's token spend is the cost the harness design must justify per completed compiled prompt. Deterministic-by-design parts (fixture validation, metric wrappers) stay code; model calls are reserved for proposals and evaluations whose outputs the metrics can score.

| Component | Intelligence embedded | User value | Token and context strategy | Guardrail and evaluation | Verdict |
|---|---|---|---|---|---|
| signatures.py | Compiled severity/review prompts (pending optimizer results) | J-2 (trustworthy verdicts) | Per-model compilation; local endpoint default; budgets from measured baselines | Held-out adoption rule; prose fallback | pilot |
| metrics.py | Deterministic scoring, no model | J-2 | Zero tokens; checker constants reused | Fixture validity tests (F24-2) | embed (already) |
| run_spike.py | Optimizer proposal calls | J-2 | Rollout budgets in run.json provenance; truncation tracked separately | Preflight probe (F16-1) | pilot |

## File-by-file analysis

files_in_scope: 6

| Path | Component | Disposition | Evidence |
|---|---:|---|---|
| dspy_spike/pfct_dspy/__init__.py | runner | no change | read in census; no defect pattern matched |
| dspy_spike/pfct_dspy/fixtures.py | metrics and fixtures | no change | read in census; no defect pattern matched |
| dspy_spike/pfct_dspy/metrics.py | metrics and fixtures | no change | read in census; no defect pattern matched |
| dspy_spike/pfct_dspy/signatures.py | signatures and modules | no change | read in census; no defect pattern matched |
| dspy_spike/pyproject.toml | runner | correct | floating dspy[optuna] dependency, no lockfile (F24-1) |
| dspy_spike/run_spike.py | runner | correct | no preflight probe and no test coverage for the spike (F24-1/F24-2) |

## Deepening pass

F24-1 and F24-2 were confirmed by direct filesystem checks (no lockfile, no test files outside the venv). Attempt-log failure classification was deepened by separating adapter truncation (attempt 1), missing dependency (attempt 2), and metric typing (attempt 2) instead of treating optimizer failure as one event. One randomly drawn fixture label was re-derived from the AGENTS.md floors and matched.

## Audit status

Static review plus attempt-log evidence and live baseline scores from run.json. No spike code was modified in this lane; optimizer attempt 3 was still running at writing.

## Self-review

- Re-read: the whole lane and both attempt logs, because the first draft reported optimizer failure as one cause and the logs show three distinct ones across two attempts
- Changed: split the failure history by attempt and cause, and demoted the leading quality row to unproven until compiled deltas exist
- Residual: attempt 3 results were incomplete at writing, so every compiled-vs-prose claim in this lane rests on baselines plus setup fixes, not on a completed optimizer run
