# Innovation narratives: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the frameworks now to a pool recorded earlier; the original order of discovery is not known.

## Method

Nineteen lenses each generate candidates for the spike; a merge, an evidence check, a refill to the floors (40 in the pool, 20 kept), a Kano classification and a selection turn them into one table. The floors are minimums, so nothing is cut to reach a count.

## Process

I read the lane's pool table, the spike code, its result files and logs, the README, `AGENTS.md` line 196 and `PROMPTS.md` line 7, and counted train and validation overlap with a short script. The original merge and check were not logged, so what follows describes how the recorded table reads.

## Analysis

Merge: rows name more than one lens where lenses met on the same idea. The preflight probe carries Ideal Final Result and inversion; the ledger carries SIT and ERRC; the registry carries trends and Wardley. Shared rows are why the lens counts add to more than 42.

Evidence check: kept rows cite a finding, a source id or a file in the spike. Several cite files that are results rather than proof, and some proposed first tests name scripts (`verify_spike.py`, `shadow.py`, `routing.py`) that are not in the directory today. A kept row is a supported proposal, not a built capability.

Refill: the pool stands at 42 rows with 27 kept, above both floors. Whether any refill round took place is not recorded.

Kano: kept rows are classed must-be, performance or delighter. Must-be rows guard the measurement (gate, intervals, contamination, provenance); delighters are conveniences such as proposed recompilation.

Selection: every row that passed the check is kept. Ordering is a separate matter. On the present facts I would first fix the supersede rule in `PROMPTS.md`, split review cases by template, and record seed, temperature and token cap, then spend more compute.

State of the evidence: no compiled prompt is adopted. The severity program equals the prose baseline, and the review program scored 0.500 against 0.583 on 12 cases.

## Options considered

Alternatives to this process: trimming the pool to a top ten (refused, floors are not caps), ranking by a single score (no measured basis for weights), and dropping assumptions from the table (refused, they name the tests still owed). Each would have hidden which claims still lack a measurement.

## Considerations

Reconstruction can make the pool look more orderly than its making was. One model build has been measured. Lens attribution comes from the pool's own column, and I did not re-derive it. Pool rows written before the tests and lock file landed may describe gaps that have since closed.

## Outcomes

**Pool:** 42 candidates, 27 kept, 10 rejected, 5 assumptions

- [triz-contradiction](triz-contradiction.md)
- [triz-ifr](triz-ifr.md)
- [triz-trends](triz-trends.md)
- [triz-resources](triz-resources.md)
- [jtbd](jtbd.md)
- [errc](errc.md)
- [wardley](wardley.md)
- [sit](sit.md)
- [analogy](analogy.md)
- [technology-push](technology-push.md)
- [autopilot](autopilot.md)
- [inversion](inversion.md)
- [lead-users](lead-users.md)
- [non-consumption](non-consumption.md)
- [morphological](morphological.md)
- [business-model](business-model.md)
- [10x](10x.md)
- [kano](kano.md)
- [working-backwards](working-backwards.md)

Selected rows cluster around trusting a measurement: the adoption gate, intervals, contamination guard, hash header, provenance and offline replay. Turned away were ideas that need data the spike lacks (a sub-1B reviewer, joint optimisation), that break a stated boundary (DSPy in target runs, hosted default, auto merge), that add noise (embedding metrics, judge only scoring, temperature search) or that lack a user (dashboard, prompt packs). The five assumptions each carry a test.

## Discussion

The lenses together found what no single one states: the held-out set is the constraint. Inversion saw leakage, lead users saw an empty review mining path, resources saw unused provenance, and Kano saw unrecorded settings. Not in the pool: the `PROMPTS.md` and `AGENTS.md` conflict, template level splitting for review cases, and keeping compiled programs per run instead of overwriting them.

## Diagram

```mermaid
flowchart LR
  L["19 lenses"] --> M["merge to 42 candidates"]
  M --> E["evidence check"]
  E --> K["kept 27"]
  E --> R["rejected 10"]
  E --> A["assumptions 5, each with a test"]
  K --> C["Kano class"]
```
