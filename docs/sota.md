# Finding the state of the art

## Spec

### Goal

A claim that a method is the best says how well that was tested, so a reader can tell a reproduced result from an author's own.

### Measured before

Before this change `SOURCE_CEILINGS` had ten kinds, all built for market research. No kind fits a research paper: 145 arXiv sources in the kit registry are filed as `review` (ceiling 0.80), a kind whose adjustment is about sample size. A finding can call something best without naming a metric, a comparison or a date.

### Behaviour

A source of kind `paper` records `tested`, `tested_note` (who tested it and where, in a sentence) and `publisher_sells`. The grade sets the highest credibility the source may carry. The ceilings are an editorial choice, not derived from data.

| `tested` | Meaning | Ceiling |
|---|---|---|
| `reproduced` | someone other than the authors got the result | 0.85 |
| `shared_benchmark` | run on a benchmark others control, against named systems | 0.75 |
| `self_reported` | the authors' own evaluation | 0.55 |
| `asserted` | no experiment supports it | 0.35 |

A finding that claims a state of the art carries a `sota` mapping with `task`, `metric`, `compared_with`, `measured_by`, `as_of`, `noise`, `cost`, `conditions`, `licence` and `recheck_by`.

A source of kind `benchmark` (a live leaderboard) records `publisher_sells`, true when those running it also compete on it; the ceiling is then 0.75, otherwise 0.85. "not reported" is a valid value; a missing field is not. A claim that cannot fill them is written as promising.

### Acceptance

The research gate fails a `paper` without a valid grade, note or `publisher_sells`, one above its grade's ceiling, and a `sota` mapping with a missing or empty field. Sources of other kinds and findings without `sota` behave as before.

### Not in scope

Regrading the 145 existing entries (grading needs each paper read). Detecting an unmarked "best" claim in prose: stage 9 judges that.

### Review rounds

1. A grade with no reason behind it would be a box ticked: added `tested_note`.
2. Vendors publish preprints about their own products: `publisher_sells` is required, and a seller's paper does not count as independent evidence.
3. A known-answer run (`docs/research/sota-backtest/`) had no kind for a live leaderboard and no field for licence or conditions: added `benchmark`, `conditions`, `licence`, `recheck_by`.
