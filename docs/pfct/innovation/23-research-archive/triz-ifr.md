# TRIZ: Ideal Final Result: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

State the outcome as if it cost nothing: the job does itself with no new system. Then walk back to the nearest step that uses what already exists. The ideal for this archive is evidence that reports when it is wrong and never has to be copied by hand.

## Process

I read the pool rows naming this lens, the research gate's extract and finding checks, and the lane's AI-native table. I wrote two ideal statements, compared each with what the gate does today, and looked for existing data that could close the gap.

## Analysis

Ideal one: a claim whose support has decayed says so itself. Today `_research_findings` checks that a finding has a valid status and cites known sources. It never looks at whether those sources are stale or fail their sha, so a finding stays `supported` while its only source rots. The resources are present: each source has a fetched date and sha256, and each finding lists its sources. An effective status derived at read time needs no rewrite of the 349 findings, which keeps the file as a human record and the derivation as a view. Ideal two: an extract that writes itself. Each of the 482 extracts is typed by hand, and the gate then checks that the first 80 characters of every quote appear in the stored markdown. That check catches a mistyped quote after the fact. The ideal removes the typing: record where the span sits, generate the quote. The stored markdown already holds the text, so no new source of truth is needed. What stays human is the Claim and Stop judgement beside the quote, which no span offset can produce.

## Options considered

Considered: rewriting findings.yaml with downgraded statuses (rejected, since it destroys the recorded judgement and churns a 3,206 line file); an archive that re-fetches and repairs itself (moved to the autopilot lens, because no scheduler exists); and generating whole extracts including Claim text (rejected, since that text is judgement).

## Considerations

Derived status will be noisy if a finding has one fresh and one stale leg and reads as unresolved, so the rule must say how many legs are needed. Span generation depends on the markdown being stable; a reconversion would shift offsets, which is why the converter row from the morphological lens matters to this one.

## Outcomes

| Candidate | Verdict |
|---|---|
| Claims auto-downgrade to unresolved when a supporting source goes stale or fails its sha | kept |
| Located extracts generated from the quoted spans, ending hand-maintained extracts | kept |

Both came from asking what data already exists to make the archive speak for itself. Neither needs a model call, which fits the lane's stated intention of deterministic verification. The downgrade is classed delighter and the span extract performance. Both keep the gate offline and repeatable.

## Discussion

The ideal exposes a gap the findings list missed: F23-2 asks for a stale flag, but a flag nobody propagates changes nothing a reader sees. The weak spot is that the ideal says nothing about quality of support; a fresh, verified, irrelevant quote still passes. The technology-push lens takes that on. Run the downgrade on a copy of the registry with one source forced stale to see how many of the 319 supported findings move.

## Diagram

```mermaid
flowchart LR
  T["today: finding stays supported whatever its sources do"] --> M["intermediate: derived effective status from sha and age"] --> I["ideal: archive tells you a claim has lost support"]
  T2["today: 482 extracts typed by hand"] --> M2["intermediate: spans recorded, quotes rendered"] --> I2["ideal: no extract is ever maintained by hand"]
```
