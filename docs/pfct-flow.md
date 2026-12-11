# How a PFCT run works

This document describes the process a PFCT run follows, from the operator's request to the completed plan and the executed items. It is a map of the kit as written: each step names the spec that defines it and the gate that checks it. Where the kit's documents disagree with each other or with the validator, the disagreement is recorded in the last section rather than resolved here.

A run has four layers:

1. **Intake** decides every input the run needs, without asking anyone.
2. **Evidence phases 0 to 7** measure the target repository and write what is true about it.
3. **Prescription phases 8 and 9** turn the findings into a plan and then attack that plan.
4. **Execution, phase 10** implements the plan, one commit per item, on a dedicated branch.

The validator, `bin/pfct_check.py`, checks each layer. The agent does the work. The validator never runs a phase itself.

## The flowchart

```mermaid
flowchart TD
    OP["Operator: do a PFCT on this repo"] --> INT
    INT["Intake: fingerprint tree, stack, credentials, constraints, prior research, competitors, jobs"] --> IG{"Intake check passes?"}
    IG -- no --> FIXI["Fix the field, or take the documented default and mark dependents provisional"] --> P0
    IG -- yes --> P0

    P0["Phase 0: inventory and users"] --> G0{"Phase 0 check passes?"}
    G0 -- yes --> M0["Write _phases/0.done, status passed"] --> P1
    G0 -- no --> R0["Decide: retry differently, or move on as degraded (decision: move_on)"] --> P1
    P1["Phase 1: control matrix"] --> G1{"Phase 1 check passes?"}
    G1 -- yes --> M1["Write _phases/1.done, status passed"] --> P2
    G1 -- no --> R1["Decide: retry differently, or move on as degraded (decision: move_on)"] --> P2
    P2["Phase 2: production evidence"] --> G2{"Phase 2 check passes?"}
    G2 -- yes --> M2["Write _phases/2.done, status passed"] --> P3
    G2 -- no --> R2["Decide: retry differently, or move on as degraded (decision: move_on)"] --> P3
    P3["Phase 3: lane plan"] --> G3{"Phase 3 check passes?"}
    G3 -- yes --> M3["Write _phases/3.done, status passed"] --> P4
    G3 -- no --> R3["Decide: retry differently, or move on as degraded (decision: move_on)"] --> P4
    P4["Phase 4: cross-cutting lanes 10 to 19"] --> G4{"Phase 4 check passes?"}
    G4 -- yes --> M4["Write _phases/10.done to 19.done"] --> P5
    G4 -- no --> R4["Decide: retry differently, or move on as degraded (decision: move_on)"] --> P5
    P5["Phase 5: domain lanes 20 onward"] --> G5{"Phase 5 check passes?"}
    G5 -- yes --> M5["Write _phases/20.done onward"] --> P6
    G5 -- no --> R5["Decide: retry differently, or move on as degraded (decision: move_on)"] --> P6
    P6["Phase 6: architecture synthesis"] --> G6{"Phase 6 check passes?"}
    G6 -- yes --> M6["Write _phases/6.done"] --> P7
    G6 -- no --> R6["Decide: retry differently, or move on as degraded (decision: move_on)"] --> P7
    P7["Phase 7: roadmap, completion report, reviews"] --> G7{"Phase 7 check passes?"}
    G7 -- yes --> M7["Write _phases/7.done, then _complete last"] --> P8
    G7 -- no --> R7["Decide: retry differently, or move on as degraded (decision: move_on)"] --> P8

    P8["Phase 8: draft the plan"] --> G8{"plans gate passes?"}
    G8 -- yes --> P9
    G8 -- no --> R8["Repair the failing items, amend them, then continue"] --> P9
    P9["Phase 9: six rationalization passes"] --> G9{"plans --strict passes?"}
    G9 -- yes --> PRE{"Phase 10 preconditions hold?"}
    G9 -- no --> R9["Rerun the failing pass; record what changed"] --> PRE
    PRE -- no --> REP["Repair: rerun a Phase 9 pass, or re-baseline with a disclosure"] --> LOOP
    PRE -- yes --> LOOP["Phase 10: for each item in dependency order"]
    LOOP --> ITEM["Search first, baseline, implement, test, slop audit, one commit"]
    ITEM --> EG{"Execution gate passes for the item?"}
    EG -- no --> FIXE["Fix the todo entry before the next item"] --> ITEM
    EG -- yes --> MORE{"More items?"}
    MORE -- yes --> LOOP
    MORE -- no --> RPT["Execution report: Run status line"]
    RPT --> ST{"Run status"}
    ST -- "complete" --> DONE["Run complete"]
    ST -- "complete with degradation" --> DONE
    ST -- "blocked" --> BLK["Run blocked: no item done, blocker named in the report"]
```

The flowchart shows the whole run. No check holds it: a failed intake check, phase check, precondition, or plan gate gets a decision: retry differently, or move on with a disclosure, and the run continues. The only node that can end the run blocked is the `Run status` line in the execution report, and it is `blocked` only when no plan item was completed.

## Intake

Intake runs before Phase 0. It is the only step that reads the operator's environment to decide how the run will behave. Its record is `docs/pfct/intake.yaml`, and its check (`pfct_check.py intake`) is run before Phase 0. A failing check is repaired or defaulted, and Phase 0 starts regardless. Source: `INTAKE.md`.

1. **Tree and prior state.** Confirm the target is a git working tree. Record the dirty baseline without requiring a clean tree. Create the run branch `pfct/<run-id>` and fingerprint every path outside the three write roots, so the `plans` gate can later prove the tree did not move. If a prior `_complete` exists, take the recheck route instead of a silent re-run.
2. **Stack resolution.** Walk the detection ladder over the manifests, lockfiles and entry points. Each derived field carries a `source` and a `confidence`. `unknown` is preferred to a guess.
3. **Credential discovery.** Look for a database or fleet credential through a fixed ladder: a pinned path, repository conventions, a local password-store lookup (`pass`). Each candidate is verified with a read-only query. The record stores where the credential came from and whether it worked. The value is never written, printed or echoed. If nothing works, the run falls back to static evidence and records the coverage debt.
4. **Constraints.** Read `config/CONSTRAINTS.md` if present. Otherwise infer constraints from the repository.
5. **Prior research inventory.** Search `docs/research/`, `docs/adrs/` and `docs/architecture/` for earlier work. Record each topic's path, kind and intended use, so that competitor research is not bought twice.
6. **Competitive landscape.** Run the deep-research procedure in nine stages (`DEEP-RESEARCH.md`): interpret the market, decompose into sub-questions, plan searches and inclusion criteria before running them, execute with credibility scoring, ground in standards, quantify with units and dates, synthesize, and report with a PRISMA flow. If no admissible competitor is found, the landscape is recorded as `unproven`. The run never invents a market.
7. **Core jobs.** Derive the jobs the product serves from the README quickstart, the docs, or the OpenAPI operation tags.

Intake never blocks on a human. Every decision it cannot make from the repository is taken from a documented default, recorded with its source, and marks its dependent artifacts `provisional: true`.

```mermaid
flowchart TD
    S1["1 Tree and prior state: fingerprint, dirty baseline, branch pfct/run-id"] --> S2
    S2["2 Stack resolution: detection ladder over manifests and entry points"] --> S3
    S3["3 Credential discovery: pinned path, conventions, pass lookup"] --> CR{"Credential verified read-only?"}
    CR -- yes --> S4
    CR -- no --> DEG["Static fallback, record coverage debt"] --> S4
    S4["4 Constraints: CONSTRAINTS.md, else inferred"] --> S5
    S5["5 Prior research inventory: docs/research, adrs, architecture"] --> S6
    S6["6 Competitive landscape: nine-stage deep research"] --> S7
    S7["7 Core jobs: README, docs, OpenAPI tags"] --> IG{"pfct_check.py intake exits 0?"}
    IG -- no --> FIX["Fix the derived field, or take the documented default and record its source"] --> P0["Phase 0 begins"]
    IG -- yes --> P0["Phase 0 begins"]
```

## Phases 0 to 7: evidence

Each phase writes artifacts under `docs/pfct/`, then the validator checks them. A phase that fails its check gets a decision: retry differently (up to two retries), or move on. Moving on writes the marker with `status: degraded`, `decision: move_on`, and a `reason`, and the run continues. Every later phase still runs. Completion is recorded as a marker, `docs/pfct/_phases/<n>.done`, holding the phase number, a timestamp, an input hash over the phase's files, and the gate output. The markers make a run resumable, so a successor session starts at the first phase without a marker.

### Phase 0: inventory and users

- **Writes:** `00-inventory.yaml` and `00-inventory.md`, which measure the platform's size and shape, from the domain map in `DISSECTION.md`. `00-users.yaml`, which records segments, jobs and pains, each with its evidence and a strength, following `USERS.md`.
- **Why it exists:** no lane may claim an ergonomic or innovative verdict before the users are named.
- **Gate:** the phase 0 checks (`phase0` in `pfct_gates/phases.py`).

### Phase 1: control matrix

- **Writes:** `01-controls.yaml` and `01-controls.md`, a file-level control matrix with its two inverse signals: controls that exist without a caller, and callers that reach no control.
- **Gate:** the phase 1 checks (`phase1` in `pfct_gates/phases.py`).

### Phase 2: production evidence

- **Writes:** `02-prod-evidence.md` and one `evidence/<session>.yaml` per read-only session. The file records what production contains and the raw queries that proved it.
- **Permitted access:** read-only SQL only (`SELECT`, `EXPLAIN`, `SHOW`, `\d`, `information_schema`, `pg_catalog`), plus the read-only fleet and SSH commands listed in `AGENTS.md`. No write statement reaches a deployed instance.
- **When access fails:** the phase records the refusal and the static fallback in `coverage-debt.md`. Dependent items become `blocked` with a reason. The run continues.
- **Gate:** the phase 2 checks (`phase2` in `pfct_gates/phases.py`).

### Phase 3: lane plan

- **Writes:** `03-lanes.yaml` and `03-lanes.md`. The dissection from phase 0 becomes reviewable parts. Each domain is scored into one of four bands using sensitivity (from data classes and `config/sensitivity.yaml` overrides), user impact, and the other scoring factors in `DISSECTION.md`. The scoring fixes which domains get a deep lane.
- **Gate:** the phase 3 checks (`phase3` in `pfct_gates/phases.py`).

### Phase 4: cross-cutting lanes 10 to 19

Each lane is one technique applied to the whole platform. Each writes `1N-<name>.md` and then its marker.

| Lane | File | Question it answers |
|---|---|---|
| 10 | `10-core-platform.md` | Census and shape of the platform |
| 11 | `11-api-contract.md` | Does the API contract match what is served? |
| 12 | `12-silent-failures.md` | Where do errors vanish without a signal? |
| 13 | `13-migrations.md` | Do migrations and the applied ledger agree, and who owns each object? |
| 14 | `14-gates.md` | Do the project's own gates run, and do they catch anything? |
| 15 | `15-deploy.md` | Deploy topology, activation proof, dependency posture |
| 16 | `16-pipelines.md` | Pipeline stage tracing and drop-off |
| 17 | `17-indexes.md` | Index inventory and query plans |
| 18 | `18-page-audit.md` | State coverage and the worst offenders at scale |
| 19 | `19-visual-review.md` | Rendered review by route and viewport, and a design token census |

Each lane follows `LANES.md`, and the commands it runs come from `TECHNIQUES.md`. A command outside the read-only allowlist must be recorded as such. Each lane's marker is `_phases/10.done` through `_phases/19.done`.

- **Gate:** the phase 4 checks, which require each lane file and marker. The lane checks in `pfct_gates/lanes.py` then require the lane's sections, its measured tables, its findings in the four-axis form, and its theory and conformance tables.

### Phase 5: domain lanes

- **Writes:** one `NN-<domain>.md` per domain lane named in `03-lanes.yaml`, for example `20-shop.md`. Each lane has a marker `_phases/NN.done`.
- **Content:** the lane's measured findings and gap analysis, its architecture and control flow with rendered diagrams, its innovation analysis, and its quality bar. Each finding row carries the four-axis severity (exploitability, data class, reversibility, blast radius) in its Area column.
- **Research:** domain claims that rest on a standard or a market are archived under `docs/research/<slug>/`, with sources in `sources.yaml` and copies under `sources/`.
- **Gate:** the phase 5 checks (`phase5` in `pfct_gates/phases.py`), with the lane checks above applied to each domain lane.

### Phase 6: architecture synthesis

- **Writes:** `90-architecture.md`, with a mermaid dependency graph rendered to an SVG under `diagrams/`. `90-services.yaml`, one record per service with its owner. `90-dedup.yaml`, the dedup audit at platform level. `91-workstreams.md`, the grouping of fixes into workstreams.
- **Dedup rule:** capabilities are not merged by name similarity alone. The `verify` gate flags a merge that rests on name similarity, and a reviewer reads each merge to confirm it keeps the meaning of both capabilities (`VERIFY.md`, Phase 6).
- **Graph:** the mermaid graph is drawn from the phase 0 dependency edges, not from memory of the lanes (`PROMPTS.md`, section 17).
- **Gate:** the phase 6 checks (`phase6` in `pfct_gates/phases.py`).

### Phase 7: roadmap, completion, and reviews

- **Writes:** `99-roadmap.md`, `README.md` with the run's verdict (for example "Complete with degradation"), `99-completion-report.yaml`, `governance.yaml`, `sources.yaml`, `manual-checks.md` (findings the commands cannot decide), `disclosures.md`, `out-of-scope.md`, and `reviews.yaml`.
- **Findings:** `findings.yaml` is the ledger. Every finding carries a `verify_cmd` that exits 0 while the defect is present, an `expect` that describes the post-fix state, a status, a history, and `evidence_ids` that point at a measured record. A finding whose command cannot decide goes to `manual-checks.md` with `verify_cmd: manual`.
- **Reviews:** `reviews.yaml` holds one judgement per phase and per lane, with a verdict, the checks the reviewer made, a residual risk, and the defects found and fixed. A review that found nothing is unfinished. The review gate fails a phase whose verdict is `fail` or whose `found` list is longer than its `fixed` and `deferred` lists.
- **Completion:** `_complete` is written last, after every other gate passes, with a `tree_hash` over the phase's files. A run that has `_phases` markers but no `_complete` is not complete.

### Capability and research gates, across phases 0 to 9

Two model layers run alongside the phases rather than inside one of them.

- **Capability model.** `capability-taxonomy.yaml` lists the capability keys, each introduced by a lane. `capability-model.yaml` lists each capability with its importance, class, statement and four enumerations (standards, competitors, literature, incidents), recorded as true or false even when false. The capability gate checks the join between the taxonomy and the model, the hygiene and management clusters, and the thresholds for evidence and for differentiation.
- **Research.** Each topic folder under `docs/research/` has a `README.md`, and each source has an archived copy and an entry in `sources.yaml`. `findings.yaml` records the research findings with their support status. The research gate (`check_research` in `pfct_gates/research.py`) checks the archive and the findings register.

## Phase 8: plan

Phase 8 turns the findings into work. It writes `docs/plans/pfct/plan.yaml`, one `items/<id>.md` per plan item, the workstream files `W-<nn>.md`, `milestones.md`, and `README.md`. The plan's content is derived from findings and capabilities. A plan item that cites neither is rejected.

Each item file has these sections, and the plans gate checks each one:

| Section | Requirement |
|---|---|
| Context and evidence | Cites at least one of the item's findings or capabilities |
| Target state | Observable facts after the change |
| Decisions closed | A table of decision, chosen, rejected, and why, with at least two rows |
| Files touched | Exact paths, each marked new or modified |
| Interfaces | Types, signatures, DDL or wire formats, verbatim |
| Algorithm and complexity | The algorithm, its complexity, the rejected alternatives, and a cited archived source |
| Implementation steps | Ordered, with no branches |
| Tests | Exact cases with expected values |
| Migration and rollback | Forward and back, in order |
| Acceptance | Contains the item's `exit_test` from `plan.yaml` |

The gate rejects an item containing `TBD`, `TODO`, `to be decided`, `choose between`, `as appropriate`, or `if needed` outside a code fence. The depth contract is that a junior engineer can implement the item without making a technical, architectural, structural or algorithmic decision.

## Phase 9: rationalization

Phase 9 attacks the draft and proves it against the code it claims to change. It writes `docs/plans/pfct/rationalization.md` with six passes:

1. **Completeness.** Every finding, capability, quality failure and file disposition traces to an item, or is exempt by a fixed, disputed or unverifiable status with evidence. The walk covers four ledgers, and each walk is recorded.
2. **Correctness.** Each `Files touched` path exists or is marked new. Each named symbol exists.
3. **Implementability.** Every step can be executed without a decision.
4. **Reliability.** Each item states what happens when its dependency fails, is slow, or is unavailable.
5. **Robustness.** Each item states its failure modes and how they surface.
6. **Detail.** Tests pin exact values, not shapes. The item reuses existing helpers, adds no abstraction with a single caller, and introduces no dependency the task does not require.

The gate `plans --strict` must exit 0. The plan is then committed as `pfct: rationalization`.

## Phase 10: execution

Phase 10 is the only phase that edits the repository's own source. It starts only when four preconditions hold: `plans --strict` exits 0, the intake fingerprint still matches outside the docs roots, the branch `pfct/<run-id>` is checked out, and `docs/plans/pfct/execution/todo.yaml` has one entry per plan item.

For each item, in dependency order and never in plan order:

1. **Read.** Read the item in full, read its `Files touched`, and read the two nearest analogous files. The surrounding code sets the style. Search first: find the helper, algorithm or pattern the item would otherwise reimplement.
2. **Start.** Set the todo entry to `in_progress`, increment `attempts`, and record a `baseline_output` by running the touched area's existing tests. A failure that was already there is never mistaken for one the item caused.
3. **Implement.** Follow the steps exactly, with the smallest diff that satisfies the item. If the plan and the code disagree, amend the item and record the deviation before any further change ("when the plan is wrong").
4. **Verify.** Run the item's tests, then its `exit_test`, then the repository's own lint and typecheck commands. Record the output in `exit_output`, and record the fact when the repository defines no such commands.
5. **Audit for slop.** Read the diff line by line against the slop table: hallucinated surface, duplication, scaffold debris, over-abstraction, boilerplate, test slop and style drift. Fix what it finds before committing, because a fix after commit would break the one-commit rule.
6. **Commit.** Only when `exit_test` passes, commit only the item's declared files, with the message `pfct(<id>): <title>`. Append the short sha to `docs/pfct/git.yaml`.
7. **Record.** Set `status: done`, record the short sha and `exit_output`.
8. **Check.** Run `pfct_check.py execution`. A failure is fixed in the todo entry before the next item starts.

```mermaid
flowchart TD
    NX["Next item in dependency order"] --> R["1 Read item, Files touched, two analogous files; search for existing helpers"]
    R --> B["2 Todo in_progress, attempts plus 1, baseline_output recorded"]
    B --> I["3 Implement the steps exactly, smallest diff"]
    I --> PW{"Plan and code agree?"}
    PW -- no --> WP["Amend the item and record the deviation"] --> I
    PW -- yes --> V["4 Run item tests, exit_test, repo lint and typecheck"]
    V --> VP{"exit_test passes?"}
    VP -- no --> I
    VP -- yes --> SA["5 Slop self-audit on the diff; fix before commit"]
    SA --> C["6 Commit declared files only: pfct(id): title; append sha to git.yaml"]
    C --> D["7 Status done, short sha, exit_output"]
    D --> EC["8 pfct_check.py execution"]
    EC --> EP{"Gate passes?"}
    EP -- no --> D
    EP -- yes --> MO{"More items?"}
    MO -- yes --> NX
    MO -- no --> RP["Execution report, slop audit, code review record, quality gates"]
```

The todo list is the execution record and the resume point. The gate enforces that each done item has a commit sha and an `exit=N` token, that at most one item is `in_progress`, that a dependent is not done while its dependency is not, and that a blocked item carries a blocker string. The execution report must carry one `Run status` line, and the gate checks it against the todo: `complete` needs every item done, `complete with degradation` needs at least one done, and `blocked` needs none done.

Two gates keep Phase 10 inside its scope. The `plans` gate fails if the intake fingerprint has moved, which means source changed outside the docs roots since intake. The `execution` gate fails if a done item's commit touches a file the item did not list.

Pragmatic resolutions, from `EXECUTION.md`, where a stop used to be:

- **The plan is wrong.** The deviation is recorded in the item, the plan is amended, and the item resumes.
- **A dependency is blocked.** Dependents are `skipped` with the blocker named. Independent items continue.
- **A merge conflict appears** because the tree changed mid-run. The item's change is reapplied once on the current HEAD. Still conflicting, the item is `blocked` and the run continues.
- **A commit hook rejects.** Retried once. A second failure marks the item `blocked` with `blocker: commit-hook` (or records a checkpoint as missing). The run never uses `--no-verify`.
- **Most items end blocked.** The run still reaches the report. Its status is `blocked` only when no item is done.
The execution report, `docs/plans/pfct/execution/report.md`, carries the item results, a slop audit section for the run, and a code review record that names the reviewer for each item.

## The validator's gates

`bin/pfct_check.py` runs these gates. `all` runs them in order. A single gate can be run by name.

| Gate | What it checks |
|---|---|
| `intake` | `intake.yaml` exists and its derived fields carry sources |
| `phases` | Phase 0 to 7 artifacts and their checks, in order; a failed phase is reported and never blocks the phases after it |
| `lanes` | Every lane file: sections, measured tables, four-axis findings, theory and conformance tables, gap triplet |
| `verify` | Six sub-checks: audit status, backlog, duplicate findings, em-dash and style rules, run-log shape, and table shape |
| `markers` | Each `_phases/*.done` and `_complete` has the marker fields |
| `recheck` | Runs every finding's `verify_cmd` and reads the exit code. A fixed finding whose command exits 0 is a regression |
| `quality` | Quality bar rows, benchmarks and quality records |
| `plans` | Plan items, their sections, the open-phrase ban, the fingerprint, and the rationalization passes |
| `research` | Research topics, archived sources, and findings with sources |
| `execution` | Todo entries, exit evidence, attempts, scope against `Files touched`, and the slop scan |
| `commits` | Checkpoint messages and the ledger in `git.yaml` |
| `capability` | Taxonomy and model join, enumerations, hygiene and management clusters, evidence thresholds |
| `reviews` | One judgement per phase and lane, with a non-failing verdict and found defects matched by fixes |
| `lengths` | Structural rules on the size and shape of each artifact |
| `secrets` | Credential-shaped strings in the artifacts and the diff |
| `disclosures` | Every degradation recorded in `disclosures.md` |

Two modes change the behaviour of the whole run. `--strict` turns structural advisories into failures. `--force` removes the phase markers, writes `_resumable`, and runs the requested checks again. It deletes no artifacts.

## Records the run keeps

- `docs/pfct/RUN-LOG.md`: the phase start and end times, failed commands and their reasons, rejected findings and why, degradations, and the questions written to `REQUESTS.md`. It is append-only, and a re-run starts a new section.
- `docs/pfct/REQUESTS.md`: a report of the decisions the run took on its own. It is not an inbox. Nothing waits for an answer.
- `docs/pfct/disclosures.md`: every degradation, with its reason.
- `docs/pfct/git.yaml`: the checkpoint commits and one entry per item commit.

## Where the kit's documents disagree

These were found while writing this document. None is resolved here. Each needs a decision in the kit.

1. **Phase count.** `AGENTS.md` says "phases 0 to 10". The validator's `phases` gate covers phases 0 to 7, and phases 8 to 10 are checked by the `plans`, `execution` and `commits` gates. The reader has to know that a phase number names a gate in one place and a document set in another.
2. **Verify checks.** `RUNBOOK.md` says the `verify` gate runs "the five verification checks". `pfct_gates/verify.py` reports six sub-checks (audit status, backlog, duplicates, em-dash, run log, tables), with `recheck` as a separate gate.
Also a gap, not a disagreement: no gate checks that a lane's finding rows match `findings.yaml`. The golden fixture drifted this way, with lane tables showing verify commands that `findings.yaml` no longer ran, and it was synced by hand.
