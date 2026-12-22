# Working backwards: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Write the release announcement for the engine as it should be in a year, then the hard questions a user would ask. Every question without a good answer is a candidate. The reader of this release is an agent operator who must believe a green run they did not watch.

## Process

I drafted the release from J-1 and pain P-1, wrote questions, and answered each from `cli.py`, `core.py`, `verify.py` and `ci.toml`. The questions are mine; no user was interviewed. Answers marked partly or no answer were then matched to pool rows.

## Analysis

**Release (draft).** "pfct-check now shows its work. Every green can be traced to the run that produced it, every gate has been seen to fail, and any failure explains itself. For operators who sign off runs they did not watch."

**Questions and today's answers.**

Which run passed this, and on what tree? No answer: `Report` is printed and discarded; `_complete` markers and `git.yaml` record milestones, not per-check results.

How do I know this gate can fail? Partly: `ci.toml` falsifies four CI gates and the suite has failure fixtures; no command proves it for each of the 17 gates on demand.

Why did this check fail? The message and ref prefix; the rule's reason lives in protocol files the reader must find.

Can a ledger run code on my machine? Only read-only programs; the environment is inherited.

Is a done item's test result real? Its format is checked, not its truth.

Which engine version judged? Not recorded in the report.

Can you verify last week's commit? Only by checking it out.

The first three weak answers map to the three credited rows.

## Options considered

Weighed as release headlines: speed (no evidence of complaint), CI integration (other lenses), and provable verdicts. The last fits pain P-1, the one the lane names as driver. A headline was chosen by whether the named reader would act differently because of it.

## Considerations

A release written by the builder tends to ask questions the roadmap already answers. The journal's answer to "which run" holds only if nobody edits it, and the agent being checked can. It raises the cost of a false claim without preventing one.

## Outcomes

| Candidate | Verdict |
|---|---|
| Append-only verdict journal per run: gate, check id, result, tree fingerprint, so any green is replayable | kept |
| Selftest subcommand mutates a golden tree and proves each gate fails on its defect class | kept |
| An `explain` command, given a check id, prints the spec section, the rule's reason and a passing and failing example | kept |

Each row is the capability that would turn a weak answer into a good one: journal for "which run", selftest for "can it fail", explain for "why". All were kept because each answer matters to the reader named in the release.

## Discussion

Questions beyond the three produced rows that other lenses own, a useful cross-check on coverage. The lens says nothing about cost.

**Not in the pool:** a one-page run certificate composed from the journal, listing gates, counts, skipped checks and engine hash, which is what the release actually promises the operator.

## Diagram

```mermaid
sequenceDiagram
  participant O as Operator
  participant E as Engine
  E->>O: release: green you can trace
  O->>E: which run passed this
  E-->>O: verdict journal
  O->>E: can this gate fail
  E-->>O: selftest mutations
  O->>E: why did it fail
  E-->>O: explain command
```
