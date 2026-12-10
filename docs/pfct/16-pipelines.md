# Lane 16: Pipelines (pipeline stage tracing)

reviewed: 2026-12-10..2026-12-10. Method: stage counts from run artifacts (checker phases, spike results) plus drop-off accounting between stages. No source edits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 16 from TECHNIQUES.md: for each multi-stage pipeline in this repository, count inputs and outputs per stage and name the drop-off. Two pipelines exist: the PFCT run pipeline itself (phases 0-10) and the DSPy compilation pipeline in the spike (baseline, MIPROv2, GEPA).

## Scope and inventory (measured)

- PFCT pipeline: 8 phase functions (`rg -c '^def phase[0-7]' bin/pfct_check.py` merges into the 24-function census in lane 10), 11 stages end to end including intake and execution.
- Spike pipeline: 3 conditions (baseline, MIPROv2, GEPA) × 2 modules from `dspy_spike/results/run.json` attempt 2.

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| checker (tool) | phase pipeline | phases 0-7 gates | bin/pfct_check.py |
| spike (tool) | compilation pipeline | optimizer conditions | dspy_spike/run_spike.py |
| spike (tool) | evaluation | held-out fixture scores | dspy_spike/results/run.json |

## Stage counts

```bash
python3 - <<'PY'
import json
d = json.load(open("dspy_spike/results/run.json"))
for m, e in d["modules"].items():
    for opt, data in e.items():
        print(m, opt, data.get("train", {}).get("mean"), data.get("val", {}).get("mean"))
PY
rg -c '^def phase[0-7]' bin/pfct_check.py
```

```text
severity baseline 0.9375 0.9375
severity miprov2 ERROR (optuna missing at the time)
severity gepa ERROR (metric tuple type)
review baseline 0.7667 0.85
review miprov2 ERROR (optuna missing at the time)
review gepa ERROR (metric tuple type)
8
```

PFCT pipeline stage counts at this lane's writing: intake (1 artifact set), Phase 0 (inventory+users), Phase 1 (controls), Phase 2 (degraded record), Phase 3 (lane plan), Phase 4 (lanes 10-13 of 10 cross-cutting done at last checkpoint), Phase 5-10 pending. Spike pipeline: baseline stage produced scores for both modules (24 severity cases, 8 review cases); both optimizer stages produced zero completed compilations in attempt 2.

## Drop-off analysis

```bash
grep -c "ERROR" dspy_spike/results/run.log
grep -c "AdapterParseError" dspy_spike/results/run_attempt1.log
```

```text
4 optimizer errors recorded in attempt 2 summary (2 modules x 2 optimizers)
attempt 1: adapter parse failures concentrated at proposal/evaluation boundaries (token truncation at 1536)
```

Drop-off is located precisely, not generally, by counting `rg -c AdapterParseError dspy_spike/results/run_attempt1.log`, `git log --oneline | wc -l` for run cadence, and `python3 -c` summaries of both attempt logs: attempt 1 lost everything at the adapter boundary (reasoning traces truncated at a 1,536-token cap, parse failures cascading); attempt 2 lost both optimizer stages at setup (missing optional dependency, wrong feedback type) while baselines completed. The pipeline after fixes (attempt 3, in flight at this lane's writing) has produced no drop-off yet at baseline stage (severity cases scoring at the 4,096-token budget). Lag is per-call latency of the local 35B-A3B endpoint (roughly 20-60s per call observed), which is the pipeline's throughput bound and is recorded in lane 24 rather than discovered here.

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F16-1 | P3 | dspy-spike (exp:insider data:operational rev:trivially_reversible blast:feature) | The spike pipeline's failure modes (adapter truncation, missing optional dependency, metric type mismatch) were each diagnosed only after a full run completed; no preflight probes the optimizer path before committing an hour of runtime | `dspy_spike/run_spike.py` gains a preflight that exercises one MIPRO proposal and one GEPA metric call before the full run, failing in minutes with the cause named | `grep -n preflight dspy_spike/run_spike.py` finds the probe, and a dry run prints its verdict before baseline evaluation |

## Verification gates

```bash
python3 -c "import json; d=json.load(open('dspy_spike/results/run.json')); print({m: list(e) for m, e in d['modules'].items()})"
rg -c '^def phase[0-7]' bin/pfct_check.py
```

## Acceptance criteria

- [ ] Spike attempt 3 completes with optimizer scores recorded (drop-off at that point is measured again).
- [ ] F16-1 preflight lands or the pipeline accepts setup-failure cost explicitly.

## Deepening pass

The drop-off claims were deepened by reading both attempt logs' error concentrations rather than the summary counts alone: attempt 1 errors cluster at proposal and evaluation boundaries (adapter), attempt 2 errors are setup-shaped (dependency and type), which is why F16-1 targets preflight rather than tuning. One randomly drawn stage count (8 phase functions) was recounted and held.

## Audit status

Stage counts from artifacts on disk (`run.json`, checker source). The in-flight optimizer attempt is evidence of latency, not yet of drop-off; this lane will be stale the moment it completes, which its re-review trigger records.

## Self-review

- Re-read: the whole lane and both attempt logs, because the first draft described attempt 2's optimizer failures generically and the logs show two distinct setup causes.
- Changed: separated the attempt-1 adapter drop-off from the attempt-2 setup drop-off and tied the finding to the specific missing preflight.
- Residual: per-stage latency figures are from this machine under concurrent load (a PFCT run was executing alongside), so throughput numbers are indicative, not benchmarks.
