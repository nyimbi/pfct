# Documents

One entry per artifact the run produces. Read the entry before writing the file. Each states what the document is for, what it must contain, what a strong version looks like, the failure it usually becomes, and the gate that catches it.

Common to all of them: a section states, it does not point. "See above" is a defect. A number without a command behind it is a guess. A table with one row is a placeholder.

## 1. Intake and evidence

### `docs/pfct/intake.yaml`

Produced by intake, before Phase 0. The record of every decision the run made about its own inputs.

Must contain: `stack` with evidence, `constraints` with source, `credentials` with the rung and no secret, `market` (category, buyer, job, deployment, source), `competitors` with scored candidates and the sources each rests on, `research` with search lanes and the note path, `prior_research` (searched paths and inventoried topics with kind and use), `core_jobs`, `thresholds`, `unknowns`, `git_baseline`, `git_dirty`, and `fleet_services` when the platform uses one.

Strong: every field names where it came from. `stack.evidence` quotes the manifest line. `credentials.attempts` lists what was tried and what each returned. `unknowns` carries the default taken.

Anti-pattern: `stack: nextjs` with no evidence, or `competitors` scores with no `sources`.

Gate: `intake`.

### `docs/pfct/00-inventory.yaml` and `.md`

Phase 0. The size and shape of the platform, measured.

Must contain: stack, API totals by domain with mutating counts, per-domain dissection (`derivation`, `confidence`, owned `tables`, cross-domain `dependencies`, `hotspots`, and the `modules` unit taxonomy of modules/components/subcomponents per `DISSECTION.md`), `unassigned` units with reasons, UI totals, data layer (schemas, tables, source), supporting structure (languages, test framework, CI, deploy, lockfile).

Strong: the Markdown carries the exact command and its raw output for every count, and the coverage implication ("118 domains, 12 will get their own lane").

Anti-pattern: a total with no command. A count of zero that means "we did not look".

Gate: `phases` (phase 0, including dissection reconciliation: domain units sum to totals, every domain carries derivation and confidence).

### `docs/pfct/00-users.yaml`

Phase 0, per `USERS.md`. Who uses this platform, what jobs they hire it for, and where it hurts, each with evidence and strength.

Must contain: `segments` (id, name, evidence, strength), `jobs` (id, segment, job in progress language, entry, evidence, strength), `pains` (id, job, statement, evidence, strength), optional `accommodations` per segment.

Strong: a pain cites a production count or a code artefact (`221 unattributed rows`), so a lane can trace its innovation analysis to a felt cost instead of a persona sketch.

Anti-pattern: invented personas, feature-shaped jobs, pains asserted from empathy with no search recorded.

Gate: `phases` (phase 0).

### `docs/pfct/01-controls.*`

Phase 1. The file-level control matrix, and its two inverse signals.

Must contain: per domain, mutating, csrf, rls, broad, ddl. Plus env reads in library code, and API units with no adjacent test. Plus the one-line caveat that the matrix is file-level.

Strong: the systemic reading names the worst quartile by each control, and cites the row.

Anti-pattern: subtracting coverage and calling the difference a P0. The matrix triages; lanes confirm.

Gate: `phases` (phase 1).

### `docs/pfct/02-prod-evidence.md` and `evidence/<session>.yaml`

Phase 2. What production actually contains, and the raw queries that proved it.

Must contain: session list, a table per measured table with rows, latest, last 30 days, top source, and a one-line reading; the fixture register; the freshness register; the unreachable list.

Strong: the fixture register names every table whose `source` distribution contains synthetic, seed, or default values, with the count. A 146,608-row table fed by one synthetic trigger is the headline of the document, not a footnote.

Anti-pattern: counts with no distribution read. "146k rows, active" when every row came from a fixture.

Gate: `phases` (phase 2).

## 2. Lanes

### `docs/pfct/1N-<name>.md`, cross-cutting

Phases 4. Ten of them, fixed by `LANES.md`.

Must contain: Method, Scope and inventory (measured), Findings, Verification gates, Acceptance criteria, the two technique sections from `TECHNIQUES.md`, Deepening pass, Self-review, Audit status.

Strong: the technique sections carry the command and the output, and a finding that changes what someone would do on Monday.

Anti-pattern: "Measured in this run: see Scope counts above", which is what lane 11 contained and why the gate now rejects deferrals.

Gate: `lanes`.

### `docs/pfct/03-lanes.yaml` and `03-lanes.md`

Phase 3. The lane plan: how the dissection becomes reviewable parts.

Must contain: `cross_cutting` (all ten), domain rows with the four risk components summing to `risk_score`, closed-set `coverage`, `domains` per lane, `deferred` with reasons; the Markdown carries scoring sources, batching composition, and the escalation sample record.

Strong: a reader can recompute any lane's coverage from its bands and see why the sample did or did not escalate a domain.

Anti-pattern: a lane list with totals nobody can recompute, or domains that vanish between inventory and assignment.

Gate: `phases` (phase 3, including assigned-or-deferred reconciliation against `00-inventory.yaml`).

### `docs/pfct/NN-<domain>.md`, domain

Phase 5. One per lane assigned in `03-lanes.yaml`.

Must contain: Scope with a Unit registry (every module/component/subcomponent the lane is accountable for), twenty SOTA requirements each carrying a source tag, Prod read-only evidence, a Quality bar, a UI/UX analysis with a table, Theoretical underpinnings with a conformance table (per component: theory, implemented behaviour, verdict), Architecture and control flow with at least two mermaid diagrams and an Integration subsection (rendered SVGs committed under `docs/pfct/diagrams/`), Findings, Prescriptive target architecture, Verification gates, Acceptance criteria, Immediate execution order, the eight deep-research subsections plus Innovation and AI-native analyses, a file-by-file table covering every file declared in `files_in_scope:`, a Deepening pass record, and the self-review.

Strong: the twenty requirements come from the four enumerations in `CAPABILITY.md`, and the gap analysis turns them into capabilities with keys and finding links.

Anti-pattern: twenty restatements of "add tests and validation". A baseline that could have been written without opening a source.

Gate: `lanes`, `quality`.

## 3. Research

### `docs/research/<slug>/README.md`

The research note: one per topic, `competitive-landscape` for the market, `<lane>-<name>` per domain lane.

Must contain: Sources, Decisions, Rejected options, Negative results, Search lanes, Citation discharge, Depth review. The market note also carries market definition, sub-questions, method, candidate table, capability matrix (or a sibling `*matrix*.md`), grounding, quantities, contradictions, gaps, limitations. Every topic folder also contains `SYNTHESIS.md` (the synthesis document in `DEEP-RESEARCH.md`): executive synthesis, problem framing, historical context and evolution, theoretical underpinnings, SOTA synthesis, contested and open questions, implications for design, gaps and next research. The README is the audit trail; the synthesis is the knowledge product other lanes consume.

Strong: the citation discharge states the requirement, discharges each condition against this platform, derives, and stops. The depth review names the weakest claim.

Anti-pattern: a bibliography with no decisions. A depth review that finds nothing.

Gate: `research`, `intake`.

### `docs/research/sources.yaml`, `sources/<id>.md`, `sources/md/<id>.md`, `sources/raw/`

Per source: what was read, where it lives, and the bytes it came from.

Must contain: registry fields (id, tier, kind, credibility, publisher_sells, archive, raw, markdown, sha256); an extract with two or more located passages and a claim per passage; the full page as markdown; the raw response.

Strong: the quoted passage appears verbatim in the stored markdown, and the locator says which heading it came from. A reader can check any claim without network access.

Anti-pattern: a page's navigation menu, quoted. A 1,500-byte "extract" that is the first paragraph of the page.

Gate: `research`.

### `docs/research/findings.yaml`

Every claim the run makes that is not a measurement of the repository.

Must contain: id, statement, sources, strength (`measured`, `reported`, `inferred`), status (`supported`, `contradicted`, `unresolved`). A contradicted claim cites both sides.

Strong: the statements carry numbers and names. "GuardsPro publishes 5 USD per user per month; the vendor page says 10, and the 5 comes from an aggregator" is a finding. "GuardsPro is affordable" is not.

Gate: `research`.

## 4. Capability

### `docs/pfct/capability-taxonomy.yaml`

The registry of capability keys, built from the lanes.

Must contain: `key`, `owner_service`, `introduced_by` (lane), `description`.

Each key is also declared by its introducing lane as a `**capability:** <key>` line in that lane's gap analysis. The taxonomy and the lanes must name the same keys with the same owner. The gate checks both directions, so a key that no lane declares fails, and a lane declaration with no taxonomy entry fails.

Strong: a key names a capability, not a component: `audit.immutable_trail`, not `billing_module`.

Gate: `capability`, `plans`.

### `docs/pfct/capability-model.yaml`

The researched state of each capability against the world.

Must contain: id (a taxonomy key), domain, statement, importance, class, enumerations, and either a frontier (with source, tier, archive) or, for table stakes, `competitors_offering` or `standard`. Hygiene and management entries carry a `cluster`.

Strong: `importance: differentiating` only where the platform can win, with a frontier that states a measurable property. All sixteen platform clusters present.

Anti-pattern: 126 capabilities, none differentiating, none with a frontier. That is a list, not a model.

Gate: `capability`.

### `benchmarks.yaml`, `quality.yaml`

The proof of a leadership claim, and the position per capability.

Must contain: benchmark id, axis, unit, direction, method, noise, platform value, competitor values; quality entries with verdict and the benchmark or finding they rest on.

Strong: a `leads` verdict whose benchmark wins by more than the noise.

Anti-pattern: `leads` with one competitor, or a benchmark with no unit.

Gate: `quality`.

## 5. Plan and execution

### `docs/plans/pfct/plan.yaml` and `items/<id>.md`

The work, and the specification of each piece of it.

Must contain: per item, workstream, findings or capabilities, dependencies, effort, exit test, owner. Per item file, ten sections with closed decisions.

Strong: `## Decisions closed` names the algorithm, the storage, the failure mode, and the rejected alternative, each with why. A junior engineer reads it and has nothing left to choose.

Anti-pattern: a decision table whose rows are "use best practice" and "TBD".

Gate: `plans`, and `plans --strict` for the Phase 9 rationalization file (six mandated pass sections, completeness ledger naming every deferred finding).

### `docs/plans/pfct/W-<nn>.md`, `milestones.md`, `execution/todo.yaml`, `execution/report.md`

Workstreams, delivery order, and the execution record.

Strong: the todo shows one item at a time, a commit per item, and a reason for every block. The report says what a future run should know, and carries a `## Slop audit` (marker scan, assertion delta, dependency diff) per `EXECUTION.md`.

Gate: `plans`, `execution`.

## 6. Ledger and synthesis

### `docs/pfct/findings.yaml`

The single source of truth for status.

Must contain: id, severity, four axes, verify command and expect, status, history, required fix naming a file or object, evidence ids.

Strong: every finding was run before it was written. Status changes carry history. A done plan item's findings are `fixed`, because the work landed.

Anti-pattern: 81 findings, none citing an evidence id, all still `open` after six were fixed. That is a ledger that contradicts the commits.

Gate: `phases`, `recheck`, `execution`.

### `90-architecture.md`, `90-services.yaml`, `90-dedup.yaml`, `91-workstreams.md`

Phase 6. The shape of the fixes: what is shared, what is sequenced, what is not built.

Strong: the non-goals list cites the existing implementation, so nobody rebuilds it. The dependency graph is a mermaid diagram with a rendered `90-platform.svg`, and carries the maintainability scorecard per domain; duplication sets in `90-dedup.yaml` name their capability and at least two lanes, each resolved to one shared service or an owned domain decision.

Anti-pattern: nine services that each restate one lane's wish list.

Gate: `phases` (phase 6).

### `99-roadmap.md`, `README.md`, `99-completion-report.yaml`

Phase 7. What to do first, what the run concluded, and what it honestly covered.

Strong: the roadmap orders by dependency in a priority table, the README leads with `## Verdict` in one paragraph and states what to do Monday, the completion report's `result` matches what the gates actually did. Report composition, editing, scheduling, and distribution are judged in `RUNBOOK.md` (Report quality); a complete gate run with an unreadable report is still a failed deliverable.

Anti-pattern: `complete` over a ledger with open P0s.

Gate: `phases` (phase 7).

## 7. Registries

| File | What it records | Floor |
|---|---|---|
| `coverage-debt.md` | lanes that are not deep, and what is owed | an entry per degraded lane, with a reason |
| `manual-checks.md` | findings a command cannot decide | one row per `verify_cmd: manual` |
| `disclosures.md` | live vulnerabilities found | a block per finding, or the exact sentence that there were none |
| `out-of-scope.md` | what was excluded and why | one row per exclusion |
| `RUN-LOG.md` | what happened, append-only | a section per run |
| `REQUESTS.md` | decisions taken where the process would have asked | every row carries the default taken |
| `reviews.yaml` | the judgement of each phase | verdict, two checks, a defect fixed or filed, residual |
| `git.yaml` | the checkpoint ledger | one entry per phase and per item |
| `governance.yaml` | invariants as runnable assertions | assert and expect per invariant |

A registry is not a formality. `reviews.yaml` and `git.yaml` are how a reader knows the run was judged and committed rather than narrated.


## 8. Minimum length

Measured in non-whitespace characters, so padding does not count. A document below its floor is a stub, whatever its headings say.

| Document | Floor |
|---|---:|
| `intake.yaml` | 1200 |
| `00-inventory.md` | 2000 |
| `01-controls.md` | 1500 |
| `02-prod-evidence.md` | 2000 |
| `evidence/<session>.yaml` | 500 |
| `03-lanes.md` | 1500 |
| cross-cutting lane | 2500 |
| domain lane | 6000 |
| `90-architecture.md` | 3000 |
| `91-workstreams.md` | 1000 |
| `00-users.yaml` | 400 |
| `99-roadmap.md` | 2000 |
| `README.md` | 1500 |
| `findings.yaml` | 1500 |
| `capability-model.yaml` | 2000 |
| `reviews.yaml` | 600 |
| research note | 2000 |
| research `findings.yaml` | 1500 |
| source extract | 800 |
| stored page | 1000 |
| plan item | 3000 |
| `plan.yaml` | 800 |
| workstream file | 600 |
| execution report | 600 |

The YAML registries have lower floors because a valid inventory can be short; the prose artifacts have higher ones because a short synthesis is a summary of a review that did not happen. A 400-character `03-lanes.md` means the lane plan was never written down.

`pfct_check.py lengths` applies the whole table. A run that fails it has produced structure without substance, which is the failure this file exists to name.

## 9. The rule that applies to all of them

If a section can be written without opening the code, the data, or a source, it will be. The kit's answer is the same in every family: a recipe with commands, a floor the gate measures, and a step where the agent reads its own output and changes it. This file is the recipe index. `VERIFY.md` is the reading step. The gates are the floor.
