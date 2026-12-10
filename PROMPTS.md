<!-- docs-qa: ignore-file SLOP001 -->
<!-- 'landscape' is the domain term. -->
# Prompts

One complete brief per deliverable. Each states the file, the question it answers, what to read first, the numbered method, what the output must contain, the standard it is judged against, what not to do, and the self-check.

These are the asks. `TASKING.md` explains why they are shaped this way, `DOCUMENTS.md` holds the artifact contract, and the gates are the backstop. Where a compiled variant exists for your model family (`$KIT/dspy_spike/results/compiled_prompts.md`), it supersedes the prose below for that deliverable; record which form you used in the run header. Routing and token discipline for the run itself are in `AGENTS.md` (AI-native execution). Control depth with routing and effort parameters, not with intensifiers in prose.

## 1. Intake

**Deliverable:** `docs/pfct/intake.yaml`, `docs/pfct/git.yaml`, the seeded artifact tree.

**Question:** what am I reviewing, with what access, against whom, and what did I decide when I could not know?

**Read first:** `INTAKE.md` in full. Run `bootstrap`; do not evaluate the preconditions by hand.

**Do:**

1. Run `python3 <kit>/bin/pfct_check.py --root <repo> bootstrap`. If it exits non-zero, report the one failing check and stop.
2. Resolve the stack by the detection ladder, then by the framework fingerprints. Record the file and line that proved it.
3. Walk the credential ladder in order. Record every rung tried, its status, and the reason. Never write a secret, and never pass a URL containing one as an argument: `psql` echoes options in errors. Use `PG*` variables in a subshell with `psql -w`.
4. Probe search lanes with one real query each. Record `ok`, `failed`, or `absent`, with the error.
5. Inventory prior research (`INTAKE.md`, Prior research inventory): search `docs/research/`, `docs/adrs/`, `docs/architecture/` and research/audit-shaped docs before deriving anything afresh. Record `prior_research` (searched paths, topics with kind and use). Prior conclusions are leads to re-verify; prior archived sources are reusable after sha checks.
6. Frame the market: category, buyer, job, deployment model. Each with a source.
7. Score competitors on the eight-criterion rubric. Every candidate cites the sources its score rests on.
8. Derive three to five core jobs from the README, the OpenAPI tags, or the primary navigation.
9. Record every unknown with the default you took.
10. Open the `RUN-LOG.md` run section with its provenance header lines, exactly as the scaffold template lays them out: `model:` (id and endpoint), `routing:` (tier assignment and escalation rule), `prompts:` (`prose` or `compiled(<model-family>)`), plus harness, kit path, date, and the first failing check if bootstrap stopped you. The `verify` gate fails a run record missing any of the three labelled lines.

**Must contain:** every block named in `DOCUMENTS.md` section 1, and at least 1200 non-space characters.

**Standard:** a reader can reconstruct why each decision was made without asking you. `intake.yaml` that says `stack: nextjs` with no evidence is a guess wearing a schema.

**Do not:** invent a competitor, paste a credential, or leave a field empty rather than `unknown`.

## 2. Repository inventory

**Deliverable:** `docs/pfct/00-inventory.md`, `docs/pfct/00-inventory.yaml`, `docs/pfct/00-users.yaml`.

**Question:** how big is this system, where is the weight, and what would a reviewer get wrong by guessing?

**Read first:** the stack adapter's roots from `INTAKE.md` Step 2.

**Do:**

1. Count API units per domain, and mutating units per domain. Show the command and its raw output for each number.
2. Count UI units per domain.
3. Count the data layer: schemas, tables per schema, extensions. Record whether the source is production or migrations.
4. Record languages by file count, the test framework, the CI system, the deploy mechanism, and the lockfile.
5. Name the single largest domain and the five largest files. Say what that concentration implies.
6. Dissect, don't just count (`DISSECTION.md`): derive domains by the ladder (explicit modules, normalized route grouping, data ownership, UI reconciliation), recording per domain its `derivation` and `confidence`. First path segment is raw material, not a domain list. Merge aliases only with evidence and record the merges.
7. Build the component map per domain: owned tables (shared tables named, assigned nowhere), cross-domain dependency counts in and out, and hotspots (90 days of git churn intersected with file size, at most five per domain; shallow history recorded as a limitation, never fabricated).
8. Reconcile out loud: every unit assigned or in `unassigned` with a reason, domain units summing to the totals, in the YAML and in one narrative paragraph. If the arithmetic needs a fudge, the partition is wrong; fix the partition.
9. Spot-check the boundaries: read three files, one per sampled domain, and confirm each belongs where the map puts it. A domain whose files disagree with its name is a dissection defect to record, not to smooth over.
10. Identify the users (`USERS.md`): segments from the authorization model, surfaces, and production distributions (precedence in that file); jobs in progress language tied to real entry points; pains with evidence and strength, or recorded negative searches. Write `00-users.yaml`. A segment with no evidence is not written down, and an inferred job caps every ergonomic claim built on it.
11. Enumerate the unit taxonomy exhaustively (`DISSECTION.md`, Unit taxonomy): per domain, its modules, each module's components, each component's subcomponents, with paths from enumeration commands. Every file lands in exactly one subcomponent or in `unassigned` with a reason; shared-kernel modules are marked shared, not absorbed into a domain.

**Must contain:** the numbers, the commands, the per-domain dissection (derivation, confidence, tables, dependencies, hotspots, unit taxonomy), the reconciliation, the users artifact (`00-users.yaml`), and a "Coverage implication" sentence stating how many domains Phase 3 must assign.

**Standard:** every figure is reproducible by pasting the command. A total with no command is a rumour.

**Do not:** report a count of zero without saying you looked.

**Self-check:** pick one domain and recount it by hand. If your number differs, the command was wrong.

## 3. Control matrix

**Deliverable:** `docs/pfct/01-controls.md`, `docs/pfct/01-controls.yaml`.

**Question:** which domains look covered and are not?

**Read first:** `DISSECTION.md` (the domain map Phase 0 produced) and `INTAKE.md` Step 2 (stack roots and per-stack idioms).

**Do:**

1. For each domain count: mutating units, CSRF idiom, tenant-scope idiom, broad-access client, request-time DDL.
2. Record the two inverse signals: environment reads in library code, API units with no adjacent test.
3. Write the "Systemic reading" paragraph naming the worst quartile by each control, with the row it came from.

**Must contain:** the file-level caveat as the first line, the per-domain table, both inverse signals with commands, and the systemic reading.

**Standard:** the reading names a domain and a control, and someone could go and check it. "Coverage is uneven" is not a reading.

**Do not:** subtract CSRF coverage from mutating units and call the difference a P0. The matrix triages; a lane confirms.

## 4. Production evidence

**Deliverable:** `docs/pfct/02-prod-evidence.md`, `docs/pfct/evidence/<session>.yaml`.

**Question:** is this data real, and what is dead?

**Read first:** `AGENTS.md` Production access (read-only session rules) and `INTAKE.md` 3.3 to 3.5 (credential handling, read-only verification).

**Do:**

1. Open a read-only session. Write every query verbatim into the session file with its result.
2. For each important table: row count, newest timestamp, rows in 30 days, the top categorical distribution, and the distribution of every `source`, `authority`, or `provenance` column.
3. Read the distributions. Name every table where the dominant value is synthetic, seed, fixture, or default.
4. Register every table with no rows in 30 days and its newest timestamp.
5. List what you could not reach, and why.

**Must contain:** the session list, the per-table summary with a one-line reading, the fixture register with counts, and the freshness register.

**Standard:** "146,608 rows, active daily" is wrong when 146,376 came from one synthetic trigger. The fixture register is the headline of the document.

**Do not:** report counts without reading the source distribution. Do not query with a writable connection.

## 5. Cross-cutting lane

**Deliverable:** `docs/pfct/1N-<name>.md`.

**Question:** what does this technique reveal that nobody would guess from the file tree?

**Read first:** `TECHNIQUES.md` for your lane number. Copy its commands; do not improvise.

**Do:**

1. Run the technique's commands. Paste the command and its output into the lane.
2. Read what the output implies. Where a count is surprising, open one file and confirm the cause.
3. Write findings only for defects you can prove with a command or a line reference.
4. Apply the deepening pass (`VERIFY.md`): the three highest-severity findings, every P0 among the rest, and one finding drawn at random from the remainder (rank-ordered review alone misses systematic misreads). Read the code at `file:line` plus one hop into callees, then confirm, correct, or deepen.
5. Read the file end to end and fix what reads as filler. Record it in `## Self-review`.
6. If you are a lane worker, write only this lane file (and your research note if assigned one). Findings, the source registry, and the git ledger are merged by the orchestrator; a worker that edits them creates the merge conflicts the single-writer rule exists to prevent.

**Must contain:** the technique sections carrying real output, the Unit registry, at least four recorded commands, findings with exact fixes, a Deepening pass record, and the self-review.

**Standard:** the lane answers its question in one sentence before the tables. If the reader cannot say what the technique revealed, the lane failed.

**Do not:** write "measured in this run: see above". The gate rejects it, and so should you.

## 6. Domain lane

**Deliverable:** `docs/pfct/NN-<domain>.md`.

**Question:** what must a product in this domain do that this platform cannot, and what should be built first?

**Read first:** `DISSECTION.md` (your domain assignment, unit taxonomy, and component map), `LANES.md` (your lane's required sections), `USERS.md`, `CAPABILITY.md`, and `schemas/lane-exemplar.example.md` for the depth standard.

**Do:**

1. Enumerate the capability universe from the four sources in `CAPABILITY.md` before reading the domain's code. Start from the intake `prior_research` topics mapped to this domain: prior conclusions are leads to re-verify against current code, prior archived sources are reusable evidence after sha checks.
2. Write twenty domain requirements, each with the source that justifies it. No platform hygiene; those are separate.
3. Measure the domain: routes, mutating handlers, tables, live data, controls.
4. Build the capability inventory with the existence test: `present` needs code, data, and a consumer.
5. For each gap: current state, the gap and its consequence, the new capability named, its taxonomy key, and the finding that tracks it.
6. Rank the backlog in three tiers with effort.
7. Read the file end to end; fix the weakest section; record it.
8. Calibrate against `schemas/lane-exemplar.example.md`: a complete lane at passing depth. Match its evidence density (a command behind every number, a source behind every requirement), never its fictional figures.
9. If you are a lane worker, write only this lane file and its research note, and return a condensed handoff: commands run, counts, findings pre-verified or rejected with reasons, sources archived, questions left open. Raw output stays in the files.
10. Read every source file in scope. Enumerate them with a command, declare the count as `files_in_scope: <n>`, and disposition each one in `## File-by-file analysis`: correct, optimize, improve, enhance, or no change, with the evidence that decided it. Sampling is for deepening, not for coverage: a file with no row is a file nobody analyzed, and the gate counts the rows.
11. Write the `## UI/UX analysis` per segment and job from `00-users.yaml`: surfaces and task flows with interaction counts, the state matrix, WCAG 2.2 AA evidence (contrast, focus, target size, motion, semantics), internationalization (externalized strings, locales, right-to-left, date/number formats, pluralization), CSS and design-token consistency, accommodations, and reporting surfaces under composition, editing, scheduling, and distribution where this domain reports. No UI surface means the section states that with its zero-count command; it is never omitted.
12. Write the `### Innovation analysis`: start from a named pain in `00-users.yaml`, formulate it as a TRIZ contradiction, resolve it with a named principle or an Ideal Final Result, and classify each resulting feature by Kano, with any ERRC move stated. "No innovation warranted" is an acceptable conclusion only with the pains checked named.
13. Write `## Theoretical underpinnings`: per component and subcomponent, the governing theory or invariant with its archived source, the implemented behaviour measured in code, and a conformance verdict (conforms, partial, diverges). Research the SOTA for the component, not only for the domain: a component whose algorithm is asymptotically worse than its theoretical bound, or whose consistency model contradicts its claim, gets a finding tied to the diverging row. State each theoretical claim mathematically where the theory admits it (invariant, bound, complexity class, probability, cost identity, with a worked instance) or record why it does not formalise; the gate warns when neither is present and the deepening or review pass assesses the elucidation itself.
14. Write `## Architecture and control flow`: an architecture mermaid diagram (components, stores, cross-domain edges) and a control-flow mermaid diagram (the main request or data path), an Integration table (direction, contract, failure and idempotency behaviour, evidence), and render both to committed SVGs under `docs/pfct/diagrams/` per `DISSECTION.md`. Record the rendering tool in Audit status; a hand-rendered fallback is labelled as one.
15. Write `### AI-native analysis` per component and subcomponent (`CAPABILITY.md`, AI-native capabilities): what intelligence embeds where, which job or pain id it serves, its token and context economics (context assembled, model tier and routing, budget per interaction), its guardrails (evaluation set, human approval point, fallback, data boundary), and an honest verdict per component, including `deterministic instead` where a rule or transaction is the right answer. Intelligence with no named pain is not embedded and not planned: remove it or evidence the pain first, never embed for novelty.
16. Open the lane with its `### Unit registry` copied from the dissection: every module, component, and subcomponent this lane is accountable for, with paths. Every row of the file-by-file table names its component from this registry; a file in no registry row is out of scope by accident.
17. Write the lane's research note and its sibling `SYNTHESIS.md` (`DEEP-RESEARCH.md`, The synthesis document): the domain's theory, history, and SOTA frontier synthesised for consumption by other lanes, with implications per component, not only an audit trail of searches.

**Must contain:** the twenty requirements (each with a source tag), the prod evidence table, the UI/UX analysis, theoretical underpinnings with a conformance table, architecture and control-flow diagrams with rendered SVGs, findings with exact fixes, the ten research subsections including innovation and AI-native analyses, the file-by-file table covering every in-scope file, a Deepening pass record, and the self-review.

**Standard:** the twenty requirements could not have been written without opening a source. The gap analysis distinguishes what to build from what a naive reviewer would rebuild.

**Do not:** restate "add tests and validation" twenty times, or list capabilities the platform already has.

## 7. Competitive landscape

**Deliverable:** `docs/research/competitive-landscape/README.md` (or the note path declared in intake), `docs/research/sources.yaml`, `docs/research/findings.yaml`.

**Question:** who is actually competing for this buyer, what can each do, and where is the market ahead?

**Read first:** `DEEP-RESEARCH.md` all nine stages.

**Do:**

1. Interpret: one market sentence, its hidden assumptions, two rejected framings.
2. Decompose into sub-questions; mark each answered or unanswered.
3. Plan before searching: source classes, Boolean queries, inclusion and exclusion criteria, protocol written before the first query runs. Read the intake `prior_research` topics mapped to your sub-questions first; reuse archived sources by id after sha verification and record reuse-vs-refresh decisions. Log every query verbatim in the note's Method section with its engine, date, and hit count; criteria written after results are rationalisation, and the gate cannot tell the difference, so the log has to.
4. Execute with credibility scoring and archive every source: raw, markdown, extract, sha256.
5. Ground in the discipline's standards and regulation.
6. Quantify with units and dates, or `unknown` with a reason.
7. Build the capability matrix: ten or more capabilities, one column per selected competitor, each row sourced.
8. Synthesize: patterns, contradictions with both sides, gaps nobody ships, temporal and geographic variation.
9. Score six axes, name the weakest claim, say what would change it, fix what you can, and record the repair.
10. Write `SYNTHESIS.md` beside the note (`DEEP-RESEARCH.md`, The synthesis document): executive synthesis first, then problem framing with rejected framings, a historical timeline including dead ends, theoretical underpinnings with boundary conditions, SOTA synthesis in tables, contested questions with settling evidence, implications per affected module, and gaps with re-review triggers. The synthesis must stand alone for a reader who will not reopen the sources.

**Must contain:** every section in `DEEP-RESEARCH.md` stage 8, the matrix, the findings ledger, a depth review with at least one repair, and the sibling `SYNTHESIS.md` with all eight synthesis sections.

**Standard:** a claim about a competitor traces to a passage in their own documentation, quoted and located. A cell in the matrix that is assumed is marked assumed.

**Do not:** rank a market on vendor comparison pages. Do not let a vendor blog count as an independent source.

## 8. Source extract

**Deliverable:** `docs/research/sources/<id>.md`, `docs/research/sources/md/<id>.md`, `docs/research/sources/raw/<id>.<ext>`.

**Question:** what does this document actually say, in the passage that settles it?

**Read first:** `RESEARCH.md` section 4 (the archive protocol and extract format).

**Do:**

1. Fetch once. Store the bytes.
2. Convert the page to markdown, chrome stripped.
3. Quote at least two passages verbatim, each with a locator naming where in the document it sits.
4. State the claim the passages support, in one sentence.
5. State what the source does not cover.

**Must contain:** two or more passages, 300 quoted characters minimum, a locator per passage, the claim, the stop, and the sha256 of the raw file.

**Standard:** every quote appears verbatim in the stored markdown. A reader can check the claim offline.

**Do not:** quote a navigation menu, summarise instead of quoting, or store a link.

## 9. Capability model

**Deliverable:** `docs/pfct/capability-model.yaml`.

**Question:** where is the market ahead of this platform, by how much, and where can it get ahead?

**Read first:** `CAPABILITY.md` in full and `DOCUMENTS.md` section 4.

**Do:**

1. Take every capability key from the lanes.
2. For each, record the frontier: the best known implementation, as a measurable property, with an archived source.
3. Classify: absent, partial, parity, frontier, beyond.
4. Mark importance: critical, table stakes, hygiene, management, differentiating, optional.
5. Evidence table stakes with two selected competitors or a standard.
6. Cover all sixteen platform clusters.
7. Join every critical, table_stakes, and differentiating capability to a plan item or a finding, every hygiene or management capability below parity likewise, and every optional capability below frontier/beyond likewise: sequence is plan order, never omission. `capability` refuses the rest.

**Must contain:** the fields in `DOCUMENTS.md` section 4, at least 2000 non-space characters, and no untracked key.

**Standard:** `differentiating` only where the platform can win, with a frontier that could be measured. A model with no differentiating capability is a list.

**Do not:** mark everything critical, or leave a frontier as "best practice".

## 10. Findings ledger

**Deliverable:** `docs/pfct/findings.yaml`.

**Question:** what is broken, provably, and what command proves it?

**Read first:** `schemas/findings.example.yaml`, `AGENTS.md` (Evidence, Pre-verification, Severity), and `VERIFY.md` (substance rule).

**Do:**

1. Run each `verify_cmd` before writing the finding. If it does not confirm the defect, do not write it; log the rejection.
2. Record the four axes and map them to a severity using the floors in `AGENTS.md` (Severity), capped by evidence strength.
3. Name the exact fix: a file path or a database object.
4. Record the evidence ids that support it.
5. After execution, update `status` and append `history` for every finding the work closed.

**Must contain:** id, severity, axes, verify command with expect, status, history, required fix, evidence ids.

**Standard:** every finding can be re-run. A done plan item's findings read `fixed` because the work landed, and the history says when.

**Do not:** write a finding you could not reproduce, or leave a ledger saying `open` after committing the fix.

## 11. Plan item

**Deliverable:** `docs/plans/pfct/items/<id>.md`.

**Question:** what must a junior engineer not have to decide?

**Read first:** `PLAN.md` (depth contract and item-file table) and `schemas/plan-item.example.md`.

**Do:**

1. Write the context from the finding and the evidence.
2. State the target as observable facts.
3. Close every decision: technical, architectural, structural, algorithmic. Each with what you rejected and why.
4. List every file touched, marked new or modified.
5. Write the interfaces verbatim: types, signatures, DDL.
6. Name the algorithm and its complexity, with a source.
7. Write the ordered steps, then the exact tests with expected values, then the rollback.
8. Write the acceptance command, identical to the item's `exit_test` in `plan.yaml` (the gate checks containment).

**Must contain:** ten sections, 3000 non-space characters minimum, two decisions minimum, no open-question phrase, Context citing the item's findings or capabilities, and Acceptance containing the `exit_test`.

**Standard:** read it as the implementer. List what you would still have to guess. If the list is not empty, the item is not done.

**Do not:** write "use best practice", "choose an appropriate library", or "add tests".

## 12. Roadmap and index

**Deliverable:** `docs/pfct/99-roadmap.md`, `docs/pfct/README.md`.

**Question:** if the team has four weeks, what ships first, what waits, and what do you refuse to do? (Sequencing is ordering, not deferral: everything needed is planned.)

**Read first:** `DOCUMENTS.md` section 6 and `RUNBOOK.md` Report quality.

**Do:**

1. Order the work by dependency, not by severity.
2. Name each phase's items, the evidence that justifies them, and a runnable exit criterion.
3. Add the priority table ranked by risk reduction times dependency unlock over effort.
4. Write the verdict in one paragraph under `## Verdict`: what this platform is, what is broken, what to do first. The verdict leads; counts and tables follow it, never precede it.
5. Record the coverage ledger and the finding counts by severity and status.
6. Compose the report as a report, not a dump (`RUNBOOK.md`, Report quality): verdict first, evidence-linked claims, the priority table, and a distribution check (index links resolve, counts match the ledger, no placeholder survives).

**Must contain:** the roadmap at 2000 characters minimum, the index at 1500, the priority table, and truthful counts.

**Standard:** a reader knows what to do on Monday and why. The verdict could not have been written before the review.

**Do not:** produce an ordered list of everything. A roadmap that includes everything has made no decision.

## 13. Phase review and self-review

**Deliverable:** `docs/pfct/reviews.yaml`, and `## Self-review` in every lane.

**Question:** what did you get wrong, and what did you do about it?

**Do:**

1. Read the artifact end to end.
2. Name what was wrong, thin, or uncertain. At least one thing.
3. Fix it, or file it as a planned finding (deferral is not a disposition at any severity).
4. Re-run the phase gate.
5. Record: what you checked, what you found, what you fixed, what remains.
6. For any P0, any `leads` claim, and the competitor selection: re-derive the judgement from the evidence before reading your own conclusion. Where the re-derivation disagrees, the review found something; record both answers and which one survived, and why.

**Must contain:** a verdict, two checked items, a defect fixed or filed as a planned finding, a residual risk, and (when the reviewer is a second opinion) the `second_opinion_basis` stating what it re-derived blind.

**Standard:** a review that finds nothing is unfinished. Name the weakest sentence in the file and improve it.

**Do not:** write a review after the fact from the diff. Read the file as a stranger would.

## 14. Plan review

**Deliverable:** `docs/plans/pfct/rationalization.md`, and the corrected `plan.yaml` and item files.

**Question:** can a junior engineer implement each item without deciding anything, and does every step match the code as it exists today?

**Read first:** every item file, then the files each item claims to touch. Read the code, not the plan's description of the code.

**Do:**

1. **Completeness.** Walk all four ledgers (`PLAN.md`): every finding planned at every severity (fixed/disputed/unverifiable exempt with evidence; deferral is not a disposition), every capability below frontier reached by an item, every quality-bar fail and theory divergence, and every non-`no change` file disposition. Name anything that traces to nothing.
2. **Correctness.** Open every path in `## Files touched`. It exists, or the item marks it new. Resolve every symbol the item names. Run every `exit_test` and confirm it executes, not that it passes.
3. **Implementability.** Read the item as the implementer. List every question you would still have to ask. Each one is an unclosed decision; close it in the item or cut the item.
4. **Reliability.** For each item, state what happens when its dependency is slow, unavailable, or fails. An item with no failure behaviour is a happy-path sketch.
5. **Robustness.** State the item's failure modes and how they surface. Silent degradation is the defect this review exists to catch.
6. **Detail.** Do the tests pin exact values? A test asserting a shape cannot fail, and a test that cannot fail proves nothing.
7. Fix what the six passes find, then re-run `plans --strict`.

**Must contain:** `rationalization.md` with the six mandated pass headings (`## Completeness` through `## Detail`): what was checked, what was found, what changed, per pass. At least one concrete correction per pass, or the reason there was none. The Completeness section is the proof: every needed finding planned, exemptions named by status with evidence.

**Standard:** the plan survives being read against the code. A path that moved, a symbol that does not exist, and an exit test that errors on a missing binary are all plan defects.

**Do not:** re-read your own prose and call it verification. The six passes are about the codebase.

## 15. Executing a plan item

**Deliverable:** the code change, one commit, and the updated `execution/todo.yaml`.

**Question:** does this diff do exactly what the item says, and nothing else?

**Read first:** the item file in full, then every file in `## Files touched`. Set the todo entry to `in_progress`.

**Do:**

1. Search first: find the helper, algorithm, or pattern the item needs and reuse it; duplicating it needs a plan amendment. Read the two nearest analogous files for style and idiom. Record the baseline (existing failures in the touched area) before changing anything.
2. Implement the steps in the order written, with the smallest diff that satisfies the item. Where the code disagrees with the plan, stop and amend the plan first.
3. Add the tests the item specifies, with the exact cases and expected values.
4. Run the item's tests, then the `exit_test`, then the repo's lint and typecheck commands. Paste test output into `exit_output` and lint/typecheck commands with results into `quality_output` (or record that the repo defines none); the gate fails a done item without it.
5. Slop-audit the diff line by line (`EXECUTION.md`, AI slop): markers, duplication, dead code, speculative abstraction, weakened tests. Fix before committing. Sensitive-path items (auth, crypto/secrets, migrations, money movement, deletion/export, network boundary) get a second reader before `done` wherever the harness allows one; record the reviewer, honestly `self:<model>` when no second pass exists.
6. Read the diff line by line. Anything not in `## Files touched` is a defect; revert it.
7. Commit with `pfct(<id>): <title>`, touching only declared files, and append the sha to `git.yaml`.
8. Set the item `done` with the commit and the exit output.

**Must contain:** a passing exit test, a diff scoped to the item, and a todo entry with the commit, exit output, and `quality_output`.

**Standard:** the diff reads like the surrounding code, and a reviewer can trace every line back to a step in the item.

**Do not:** refactor adjacent code, upgrade a dependency the item did not name, add a file the item did not declare, or weaken a test to make it pass. Three failed attempts means `blocked` with the command, the exit code, and the output.

## 16. Validating the execution

**Deliverable:** `docs/plans/pfct/execution/report.md`, the updated `findings.yaml`, and a truthful completion report.

**Question:** did the work actually fix the defect, and did it break anything else?

**Read first:** `EXECUTION.md` (Quality gates per item, AI slop) — validation is that table executed.

**Do:**

1. Run `recheck`. For every finding whose item is `done`, the `verify_cmd` must now report the defect absent. If it still fires, the item is not done. The gate refuses destructive `verify_cmd` patterns without executing them (monotonic safety guard); a refusal is a finding about the ledger, to be rewritten as a safe command, never worked around.
2. Re-run every `exit_test` in the todo, from the committed state, and record the output.
3. Run the project's own suite. Compare failures against the baseline you recorded before execution. A new failure is a regression, not a flake.
4. Review the branch diff as a whole: does it cohere, are there debug prints, commented-out code, or unrelated changes.
5. Update the ledger: `fixed` with a history entry naming the commit, for every finding the work closed. Update `disclosures.md` to match, and run `pfct_check.py disclosures`: a disclosure that reads open while the ledger reads fixed is a contradiction a reader will act on.
6. Confirm previously `fixed` findings still verify absent. A regression reopens the finding and fails the run.
7. Slop-audit the branch diff as a whole (`EXECUTION.md` taxonomy): markers in added lines, duplicated helpers, new abstractions with one caller, dependencies the plan did not name, and any test-file assertion removed without replacement. Record counts in the report's `## Slop audit`; the gate scans for them mechanically.

**Must contain:** one block per done item with its commit, exit output, lint/typecheck record, and diff review naming the reviewer; the recheck result; the suite comparison; the reopened list if any; and a `## Slop audit` section with the marker scan, assertion delta, and dependency diff for the whole branch.

**Standard:** the ledger, the commits, and the code agree. The todo is a claim; the recheck is the evidence.

**Do not:** declare complete because every todo entry says `done`. Validation is what makes `done` true.

## 17. Architecture synthesis

**Deliverable:** `docs/pfct/90-architecture.md`, `docs/pfct/90-services.yaml`, `docs/pfct/90-dedup.yaml`, `docs/pfct/91-workstreams.md`, and the platform diagram under `docs/pfct/diagrams/`.

**Question:** what should exist once, what should each domain own, and where does this platform hurt to change?

**Read first:** `DISSECTION.md` (Platform composition) and the Phase 6 entries in `DOCUMENTS.md`.

**Do:**

1. Draw the platform graph as mermaid from the Phase 0 dependency edges (not from memory of the lanes), and render `90-platform.svg`.
2. Run the duplication audit (`DISSECTION.md`, Platform composition): capability-name duplicates, algorithm duplicates found by signature idiom, and dependency hubs. Resolve each set with a recorded composition rule.
3. Extract shared services only where the rule says so (same semantics in three or more domains, or the shared kernel): one owner lane, named consumers, explicit exclusions. Everything else stays domain-owned, on purpose.
4. Score maintainability per domain (volume, duplication, unit size, hotspot concentration, coupling, test adjacency, dead components) and put the worst rows in the programme backlog with owners.
5. Write the non-goals from what already works, citing the implementation nobody should rebuild.

**Must contain:** the dependency graph diagram and rendered SVG, the maintainability scorecard, the programme backlog, the non-goals, services with owner and consumer lanes, and duplication sets naming capability and at least two lanes.

**Standard:** a reader can see the platform whole, see what is duplicated and what was decided about it, and see which part to fix first when maintenance cost is the question.

**Do not:** merge capabilities by name similarity alone (the `verify` gate flags it, and so should you), extract a service nobody consumes, or let the diagram drift from the Phase 0 edges without recording why.

## 18. Lane plan (Phase 3)

**Deliverable:** `docs/pfct/03-lanes.yaml`, `docs/pfct/03-lanes.md`.

**Question:** given the dissection, which reviewable parts exist, how risky is each, and what coverage does each get?

**Read first:** `DISSECTION.md` (derivation ladder, unit taxonomy, Phase 3 scoring bands, batching and escalation rules) and `LANES.md` (lane numbering and coverage semantics).

**Do:**

1. Score every dissected domain into the four bands (sensitivity from data classes and `config/sensitivity.yaml` overrides, user_impact from `00-users.yaml` core-job entries, mutation weight from Phase 0 counts, liveness weight from Phase 2 evidence). `risk_score` is their sum; the gate recomputes it.
2. Assign coverage by the documented thresholds (deep, standard, inventory-only), one lane per deep domain, batching only non-deep domains (at most five, never mixing sensitivity >= 30 with public-only), naming batched lanes for their first member.
3. Assign contiguous lane numbers from 20. Anything the 40 slots cannot hold after batching goes in `deferred:` with a reason and a coverage-debt entry; it does not silently vanish.
4. Run the escalation sample before any lane file is written: one mutating handler from the highest-churn inventory-only domain and one from the highest-mutating batched member, checked against their scored sensitivity. A contradiction reassigns that domain now, while renumbering is still free.
5. Write `03-lanes.md` as the reasoning surface: per-domain scores with sources, batching composition, deferred domains, sample results. The YAML is the contract; the Markdown is why.

**Must contain:** `cross_cutting` listing all ten lanes, domain rows with risk components summing to `risk_score`, closed-set coverage, `domains` per lane, `deferred` with reasons, and the escalation sample record.

**Standard:** every inventory domain is assigned or deferred on the record the gate can check, and a reader can recompute any lane's coverage from its four bands without trusting the author.

**Do not:** freehand a lane's risk total, batch a deep-eligible domain to save effort, or skip the escalation sample because the scores look obvious.
