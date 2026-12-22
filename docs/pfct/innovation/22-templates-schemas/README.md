# Innovation steps across lenses: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the cross-lens steps now to a candidate pool recorded earlier in the lane, so the order of discovery and the original merge and refill rounds are not known.

## Method

The steps after generation are: merge candidates that several lenses reached and keep every lens on the row; run the evidence check, which keeps, rejects with a reason, or holds as an assumption with a test; refill until the floors of 40 pool rows and 20 kept rows are met; class each kept row by Kano; and select for the plan. The gate in `pfct_gates/lanes.py` checks the facts.

## Process

I read the pool table in `docs/pfct/22-templates-schemas.md`, counted its rows, verdicts, Kano classes and pain ids with a short script, read the pool checks in `lanes.py`, and matched the kept rows to plan items P-301 to P-326 by their titles and the openings of their Measured and Target sections.

## Analysis

Merge. Many rows carry two or more lenses. Exported shape constants joins TRIZ contradiction, trends and Wardley; the error hint joins TRIZ resources and jobs to be done; the upgrade report joins working backwards, lead users and task unification. Agreement between lenses raises my confidence that a gap is real, but the lenses were applied by one team to one tree, so it is not independent evidence.

Evidence check. Kept rows cite a finding, a file or an archived source, which is what the gate tests. It cannot test that the citation supports the claim. Two points weakened on rereading: the schema smoke row describes work that `SchemaSmokeTest` partly does already, and the lead user wording claimed exemplar rows had been seen in runs with no file behind it; the pool row now says this is assumed.

Refill and floors. The pool holds 46 rows against a floor of 40, and 29 kept against 20. No record shows whether any rows were added to reach a floor.

Kano. Of the kept rows, 11 are must-be, 15 performance and 3 delighter.

Pains. Kept rows name P-1 fourteen times, J-2 nine, P-2 and P-4 twice each, J-1 and J-3 once each. False success dominates.

Selection. Every kept row has a plan item among the 26, so some items serve more than one row. None of those items was marked done in `plan.yaml` when read.

## Options considered

I weighed two other rules. Ranking by Kano alone would put the delighters last and the must-be checks first, a reasonable order that the plan's dependencies only partly follow. Keeping only the two original findings' fixes would be far smaller and would ignore the gaps the lenses found in blank templates and copied exemplar text.

## Considerations

The lane file was written before F22-1 and F22-2 were marked fixed, so parts of it describe an earlier tree: there are now 44 files under `schemas/`, not 28. Kano classes are judgment without user data. Several plan items depend on shared shape constants and on the fill sentinel, so a delay there holds up much of the set.

## Outcomes

**Pool:** 46 candidates, 29 kept, 13 rejected, 4 assumptions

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

The selection favours checks that can fail: canaries, mutation tests, example binding, a single sentinel and refusal of unknown keys, alongside a smaller group of maintainer aids (dry run, upgrade report, schema command). What was turned away falls into a few kinds. Second sources of truth and new dependencies lost (JSON Schema beside every example, a template engine). So did anything that changes the blank state per run or overwrites operator files, machinery with no job behind it (marketplace, paid tier, wizard, translations, dashboard, blockchain ledger) and duplicates of shipped capability (curl installer, second secret scan). Four assumptions wait on measurement rather than argument.

## Discussion

The lenses agree on one theme: a template or example is only trustworthy once something has tried to break it. The weakest area is user evidence, since lead users and non-consumption rest on inference. Not in the pool, and worth a look: preserving `intake.yaml` comments when bootstrap rewrites it, running the lanes gate from the pre-commit hook, and a per-release note of new failures that existing targets should expect. Recheck rows that cite counts before building their items.

## Diagram

```mermaid
flowchart LR
  L["19 lenses"] --> P["pool of 46"]
  P --> M["merge and evidence check"]
  M --> K["29 kept"]
  M --> R["13 rejected"]
  M --> A["4 assumptions"]
  K --> C["Kano: 11 must-be, 15 performance, 3 delighter"]
  C --> S["plan items P-301 to P-326"]
  A --> T["measure before planning"]
```
