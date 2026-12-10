# 91 Workstreams

## W-01 Gate engine hardening

Owns F20-1, F20-2, F17-1, F10-1/F10-2 decisions, F11-1. Consumers: every lane gate.


Entry criteria: `plans --strict` green and the intake fingerprint unchanged. Exit criteria: recheck refuses non-allowlist commands in a test fixture, done items without an `exit=` token fail the execution gate in tests, and the findings load in `check_execution` executes once per invocation regardless of done-item count. Risks: the allowlist must cover every `verify_cmd` shape the kit's own fixtures use, enumerated from `tests/test_pfct_check.py` before the refusal ships, or legitimate verification breaks. The monolith decision (P-003) is owned here but executed last in this workstream, after P-001 and P-002, for the sequencing reason recorded in `90-architecture.md`.

## W-02 Protocol and templates

Owns F21-1, F21-2, F22-1, F22-2, F18-1. Consumers: agent runs.


Entry criteria: bundle tests green on a clean tree. Exit criteria: the RUN-LOG template carries `model:`, `routing:`, `prompts:`, and `tokens:` lines in its visible skeleton; a tokens line is defined in `AGENTS.md` AI-native execution; every `schemas/*.yaml` file loads under a test; and `RUNBOOK.md` records both a skill-activation check per harness upgrade and the `llocal-ci` invocation point. Consumers are agent runs in arbitrary target repositories, so every change here is validated by running the kit's own gates against this repository after the edit, never by prose inspection alone. The schema-smoke item is the largest in this workstream (28 files); if any example fails to parse, the item stops and the example is corrected in the same commit with the failure recorded in the item's history.

## W-03 Evidence lifecycle

Owns F23-1, F23-2, F13-1 (recorded acceptance), F19-1 (trigger record). Consumers: research reuse.


Entry criteria: the research gate passes 964 checks on a clean tree. Exit criteria: `docs/research/README.md` records a corpus retention budget beside the measured raw total (6,648 KB by `du -sk` at this run's census), `sources.yaml` carries stale flags computed from fetch dates, and `RUNBOOK.md` states both the archive verification cadence and the inventory-only rendered-review trigger. No archived byte moves in this workstream: retention is a budget and a flag convention, freshness is a marking rule, and both are reversible by editing the registry copy under `docs/research/`, which the research gate then re-verifies. The rendered-review trigger is the only item here whose completion is a recorded decision rather than a code path, because no web surface exists to verify against.

## W-04 Spike maturity

Owns F24-1, F24-2, F15-1 (same lockfile), F16-1, F12-1. Consumers: compiled-prompt adoption in lane 20/21.


Entry criteria: attempt baselines recorded in `dspy_spike/results/run.json` (severity 0.9375 held-out, review 0.85 held-out). Exit criteria: spike dependencies exact-pinned or locked, offline tests cover fixture validity against checker axes and the metric wrappers with zero LM calls, and the runner's preflight probe exercises one proposal and one metric call before any baseline evaluation starts. This workstream gates compiled-prompt adoption: lanes 20 and 21 keep `pilot` verdicts until a completed optimizer run records held-out deltas in `run.json`. The loud-fallback item for `ScoreWithFeedback` lives here because the silent path is inside `metrics.py` and its fix is a recorded warning at the import site, not a behaviour change.
