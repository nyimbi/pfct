# TRIZ: resources: DSPy spike (offline prompt compilation)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

List what already exists and goes unused: data, files, by-products and history. A capability built from them is cheap and specific to this repository. I sorted the spike's resources into files, signals, history and hardware. A resource counts only if it exists in the repository today or is produced by a run already.

## Process

I read `run_spike.py`, `metrics.py`, `eval_heldout.py`, the key lists of `run.json` and `run-expanded.json`, `uv.lock`'s presence, the logs' warnings and `docs/pfct/findings.yaml` through `mine_cases.py`. For each item I checked whether any code reads it. Unread items became the candidates to examine. Logs and results were treated as resources too, not only code.

## Analysis

Unused files: `uv.lock` is committed now (F24-1 closed by commit a7c6b2b), yet `run.json` records only `dspy_version`. A sha256 of the lock is one line and pins optuna and every transitive package too.

Unused signals: `metrics.py` writes feedback strings built from the gold floor ("adjacent but wrong: gold P1 because..."). The real gate library raises its own messages per defect, and only `FINDING_AXES` is imported from it. The docstring mentions the checker's `WEAK` regex; the code does not import it. Quoting `check_lane` output would give the reflection model the words the deployed agent will actually see.

Unused history: the floors live in `AGENTS.md` prose and again as Python in `severity_oracle`. The pool row speaks of floors from `lanes.py`, but the severity floors I found are in `AGENTS.md`; the resource is that text, and nothing binds the two copies today.

Unused by-products: per case `seconds` and LM history are collected or available and never totalled into token cost. Run logs hold the truncation warnings that would size a token budget.

The lock and the feedback text are the cheapest: both exist and need only to be read.

## Options considered

- Record the lock hash (kept).
- Record a `pip freeze` instead. Dropped: duplicates the lock and drifts from it.
- Bind oracle to floor text (kept).
- Parse the floors from `AGENTS.md` at run time. Rejected by me here: prose parsing is brittle; a clause match test is simpler.
- Gate messages as feedback (kept).
- Reuse run logs as replay recordings. Belongs to the 10x lens.

## Considerations

Many injected review defects (padding, minor weakness) trigger no pattern gate, so gate derived feedback would be empty for them. Feedback that quotes checker text may teach a model to avoid patterns rather than defects. A lock hash proves what was locked, not what was installed.

## Outcomes

| Candidate | Verdict |
|---|---|
| Lockfile hash and dspy version written into run.json provenance | kept |
| Metric labels derived from lanes.py floors so fixtures cannot drift from gates | kept |
| GEPA feedback strings built from real gate failure messages | kept |

Each row converts something already on disk into provenance or signal. Nothing from this lens was rejected; the weakest is gate feedback, because GEPA is currently off the default path after its reflection proposer failed to parse on this endpoint.

## Discussion

The lens found small items that no pain statement would surface, such as the docstring claiming a `WEAK` import that the code lacks (the README repeats it). That is a defect to fix, not a candidate. It is weak at value: a cheap resource is not therefore worth using. Not in the pool: writing the endpoint's usage fields next to each record in `eval_heldout.py`, which would give cost per case for the adoption rule's third condition.

## Diagram

```mermaid
mindmap
  root((unused resource))
    files
      uv.lock hash
      saved programs
    signals
      gate failure messages
      truncation warnings
    history
      floors in AGENTS.md
      reviewed findings
    by products
      per case seconds
      LM token usage
```
