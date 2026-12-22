# TRIZ Ideal Final Result: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

The Ideal Final Result describes the job done with no added system, cost or harm, then asks which resources already present get closest. For a gate engine the job is a verdict that can be trusted, so the ideal is a verdict whose trustworthiness needs no separate evidence: the checker shows by itself that it could not have answered differently.

## Process

I read the SOTA requirement 1 (identical inputs give identical verdicts) and the theory table row on determinism in the lane, then `core.py` for hidden inputs: the read caches, `parallel_workers`, and the set and glob handling. I read `check_recheck` for the one place verdicts depend on the machine.

## Analysis

The lane claims verdict = f(artifact tree) with no hidden state. The code shows where that function has other arguments. `parallel_workers` reads `PFCT_PARALLEL`. `run_phases` reads `PFCT_FRONTIER_ONLY`. `check_recheck` runs commands with the caller's environment, so `LANG` can change how `sort` orders output that an `expect` compares. Python's hash seed changes set iteration order, which matters wherever a message is built from a set without sorting; many sites in `core.py` and `cli.py` sort, and I did not audit them all.

**Today:** determinism is asserted, and supported by the suite giving the same result when run.

**Intermediate:** run each gate twice in fresh processes with different hash seed, locale and worker count, and compare the report bytes. That turns the claim into an observation on every run that asks for it.

**Ideal:** the verdict carries its own proof at no extra cost, because every input is listed (file hashes, environment variables read) and nothing outside that list can reach a gate. A second run is then redundant by construction.

The distance between intermediate and ideal is an input manifest, which is the same object the cache and journal candidates need.

## Options considered

I considered static linting for unsorted iteration (cheap, catches one cause), freezing the environment inside the engine (removes causes but proves nothing), and the double run (catches any cause that shows up in two trials). The double run was preferred as the first step because it tests the property itself.

## Considerations

A double run costs a second pass over all 17 gates and must not sit in the hook path. Two trials cannot prove absence of nondeterminism; a race that appears once in a hundred runs passes. `recheck` should be compared with its environment held fixed, or the proof will blame the engine for the target's behaviour.

## Outcomes

| Candidate | Verdict |
|---|---|
| Determinism self-proof: run every gate twice under varied env and locale and byte-compare reports | kept |

The ideal ("the gate proves it cannot be nondeterministic") is stronger than what the kept row delivers. The row is the reachable intermediate: it samples variation in seed and locale and byte-compares. It was kept because it needs only subprocesses and stdlib.

## Discussion

The lens added a direction the others lack: make inputs enumerable rather than test outputs more. It says little about usability.

**Not in the pool:** have each gate declare the environment variables and file globs it reads, and fail a test when it touches anything else.

## Diagram

```mermaid
flowchart LR
  T["today: determinism asserted in the lane"] --> M["intermediate: double run, byte compare"]
  M --> I["ideal: verdict lists all its inputs, second run unnecessary"]
  H["hidden inputs: env vars, locale, hash seed"] -.-> T
```
