# DSPy spike: compiled prompts for PFCT adjudication modules

Offline prompt compilation for the two repeated judgment surfaces in PFCT —
severity adjudication and lane review — measured against the prose baselines
that ship in `pfct_dspy/signatures.py`. Nothing here runs at PFCT runtime:
compiled artifacts are plain text (`results/compiled_prompts.md`) that a run
may consume when its header records an adopted module (see `AGENTS.md`,
"Compiled prompts per model family").

## Modules and fixtures

| Module | Input | Output | Fixtures | Gold source |
|---|---|---|---|---|
| SeverityModule | finding title + 4 axes + evidence strength | P0–P3 + deciding floor | `fixtures.severity_cases()`: 24 hand cases + 96 oracle-generated floor combinations (120 total; train 80 / val 40, generated cases never seen by attempt-3 compilation) | AGENTS.md severity floors implemented as `severity_oracle` |
| ReviewModule | lane excerpt + gate output | verdict + weakest point + fix | `fixtures.review_cases()`: 8 hand cases + 24 mutated-defect cases (train 18 / val 14) | VERIFY.md substance rule; labels derive from the injected defect |

Metrics (`pfct_dspy/metrics.py`) import the checker's closed sets
(`FINDING_AXES`, `WEAK`) so fixtures cannot drift from gates. Offline tests
(`tests/test_spike.py`, zero LM calls) pin fixture validity and metric wrappers.

## Attempts

- **Attempt 2** (2026-12-10): baselines measured (severity val 0.9375, review
  val 0.850 on the old tiny splits); both optimizers errored on setup causes.
- **Attempt 3** (2026-12-10, `results/run.json`): MIPROv2 severity val 1.000
  (n=8), review val 0.850 (tied), GEPA proposed no candidate (reflection
  adapter parse failures — LM returned bare scores). Superseded as evidence
  by the held-out evaluation below; kept as the compiled artifact under test.
- **Held-out evaluation (P0, `eval_heldout.py`)**: the attempt-3 MIPROv2
  programs evaluated against prose baselines on the *generated* cases only —
  cases created after compilation, so untouched by training or validation.
  Output: `results/heldout-eval.json`. **Result (2026-12-13): attempt-3
  artifacts do not generalise — severity exact 0.742 vs prose 0.807 (n=31,
  1 adapter error), review exact 0.500 vs 0.583 (n=12). No adoption.**
  Both over-call severity on floor-only P3 combinations. The expanded-train
  recompilation ran 2026-12-13 (about 6 hours on the local model;
  `results/run-expanded.json`): severity baseline train 0.887 / val 0.850 and
  MIPROv2 train 0.887 / val 0.850 (float metric, tied); review baseline train
  0.722 / val 0.664 vs MIPROv2 train 0.794 / val 0.614 (compiled overfits
  train, loses val). Same held-out test on the untouched generated cases:
  severity exact 0.807 vs prose 0.807, mean 0.855 both (n=31, 1 adapter
  error) — a tie, not a win; review exact 0.500 vs 0.583 (n=12). **No
  adoption for either module on this model family:** the adoption rule
  requires an exact-accuracy win, and expanded training closed the severity
  gap to a tie without crossing it. Prose remains the default; revisit on a
  model-family change, a larger/different fixture set, or a clustered
  failure. GEPA is dropped from the default path: on attempt 3 its
  reflection proposer returned bare scores the JSON adapter cannot parse on
  every iteration with this endpoint; revisit only with a fixed adapter.

## Adoption rule

A module is adopted for a model family only when: held-out exact accuracy
exceeds the prose baseline on cases the compiler never saw, no severity/verdict
class collapses, and cost per case stays within the run's routing budget.
Adoption is recorded in the artifact header and the run's `prompts:` line;
the AGENTS.md floors/rubric remain normative on any conflict. Recompile on
model-family change, floor/rubric change, or a clustered failure (≥3 same-class
errors in one run, mined per below).

## Mining new cases

`mine_cases.py` extracts candidate severity cases (axes + recorded severity)
and review defects (`added_checks` from review rounds) from a target repo's
run artifacts into a labelling queue. Mined cases enter fixtures only after a
human confirms the gold label — the model's own past output is never its own
training gold.

## Run

```bash
cd dspy_spike
uv sync            # creates .venv from pyproject.toml + uv.lock (pinned DSPy)
.venv/bin/python -m unittest discover -s tests          # offline, no LM
.venv/bin/python run_spike.py --optimizers miprov2 --out results/run-expanded.json
.venv/bin/python eval_heldout.py --workers 4            # adoption test on generated cases
```

`run_spike.py` preflights imports and one bounded LM call before any baseline
spends tokens (`--skip-preflight` for fixture-only runs).
