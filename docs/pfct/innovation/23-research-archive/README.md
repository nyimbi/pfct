# Innovation overview: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

The nineteen lens files feed one pool. Cross-lens steps are merging duplicate ideas, checking each row's evidence, refilling until the floors (40 in the pool, 20 kept) hold, classing kept rows by Kano and selecting. The floors and verdict forms come from prompts/innovation.md.

## Process

I read the lane's pool table, the floors and recording rules, the lanes gate's row checks, and the plan item headings under docs/plans/pfct/items. I did not observe the original merge or refill, so the steps below describe what the table shows.

## Analysis

Merge: rows list every lens that found them, so the reverse index carries two lenses, content-addressed dedupe two, the verifier two. Convergence clusters around freshness (flag, half-life, downgrade, propagation, refresh), finding things (lookup, indexes) and trust in the gate (canaries, messages). Evidence check: kept rows cite a finding, a file or an archived source; ideas without one were held as assumptions with a probe, such as embedding retrieval, and ideas against a rule or without a problem were rejected, such as blockchain timestamps. Refill: the pool has 48 rows and 28 kept, above both floors; I cannot tell whether refill rounds were needed. Kano: each kept row has a class, with lookup, half-life default and canaries among the must-bes. Selection: the kept rows map onto plan items P-401 to P-425, which are specifications. The research gate code I read computes no staleness and there is no archive module, so selection is planned work, not delivered. Some rows share an item (for example the reverse index with the unused report).

## Options considered

Weighed at overview level: merging the freshness rows into one (kept separate, since each has its own test); dropping assumption rows (kept, each names its probe); ordering by lens count (rejected, convergence is not evidence). Each would have changed the counts or hidden which lens saw what.

## Considerations

Figures move: the lane text describes 29 sources, the registry now holds 482 and raw files 154,540 KB, while the README retention note still says 6,648 KB with a 25,000 KB budget. Some pool cells quote a newer README figure and budget that the file does not yet hold. Judge Must-be-true cells against the current tree.

## Outcomes

**Pool:** 48 candidates, 28 kept, 14 rejected, 6 assumptions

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

Selected: a lifecycle layer over a mechanically sound core (age, budget, lookup, honest failure, recorded judgement). Turned away as rejected: ideas that edit or delete evidence, add a service or scheduler, trust unseen model scores or serve no observed user. Held as assumptions: those needing a second repository, an eval set or data that does not exist yet.

## Discussion

The pool is broad but its evidence is mostly the kit's own documents, and several lenses rest on the same few facts. The next steps worth running are the 20-question eval set, a freshness canary and a recount of the corpus before the budget is fixed.

## Diagram

```mermaid
flowchart LR
  L["19 lenses"] --> M["merge shared rows"] --> E["evidence check"] --> R["floors: 40 pool, 20 kept"]
  R --> K["kept: 28, classed by Kano"]
  R --> X["rejected: 14"]
  R --> A["assumptions: 6"]
  K --> P["plan items P-401 to P-425, not yet built"]
```
