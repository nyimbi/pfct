# Non-consumption: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Look for jobs that need doing where no one uses the product, name the barrier, and ask what version would remove it. Here the non consumers are prompts that are never compiled and readers who never see results. A barrier counts only if removing it would let an existing role or person use the spike.

## Process

I listed the judgment surfaces the README calls covered (severity and review), looked at `metrics.py` to see what makes a role compilable, and read the pool's rows about other roles. No user research was done. For each surface outside the two covered, I asked whether a gold answer could be produced without a model.

## Analysis

Barrier one, no gold labels: a role can be compiled only if its answers can be scored. Severity has a floor oracle. Review has injected defects. Source credibility and candidate evidence checking have closed answer sets (a source kind; whether a row cites evidence) that could be labelled, but nobody has labelled them.

Barrier two, hours of compile time on a local model: it blocks frequent use.

Barrier three, one maintainer's environment: the default model id is a specific MLX 4bit build. `PFCT_LM_MODEL` overrides it, but every recorded result is from that build.

Barrier four, results need reading raw JSON. This blocks little: the only identified consumer is the operator.

Who is blocked by barrier one: any role whose judgment the agent repeats often. Removing it is mostly labelling work, not code. A risk specific to the source classifier: the registry's existing `kind` field was presumably written by a model, so it is not independent gold.

## Options considered

- Compile source credibility and evidence checking (kept).
- Dashboard for prompt evolution (rejected).
- Ship precompiled prompts for popular models so users need not compile. Related to the business model rejection.
- A cheap compile mode (few rollouts). Not in the pool.

## Considerations

Adding roles before either existing role shows a win multiplies unproven work. Prose may already be near ceiling on closed set classification, leaving nothing to gain. Each new role needs its own held-out set. I have no evidence of anyone who tried and gave up.

## Outcomes

| Candidate | Verdict |
|---|---|
| Compile more roles: source credibility classifier and candidate-evidence checker | kept |
| Prompt-evolution dashboard for the spike | rejected because one operator reads run.json directly and no source shows another consumer |

The label barrier led to the extra roles. The dashboard lost because one operator reads `run.json` directly and I know of no second consumer; it would remove no real barrier. The extra roles are classed performance and depend on hand labelling about thirty source entries first.

## Discussion

The lens reframed "which roles" as "which roles can be scored", which is a usable filter. It is weak here because non-consumption theory concerns markets, and this component has no market. Not in the pool: a low budget compile preset that lets someone with a smaller machine get a yes or no in under an hour. Whether that preset still finds anything is untested.

## Diagram

```mermaid
flowchart LR
  B1["barrier: no gold labels"] --> R1["source and evidence roles never compiled"] --> K["Compile more roles"]
  B2["barrier: hours of local compile"] --> R2["rare use"]
  B3["barrier: one model build measured"] --> R3["other setups unserved"]
  B4["barrier: raw JSON results"] --> R4["dashboard, rejected"]
```
