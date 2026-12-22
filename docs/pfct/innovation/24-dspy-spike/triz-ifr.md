# TRIZ: Ideal Final Result: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

The ideal states the job as done with no added system, time or cost, then works back to what can be built from resources already present. For the spike the job is: learn whether a compiled prompt beats prose, without spending hours to discover a setup fault.

## Process

I read the lane's failure history, `preflight` in `run_spike.py`, the attempt logs' warning lines and `results/run.json`. I wrote the ideal, listed today's state and an intermediate step, and checked which part of the pool's preflight candidate already exists in code.

## Analysis

Ideal: a broken run fails before it starts, costs nothing, and names its cause. Better still, no configuration that can fail this way is accepted at all.

Today: `preflight` checks the optuna import, the GEPA feedback type, and one short LM call asking for "ok". That catches the two attempt 2 faults by construction (missing optuna, and the feedback type flag). It cannot catch the attempt 1 fault: a one word reply needs few thinking tokens, so a 1,536 cap that truncates real review cases would still pass. Nor does it exercise the adapter that parsed GEPA's bare scores badly in attempt 3.

Intermediate, the pool's candidate: three real cases through each optimiser at minimum budget. Real inputs make the model think at realistic length and drive the adapter's parse path and the metric's return type. The price is minutes of local inference, against compile times of 3,433 seconds (severity) and 1,040 seconds (review) in attempt 3 and about six hours for the expanded run.

Closer to the ideal would be a check that needs no model at all, which is where recorded response replay (10x lens) fits: the adapter faults are deterministic once the response text is known.

## Options considered

- Leave the one call probe as is. Dropped: it cannot see truncation.
- Three case probe per optimiser (kept).
- Raise the token cap high enough that truncation cannot happen. Dropped as the answer: it hides the cost and a warning still appeared at 4,096 in `heldout-eval.log`.
- Static config validation only. Covers bad values, not model behaviour.
- Checkpoint and resume so a late failure loses little. Not in the pool.

## Considerations

A three case probe can pass while case 40 fails, because thinking length varies. MIPROv2 has a minimum work size, so "tiny budget" may still take many calls. The probe must use the same `max_tokens`, model and adapter as the full run, or it certifies a different pipeline. Its effect has not been measured.

## Outcomes

| Candidate | Verdict |
|---|---|
| Preflight probe: three cases through each optimizer at tiny budget before a full run | kept |

The ideal of a free failure points straight at moving the failure earlier. The probe is the nearest step that reuses parts already present: the fixtures, the metric and the runner. The other options lost because they either miss truncation or pay for safety on every call.

## Discussion

This lens showed that the existing preflight is a partial answer, which the lane text (written before it was added) does not say. It is weak at ranking: many things fail for free on paper. Not in the pool: per case checkpointing of the compile and evaluation loops, so that a run that dies at hour five keeps its results. `run_spike.py` writes `run.json` only at the end, so today a crash in the backtrack demo's surroundings or a session loss discards everything already scored.

## Diagram

```mermaid
flowchart LR
  T["today: import checks plus one 'ok' call"] --> I["intermediate: 3 real cases per optimiser, same cap and adapter"]
  I --> R["replay recorded responses offline"]
  R --> D["ideal: a failing config cannot start, at no cost"]
  T -.misses.-> X["1536 cap truncation"]
  I -.catches.-> X
```
