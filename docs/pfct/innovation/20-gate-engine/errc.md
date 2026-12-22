# Blue Ocean: eliminate, reduce, raise, create: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

ERRC asks what the field competes on, then what to eliminate, reduce, raise and create. The comparison set for this engine is the lane's SOTA baseline (linters, CI reporting, agent harness practice) since the lane records no benchmark product row. Placements are my judgment.

## Process

I read the lane's quality bar, UI analysis and the two pool rows crediting this lens, then the `Report` class in `core.py` and `_print_report` in `cli.py` to see how advisories behave. I scored no competitor numerically, because I opened none for this file.

## Analysis

Factors the engine could compete on: speed, determinism, falsifiability, output richness, interactivity, configurability, and what happens to a warning.

**Eliminate:** a visual dashboard. The consumers are an agent and a terminal; the lane records that output is pipe-safe with no colour dependence, and no job in `00-users.yaml` needs a screen.

**Reduce:** the advisory tier as a resting place. `Report.warn` appends to a list that exits 0 unless `--strict` is set, and I counted 34 lines matching `r.warn(` in `pfct_gates`. Output volume sent to a model also belongs here.

**Raise:** the price of ignoring a warning. An advisory is recomputed each run and forgotten; the engine cannot tell a warning seen once from one seen for a week.

**Create:** memory of verdicts across runs, so that repetition itself is evidence. A warning that survives N runs on a changing tree has been seen and left, and promotes to failure. Ordinary linters offer baselines that freeze old findings; promotion with age runs the other way, and I have not checked whether any tool does it.

## Options considered

For warnings I considered turning every one into a failure now, deleting the tier, and promotion by age. For the surface I considered a colour TUI and an HTML report. Both surfaces serve a person watching a run, which the autonomy contract is designed to avoid.

## Considerations

Some advisories describe run state and are meant to stay, for example `run_phases` reports the frontier phase as one. Promotion needs stable identities (messages embed counts and paths) and persisted state, which conflicts with the pure function of the artifact tree that requirement 1 asks for.

## Outcomes

| Candidate | Verdict |
|---|---|
| Advisory warnings persisted across runs; a warning seen in N consecutive runs promotes to failure | kept |
| Colour TUI dashboard for gate runs | rejected because the CLI is pipe-safe by design and no user job needs a dashboard |

Promotion was kept because it raises a factor at little cost and uses the same journal other candidates need. The dashboard was rejected because the eliminate column already held it: the CLI is pipe-safe by design and no user job asks for a picture.

## Discussion

This lens made the warning tier visible as a competitive choice. SIT reaches the same tier from subtraction and proposes a one-off audit; the two compose, audit first and promotion for what remains.

**Not in the pool:** give each advisory a stable id at the call site, which both rows need and neither states.

## Diagram

```mermaid
quadrantChart
  title ERRC for the gate engine, judgment placements
  x-axis "low today" --> "high today"
  y-axis "want less" --> "want more"
  quadrant-1 "raise"
  quadrant-2 "create"
  quadrant-3 "eliminate"
  quadrant-4 "reduce"
  "cost of ignoring warnings": [0.6, 0.85]
  "verdict memory": [0.15, 0.9]
  "colour dashboard": [0.1, 0.1]
  "silent advisory tier": [0.8, 0.2]
```
