# Blue Ocean: eliminate, reduce, raise, create: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

List the factors an evidence store competes on, then decide which to eliminate, reduce, raise far above the norm and create. The comparison is against the common practice the synthesis names, URLs cited in notes, since no scored competitor exists in this lane.

## Process

I read the synthesis's SOTA section, the lane's quality bar row that marks retrieval cost unproven, and the four pool rows for this lens. I sorted factors into the grid myself; no benchmark scoring of other tools was done. No external product was opened for this file.

## Analysis

Factors: link citation, byte integrity, breadth of capture, popularity ranking, cold start and retrieval cost. Eliminate link-only citation, which the archive has already done, and eliminate the cold start for a new repository by shipping vetted sources. Reduce breadth: archive what is cited, not what is linked. At 154,540 KB of raw bytes for 482 sources, roughly 320 KB a source, following every link would multiply that, and F23-1 is already over budget. Raise integrity, which is the archive's one clearly mature factor, and keep credibility tied to kind ceilings instead of popularity. Create a retrieval-cost factor: tokens spent per reused fact against a fresh search, recorded per run. No row of the lane's quality bar can currently say the archive is leading, because the line reads "No benchmark row exists". Creating the measurement is what turns "reuse saves tokens" from an assertion into a number that could also show it false.

## Options considered

Weighed: recursive archiving of every outbound link (raise on the wrong factor); ranking sources by citation count (imports popularity as quality); shipping a seed archive (create against cold start, unproven demand). Each was tested against the size budget and the trust rules already in force.

## Considerations

Without competitor scores the grid is a design argument, not a strategy canvas. The retrieval benchmark counts characters divided by four as tokens in the plan, which is a proxy. A seed archive ships other publishers' pages, and licences may forbid redistributing them; the lens alone would miss that.

## Outcomes

| Candidate | Verdict |
|---|---|
| Retrieval-cost benchmark: tokens per reuse against a fresh search, recorded per run | kept |
| Seeded starter archive of vetted high-reuse sources shipped with the kit | assumption: probe a fresh target repo and count how many of its citations a seed would cover |
| Recursive archive of every link on every cited page | rejected because it breaks the size budget and archives pages nobody cited |
| Rank sources by citation count | rejected because popularity is not credibility and per-kind ceilings already encode credibility |

The benchmark is the only Create that needs no outside party. The seed stays an assumption until a fresh target repository shows how many citations it covers. Recursive archiving lost on size and relevance, citation ranking because ceilings per kind already encode credibility.

## Discussion

The lens's useful discipline was that "raise" must not mean "more": the two rejections are both more of something. It is weak without a second product to compare. Not in the pool: eliminate the hand-maintained topic table in docs/research/README.md as a factor, which the generated index covers from another lens, and reduce the stored markdown by dropping pages no extract quotes.

## Diagram

```mermaid
flowchart TD
  E["eliminate: link only citation, cold start"]
  R["reduce: breadth of capture to cited pages"]
  U["raise: byte integrity, ceiling based credibility"]
  C["create: tokens per reuse benchmark"]
  E --> S["seed archive, assumption"]
  R --> X["recursive link archive, rejected"]
  U --> Y["rank by citation count, rejected"]
  C --> Z["retrieval cost benchmark, kept"]
```
