# TRIZ trends of evolution: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

TRIZ observes that systems move along recurring lines: fixed to configurable to adaptive, one to many and back to one, open loop to closed loop, batch to continuous. Each engine function is placed on a line, and the next stage becomes a candidate.

## Process

I read the pool rows crediting this lens, then `cli.py` for how gates are registered and run, `core.py` for how results are held (the `Report` class) and how reads are cached. I placed four functions on a trend and named the next stage of each.

## Analysis

**Record keeping: stateless to event sourced.** `Report` holds failures, advisories, pending items and a pass count in memory and the process prints them. Nothing persists. The next stage is an appended record per gate and check with the tree state, so a claimed green can be looked up later. The harness practice the lane cites already works this way.

**Registration: hand list to self-describing.** `cli.py` has a `GATES` tuple of 17 name and function pairs, and `COMMANDS` is derived from it plus nine extra names. That is already one step past a hand-written dispatch chain. The next stage is a row that also carries order, inputs, phase and cacheability, so other features read it instead of repeating it.

**Execution: batch to continuous.** Each call starts Python, reads files and exits. `_TEXT_CACHE` and `_YAML_CACHE` are keyed by path, modification time and size, which is exactly the invalidation a long-lived watcher would need. The next stage is warm, incremental checking.

**Feedback: open to closed loop.** A failure prints and stops. The next stage feeds results back into what runs next, which the advisory promotion and resume candidates do; they are credited to other lenses.

## Options considered

I also considered the rigid to field-driven line (learned rules replacing fixed ones) and dropped it, since requirement 1 demands deterministic verdicts. Many to one (folding all gates into one pass) would save start-up work but loses the per-gate commands that the harness contract exposes.

## Considerations

The watch mode's value depends on cold run time. My single timing of the `research` gate today was about one second of wall time, which is one gate on one machine and says nothing about `all` on a large tree. A journal inside the repository also creates a file that two agents can conflict on.

## Outcomes

| Candidate | Verdict |
|---|---|
| Append-only verdict journal per run: gate, check id, result, tree fingerprint, so any green is replayable | kept |
| Gate registry: gates self-register with metadata and the CLI command list derives from it | kept |
| Watch mode keeping parsed artifacts warm between agent edits | assumption: probe cold versus incremental latency on this repo; worthwhile only if cold exceeds 2s |

Two rows were kept because their next stage answers a named pain: the journal answers dead sessions and unreplayable greens, the registry answers feature code that would otherwise keep its own gate lists. Watch mode stays an assumption until cold latency is shown to matter.

## Discussion

The registry trend is partly behind us: the row's first test (replace a hand-written `COMMANDS` list) describes code that already derives from `GATES`. The remaining work is the metadata.

**Not in the pool:** record the per-gate duration in the journal, which gives the runtime budget candidate its variance data for free.

## Diagram

```mermaid
timeline
  title Engine functions on evolution trends
  Record : in-memory Report : next appended verdict journal
  Registration : GATES tuple : next rows with inputs and phase
  Execution : one-shot CLI : next warm watch mode
```
