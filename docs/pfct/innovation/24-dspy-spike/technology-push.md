# Technology push: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Cross current capabilities (local reasoning models, LLM judges, small distilled models, prompt optimisers) with each step of the spike's job and keep the crossings that remove a real pain. Feasibility claims are judged against this repository's data, not vendor claims.

## Process

I read the README, `metrics.py`, the fixture counts, the held-out numbers and the lane's statement that the judge-bias source shows position and self preference effects (that source file I did not open). For each capability I asked which job step it changes and what data it would need.

## Analysis

Capability: a second model family as judge. The review metric now scores a verdict (0.7) and defect keywords (0.3). Keywords punish a correct review that uses other words and reward a wrong one that drops the word "verify". A judge could grade whether the weakest point names the injected defect. Swapping positions controls order effects; a different family controls self preference.

Capability: small local models. Compiling a sub-1B reviewer would need training and validation data the spike lacks: 32 review cases, eight templates.

Capability: compiled prompts lifting a small model to a large one. Untested. Only the 35B model has been run.

Capability: LM judging everything. This would replace the one deterministic measure with a stochastic one in the place where the spike's evidence is already thin.

So the judge enters only beside the checker metric, for the part that needs reading comprehension, and only where the operator has a second family.

## Options considered

- Judge for rubric quality with position swap (kept).
- Ship a sub-1B reviewer (rejected).
- Judge as sole metric (rejected).
- Claim that compiled small models match large ones (assumption).
- Constrained decoding to force the verdict into its three values. Not in the pool; see Discussion.

## Considerations

A judge is itself a prompt that needs validation against human labels, and none exist. It doubles inference per case. An operator with one local model cannot run the cross family rule, so it cannot be a must-be for adoption.

## Outcomes

| Candidate | Verdict |
|---|---|
| Cross-family judge for rubric-graded prompt quality, with position-swap | kept |
| Compile and ship a sub-1B local model for reviewer duty | rejected because 32 labelled fixtures cannot train or validate a model that small and the held-out set is already near ceiling |
| LLM judge as the only review-quality metric | rejected because the judge-bias literature in src-judge-bias shows position and self-preference effects that a deterministic checker metric avoids |
| A compiled small model matches a larger model on prose | assumption: measure held-out scores of the smaller compiled model against the larger prose baseline |

The judge survived because it covers a named blind spot of the keyword score and keeps the checker metric as anchor. The small model reviewer lost on data volume, and the judge only metric lost on bias. The parity claim waits for a second model.

## Discussion

The lens tends to start from the tool, so half its output was rejected; that is the screen working. Not in the pool: schema constrained output, which would remove the bare score parse failures that emptied GEPA's run, at the endpoint level if the local server supports it. I have not checked that it does.

## Diagram

```mermaid
flowchart LR
  C1["capability: second family judge"] --> J1["grade weakest point, swap positions"]
  C2["capability: sub-1B local model"] -.no data.-> J2["reviewer duty, rejected"]
  C3["capability: LLM judge alone"] -.bias.-> J3["sole metric, rejected"]
  C4["capability: compiled small model"] -.untested.-> J4["parity assumption"]
```
