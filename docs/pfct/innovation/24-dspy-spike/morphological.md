# Morphological analysis: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Split the solution into dimensions, list values, remove pairs that cannot coexist, and look at what remains unused. I used six dimensions and examined the combinations by constraint, not by listing every one. A pair is removed only when the repository or its stated rules make it impossible or disallowed.

## Process

I took dimension values from `run_spike.py` arguments, `signatures.py`, the fixtures and the README, then applied the lane's security contract as a cross consistency rule. I then marked the cells the runner and the fixtures occupy today. I kept the rest as open cells for the next pass.

## Analysis

Dimensions and values:
1. Role: severity, review, source kind, candidate evidence.
2. Optimiser: none, MIPROv2, GEPA.
3. Task model: local 35B, smaller local, hosted.
4. Case source: hand, oracle or mutated, mined and confirmed.
5. Failure handling: score zero, classify by cause, retry.
6. Sampling temperature: fixed 0, searched.

The raw product is 4 x 3 x 3 x 3 x 3 x 2 = 648. Constraints cut it: GEPA with this endpoint's JSON adapter is out; source kind and evidence roles cannot use the oracle; temperature search conflicts with recording a constant for reproducibility; hosted models need an explicit operator choice.

Used today: severity or review, MIPROv2 or none, local 35B, hand plus generated, score zero with the error string, temperature 0 (reflection at 0.7).

Unused combinations worth having: review with mined cases (supply is zero so far); any role with failure classified by cause (cheap, since errors are already caught and stored as strings); new roles with prose only and hand labels (a baseline costs little and says whether compiling is worth it).

## Options considered

- Mined cases, more roles, automatic failure class (kept).
- Temperature as search dimension (rejected).
- Full factorial runs. Dropped: hours per cell.
- Baseline only for new roles first. A sequencing choice inside the more roles row. Each was compared by the hours a run would cost and by whether gold labels exist for it.

## Considerations

My constraints are judgments; a fixed adapter would reopen GEPA cells. Pruning removes the impossible, not the pointless. Classifying causes by keywords will misfile new wording. The count of 648 depends on my choice of values. Another split of the dimensions would give another number.

## Outcomes

| Candidate | Verdict |
|---|---|
| Grow the review val set from mined candidates, operator-confirmed | kept |
| Compile more roles: source credibility classifier and candidate-evidence checker | kept |
| Failure taxonomy auto-assigned in run.json: dependency, type, truncation | kept |
| Temperature as an optimiser search dimension | rejected because temperature is a recorded constant for reproducibility and no measurement shows a gain |

The empty cells along case source, role and failure handling gave the kept rows. Temperature lost: it is recorded as a constant for reproducibility and nothing measured shows a gain. The three kept rows each fill one dimension that had a single value in use.

## Discussion

The grid showed the spike has explored a very small corner and that most unexplored cells are blocked by labels, not by optimiser choice. It is weak at priority: 648 combinations give no order. Not in the pool: task model and reflection model as separate dimensions, since a stronger proposer writing instructions for the small task model is a combination the code already allows (`prompt_model` and `task_model` are separate) and has not tried.

## Diagram

```mermaid
flowchart TB
  D1["dimension role: severity, review, source, evidence"] --> X["chosen cells"]
  D2["dimension optimiser: none, MIPROv2"] --> X
  D3["dimension case source: add mined and confirmed"] --> X
  D4["dimension failure handling: classify by cause"] --> X
  D5["dimension temperature: fixed, search rejected"] --> X
  X --> K["more val cases, more roles, failure taxonomy"]
```
