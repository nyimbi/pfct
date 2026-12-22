# Analogy across fields: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

State the problem abstractly, find fields that solved it, and borrow the solution. The abstract form here: a search produces a new procedure, and we must know whether it is better before a consumer relies on it, when tests are few and the system under test is stochastic.

## Process

I wrote the abstract problem from the README adoption rule, then picked source fields: compilers, network congestion control, machine learning evaluation, software testing and static analysis. These analogies come from general knowledge; I did not research or cite their literature here.

## Analysis

TCP slow start to token budget: probe small, watch what is used, then set the limit. The spike fixed 4,096 after 1,536 failed, and a truncation warning still appears in `heldout-eval.log`.

Compiler diagnostics to GEPA feedback: a precise error message drives the next edit. The gate's failure strings are the spike's diagnostics.

Bug trained linters to a few shot bank: defects actually seen make better examples than templated ones. The review fixtures are eight templates with rotated domain nouns.

Metamorphic testing to fixtures: with no oracle for paraphrase, require a relation instead. Renaming the lane, rewording the title, or swapping the surface must not move the verdict. The oracle ignores titles by construction, so for severity the relation is free to state and only the model can violate it.

Retrieval evaluation to embedding similarity: score answers by closeness. This one does not fit, because severity has four exact labels and review has three.

The open question the analogies raise: does invariance hold on this model? Nothing has measured it.

## Options considered

- Embedding similarity metrics (rejected).
- Borrow A/B testing from web products. Dropped: there is no traffic.
- Borrow clinical trial pre-registration: fix the adoption threshold before the run. Not in the pool.
- The four kept borrowings and one assumption listed below.

## Considerations

An analogy transfers a shape, not evidence. Slow start assumes feedback per round; reasoning length is heavy tailed and three probes may miss it. Paraphrases of review excerpts can change the defect itself. Each borrowing therefore needs its own first test on the spike's fixtures.

## Outcomes

| Candidate | Verdict |
|---|---|
| Reasoning-token budget calibrator: probe measures thinking length and sets max_tokens | kept |
| GEPA feedback strings built from real gate failure messages | kept |
| Few-shot bank drawn from PFCT's own past lane failures | kept |
| Metamorphic tests: paraphrased fixtures must keep their verdict | kept |
| Embedding similarity replaces exact metrics | rejected because checker-wired metrics are deterministic and free while embeddings add noise and a model dependency |
| Verdicts survive paraphrase of the fixture text | assumption: test ten paraphrases per fixture and measure the verdict flip rate |

The four kept rows each borrow a proven habit and apply it to an observed weakness. Embedding similarity lost because exact labels are deterministic and free, and an embedding adds noise and a second model. Paraphrase survival stays an assumption until tried.

## Discussion

Analogy yields the widest spread of any lens here, at the price of plausibility standing in for proof. Not in the pool: registering the adoption threshold and held-out cohort in a committed file before compiling, so the bar cannot move after the numbers arrive. The expanded run's tie makes that temptation concrete.

## Diagram

```mermaid
flowchart LR
  S1["source: TCP slow start"] --> T1["token budget calibrator"]
  S2["source: compiler diagnostics"] --> T2["gate message feedback"]
  S3["source: bug trained linters"] --> T3["few shot bank"]
  S4["source: metamorphic testing"] --> T4["paraphrase tests"]
  S5["source: retrieval scoring"] --> T5["embedding metric, rejected"]
```
