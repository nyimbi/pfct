# Lead users and workarounds: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Find people who already built their own fix and read the fix as a tested design. For an internal spike the lead users are the kit's maintainers, visible only through the repository. I searched no forums and count no users.

## Process

I read `fixtures.py`, `mine_cases.py`, its output `mined-candidates.json`, `docs/pfct/reviews.yaml` for `added_checks`, and the README's mining section. For each workaround I asked what product behaviour would make it unnecessary. I then checked which workaround already has output on disk. I compared the mined count by kind to see which path produces nothing.

## Analysis

Workaround one: hand written labelled cases. The fixtures began as 24 severity and 8 review cases typed by hand, then were padded with generated ones (96 from a floor oracle, 24 by template mutation). Generation was the fix for scarcity, and it brought the sibling leakage that inversion found.

Workaround two: `mine_cases.py`, a script that pulls findings from a run into a queue marked `gold_confirmed: false`. It is the strongest evidence that real cases are wanted. It has produced 21 candidates, all severity, none review. Its review path reads `added_checks` from `reviews.yaml`, and I found no occurrence of that key, so the path has no input.

Workaround three: failures pasted into prose. The review brief names concrete defects (placeholder token, finding with no verify command, repeated filler, P0 on inferred evidence). That is a hand maintained demonstration bank written as sentences.

The product capability: confirm the queue into validation, and feed confirmed failures back as demonstrations. A case used as a demonstration must never also be in validation.

Are the mined labels right? They are the recorded severity, produced by an earlier model run, which is why the script refuses to trust them.

## Options considered

- Grow validation from mined, confirmed cases (kept).
- Trust recorded severity as gold. Dropped: a model's output would grade itself.
- Few shot bank from past failures (kept).
- Generate more mutated cases. Dropped as the main route: same templates.
- Assume mined labels are clean (left as assumption).

## Considerations

Confirmation costs operator time that nothing has budgeted. One repository's findings are a narrow sample, mostly about the kit itself. Lead user evidence here is a sample of one team. The counts are file counts, not user counts. Nobody was asked about either workaround.

## Outcomes

| Candidate | Verdict |
|---|---|
| Grow the review val set from mined candidates, operator-confirmed | kept |
| Few-shot bank drawn from PFCT's own past lane failures | kept |
| Mined candidate labels are clean against the AGENTS.md floors | assumption: probe 20 mined cases by hand against the floors and measure the disagreement rate |

Each row productises a habit already visible. The label cleanliness question is an assumption to measure by hand on twenty of the mined cases before any of them is used. Neither has run end to end, since no mined case has been confirmed yet.

## Discussion

The lens showed the review mining path is wired to a field nothing writes, which is a better next step than any new feature: either emit `added_checks` in review rounds or mine from another field. Not in the pool as such. The lens is weak on breadth; an external search for how others curate judge evaluation sets would add something, and I did not do it.

## Diagram

```mermaid
flowchart LR
  W1["workaround: hand typed fixtures"] --> P1["confirmed mined cases in validation"]
  W2["workaround: mine_cases.py queue of 21"] --> P1
  W3["workaround: defects named in the review brief"] --> P2["few shot bank of past failures"]
  P1 --> Q["label check on 20 cases"]
```
