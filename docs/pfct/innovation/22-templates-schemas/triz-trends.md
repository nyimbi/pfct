# TRIZ trends of evolution: Templates and schemas (scaffold + schemas)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now to a candidate pool recorded earlier in the lane, so the order in which the candidates were first found is not known.

## Method

Each function is placed on a trend, such as static to generated, manual to automated, or open loop to closed loop, and the next stage is taken as a candidate. I applied this to the four things this lane does: define shapes, order template text, seed targets and detect drift.

## Process

I read the lane, `copy_missing` in `bootstrap.py`, the template sizes from `wc -c`, the guidance comment in `scaffold/docs/pfct/_templates/lane.md` area, and plan items P-304, P-313 and P-319. For each function I named the current stage from the code and then the next one.

## Analysis

Shape definition is at the hand-copied stage. The same header lives in a gate constant, in a template and in the exemplar, and tests catch only some disagreements. The next stage is generated: one tuple in `shapes.py`, rendered into both files, with a `--check` mode that fails on a diff. This is trimming, since the gate constant takes over the function of two hand-kept copies.

Template text is at the unordered stage: run-specific slots such as the lane number sit on the second line, ahead of long invariant instructions. An agent reading the file therefore has almost no stable prefix a model provider could cache. The next stage moves invariant prose into one preamble and pushes fill-ins late. The size of the saving has not been measured here.

Drift detection is at the absent stage. `copy_missing` skips existing files, so a target never learns that the kit's template changed. The trend's final form would be continuous: a dashboard watching every target. That jumps two stages at once. The intermediate stage, a comparison run on demand, fits a system whose runs are occasional, and it is where the working backwards and lead user lenses arrive.

Seeding itself is already automated and needs no next stage. Its open loop (no record of what was copied) is what a manifest would close.

## Options considered

I weighed a templating engine as the next stage of generation, dropped under the Wardley lens because plain committed files need no dependency. I weighed adaptive templates that change from gate failure history, dropped because no failure history is recorded. The live dashboard was recorded and rejected.

## Considerations

A generated file must still be committed, or a reader of the repository sees nothing. That creates a new failure, forgetting to run the render script, which only the check mode catches. Prefix ordering trades readability for caching: an instruction moved away from its section may be skipped, and P-319 keeps a one-line pointer for that reason.

## Outcomes

| Candidate | Verdict |
|---|---|
| Gate heading and column constants exported once and rendered into templates and exemplar headers at release | kept |
| Stable-prefix ordering: invariant instructions first, run-specific fields last, so prompt caches hit | kept |
| Real-time dashboard of template drift across targets | rejected because runs are episodic and the drift report on demand answers the question |

Exported constants and prefix ordering are each one stage past today on a clear trend. The dashboard was rejected because it assumes a continuous operation that does not exist: runs are episodic, and the question is answered when someone asks it.

## Discussion

The trend view is useful for spotting a skipped stage, which is what the dashboard did. It says nothing about value: a function can be behind on a trend and not matter. Not in the pool: record gate failures per template heading across runs, the feedback stage that would later justify changing template text from evidence.

## Diagram

```mermaid
timeline
  title Stages now and next for this lane
  Shape strings : hand copied : next rendered from one tuple
  Template text : mixed order : next stable preamble first
  Drift detection : none : next on demand report : later dashboard rejected
```
