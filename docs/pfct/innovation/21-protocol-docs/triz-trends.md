# TRIZ trends of evolution: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the trends of evolution framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

The trends of evolution describe the stages a function tends to pass through: rigid to adaptive to learned, manual to automated, open loop to closed loop. I placed each function of the protocol documents on the trend it follows, then took the next stage as a candidate. A function already at the far end, or one where the next stage breaks comparability between runs, produces no kept candidate.

## Process

I read the lane's AI-native analysis and pool, the compiled prompts paragraph of `AGENTS.md`, the compiled adjudication rule in `prompt.md`, and `dspy_spike/README.md` for the adoption rule. I counted the briefs in `PROMPTS.md` (18 numbered sections) and checked `pfct_gates` for resume or claim-rendering code, finding none.

## Analysis

Four functions, four trends.

Restart behaviour follows open loop to closed loop. A worker brief today is dispatched whatever exists on disk; the resume rule in `prompt.md` is for the coordinator. The next stage is a brief that reads its own gate first and skips if it passes.

Facts in prose follow manual to automated. Counts of briefs, stages, gates and write roots are typed by hand, and F-KIT-15 records "eight stages" against a nine-stage file, "five sections" for seven, and "two write roots" for three. The next stage is rendering those numbers from a registry and asserting them.

Prompt wording follows rigid to learned. The kit is at an early flexible stage: `prompt.md` allows a compiled variant per model family for severity and review only, and `AGENTS.md` records that the current artifact tied severity and lost review on held-out cases. The next stage is selecting a form by routing while prose stays the source.

Adaptation during a run is the far stage: prompts that tune themselves as they go. That step is available technically and rejected here, because a run whose instructions change midway cannot be compared with any other run, which F-KIT-23 made a requirement.

## Options considered

Weighed and dropped: live self-tuning (rejected for comparability); moving briefs to a structured schema as a "more rigid" step backwards (credited to technology push); folding the 18 briefs into one parameterised brief, which follows the many-to-one trend but would raise every worker's context and hide the per-deliverable Read first lists. Resume, generated claims and compiled selection were kept because each takes exactly one stage forward.

## Considerations

A trend is a heuristic about direction, not evidence of demand, so each kept item still needs its own evidence in the pool. Compiled selection has weak support so far: the held-out result favoured prose on one module. A skip-if-passes rule trusts gates, and a gate that checks too little would let broken work be skipped.

## Outcomes

| Candidate | Verdict |
|---|---|
| Resumable lane packets: every worker brief starts with skip-if-gate-passes, so a restart redoes only what failed | kept |
| Document claims generated from the registry: counts of briefs, stages, write roots rendered into prose and asserted | kept |
| Compiled per-model prompt variants selected by routing, prose stays the portable source | kept |
| Live self-tuning prompts during a run | rejected because a prompt that changes mid-run makes runs incomparable (F-KIT-23 provenance) |

The lens produced three kept candidates, each the next stage on one trend, and one rejected candidate where the next stage would break the run record. The rejection is the useful part: it shows that a trend is followed only as far as the kit's comparability rule allows.

## Discussion

This lens found the automation gaps quickly. It undersells problems that are not on an evolutionary path, such as operator onboarding. It also suggests a fifth placement not explored in the pool: the skill description is fixed text, and the next stage would be a description checked against real operator phrasings, which the Kano and working backwards lenses reached separately.

Not in the pool: record which compiled or prose form each brief used in the worker handoff, as well as in the run header.

## Diagram

```mermaid
flowchart LR
  subgraph T1["open to closed loop"]
    a1["brief always runs"] --> a2["next: skip if gate passes"]
  end
  subgraph T2["manual to automated"]
    b1["typed counts"] --> b2["next: counts rendered and asserted"]
  end
  subgraph T3["rigid to learned"]
    c1["prose for every model"] --> c2["next: compiled variant by routing"]
    c2 --> c3["later: self tuning, rejected"]
  end
```
