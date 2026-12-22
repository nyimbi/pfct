# Inversion and pre-mortem: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Ask what would guarantee the spike misleads or wastes a run, trace each failure to its cause, and turn the counter into a capability. Then assume a year from now it was abandoned and write why. Each counter is kept only if it can be tested without trusting the failing part.

## Process

I read the lane's three failure causes, `run_attempt1.log` warnings, `heldout-eval.log`, the fixture generator, and ran a short script counting train and validation overlap. The overlap script compared severity inputs field by field and review cases by defect label. I also compared the supersede wording in two protocol files.

## Analysis

Failure: hours lost to setup. Cause: faults surface mid compile. Counter: preflight on real cases.

Failure: truncated answers scored as wrong. Cause: a fixed cap below thinking length. Attempt 1 at 1,536 failed to parse; a truncation warning still appears at 4,096. Counter: size the budget from probes.

Failure: a stale compiled prompt steers a run. Cause: nothing links it to its brief. Counter: a source hash. A sharper version exists now: `PROMPTS.md` line 7 says any compiled variant for your family supersedes the prose, so the unadopted review prompt, which lost on held-out, could be picked up by an agent following that line.

Failure: a false win. Cause: leakage. I counted 5 of 40 severity validation cases sharing all five inputs with a training case, 15 sharing the four axes, and all 12 held-out review cases sharing a defect template with training. The review loss stands, since leakage favours the compiled side, but a future win on this set would not be believable.

Failure: a tie read as failure of the method. Attempt 3 compared review on 2 validation cases and severity on 8. The pool's "8-case ceiling" assumption applies to severity; review had even less.

Pre-mortem: abandoned because every compile ended in a tie nobody could interpret.

## Options considered

- Preflight, budget calibrator, hash header, contamination guard (kept).
- Explain the GEPA tie by the val ceiling (assumption). The log record says the reflection adapter returned bare scores, which is a competing explanation.
- Ban compilation until fixtures are clean. Dropped: the guard does this locally.

## Considerations

A similarity threshold can reject legitimate siblings, since severity cases differ only in axes by design. The overlap counts depend on my definition of "same". The GEPA assumption may be wrong: an expanded run cannot test it while the proposer fails to parse.

## Outcomes

| Candidate | Verdict |
|---|---|
| Preflight probe: three cases through each optimizer at tiny budget before a full run | kept |
| Reasoning-token budget calibrator: probe measures thinking length and sets max_tokens | kept |
| Compiled artifact header carries a hash of its source prose brief; stale on mismatch | kept |
| Contamination guard: near-duplicate train and val cases fail the fixture test | kept |
| GEPA review tie comes from the 8-case val ceiling, not the method | assumption: experiment with an expanded 24-case val set and measure whether GEPA separates from baseline |

Each kept row is a counter to a failure with evidence in a log or a count. The tie explanation is an assumption, and I would test the adapter first. The setup, truncation and staleness failures have log or text evidence, and the leakage failure has a count.

## Discussion

This lens found the most serious items: template leakage in the held-out review set, the conflicting supersede rule, and the severity program equal to its baseline. Not in the pool: fixing `PROMPTS.md` line 7 to say adopted, and splitting review cases by defect template so a validation template never appears in training. Both are cheap and should precede another compile.

## Diagram

```mermaid
flowchart LR
  F1["failure: run dies at hour N"] --> C1["cause: setup checked late"] --> K1["preflight on real cases"]
  F2["failure: truncated output"] --> C2["cause: cap below thinking"] --> K2["budget calibrator"]
  F3["failure: stale prompt used"] --> C3["cause: no link to brief"] --> K3["source hash header"]
  F4["failure: false win"] --> C4["cause: templates in both splits"] --> K4["contamination guard"]
```
