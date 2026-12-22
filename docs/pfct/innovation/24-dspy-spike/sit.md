# Systematic Inventive Thinking: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Work only with parts the spike already has, using five templates: subtraction, division, multiplication, task unification and attribute dependency. A template output is kept only if it answers a problem I could point to in a file. Each template is tried on every part where it makes sense, and weak combinations are not listed.

## Process

I inventoried the parts from the directory: runner, held-out evaluator, miner, signatures, metrics, fixtures, saved programs, result JSON. I applied each template in turn and kept the outputs that match a problem visible in the files. Outputs that merely renamed an existing function were dropped.

## Analysis

Subtraction: remove the compiled variant where it does not beat prose. The product still works, because the prose is the docstring of each signature.

Multiplication: copy the validation measurement many times by resampling its cases, so a difference gets an interval. Review 0.583 against 0.500 is one case in twelve. Also copy the reviewer: run compiled and prose side by side on a real lane and diff.

Task unification: `run_spike.py` already loads fixtures, preflights and scores; let one entry also run the tests and `eval_heldout.py`. Today adoption needs two commands, and `eval_heldout.py` loads whatever sits in `results/programs/`. That is how one file (`heldout-eval.json`, 0.807 compiled) and its log (0.742) came to describe different programs.

Attribute dependency: make an artifact's validity depend on the hash of its source brief and model. `compiled_prompts.md` records the model but no source hash.

Division: move evaluation out of the compile run in time, so it can be repeated without recompiling. `eval_heldout.py` already does this; the missing half is pinning which programs it read.

## Options considered

- Remove GEPA entirely. Partly done by defaults; not a new candidate.
- Remove train evaluation to save calls. Dropped: it shows overfitting.
- Bootstrap intervals (kept).
- Larger fixed val set instead of resampling. Complements it; see lead users.
- Source hash header, ledger, verify command, shadow run (kept).

## Considerations

Resampling 12 cases cannot create information; it only shows how little there is. A one command run that takes hours hides which stage failed unless each stage reports. A diff from one lane is an anecdote. None of the five rows has code in the directory today.

## Outcomes

| Candidate | Verdict |
|---|---|
| Bootstrap confidence interval on held-out deltas, because an 8-case val set ties at its ceiling | kept |
| Compiled artifact header carries a hash of its source prose brief; stale on mismatch | kept |
| Prose-wins ledger: when baseline ties or beats a compiler, delete the compiled variant | kept |
| One verify command: baseline, preflight, held-out eval, report | kept |
| Shadow run: compiled reviewer beside prose reviewer on a real lane, findings diffed | kept |

Five rows came from four templates: multiplication gave two (intervals and shadow run), subtraction the ledger, unification the verify command, attribute dependency the hash header. Division produced nothing new because the split already exists. Nothing from this lens was rejected.

## Discussion

This lens was the most productive for trust, not capability: it works on the measurement, which is where the spike is weak. It cannot propose anything that needs a new part, such as new case sources. Not in the pool: writing into `heldout-eval.json` a hash of each program file it loaded, so the log and result mismatch seen here cannot recur silently. Note also that `load_program` falls back to the baseline on a load failure and records it only in a `how` field that `summarise` ignores.

## Diagram

```mermaid
flowchart TB
  P["existing spike parts"] --> A["subtraction: drop variants that do not win"]
  P --> B["multiplication: resample cases, run two reviewers"]
  P --> C["task unification: one verify command"]
  P --> D["attribute dependency: validity tied to brief hash"]
  P --> E["division: evaluate apart from compile"]
  A --> A1["Prose wins ledger"]
  B --> B1["Bootstrap interval"]
  B --> B2["Shadow run"]
  C --> C1["Verify command"]
  D --> D1["Source hash header"]
  E --> E1["already present"]
```
