# Lead users and workarounds: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Lead users build their own fix before a product offers one, so a workaround shows both the need and a working design (von Hippel). The users of this engine are the agents and operators of PFCT runs, and their workarounds show in protocol text, lane blocks and configuration.

## Process

I looked for workarounds in files I opened: the lane's Verification block, `ci.toml`, `cli.py` and `DEBT.md`, and the environment switch in `run_phases`. I found no usage logs or forum reports and count no users; each workaround below is one instance in this repository.

## Analysis

**Workaround 1: run only part of the checks.** `cli.py` offers `--frontier-only`, and `run_phases` honours `PFCT_FRONTIER_ONLY`, described in its comment as a mid-run fast path. Someone needed cheaper checks between edits and built it for phases. The product form is to choose gates by which inputs changed.

**Workaround 2: declare what each check reads.** `ci.toml` gives every gate a `touches` list so the runner can skip unaffected gates. The engine's own gates have no such list, so the outer tool can only treat `pfct_check.py` as a whole.

**Workaround 3: hand-written checking commands in lanes.** This lane ends with a fenced block of three shell lines for a reviewer to run, one trimmed with `tail -3`. The product form is for the `lanes` gate to parse, and on request run, those blocks. Testing the idea against the grammar now: two of the three lines start with `python3`, which `_argv_is_read_only` refuses. Only the `rg` line passes, and `rg` itself is permitted with argument rules.

**Workaround 4: stay in one process.** The read caches in `core.py` exist because gates reread the same files within one `all`. A watch mode would extend that across edits.

## Options considered

I considered treating `--strict` as a workaround (it is a designed feature), and the vendored `llocal-ci` as one (it replaced a CI service that never ran, F-KIT-29, but says nothing about the engine itself). The test applied was whether someone built something to get around a limit of the engine.

## Considerations

One repository and one maintainer is a thin sample and tends to confirm existing habits. The lane block row's must-be-true says the kit's blocks fit the allowlist once redirects are dropped; for this lane that is false, so either the grammar gains test runners or the blocks change.

## Outcomes

| Candidate | Verdict |
|---|---|
| Pre-commit mode runs only the gates whose input files changed | kept |
| Lane Verification gates blocks executed through the allowlist by the lanes gate | kept |
| Watch mode keeping parsed artifacts warm between agent edits | assumption: probe cold versus incremental latency on this repo; worthwhile only if cold exceeds 2s |

Both kept rows turn a visible habit into an engine feature: partial runs and hand-run lane commands. Watch mode has a weaker trace (only the caches) and waits on a latency probe.

## Discussion

The lens earned its place by producing a concrete counterexample to one row's assumption. It cannot see users outside this repository.

**Not in the pool:** give engine gates a `touches` list in the same shape as `ci.toml`, so one declaration serves the outer runner, the cache and changed-only mode.

## Diagram

```mermaid
flowchart LR
  w1["workaround: frontier-only env switch"] --> p1["run gates whose inputs changed"]
  w2["workaround: ci touches globs"] --> p1
  w3["workaround: hand-run lane commands"] --> p2["lanes gate checks Verification blocks"]
  w4["workaround: per-process read cache"] --> p3["watch mode"]
```
