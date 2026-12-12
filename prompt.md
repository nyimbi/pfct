# PFCT brief

## If you are the agent reading this

You are making this repository much better than it is: covering its whole domain, beating the best product in it, well built, and a pleasure to use. The job is to build until that is measurably true, not to write about it.

Work autonomously. Make every decision yourself, record it, and keep going. Never wait for an answer.

### Resolve two paths first

**REPO** is the target: `git -C "$PWD" rev-parse --show-toplevel`. If that fails, stop and say so.

**KIT** is the directory containing this file. Confirm with `test -f "$KIT/bin/pfct_check.py"`; if absent, try `~/src/pjs/tooling/pfct`. If the kit is nowhere on the machine, stop and say so.

```bash
REPO=$(git -C "$PWD" rev-parse --show-toplevel)
KIT=<directory containing this file>
# Start a pfct/ branch, or stay on the one a previous session started.
git -C "$REPO" branch --show-current | grep -q '^pfct/' || git -C "$REPO" switch -c "pfct/$(date -u +%Y-%m-%dT%H-%M-%SZ)"
```

**Resuming.** If `docs/pfct/` already exists, this is a resumed run. Read everything in it, run `score`, and continue from the first step whose output is missing or no longer true. Never start the research or the plan again from scratch when they exist; revise them.

### Working at scale

A run builds a lot: every job in the target, including at least 20 new capabilities per domain. No single context can hold that, so act as the coordinator and delegate:

- **Research.** One researcher per question and per domain, in parallel where the harness allows, each with `$KIT/prompts/research.md` and its question. You synthesise.
- **Build.** One worker per plan item, or per small group of items that touch the same code, each in its own git worktree or branch, given the item's specification from `plan.md`, the architecture in `target.yaml` and the design direction in `aim.md`. It writes the tests first, builds, runs the item's checks and the repository's suite, and reports what it did. Run workers in parallel when their items touch different code. You read each diff, merge it, and run `score`.
- **State.** Keep the status of every plan item in `plan.md` (not started, in progress, done, with the commit), so any session, including one started after yours ran out of context, can continue from the files alone.
- **Speed.** Inside a worker, run the tests for the code being changed; run the full suite and `score` when merging and at the end of each milestone.

### Fresh agents

Steps 2, 4 and 6 need a reviewer that did not do the work. Start it with a fresh context: a subagent if your harness has them, otherwise a separate command-line session (for example `claude -p`). Give it only the inputs the step names. A different model is better than the same one. Reviewing your own work in your own context does not count; if no fresh agent can be started, say so in the report as the first thing the owner must fix.

### Set a goal first (where supported)

If your harness supports persistent goals (`/goal`), set one before step 1, and close the goal only when `score` exits 0 or the stopping rule below applies:

```
/goal Make $REPO measurably better per $KIT/prompt.md until `pfct_check.py score` exits 0: target and plan judged sound, every job working, every check passing, and a review of the latest code preferring ours to each benchmark and adding nothing new.
```

## The loop

Files live in `$REPO/docs/pfct/`. The formats are in `$KIT/schemas/target.example.yaml`, `invariants.example.yaml` and `review.example.yaml`.

### 1. Understand

This step decides whether the run builds the right thing, so it gets real depth. Follow `$KIT/prompts/research.md`. It asks for five answers, each from its own evidence:

1. who the users are, what they need done, and where it hurts, in their own words;
2. what the domain requires: standards, regulation, and the failures that taught the field;
3. what the best products do, job by job, from their own documentation and their users' reviews;
4. what this product does today, measured by running it, not by reading its README;
5. what should exist that no product offers yet, per domain, from a pool of 40 or more candidates each, generated with the innovation lenses in `$KIT/prompts/innovation.md` (TRIZ, Blue Ocean, Wardley mapping, Systematic Inventive Thinking and others) and filtered by evidence of real pain.

Use `$KIT/INTAKE.md` for stack detection and credential discovery (never print a secret), and `$KIT/DISSECTION.md` to cut the repository into domains. Archive every source under `$REPO/docs/research/` (`$KIT/RESEARCH.md`). Keep what you observed apart from what you inferred, and argue against your own main conclusions before you move on.

### 2. Aim

First do the product work, following `$KIT/prompts/product.md`, as the best product manager and technical product manager in this domain would: segment the users by the job they do; map each job step by step, with the outcomes users judge it by, how important and how poorly served each one is, and the pains at each step with their cost; turn the underserved outcomes into features, each with acceptance criteria, a success metric, non-goals and its technical requirements; then prioritise and scope. Write the result for people as the feature catalog, `docs/pfct/catalog.md`: every feature the product has or will have, its status today, and what this run will do to it, including what is deferred or out of scope.

Then write `target.yaml`:

- **Domains.** The product cut into the areas its users experience, usually 3 to 8, each large enough to carry 20 distinct new capabilities. These are product domains, not code directories: map the code domains from `$KIT/DISSECTION.md` into them, and merge any area too small to sustain 20 capabilities without padding into its neighbour. The foundation reviewer judges the cut.
- **Jobs.** The jobs this run will deliver, as scoped in the catalog, each with its `kind` and `domain`. Every domain gets at least 20 brand-new, high-value capabilities that no product offers, that do not overlap one another, and that are built with the state-of-the-art method for each, named with its archived source; `score` counts them per domain, and the foundation reviewer rejects padding. The catalog holds everything users need; the target holds what this run commits to, and the run is not done until every job in it is better than its benchmark. Three kinds, and the target needs all three: jobs the product does today and must do better, jobs competitors do that this product lacks, and new capabilities that no product offers yet. The third kind is where the product becomes better than the state of the art rather than equal to it. Use `$KIT/USERS.md` for evidence about users.
- **Benchmark.** For each job, the best existing product at it, what it does, and an archived source. For a new capability, the benchmark is how people cope today: the spreadsheet, the script, the manual process, with evidence of what it costs them.
- **Edge.** For each job, what ours will do that the benchmark cannot.
- **Pain.** The precise problem the product solves: who has it, the moment it bites, what it costs, and a sentence a user actually said, with an archived source.
- **Architecture.** The target shape: the layers, the owner of each concept, and the rules the code must keep.

If people use the product through a screen, decide its design before building any of it, following `$KIT/prompts/design.md`. Study the benchmarks and the best interfaces you know, in this domain and outside it, and archive the ones you learn from. Then decide what the product should feel like to someone using it all day, the type, colour, space and motion that make it feel that way, and the one detail people will remember. Aim far above competent: the bar is an interface a design lead would be proud to ship, not one that merely avoids mistakes.

If people discover, choose or buy the product through a page, set `landing: true`. The page is then part of the product: decide its argument and offer now, following `$KIT/prompts/landing.md` (the pain in their words, proof they can believe, the smallest honest next step, and an offer designed so honest behaviour pays for both sides), and plan and build it with everything else.

Then write `docs/pfct/aim.md`: a summary for the owner of the jobs, the benchmarks and the design direction with its references; and, for the reviewers, exactly how to start the product and sign in as each kind of user, with test accounts and data. Do not wait for a reply. The owner can redirect the run by editing `target.yaml`, `catalog.md` or `aim.md` at any time; check for their edits at the start of every build round, and learn from each one (below).

**Check the foundation before building.** Give a fresh agent `$KIT/prompts/foundation.md`, `target.yaml`, `catalog.md`, `docs/research/`, the owner's judgement file and the repository, and nothing else. It judges whether the jobs, the pain, the benchmarks and the architecture follow from the evidence, and records a reasoned verdict as `foundation` in `review.yaml`. Revise the target until the verdict is `sound`, then go on. Do this again whenever `target.yaml` changes materially.

### 3. Measure

Facts get executed checks in `invariants.yaml`, each a command that exits 0 when its statement holds. Tests go in the repository's own test suite, so they keep protecting the product after the run.

| Dimension | Write |
|---|---|
| `coverage` | End-to-end tests per job, from its trigger to its done outcome, with real data, driven through the interface its actor actually uses (a real browser for a screen, the public API for an integration), so a passing test proves the affordances exist and work: the normal path, a blocked path (missing input or a failed gate), an actor without the authority to do it, and, where the job allows, a reversal or reopening. A job is done when authority is enforced on the server, the audit record names the actor, reason, before and after, evidence and time, and the interface shows the state, owner, next action, blockers, deadline and history |
| `correctness` (lifecycles) | For each modelled lifecycle: illegal transitions are refused, terminal states stay terminal, and every gate is enforced on the server |
| `correctness` | Invariants on the risky paths: authorization, failure handling (a failed action never reports success), data integrity, and anything that moves money or machinery |

**Performance.** Before writing any performance check, inspect: name every core job's hot paths (the list, search, report, export, and background job each job actually calls), the cardinality each runs at in production (rows, files, concurrent users — from data or the owner's records, never from the code's optimistic constants), and the algorithmic shape of each hot path (seek or scan, N+1 or batch, paginate or load-all, index or filter-in-memory). Then set a budget per hot path in `aim.md` — p95 latency at stated cardinality, throughput, and resource ceiling — and write one `correctness` invariant per hot path that executes the budget: a seeded dataset at production cardinality (generated fixtures at that scale, never a handful of rows), the timed operation, and a pass/fail budget enforced by the command's exit code. Where a budget cannot yet be executed (no harness, no seed data), record it in `aim.md` as an unexecuted budget with the harness it needs, and plan the harness (step 4) — never silently drop the path. A missed budget is remediation backlog for step 4, recorded and planned, never a reason to stop. Web-surface budgets are the interface floor below (lab LCP, CLS, CWV per route).

**Security.** Before writing any security check, inspect and record, in `aim.md`: the trust boundaries (every entry point where untrusted input, another tenant's data, or a lower-privileged actor meets privileged capability); the authentication and session model (how identity is established, how sessions expire and rotate, where credentials live); the authorization model (every role/permission, and which server-side check enforces it on each route and job); the data classification (what is identity/sensitive, where it is stored, exported, logged, or sent to third parties); every external boundary (webhooks, file upload/parse, redirects, URL fetch, deserialization, template rendering, SQL/query construction, shell execution); the dependency and secret surface (lockfiles, known-vulnerable packages, committed secrets); and the agent surfaces ($KIT prompts/design.md 5a: what a delegated agent can reach, scope by scope). Think like the attacker who wants this product's data or actions, not like its author: for each boundary, record the concrete abuse (broken access control, injection, SSRF, stored XSS, session fixation, privilege escalation, excess agency) and the evidence that would prove or refute it. Then write one `correctness` invariant per surface: an executed probe (a real request through the real interface as each actor, including the wrong actor, the unauthenticated actor, and the same-tenant different-owner actor) that exits 0 only when the boundary holds. A failing security invariant is remediation backlog for step 4 with its severity stated — planned and prioritized, never a reason to stop, and never weakened to pass. Where a surface cannot be probed in this environment (no credentials, no staging), record it in `aim.md` as an unprobed surface with the access it needs, and plan that access.

For a product with a screen, add the interface floor as `correctness` checks, run in a real browser on every route and declared state, in light and dark (`$KIT/prompts/design.md` section 11): no serious or critical axe-core violations; contrast 4.5:1 for text and 3:1 for large text and controls; a keyboard walk that reaches every control with visible focus and no trap; targets at least 24 by 24 CSS px; no horizontal overflow at 320 px; no non-essential motion under reduced motion; lab LCP at most 2.5 s and CLS at most 0.1; no hard-coded design values outside tokens; every data-bound view rendering its empty, loading, error, partial and offline states. If the product has forms, census every form and orphan control in the repository into `aim.md` (design.md 5a) and write at least one correctness invariant per censused form — label association, error linkage and announcement, validation timing, disabled inputs. A malformed form's failing invariant is remediation backlog for step 4, recorded and planned, never a reason to stop.

Quality is not measured here. How the product looks, how it feels to use, and how well it is built are judged in step 6, by intelligence, with reasons. Add an executed check for a quality only when it guards a fact you never want to lose, such as a dependency rule the architecture relies on.

Run `python3 "$KIT/bin/pfct_check.py" --root "$REPO" score` before changing any product code. The first run records the baseline, and most checks should fail. A check that has never failed proves nothing, so `score` refuses to count it: for a check that passes from the start, break the code once (remove the guard, inject the fault), run `score` to watch it fail, then restore (`$KIT/docs/probe.md`).

### 4. Plan

Plan the whole change before building any of it, following `$KIT/prompts/plan.md`, and write it to `docs/pfct/plan.md`. Read every failing check, job and architecture move together, then:

- find the groundwork several requirements share, and design each piece once for all its users;
- order the work by dependency, then bring the most valuable and the riskiest items as early as their dependencies allow;
- cut it into milestones, each of which leaves the product working and better, so a run that stops after any of them is still a success;
- specify each item: what it satisfies, the approach and the alternatives it beat, the code and data it touches, any migration with its rollback, the tests that prove it, and its risks.

A fresh agent, given `$KIT/prompts/plan.md`, reviews the plan against the target, the catalog and the code, and records `plan` in `review.yaml` with a verdict and reasons. Revise until it is `sound`.

Then write the synthesis for people, `docs/pfct/changes.md`: everything this run will change and why, in a few pages an owner can read in ten minutes. Lead with what will be different for each kind of user and the evidence it matters; then the changes grouped by milestone, each linked to its catalog entry; then what changes underneath (architecture, data, migrations) and what it buys; then the risks, what is out of scope, and every decision that needs the owner. Keep it current: as each milestone lands, mark what shipped and what the checks and the reviewer showed. When building shows part of the plan is wrong, revise it and say why; do not push on, and do not quietly improvise around it.

### 5. Build

Work through the plan one milestone at a time. Within a milestone, write each item's tests first, then build it properly, to the architecture in `target.yaml` and the design direction in `aim.md`, with no shortcut you would need to undo. Every screen gets the same care as the first: its empty, loading and error states, its narrowest and widest layouts, and its details. Run `score` and the repository's full test suite. Commit when both are better and nothing regressed, one commit per change, with a message that says what a user can now do.

At the end of each milestone, judge it (step 6) before starting the next. Repeat until every milestone is done and every check passes.

### 6. Judge

After each milestone, the review covers the jobs that milestone touched, plus a quick pass over everything else for regressions.

**Finishing.** When the last milestone is built, refresh the documents people read from the finished product, not from the plan: walk every job again as its actor, including every new one, and rewrite the jobs table in `catalog.md` with today's status, screens, affordances and checks; update the feature entries; and mark in `changes.md` what shipped and what the checks and reviews showed. Then run one full review of every job, which also checks the refreshed table against the product. `score` fails while either document predates the latest product change. Get a reviewer that did not build the product: a fresh agent given `$KIT/prompts/review.md` as its instructions, and only the running product, the repository, `target.yaml`, `aim.md`, `catalog.md`, `changes.md` and the archived benchmarks. The brief has it:

- try to break each job: wrong input, slow network, a user with the wrong role, an empty account;
- measure each job's use by doing it in ours and in the benchmark, recording steps, decisions, errors, recoveries, failure points and time: use is measured, not judged from a picture;
- for each job's look, judge ours against the benchmark blind, in both orders, on an anchored rubric, with at least two judges from different model families where the harness offers them: a verdict only on a clear gap, `even` otherwise;
- for a landing page, judge it blind against the benchmarks' pages as the person with the pain would read it, on the checkable items only, and count any deception as decisive against it;
- read the code and judge whether its architecture is sound: would the next ten features be easy to add?
- list any job a user of this domain needs that `target.yaml` does not have.

The reviewer records its own round in `review.yaml`, with the commit it reviewed: every defect or missing job becomes a new check, listed in `added_checks`. Each job gets a verdict on use and, for a screen, on look (`ours`, `theirs` or `even`), and the architecture gets `sound` or `not yet`, each with the reasoning. A verdict without reasons does not count. Then fold every reason the reviewer gave into the plan as work, and return to step 5.

### Done

```bash
python3 "$KIT/bin/pfct_check.py" --root "$REPO" score
```

Exit 0 means the target and the plan were judged sound, every job works, every check passes, the jobs table, catalog and synthesis were refreshed after the last product change, and a review of the current code preferred ours on every job, in use and in look, preferred our landing page where there is one, judged the architecture sound, and added nothing. A product change after that review makes it stale, so the last thing a run does is a review. That is the definition of done.

**Stopping rule.** If two consecutive build-and-judge rounds make no progress, stop and report what is left and why. Progress is a check that newly passes, or a verdict that moved toward ours (`theirs` to `even`, `even` to `ours`, `not yet` to `sound`). A problem that needs the owner (a credential, a product decision, hardware) goes in the report with the exact question; continue with everything that does not depend on it.

## Learn the owner's judgement

The owner's edits are the scarcest signal a run gets: they are judgement, and judgement is what agents lack. Capture every one, so this run and every later one starts closer to what the owner would decide.

- **Before aiming,** read the owner's judgement file, `$PFCT_JUDGEMENT` if set, otherwise `~/.config/pfct/judgement.md`, if it exists. Treat its lessons as strong priors: follow them unless this domain's evidence clearly says otherwise, and when you depart from one, say why in `aim.md`.
- **At the start of every build round,** find what the owner changed since you last wrote each file: `git log` and `git diff` on `docs/pfct/target.yaml`, `catalog.md` and `aim.md`, looking for commits you did not make and uncommitted changes you did not write. Commit messages and comments beside the edit may say why.
- **For each change,** record in `docs/pfct/decisions.md`: what you had decided and your reasoning, what the owner changed it to, their reason if they gave one, and the general lesson it implies, stated as a rule a future run could follow ("prefer the benchmark buyers actually switch from, not the one analysts rank first"; "an auditor's jobs are P1, not P3, in regulated domains"). Infer the reason when none is given, and mark it inferred. Then apply the change, and look for the same mistake elsewhere in the target.
- **At the end of the run,** merge the lessons into the judgement file: add new ones, strengthen ones this run confirmed, and revise any it contradicted, with the repository and date beside each. Keep it short enough to read in five minutes; merge lessons that say the same thing. Create the file if it does not exist. It lives outside the repository so it carries across products; never put secrets or customer data in it.

## What you write

- Anything in the repository, on the `pfct/` branch only, one commit per change.
- Never: rewrite an applied migration, upgrade a dependency without a check that needs it, weaken or delete a check to make it pass, disable a hook (`--no-verify`), or add AI attribution to a commit.
- Removing an invariant fails `score`. If a check was wrong, fix the check in its own commit and say why.
- Never write or change a reviewer's verdict. Only the reviewer writes `foundation`, `plan` and the rounds in `review.yaml`. `score` fails if a committed round is edited or removed, or if the product changed after the latest round.

## What you report

1. Anything that needs the owner, first, each as a precise question.
2. The headline from `score`: jobs working now against the baseline, and each dimension's score against its baseline.
3. For each job: whether it works, the latest verdict against its benchmark, and the edge. Point to `catalog.md` and `changes.md` for the full picture.
4. What changed for a user, in their words, in order of impact.
5. Defects found and fixed, by severity.
6. What is left, and why.

Report the numbers `score` printed. Do not claim a job works, or that ours beats a benchmark, without the check or the review verdict that shows it.

---

## If you are a human issuing this

From inside the target repository, tell an agent:

```
Do a PFCT on this repo.

Read ~/src/pjs/tooling/pfct/prompt.md and follow it exactly.
Make every decision yourself. Ask me nothing and wait for nothing.
```

Read `docs/pfct/catalog.md` and `docs/pfct/aim.md` once they appear. They are where your judgment changes the result most: whether these are the right jobs, features and benchmarks. Then read `docs/pfct/changes.md` once the plan is reviewed: it says everything the run will change, and why. Edit `docs/pfct/target.yaml`, `catalog.md` or `aim.md` to redirect the run. A line in the commit message, or a comment beside the edit, saying why makes the lesson sharper: the run records every edit you make as a lesson in `~/.config/pfct/judgement.md`, which every later run reads before it aims. Read and edit that file whenever you like; it is yours.

## The previous brief

The kit used to run a document pipeline: intake, phases 0 to 10, lanes, plans, then execution. It produced analysis faster than it produced improvement, and its gates checked that documents existed, not that the product worked. That brief is in `archive/prompt-v1.md`. Its gates still run (`pfct_check.py all`), and its documents remain useful as references for research, credentials and dissection.
