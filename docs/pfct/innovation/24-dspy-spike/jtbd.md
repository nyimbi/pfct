# Outcome-driven jobs to be done: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Break the job into steps, name the outcome wanted at each, and score how well it is served today from 1 (not served) to 5 (well served). The targets are important, poorly served outcomes. All scores here are my judgment, not survey data.

## Process

I took jobs J-1 and J-2 from `00-users.yaml` and followed the spike's one path through `run_spike.py`, `eval_heldout.py` and the README adoption rule, scoring each step from what the code and results show. Where a step has no code at all, I scored it 1.

## Analysis

The consumer is the implementing agent (J-2): produce gated, evidence backed lanes without asking for input. The spike's part is to give that agent the best affordable prompt for severity and review.

Define job: two roles chosen, fixtures written. Served 3: only two of the kit's prompts are covered.
Prepare job: dependencies pinned, one preflight call. Served 4.
Execute job: compile. Served 2: hours of local inference, GEPA produced no candidate.
Confirm job: held-out comparison. Served 2: 12 review cases, and those cases share templates with training (12 of 12 generated validation defects also occur in the train list with another domain noun).
Decide job: adopt or not. Served 3: the README states the rule; no gate applies it.
Deploy job: choose which model tier runs each role. Served 1: the README's third adoption condition refers to "the run's routing budget", and no measurement in the spike says which tier meets a floor.

The last is the worst served outcome I can see that matters to J-2: minimise the cost of reaching a verdict that can be trusted. Only one model has been measured, so a routing table today would have a single row (severity exact 0.807, review 0.583).

## Options considered

- Tune compile speed. Matters less: compilation is occasional.
- Measure a routing table per role (kept).
- Route by vendor tier names without measurement. Dropped: the kit already states routing in `AGENTS.md`, and an unmeasured table adds nothing.
- Cover more roles first. Handled under non-consumption.
- Improve confirmation strength. Handled by SIT and lead users.

## Considerations

The table needs at least two models of different size on the same held-out set. Intervals on 12 and 31 cases are wide, so the "cheapest passing tier" may be luck. No floor value for either role has been chosen or justified.

## Outcomes

| Candidate | Verdict |
|---|---|
| Routing table measured: cheapest model tier meeting the held-out floor per role | kept |

The job map puts the gap at the deploy step, after adoption, where the spike currently produces nothing. The routing table reuses the evaluation script with a different `PFCT_LM_MODEL`, which is why it is cheap to attempt. It is classed as performance: a cheaper tier that holds the floor improves cost, and its absence leaves verdicts as they are.

## Discussion

The lens exposed that the spike answers "compiled or prose" but the agent's question is "which model and which prompt". Its weakness is that the scores are mine and a different reader could move them a point. Not in the pool: a minimum case count per role before any tier decision is reported, so the table cannot print a winner from 12 cases.

## Diagram

```mermaid
flowchart LR
  A["job: define roles (3)"] --> B["job: prepare (4)"]
  B --> C["job: compile (2)"]
  C --> D["job: confirm on held-out (2)"]
  D --> E["job: decide adoption (3)"]
  E --> F["job: route to a model tier (1)"]
  F --> G["Routing table measured"]
```
