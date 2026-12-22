# Wardley mapping: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Start at the user need (a trustworthy verdict from a local agent), list the components that serve it, and place each on evolution from genesis through custom and product to commodity. Visibility is the vertical axis. Positions are my judgment from how the code treats each part; no market data was gathered.

## Process

I read `signatures.py`, `metrics.py`, `fixtures.py`, `run_spike.py`, `pyproject.toml` and the README. I placed six components and asked where commoditisation creates an opening and where investment would be defensible. Placement follows one question: would another team have to build this, or could they take it off the shelf.

## Analysis

Chain: verdict quality depends on the prompt, the prompt on the optimiser and the model, and adoption on the metric and held-out fixtures.

Model weights: near commodity. A 35B model runs locally behind an OpenAI compatible endpoint and can be swapped by an environment variable.
Optimiser (DSPy 3.5.0 MIPROv2): product, pinned in `pyproject.toml`. Nothing to build.
Evaluation harness plumbing: product.
Metrics tied to checker axes: custom. They only make sense for PFCT.
Held-out fixtures: between genesis and custom. No one else has labelled PFCT reviews, and they are the part that limits every conclusion.
Compiled prompts: custom, and perishable, since each is valid for one model.

Two readings follow. Build on the commodity: swapping models costs nothing, so store prompts per family and expect churn. Invest in genesis: the fixtures are the only lasting asset, so refresh them rather than hoard compiled text. The expanded run supports this order: months of model progress could replace the prompt, but the missing clean held-out data would remain missing.

## Options considered

- Treat compiled prompts as the moat. Dropped: they expire with the model, and the severity one is currently the prose itself.
- Build a custom optimiser. Dropped: DSPy already provides it.
- Registry plus prose fallback (kept).
- Invest in fixtures (kept as rotation).
- Assume compiled text transfers (left as assumption).

## Considerations

Placement changes as tools mature; DSPy APIs moved already (`signatures.py` notes `dspy.Assert` was removed). "Moat" is a strong word for fixtures that a competitor could generate with a similar oracle. The judgment that fixtures limit conclusions is grounded in the overlap counts, not in the map.

## Outcomes

| Candidate | Verdict |
|---|---|
| Per-model compiled prompt registry keyed by model id, prose as fallback | kept |
| Rotating held-out set refreshed from new PFCT runs against overfitting | kept |
| Compiled severity prompt transfers across model generations | assumption: test by recompiling on a second local model and measure the held-out delta against the first |

The commodity model layer gave the registry, the genesis fixture layer gave rotation, and the question of whether custom prompts survive a commodity swap stays an assumption until a second model is run. Both kept rows are also credited to the trends lens, so the two maps agree.

## Discussion

The map's clearest output is where not to spend: optimiser and plumbing. It is weak on timing and on anything about correctness. Not in the pool: versioning the fixture set itself (a fixture version written into `run.json`), without which two result files cannot be compared once rotation starts.

## Diagram

```mermaid
quadrantChart
  title Spike value chain by evolution
  x-axis "genesis --> commodity"
  y-axis "hidden --> visible"
  quadrant-1 Buy
  quadrant-2 Invest
  quadrant-3 Explore
  quadrant-4 Utility
  "Held-out fixtures": [0.2, 0.55]
  "Compiled prompts": [0.35, 0.8]
  "Checker metrics": [0.4, 0.4]
  "DSPy optimiser": [0.68, 0.3]
  "Local model weights": [0.8, 0.2]
  "Endpoint API": [0.9, 0.12]
```
