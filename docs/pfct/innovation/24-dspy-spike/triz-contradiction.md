# TRIZ: contradictions: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

A technical contradiction names a parameter that gets better only at the price of another. For this spike I state each pain as such a pair, then resolve it with a separation principle (time, space, condition, part and whole) or an inventive principle such as feedback or taking out. I did not use the full contradiction matrix, because its engineering parameters do not map cleanly onto prompt text.

## Process

I read the lane's theoretical table and pool, `run_spike.py`, `eval_heldout.py`, the README adoption rule, `AGENTS.md` line 196, `PROMPTS.md` line 7, and the two result files. I then wrote three contradictions from facts in those files and tested whether the pool's candidates resolve each one or only restate the trade.

## Analysis

First: improving per-model accuracy by compiling worsens portability. A compiled prompt is tied to `unsloth--Qwen3.6-35B-A3B`, while the prose baseline runs anywhere. Separation in time resolves it (compile per model generation, keep prose as source), and separation on condition decides which one ships: compiled only where held-out exact accuracy beats prose.

Second: improving train score worsens context cost and held-out score. The expanded review run moved train from 0.722 to 0.794 and val from 0.664 down to 0.614, while instructions grew from 759 to 1,856 characters and gained four demonstrations. Principle of feedback: feed size and held-out delta back into acceptance, so growth without gain is refused.

Third: the adoption bar must be strict (no noise wins) and loose (small sets can still show a win). With 12 review cases, one case moves accuracy by 8 points. Separation between whole and parts helps: judge each module separately, and demand more cases only where a module's result is inside the noise.

A wrinkle found while checking: the severity MIPROv2 program from the expanded run has the same 1,186 character instruction as the baseline and no demonstrations. Its 0.807 tie is a prompt compared with itself.

## Options considered

- Ship compiled prompts whenever they exist (what `PROMPTS.md` line 7 literally says). Dropped: it accepts the trade-off and contradicts `AGENTS.md`.
- Never compile, prose only. Dropped: it gives up accuracy that has not yet been tested on a second model.
- Gate adoption on a measured condition (kept).
- Penalise length inside the optimiser metric. Not in the pool; see Discussion.
- Keep a per-model variant and recompile on change (handled under Wardley and trends).

## Considerations

The word "variance" in the adoption gate has no measurement behind it yet: no repeated baseline run is recorded, so the threshold would be invented. The gate also needs a committed adoption record to read, which does not exist. The size rule counts characters, not tokens, and demonstrations are the larger part of the review growth.

## Outcomes

| Candidate | Verdict |
|---|---|
| Adoption gate: pfct_check refuses a compiled prompt in PROMPTS.md unless held-out delta exceeds measured variance | kept |
| Prompt-size metric: reject compiled prompts that grow context with no held-out gain | kept |
| Compiled severity prompt transfers across model generations | assumption: test by recompiling on a second local model and measure the held-out delta against the first |

The second and third contradictions led to the size metric and the adoption gate. Both turn a trade-off into a condition the checker can test. The transfer question stays an assumption because no second model has been run, and the severity program currently has nothing of its own to transfer.

## Discussion

The lens is good at showing that adoption is conditional, not binary. It is weak on noise: separation principles say nothing about sample size. Not in the pool: a length term inside the MIPROv2 metric, so the search itself prefers short instructions instead of being rejected afterwards. Also not in the pool: reconciling `PROMPTS.md` line 7 with `AGENTS.md` line 196, since one says a compiled variant that exists supersedes and the other requires adoption. That edit should come before any gate.

## Diagram

```mermaid
flowchart LR
  A["improve: per model accuracy"] -->|worsen| B["portability across models"]
  C["improve: train score 0.722 to 0.794"] -->|worsen| D["val 0.664 to 0.614, size 759 to 1856"]
  E["improve: strict adoption bar"] -->|worsen| F["detecting small wins on 12 cases"]
  B --> P1["separation in time and on condition"]
  D --> P2["feedback"]
  F --> P3["whole versus parts, per module"]
  P1 --> G["Adoption gate"]
  P2 --> H["Prompt size metric"]
  P3 --> G
```
