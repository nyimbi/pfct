# Innovation overview: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the cross-lens steps now to a pool recorded earlier; the original order of discovery and merging is not known.

## Method

The overview covers the steps that no single lens file holds: merging proposals from 19 lenses into one pool, checking each against evidence, refilling to the floors of 40 pooled and 20 kept from `prompts/innovation.md`, classifying kept items by Kano, and selecting. It is applied to the protocol documents of the kit, using the pool table in `docs/pfct/21-protocol-docs.md`.

## Process

I read the lane file, the narrative spec in `docs/innovation-narratives.md`, the lenses and floors in `prompts/innovation.md`, `00-users.yaml`, and the documents each lens file names. I did not see the original merge or any discarded draft. The steps below describe what the pool shows now and how I would read each decision.

## Analysis

Merge. Several candidates are credited to two or more lenses, so the pool merged proposals by what would be built, not by lens wording. The token spend line comes from resources and jobs, ablation from SIT and ERRC, and the handoff packet from contradictions and analogy. The Lenses column keeps that credit.

Evidence check. Kept rows cite a finding (F21-1, F21-2, F-KIT ids), an archived source or a kit document. Rejected rows state a reason and carry no evidence cell. The reasons fall into three groups: no buyer or user (marketplace, translation, wizard, voice), a standing rule would break (live tuning, version numbers, forked copies, mega-prompt), and an existing mechanism already does it (git for the ledger, the header line for a dashboard).

Refill. The pool holds 45 candidates with 27 kept, above both floors, so no refill round can be reconstructed and none is claimed.

Kano. Kept items split into must-be (activation, injection canary, verdict clarity, durable state and similar), performance and delighters. The pool's class column is authoritative.

Selection. Kept items cluster on measurement (cost, activation, gate outcome) and consistency (prose against gates). That matches the lane's two findings, F21-1 and F21-2, and widens them.

## Options considered

Selection could have kept only the two items that close F21-1 and F21-2, which the lane's own backlog lists. That would leave the drift defects of F-KIT-15 and F-KIT-25 unguarded. It could have promoted the four assumptions to kept, which would plan work on unmeasured effects. The pool takes the wider kept set and leaves assumptions as experiments.

## Considerations

The 27 kept items are far more than the two findings, and most share a fixture repo and a token meter that do not exist yet. Kept does not mean built: apart from the token line, its `AGENTS.md` sentence and a two-phrase activation test, I saw no module in `pfct_gates` for these capabilities. Item files under `docs/plans/pfct/items/` record planned work.

## Outcomes

**Pool:** 45 candidates, 27 kept, 14 rejected, 4 assumptions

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

What was selected leans to checks that keep documents honest and to measurements that would let later choices rest on data. What was turned away either added a surface or format nobody asked for, broke a rule the kit already holds (prose as the single source, git as version record, comparable runs), or duplicated an existing mechanism. The assumptions concern cheaper models, shorter briefs and paid runs, which only experiments or buyers can settle.

## Discussion

Across lenses, two dependencies stand out: a benchmark fixture underpins the ablation, shadow run and compiled-variant work, and a filled token line underpins the estimate, ceiling check and economics report. A plan that orders by Kano class alone would miss this. The weakest part of the pool is outside evidence: nearly all of it comes from the kit's own history and cited sources, with no operator spoken to.

Not in the pool: an explicit dependency column, so the two enablers are built first.

## Diagram

```mermaid
flowchart LR
  L["19 lenses"] --> M["merge by what gets built"]
  M --> E["evidence check"]
  E --> K["kept 27: checks and measurement"]
  E --> R["rejected 14: no user, rule broken, duplicate"]
  E --> A["assumptions 4: experiments"]
  K --> C["Kano class"]
  K --> D["shared fixture and token meter first"]
```
