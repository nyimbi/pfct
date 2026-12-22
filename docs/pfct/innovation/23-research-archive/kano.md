# Kano: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

List must-bes of evidence stores and adjacent research tools, performance attributes and delighters, check which the archive lacks, and use the classes to sort kept candidates. Class assignments follow the pool and my judgment; no user survey exists. A missing must-be outranks any number of delighters.

## Process

I read the pool's Kano column for every candidate naming this lens, the lane's UI/UX table and the research gate, and checked each class against what a user would notice if the thing were missing. I did not reclassify any pool row.

## Analysis

Must-be: the things whose absence disqualifies an archive. The pool marks lookup, the half-life default, canaries and stage checkpoints as must-be, and the computed flag as performance. A research tool that cannot find what it holds, or a gate that has never been seen to fail, is not acceptable, so lookup and the canary fixtures are must-be; their presence goes unnoticed when they work. Performance, where more is better: the computed stale flag, dated exceptions, failure messages that give the repair command, the uncited-sentence list, the diff report and locator precision. Precision is measurably short: 634 of 1,073 locators fail to resolve in the plan item's count. Delighter: the override log, which gives a reason for every trust decision where the kit now has 13 unexplained over-ceiling scores. A web UI for browsing would be a performance feature in another product; here nobody asked and the surface is Markdown read on GitHub and by agents.

## Options considered

Weighed: a web UI (rejected); classing provenance of conversion as delighter (the pool says performance, and I agree since users would not notice it); classing lookup as delighter, which would understate that reuse fails without it. The class follows what a user would feel when the thing is absent.

## Considerations

Delighters decay: a repair command becomes expected after one good experience. Classes here are reasoned, not surveyed, and the users file rests on the kit's own documents. Adjacent tools were not opened for this file. Class also shifts with the user.

## Outcomes

| Candidate | Verdict |
|---|---|
| Stale flag computed at gate time from fetched date, source kind and claim sensitivity | kept |
| Reuse lookup command: topic keyword returns ids, age, sha status and the located passage | kept |
| Gate canary fixtures: flipped byte, missing quote and wrong-document quote must each fail the research gate | kept |
| Access exceptions carry a retry date and the gate warns once it passes | kept |
| Override log: every human or agent change to a credibility score is stored with its reason | kept |
| Gate failures name the source id, the failed check and the exact repair command | kept |
| Synthesis gate lists every figure or claim sentence that carries no KC or src id | kept |
| Archive diff report on every commit: sources added, kind, ceiling, bytes | kept |
| Locator precision: a quote must resolve to a page or heading anchor, vague locators fail | kept |
| Web UI for browsing the archive | rejected because the surface is Markdown read on GitHub and no user in 00-users.yaml asked for one |

Nine kept, one rejected. Kano mostly sorted rows other lenses also found, and its own contribution is the judgement that lookup and canaries are non-negotiable. The web UI lost on lack of a requester and on surface. Classes do not fix build order by themselves.

## Discussion

Sorting showed that the must-be set is small and is exactly the part not yet built, which argues for building it before anything labelled delighter. The lens is weak without customer data. Not in the pool: nothing new. Hash verification is a must-be the archive already meets, so it needs no row.

## Diagram

```mermaid
flowchart TD
  M["must-be"] --> M1["lookup, gate canaries"]
  P["performance"] --> P1["stale flag, retry dates, repair commands"]
  P --> P2["uncited list, diff report, locator precision"]
  D["delighter"] --> D1["override log"]
  P --> X["web UI, rejected"]
```
