# Blue Ocean: eliminate, reduce, raise, create: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

List the factors that offline prompt compilation competes on, then decide which to eliminate, reduce, raise or create. The rivals here are not products I have measured: they are the spike's own alternatives, hand written prose and unfiltered optimiser output. No benchmark scores are claimed.

## Process

I read the lane's SOTA list, the README attempts, the two instruction lengths computed from `run-expanded.json`, and the findings on cost (`src-harness-effect` is cited by the lane; I did not open it). Each factor was then placed in one quadrant, using the measured review numbers where they exist and judgment elsewhere.

## Analysis

Factors: held-out accuracy, train score, prompt size, compile cost visibility, artifact count, setup effort.

Eliminate: train score as a reason to ship (the review run shows why: train up, val down), and compiled artifacts that do not beat prose. The severity one is the clearest: its instruction is identical to the baseline, so keeping a file for it offers a choice that does not exist.

Reduce: prompt bulk. 1,856 characters and four demonstrations against 759 characters for a lower score. Also reduce optimiser variety: GEPA is already off the default path.

Raise: cost visibility. `run.json` records compile seconds but no token counts, so "cost per case stays within the routing budget" in the adoption rule cannot be checked at all today. Seconds on a local model are also not portable to a hosted one.

Create: a written record of losses. The README narrates that prose won, but no file says which compiled variant was retired, on what numbers, so the next run may compile and adopt the same idea again.

## Options considered

- Compete on optimiser sophistication. Dropped: the problem is evidence, not search.
- Token cost in `run.json` (kept).
- Money cost per run. Dropped: local inference has no price per token.
- Delete losers and log why (kept).
- Archive losers instead of deleting. Reasonable variant: git history already holds them.

## Considerations

A tie on a small set is weak grounds to delete; a larger set might separate the two. Local endpoints may not report usage, and hidden thinking tokens may be missed. Eliminating an artifact must not eliminate the fixtures and results that explain why.

## Outcomes

| Candidate | Verdict |
|---|---|
| Cost per completed compiled prompt across all rollouts in run.json | kept |
| Prose-wins ledger: when baseline ties or beats a compiler, delete the compiled variant | kept |

"Raise" gave the cost record and "eliminate" gave the ledger. Both serve the adoption rule's own conditions. No candidate from this lens was rejected. The token record is the precondition for the third adoption rule, and the ledger is the memory of the first.

## Discussion

The grid makes subtraction feel legitimate, which this spike needs: its value may turn out to be the finding that prose is enough on this model. Weak point: without competitors the "raise" and "reduce" levels are relative to my own baseline. Not in the pool: eliminating the backtrack demo from the measured run path, since it spends a call per review case after all scores are in and nothing decides on it.

## Diagram

```mermaid
flowchart TB
  S["spike factors"] --> E["eliminate: train score as evidence, compiled copies of prose"]
  S --> R["reduce: prompt bulk and optimiser variety"]
  S --> H["raise: token cost visibility"]
  S --> C["create: ledger of prose wins"]
  H --> X["Cost per completed compiled prompt"]
  E --> Y["Prose wins ledger"]
  C --> Y
```
