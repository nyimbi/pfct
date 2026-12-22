# Innovation steps across lenses: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Nineteen lenses each look at the engine from one side. Their candidates are merged into one pool, checked against evidence, refilled to the floors of 40 pooled and 20 kept, classified by Kano and selected. This file covers those cross-lens steps; each lens file covers its own.

## Process

I read the lane's pool table and Innovation analysis, the per-lens attribution of rows, and the code in `pfct_gates/` that the lens files cite. I compared kept rows against current code to see which are already partly built. I counted nothing by hand that the outcome script supplies.

## Analysis

**Merge.** Ideas that coincide share one row listing each lens. Examples: the SARIF row serves analogy and Wardley; the Tree object serves analogy and technology push; the blob hash cache serves resources and the 10x question; `next` serves jobs and autopilot.

**Evidence check.** Kept rows cite a finding, a source id or a file. Some are dated. The lane reviewed a single `bin/pfct_check.py`; the code now lives in `pfct_gates/`. F20-1 and F20-2 are marked fixed in `findings.yaml`, so the allowlist and argv rows are largely built, without the recorded shell flag. The exit token is checked but `exit=1` passes. A `pfct-check` script already exists in `pyproject.toml`.

**Refill to floors.** The pool holds 47 against a floor of 40, with 30 kept against 20. Whether a refill round happened is not known.

**Kano.** Kept rows carry must-be, performance or delighter. Assumptions and rejections carry none. The Kano file disputes two labels.

**Selection.** A row is kept when it has a must-be-true, a first test and a risk. An assumption names the probe that would decide it. A rejection names the requirement or fact that kills it, most often determinism (requirement 1), offline use (requirement 15) or code execution.

## Options considered

At the merge step I considered splitting compound rows (scrubbed environment does three things) and merging the two recheck rows, which overlap heavily. Both were left, because this file reports the recorded pool and does not edit it. Re-running the refill to add new candidates was also possible and was left out: ideas found now are listed in each lens file instead.

## Considerations

Attribution is uneven: inversion and Kano are credited with eight rows each, while the Ideal Final Result and resources have one. Credit reflects how rows were labelled, not how valuable a lens is. Several first tests name `rg` over `pfct_gates` or new test files that do not exist yet.

## Outcomes

**Pool:** 47 candidates, 30 kept, 11 rejected, 6 assumptions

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

The selected set clusters around three things: not believing claims (re-execution, selftest, test weakening), remembering verdicts (journal, resume, promotion) and telling the agent what to do next. Turned away were moves that cost determinism or offline use, add executable third-party code, or add a surface no job needs.

## Discussion

The most useful cross-lens finding made now is that the pool lags the code, so a backlog drawn from it needs a pass against `pfct_gates/` first. F20-1's `verify_cmd` also searches a shim and can no longer fail (see the inversion file).

- [TRIZ contradictions](triz-contradiction.md)
- [TRIZ Ideal Final Result](triz-ifr.md)
- [TRIZ trends](triz-trends.md)
- [TRIZ resources](triz-resources.md)
- [Jobs to be done](jtbd.md)
- [ERRC](errc.md)
- [Wardley mapping](wardley.md)
- [SIT](sit.md)
- [Analogy](analogy.md)
- [Technology push](technology-push.md)
- [Autopilot](autopilot.md)
- [Inversion](inversion.md)
- [Lead users](lead-users.md)
- [Non-consumption](non-consumption.md)
- [Morphological analysis](morphological.md)
- [Business models](business-model.md)
- [10x](10x.md)
- [Kano](kano.md)
- [Working backwards](working-backwards.md)

## Diagram

```mermaid
flowchart LR
  L["19 lenses"] --> P["pool of 47"]
  P --> K["30 kept"]
  P --> R["11 rejected"]
  P --> A["6 assumptions"]
```
