# TRIZ: trends of evolution: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Each function is placed on the trends systems tend to follow (rigid to adaptive, one to many, open loop to closed loop, static to dynamic), and the next stage becomes a candidate. I apply it to four functions of the spike: the prompt, the held-out set, the adoption decision and recompilation.

## Process

I read `signatures.py`, `fixtures.py`, `mine_cases.py`, the README's attempts and adoption sections, and `results/mined-candidates.json`. For each function I named the current stage from the code, then the next one. A stage counts as next only if something in the files shows the current stage straining.

## Analysis

Prompt: today one prose instruction per module (`SEVERITY_BASELINE`, `REVIEW_BASELINE`) plus whatever compiled file was last written. The next stage on "one to many" is a registry keyed by model family with prose as the fold back. The programs under `results/programs/` carry no model key in their filenames, and the expanded run overwrote the attempt 3 files in place, so today the many collapse into "latest".

Held-out set: fixed, generated once with seed 20261212. The generated severity cases served as fresh data against attempt 3, then the expanded run trained on two thirds of them. A static set is spent the first time a compiler learns from its siblings. The next stage is a set that gains new cohorts from later PFCT runs, so there is always data that predates no compile.

Adoption: manual reading of JSON, open loop. Next: a gate that reads an adoption record (see contradiction lens).

Recompilation: manual, on the triggers the README lists (model family change, rubric change, three clustered errors). Next: triggered by input hashes (see autopilot).

The whole market framing does not apply well here; I have no comparison product for this component, so I claim no stage as unique.

## Options considered

- One universal compiled prompt. Dropped: compiled text is measured on one model.
- Registry per family (kept).
- Registry per exact model build including quantisation. Dropped as default: too many keys, each needing its own held-out run.
- Keep the fixed set and add more generated cases. Weaker than rotation: the same generator makes near siblings.
- Rotating cohorts from real runs (kept).

## Considerations

Mining currently yields 21 severity candidates and no review candidates, all from this repository's own findings, so rotation for review has no supply yet. Cohorts would be small and comparisons across rotations would mix set difficulty with prompt change. A family parser over ids like `UD-MLX-4bit` is fragile.

## Outcomes

| Candidate | Verdict |
|---|---|
| Per-model compiled prompt registry keyed by model id, prose as fallback | kept |
| Rotating held-out set refreshed from new PFCT runs against overfitting | kept |

The one to many step gave the registry and the static to dynamic step gave rotation. Both answer problems visible in the results directory: overwritten artifacts and a held-out set that was fresh only once. Both are kept as performance items, and neither has code yet.

## Discussion

The lens is useful for spotting that the held-out set ages, which is the main threat to every number in this lane. It says little about when a next stage is premature: with one model measured, a registry has one entry. Not in the pool: keeping each compile's program under a run id instead of overwriting, which is a smaller step than a registry and should come first.

## Diagram

```mermaid
flowchart LR
  subgraph prompt
    A["one prose prompt plus latest compiled file"] --> B["next: registry per model family, prose fallback"]
  end
  subgraph heldout["held-out set"]
    C["fixed seed 20261212 set"] --> D["next: rotating cohorts from new runs"]
  end
  subgraph adoption
    E["operator reads JSON"] --> F["next: gate reads adoption record"]
  end
```
