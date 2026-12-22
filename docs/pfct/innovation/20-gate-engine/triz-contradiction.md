# TRIZ contradictions: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

TRIZ states a pain as two parameters that trade against each other: improving one makes the other worse. A separation principle (in time, space, condition or scale) or an inventive principle then removes the trade instead of splitting the difference. For the engine, the parameters are assurance, the cost of getting it (model tokens, wall time, rework) and the reuse of what already exists.

## Process

I read the lane's pool and Innovation analysis, then `pfct_gates/verify.py`, `pfct_gates/cli.py` and `pfct_gates/core.py` to see what each trade looks like in code today. I wrote one contradiction per pain the three credited rows address, chose a separation for each, and compared the result with the current implementation.

## Analysis

Three contradictions come out of this engine.

**Strictness against ledger reuse.** Improving execution safety worsens the range of old `verify_cmd` lines that still run. Separation on condition: a command that parses into the read-only grammar runs, anything else is refused before a process starts. The current `_parse_verify_cmd` does this, refusing `;`, `||`, redirects, `$` and backticks and permitting a short program list. The cost is visible: the lane's own Verification block calls `python3`, which the grammar rejects.

**Trust in prior green against re-verification cost.** Skipping gates that passed saves time and tokens, and worsens confidence that the pass still holds. Separation in time, keyed on the tree: reuse a verdict only while the fingerprint that produced it is unchanged. `all` in `cli.py` has no such memory; it walks all 17 rows of `GATES` every time.

**Failure detail against context cost.** More failure lines help diagnosis and fill the model's window. Separation in scale: counts and the first few instances by default, everything on request. The `--json` wrapper currently emits every failure string plus the last 4000 characters of the log, so the same text can travel twice.

## Options considered

For safety I weighed a sandbox around an unrestricted shell (keeps reuse, needs OS support the stdlib does not give) against a closed grammar. For resumption I weighed trusting phase markers against trusting a fingerprinted record. For the digest I weighed grouping by `[ref]` prefix against simply truncating, which loses whole defect classes.

## Considerations

Resumption is only sound if the fingerprint covers everything a gate reads. `dirty_fingerprint` excludes `docs/pfct/`, `docs/plans/pfct/` and `docs/research/`, which are exactly the inputs most gates judge, so it cannot be reused as the resume key without change. I did not measure token cost per failure report.

## Outcomes

| Candidate | Verdict |
|---|---|
| Recheck executes only commands matching permitted-command shapes, refusing the rest before any subprocess | kept |
| `all` resumes at the first unmet gate after a dead session instead of restarting | kept |
| Capped failure digest: first N failures with counts and a full flag, sized for model context | kept |

All three rows survived because each resolves a trade with a condition the engine can decide mechanically: does the command parse, does the tree match, how many instances share a prefix. None asks the gate to judge. The first is already largely built; the other two are not present in `cli.py`.

## Discussion

This lens was sharpest on safety and cost, and weak on anything with no opposing parameter, such as packaging. The resume contradiction exposes a design constraint the pool row does not state.

**Not in the pool:** a second fingerprint over the artifact roots, so resume, cache and journal share one key that actually covers what the gates read.

## Diagram

```mermaid
flowchart LR
  A["improve safety, worsen ledger reuse"] --> A2["separate on condition"] --> A3["allowlisted shapes only"]
  B["improve speed, worsen trust in prior green"] --> B2["separate in time by tree state"] --> B3["all resumes at first unmet gate"]
  C["improve detail, worsen token cost"] --> C2["separate in scale"] --> C3["capped failure digest with full flag"]
```
