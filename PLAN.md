# Two roots

A run writes to three directories in the target repository, and, in the final phase only, to the source it just reviewed.

| Root | Purpose | Lifetime |
|---|---|---|
| `docs/pfct/` | Evidence and diagnosis. What is true, measured, with commands. | Immutable history. A re-run overwrites its own outputs; findings keep status and history |
| `docs/plans/pfct/` | Prescription and execution. What will be done, in what order, proven how. | Living. Delivery edits it; regeneration preserves hand edits |
| `docs/research/` | Findings, sources, downloads. One folder per topic, raw bytes included. | Shared with the rest of the repository |

The run writes to the three roots above and nothing else. Source edits are permitted only in Phase 10, under `EXECUTION.md`, and only through that phase's gates.

## The one rule

**Plan content is derived, never invented.** Every plan item cites at least one finding ID from `findings.yaml` or one capability key from `capability-taxonomy.yaml`. An item that cites neither is an opinion, and `pfct_check.py plans` rejects it.

## Phases 8, 9, 10

| Phase | Name | Output | Gate |
|---|---|---|---|
| 8 | Plan composition | `plan.yaml`, `items/<id>.md`, `W-<nn>.md`, `milestones.md` | `plans` |
| 9 | Rationalization | the same files, corrected and verified against the codebase | `plans --strict`, `reviews` |
| 10 | Execution | source changes, one commit per item, `execution/todo.yaml` | `execution` |

Phases 8 and 9 are still diagnosis: no source is touched. Phase 10 is the only write to the repository's own code.

## Depth contract

A plan item is finished when a junior engineer can implement it without making a technical, architectural, structural, or algorithmic decision. That is a high bar, and it is the point: decisions deferred to implementation are decisions nobody reviewed.

The test is falsifiable. For every item, ask: **what could this engineer still get wrong?** Any answer that is not a typo or a naming preference means the item is incomplete.

An item therefore specifies:

| Decision class | Must be closed in the item |
|---|---|
| Technical | library, version, runtime, storage, transport, encoding |
| Architectural | module boundary, dependency direction, sync or async, where state lives |
| Structural | file paths, function names, signatures, type shapes, schema DDL |
| Algorithmic | the algorithm, its complexity, why it beats the alternatives, edge cases |

"Use a standard approach" closes nothing. Naming the algorithm, its data structure, and its failure behaviour closes it.

## Item files

Each plan item has one file, `docs/plans/pfct/items/<id>.md`, with these sections. Shape in `schemas/plan-item.example.md`.

| Section | Content | Machine check |
|---|---|---|
| `## Context and evidence` | finding IDs, evidence IDs, the measured state being changed | cites one of the item's findings or capabilities (checker) |
| `## Target state` | what exists after, stated as observable facts | non-empty |
| `## Decisions closed` | table: decision, chosen, rejected, why | at least two rows (checker) |
| `## Files touched` | exact paths, marked new or modified | path exists, or marked new (checker) |
| `## Interfaces` | types, signatures, DDL, wire formats, verbatim | non-empty |
| `## Algorithm and complexity` | the algorithm, its complexity, alternatives rejected | cites an archived source by path or source id (checker) |
| `## Implementation steps` | ordered, no branches, no "consider" | non-empty |
| `## Tests` | exact cases with expected values | non-empty |
| `## Migration and rollback` | forward and back, in order | non-empty |
| `## Acceptance` | runnable command or measurable outcome | contains the `exit_test` from `plan.yaml` (checker) |

The gate rejects an item containing `TBD`, `TODO`, `to be decided`, `choose between`, `as appropriate`, or `if needed` outside a code fence. Those are the words that move a decision from the plan to the implementer. (`either ... or` is deliberately not banned: rejected-alternative prose is legitimate writing, and policing it produced false positives.)

## Rationalization (Phase 9)

Phase 8 drafts. Phase 9 attacks the draft and proves it against the code it claims to change. Six passes, each recorded in `docs/plans/pfct/rationalization.md`:

| Pass | Question | Failure it catches |
|---|---|---|
| Completeness | Does every finding, capability, quality failure, and file disposition trace to an item (exemptions only by fixed/disputed/unverifiable status with evidence)? | a finding, feature, or correction with no work |
| Correctness | Does each `Files touched` path exist, or is it marked new? Do the named symbols exist? | a plan against a file that moved |
| Implementability | Can every step be executed without a decision? | the depth contract, section above |
| Reliability | Does each item state what happens when its dependency fails, is slow, or is unavailable? | a happy-path design |
| Robustness | Does each item state its failure modes and how they surface? | silent failure, the thing lane 12 exists for |
| Detail | Do the tests pin exact values, not shapes? Does the item reuse existing helpers instead of duplicating them, add an abstraction with a single caller, or introduce a dependency the task does not require? Are its lint, typecheck, and test commands ones the repo actually defines (resolved in Correctness), so quality evidence is runnable rather than aspirational? | a test that cannot fail; slop specified into the plan; quality gates that exist only in the plan's prose |

Completeness walks four ledgers, and the walk is recorded, not remembered:

1. **Findings, all severities.** Every finding that needs development has an item, P0/P1 included and P3 included (gate-enforced at every severity). The only exemptions are status-based and evidenced: `fixed` (work landed), `disputed` (evidence says not a defect), `unverifiable` (named manual checks). There is no deferral disposition: recording an uncovered finding in `rationalization.md` does not excuse it, it documents a gate failure.
2. **Capabilities.** Every capability-model entry below frontier/beyond reaches an item or a finding (capability gate), optional included: sequencing is plan order, never omission.
3. **Quality and theory failures.** Every quality-bar `fail` and every theoretical-conformance divergence in a lane traces to a finding or capability that has an item, because those sections exist to create work, not commentary.
4. **File dispositions.** Every `correct`/`optimize`/`improve`/`enhance` row in a lane's file-by-file table cites a finding id or a capability key (gate-enforced), so per-file corrections cannot evaporate between lane and plan.

`rationalization.md` carries exactly six sections, one per pass, with the mandated headings `## Completeness`, `## Correctness`, `## Implementability`, `## Reliability`, `## Robustness`, `## Detail`, each recording what was checked, what was found, and what changed. `plans` (any mode) fails on any finding that needs development and has no item, recorded or not; `plans --strict` additionally fails without the file or any section.

The codebase verification is mechanical where it can be: read every path, resolve every symbol, run every `exit_test` and confirm it executes. An exit test that errors because the binary is missing is a defect in the plan, not in the code.

## Regeneration and execution

The brief for the review is `PROMPTS.md` 14: six passes, each against the codebase, each recording what was found and corrected.

On a re-run:

- `plan.yaml` items keep `owner`, `status`, and any `execution` block.
- Items whose findings are all `fixed` are marked `closing`, not deleted.
- Items that no longer trace are marked `orphaned: true`, excluded from execution ordering, and carried in the todo as `blocked` with that blocker; the rationalization records why they no longer trace. No human decision is awaited (see `AGENTS.md` Autonomy contract).
- Item IDs are stable across regenerations, keyed by their primary finding or capability trace; renumbering an item breaks its todo history, commits, and ledger joins, and is a regeneration defect.
- `closing` items (all findings already `fixed`) are carried in the todo as `skipped` with blocker `closing: findings fixed in prior run`, so the execution gate's id-set equality holds without re-executing landed work.
- `items/<id>.md` is regenerated for generated sections and preserves `## Notes from delivery`.
- `rationalization.md` is overwritten; `execution/` is append-only.

## Why separate roots and not one

The audit trail has to stay reproducible: same tree, same evidence, same findings. A work board cannot: owners, dates, and status move daily, and folding that churn into the artifacts the review is judged on would make the review unverifiable.

Separating them means `docs/pfct/` can be committed as the record of a review, while `docs/plans/pfct/` can be edited by people who will never read the review.

## Precondition note

Intake fingerprints the tree outside the three write roots (`docs/pfct/`, `docs/plans/pfct/`, `docs/research/`) and records the hash and the dirty path list in `intake.yaml`. There is no clean-tree requirement and no precondition count to print 0: a dirty tree at intake is recorded, not rejected. What the fingerprint proves is narrower and stronger: at the end of Phase 9, `plans` recomputes it and fails if it moved, so phases 0 to 9 changed nothing outside their roots.

During Phase 10 the tree is expected to be dirty, on the `pfct/<run-id>` branch. That is why the scope gate for execution lives in `EXECUTION.md` (one commit per item, declared files only) rather than in the intake fingerprint.
