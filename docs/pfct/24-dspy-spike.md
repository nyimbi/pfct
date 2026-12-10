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

Pain P-1 (success on weak evidence) at prompt level: TRIZ contradiction between prompt stability (parameter: consistency) and model turnover (parameter: adaptability) resolves by separation in time: compile per model generation, keep prose as the portable source. Kano: held-out adoption criteria are must-be, compiled prompts are performance where measured, self-improving harnesses would be excitement the spike explicitly does not claim yet.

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
