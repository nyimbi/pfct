# TRIZ contradictions: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

A technical contradiction names a parameter whose improvement worsens another. I state the lane's pains that way and then separate the two demands in time, in space, on condition, or between whole and parts, using inventive principles where one fits.

## Process

I read the lane's Innovation analysis, `pfct_gates/bootstrap.py`, `pfct_gates/schemas.py`, the `WEAK` pattern in `pfct_gates/core.py`, the pool parser in `pfct_gates/lanes.py`, and the openings of plan items P-304, P-311 and P-318. I then wrote each tension as an improve and worsen pair and tested a separation against it.

## Analysis

Three tensions matter here.

First, stricter shape against authoring effort. A gate that demands exact headings and pool columns catches drift, but every author now has to reproduce those strings by hand, and the kit keeps them by hand in several places: `POOL_COLUMNS` in `lanes.py`, `FINDINGS_HEADER` in `core.py`, the lane template and the exemplar. Separation in time resolves it. The strings are defined once and rendered at kit release, so a run inherits exactness at no authoring cost. This is principle 10, prior action.

Second, a stable shape against an evolving kit. A target bootstrapped last month holds artifacts in last month's shape, and the gates have since changed. P-311 records that the YAML examples mostly carry `schema_version: 1` while the gates barely read it. The separation is on condition: stay silent while the versions match, and name both numbers when they differ.

Third, teaching in line against token cost. `lane.md` is 13510 bytes and is read by every agent that writes a lane. Removing guidance worsens first-pass quality; adding it worsens context cost. A ceiling does not resolve this, it only makes growth a visible decision. The separation in space (guidance in one preamble, fill-ins at the end) is the nearer resolution, and it belongs to the trends and technology lenses.

## Options considered

I weighed generating the templates entirely at run time, which keeps shapes exact but loses the reviewable committed file. I weighed relaxing the gates to accept header variants, which removes the effort and also removes the detection. I also weighed a per-target override of headings, dropped because it splits the contract the gates rely on.

## Considerations

The resolutions assume the gate and the template can share one source. `shapes.py` does not exist yet, so P-304 is the premise for the first candidate and for several later plan items. The version check is only as good as the discipline of bumping the number. The byte ceiling uses bytes divided by four as a token estimate, which is a heuristic and was not measured against any tokenizer.

## Outcomes

| Candidate | Verdict |
|---|---|
| Gate heading and column constants exported once and rendered into templates and exemplar headers at release | kept |
| schema_version field on every example and scaffold registry, gates report a version mismatch by name | kept |
| Byte-size and token ceiling per template, enforced by test | kept |

The first tension produced the exported constants, the second the `schema_version` field, the third the byte and token ceiling. All three keep the strict side of their contradiction and move its cost somewhere cheaper: to release time, to the mismatch case only, or to a test run.

## Discussion

The lens is good at showing why the ceiling is the weakest of the three: it manages the trade-off and does not remove it. It is weak on the unread schema examples, which involve no real tension, only missing work. Not in the pool: render a short and a long variant of each template from the same source, long for a first lane and short afterwards. It would need measured first-pass failure rates to justify.

## Diagram

```mermaid
flowchart LR
  A["improve: shape strictness"] --> B["worsen: authoring effort"]
  B --> P1["principle 10 prior action: render shapes at release"]
  C["improve: kit evolves"] --> D["worsen: old artifacts stay readable"]
  D --> P2["separate on condition: schema_version mismatch named"]
  E["improve: inline teaching"] --> F["worsen: token cost per lane"]
  F --> P3["managed only: byte ceiling per template"]
```
