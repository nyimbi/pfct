<!-- docs-qa: ignore-file TY003 -->
<!-- git flags such as --force and -- contain literal double hyphens. -->
# Execution (Phase 10)

Phases 0 to 9 produce a plan. Phase 10 performs it. This is the only phase that edits the repository's own source, and it is the only phase that can leave the tree dirty.

## Authorization

Phase 10 always starts. These four conditions are its preconditions, and a failed one is repaired, not waited on:

1. `pfct_check.py plans --strict` exits 0.
2. The intake fingerprint still matches outside the docs roots. `plans` proves this before execution starts; a tree that was dirty at intake is recorded and expected, a fingerprint that moved since intake means unreviewed change entered the tree.
3. A branch named `pfct/<run-id>` is checked out. It was created at intake and every checkpoint commit in `git.yaml` is on it, so Phase 10 continues the same branch rather than starting one.
4. `docs/plans/pfct/execution/todo.yaml` exists with one entry per plan item.

If any is false, repair it and proceed. For a plan that does not pass `plans --strict`, rerun the failing Phase 9 pass. For a fingerprint that moved, record the changed paths in `disclosures.md`, re-baseline, and proceed; the scope gate still limits every commit to its item's files. Create a missing branch from the current HEAD and record that. Build a missing todo from the plan. An item whose plan entry failed rationalization is amended before it runs, never skipped silently, because an unverifiable plan produces unverifiable work.

Source edits are permitted only in this phase, and only within these bounds: the branch, the gate, one commit per item, and the stop conditions below.

## Scope is verified, not promised

Two gates hold the line, and neither trusts prose.

| Gate | Fails when |
|---|---|
| `plans` | before execution starts, the intake fingerprint has moved: source changed outside the three docs roots since intake |
| `execution` | a `done` item's commit touches a file the item did not list in `## Files touched` |

The first means phases 0 to 9 cannot quietly fix the code they are reviewing. The second means Phase 10 cannot quietly fix the code the plan did not mention. Both are checked with `git`, so the claim and the tree have to agree.

## The todo list

`docs/plans/pfct/execution/todo.yaml` is the execution record and the resume point. It is updated before and after every item, never retroactively.

<!-- vocab: EXEC_STATUS pending in_progress done blocked skipped -->
```yaml
schema_version: 1
run_id: 2026-12-10T19-00-00Z
branch: pfct/2026-12-10T19-00-00Z
items:
  - id: P-001
    status: done            # pending | in_progress | done | blocked | skipped
    attempts: 1
    commit: 4f2c1ab
    exit_output: "exit=0"
    blocker: null
```

Rules the gate enforces:

- every plan item has exactly one todo entry, and no entry without a plan item;
- at most one item is `in_progress`, because execution is single-threaded;
- `done` requires a commit sha and structured `exit_output` carrying an `exit=N` token;
- `attempts` is recorded before work starts and incremented per try; `pending` may be 0, every started status at least 1. Attempts are the resume record: without them a blocked item cannot say what was tried;
- `blocked` requires a `blocker` string;
- an item may not be `done` while any item in its `depends_on` is not `done` or `skipped`;
- `skipped` requires a reason in `blocker`;
- `blocked` and `done` items record what was tried (`attempts`, `baseline_output`, `exit_output`), so a later reader can tell an inherited failure from an introduced one.

## The item loop

For each item in dependency order, never in plan order:

1. Read `items/<id>.md` in full. Read the files in `## Files touched`, plus the two nearest analogous files (the surrounding code is the style authority: naming, idioms, error handling, test shape). **Search first**: find the helper, algorithm, or pattern the item needs (`rg` for its name and idioms). Reuse what exists; duplicating it needs a plan amendment saying why.
2. Set the todo entry to `in_progress`, increment `attempts`, and record the baseline: run the touched area's existing tests and note pre-existing failures in a `baseline_output` field, so a failure you inherited is never mistaken for one you caused (or hidden behind your change).
3. Implement the steps exactly, with the smallest diff that satisfies the item. Where the plan and the code disagree, stop and go to "When the plan is wrong".
4. Run the item's tests, then its `exit_test`, then the repository's own lint and typecheck commands as defined in its config or CI (discover them; if the repo defines none, record that fact). Record test output in `exit_output` and the lint/typecheck commands with their results in `quality_output`. The gate fails a done item without `quality_output`: quality that is not recorded is quality nobody can check.
5. Run the slop self-audit below on the diff, line by line. Fix what it finds before committing; a slop finding fixed after commit is a second commit, which the one-commit-per-item rule forbids. If the item touches sensitive paths (authentication, authorization, cryptography or secrets handling, migrations and schema DDL, money movement, data deletion or export, network boundary), have the diff read by a second pass before `done` wherever the harness allows one, and record the reviewer for the report as `reviewer: self:<model>` or `reviewer: second-opinion:<id>` per item; self-review alone is recorded honestly as `self:<model>` with the residual named, never dressed as independent review. The gate fails a report whose code review names no reviewer.
6. Only when `exit_test` passes: commit, scoped to the item, message `pfct(<id>): <title>`, and append the sha to `docs/pfct/git.yaml`.
7. Set `status: done`, record the short sha and `exit_output`.
8. Run `pfct_check.py execution`. If it fails, fix the todo entry before starting the next item.

One item, one commit. A commit that spans two items cannot be reverted without taking unrelated work with it. `GIT.md` owns the message convention and the ledger.

## AI slop: defined, detected, refused

Generated code degrades in predictable ways over long horizons: structural erosion (complexity concentrating until the module fights every next change) and verbosity (redundant code accumulating because each step adds and nothing removes). Empirical studies of AI-generated code in the wild find the same axes: complexity, duplication, and defect indicators drift from human-written baselines when generation is unconstrained. This phase defines slop mechanically so the gate, not taste, refuses it:

| Slop | Shape | Detection |
|---|---|---|
| Hallucinated surface | Imports, APIs, files, or dependencies that do not exist; lockfile changes the item did not name | Scope gate (undeclared files fail); tests and typecheck fail on missing symbols; declare every new dependency in the item or do not add it |
| Duplication | An existing helper, algorithm, or pattern reimplemented instead of reused | Search-first step in the item loop; Phase 6 dedup audit at platform level; a copied block needs a plan amendment justifying it |
| Scaffold debris | `TODO`/`FIXME`/`XXX` markers, `debugger;`, `breakpoint()`, `pdb.set_trace`, commented-out code blocks, debug prints left in product paths | `execution` gate scans added lines of every done commit for markers and fails the item |
| Over-abstraction | New interface, factory, or base class with exactly one caller; wrappers that only forward; speculative generality | Rationalization simplicity check (`PLAN.md` Detail pass); smallest-diff rule in the item loop |
| Boilerplate bloat | Verbose comments restating code, swallowed-exception scaffolding, redundant validation layers, copy-pasted error handling per call site | Slop self-audit on the diff; lane 12's silent-failure census at review time |
| Test slop | Weakened, skipped, or deleted assertions; shape-only tests that cannot fail; mock-heavy tests where the repo's own convention is real objects | `execution` gate counts assertion-bearing lines removed vs added in test files per commit and fails net removal; `plans` gate rejects shape-only tests at plan time |
| Style drift | Formatting, naming, logging, or idiom inconsistent with the surrounding files | Read-analogous-files step; repo lint/typecheck run recorded per item |

The execution report carries a `## Slop audit` section per run: the marker scan result, the assertion delta, new dependencies (should be none undeclared), and lint/typecheck output. The gate fails a report without it. Slop found after Phase 10 closes is a new finding against the platform, with the item that introduced it named in history, because the plan that produced it is part of the evidence.

## Quality gates per item

Quality is not guaranteed by intention; it is made falsifiable per item. Every done claim carries machine-checkable evidence, and the gate refuses claims without it:

| Gate | Evidence recorded | Enforced by |
|---|---|---|
| Tests pin exact values | Item `## Tests` + `exit_output` | `plans` Detail pass; `plans` open-phrase and section gates |
| Lint and typecheck (repo-defined) | `quality_output` per done item (commands + results, or the recorded fact that the repo defines none) | `execution/quality` presence check |
| No credentials in code | Diff scan for credential-shaped strings in added lines | `execution/quality` |
| No slop markers, no weakened tests | Diff scan; assertion delta per commit | `execution/slop` |
| Scope discipline | Commit touches only `## Files touched` (+ todo/ledger) | `execution` git scope check |
| Findings actually fixed | Ledger status + history, re-verified by `recheck` at validation | `execution`, `recheck` |
| Independent read of the diff | Report `code review` record naming the reviewer per item; second-opinion pass for sensitive-path items where the harness allows | `execution` report check |
| No regression vs baseline | `baseline_output` at item start vs validation suite rerun | `PROMPTS.md` 16 (report prose, gate-checked for presence) |
| Complexity, duplication, coverage, observability | Repo tooling where defined, recorded in `quality_output`; absence recorded as unproven per dimension (`QUALITY.md`, Code quality dimensions) | recorded (review) |
| Rollback exercised (migration items) | Rollback run or dry-run recorded in `quality_output` | recorded (review) |

What this does not claim: a gate can prove tests ran, lint ran, scope held, and a second reader looked. It cannot prove the design is the best one, which is why rationalization (Phase 9) and the deepening pass exist upstream, and why the report's residual risk is mandatory downstream. Highest achievable quality in this protocol means: no done item rests on an unverifiable assertion, and every quality claim that can be mechanised is mechanised.

## Test services

Tests run against the reviewer's own Postgres and Redis. No container is started, by this phase or any other.

- A database-backed test creates `pfct_test_<run-id>`, migrates it, runs, and drops it. It never touches the production database, and it never points a write at the read-only session.
- A Redis-backed test uses index 15 and `FLUSHDB` scoped to it.
- If the local service is absent, the item is `blocked` with the command and the error. It is not retried through Docker, and the plan is not amended to add a container dependency.
- A repository whose suite only runs under `docker compose` is itself a finding: the tests cannot prove anything without a container runtime.

### Fleet services

If the platform uses Keycloak, OpenBao, or SpiceDB, the test uses the fleet instance non-destructively:

- read-only probes first, because most claims can be settled with them;
- any object a test must create carries the `pfct-<run-id>` prefix and is deleted before the item closes;
- an existing realm, client, user, role, policy, or relationship is never edited, and OpenBao is never written at all;
- an unreachable service means the item is `blocked` with the endpoint and the error, not that a substitute is stood up.

## When it fails

| Attempt | Decision |
|---|---|
| 1 | Retry differently: fix the defect. A test failure is information, not an obstacle |
| 2 | Retry differently: change the approach, or narrow to the smallest failing case. Repeating the same change is not a retry |
| 3 | Move on: try an alternate route (below). If none works, set `blocked` with the exact command, exit code, and output, and do not commit |

Before an item is marked `blocked` at attempt 3, try the alternate routes, in order: change the approach within the item's `## Interfaces`; split the item so its proven part lands first, amending the plan and recording the split; apply a fallback the item itself names. A substitute service is never an alternate route (see the service rules above).

Then:

- if a later item depends on the blocked one, mark that dependent `skipped` with the blocked dependency named in its `blocker`;
- every independent item continues. Phase 10 does not stop.

**Never weaken an exit test to make it pass.** Never edit `findings.yaml` to close a finding the work did not fix. Never delete a failing test. A blocked item is a truthful outcome; a green gate bought with a weaker test is fraud, and `recheck` exists to catch it later.

## When the plan is wrong

The plan is the contract, so a deviation is a plan defect, not an implementation detail.

1. Hold the item's commit and record the deviation before any further code change.
2. Amend `items/<id>.md`: correct the decision, record what the code revealed.
3. Re-run `pfct_check.py plans`.
4. Resume the item with `attempts` preserved.

If the correction changes an interface another item depends on, update both items before resuming. Silent divergence is how a plan becomes fiction.

## Prohibitions

- No `git push --force`, no history rewrite, no `git checkout -- <file>`, no `git stash`, no bare `reset --hard`.
- No edits to an applied migration. Add a revision.
- No edits to `docs/pfct/` during execution beyond the ledger appends this phase owns: `git.yaml` checkpoint shas while items run, and `findings.yaml` status and history updates during validation (`PROMPTS.md` 16). The evidence itself is not revised to match the outcome.
- No dependency upgrades not named in the item. A version bump is its own item or it does not happen.
- No new files outside `## Files touched`. If the item missed one, amend the plan first.
- No AI attribution in commits, per the operator's standing rule.

## Rollback

Per item: `git revert <sha>` on the branch, then set the todo entry back to `pending` with the reason. Never restore by checking out an older file.

Per run: the run never deletes its branch. Most items blocked does not stop the run. It still ends with the report, and its status is `blocked` only when no item is done. Deleting the branch is the operator's call, not the agent's.

## Completion

The briefs are `PROMPTS.md` 15 for one item and 16 for validating the run. Validation is a separate act: the recheck, the suite comparison, the diff review, and the ledger update.

Phase 10 is complete when:

- every todo entry is `done`, `blocked` with a reason, or `skipped` with the blocked dependency named;
- `execution/report.md` carries exactly one `Run status:` line. `complete` means every item is done. `complete with degradation` means at least one item is done and each blocked or skipped item is listed with its reason. `blocked` means no item is done, and the report names the blocker. This report is the only place a run can end blocked;
- `pfct_check.py execution` exits 0;
- the tree is committed, so `git status --porcelain` shows only `docs/` paths;
- `execution/report.md` states per item: status, commit, exit output, and what a future run should know.

The `execution` gate warns on every non-terminal entry (`pending` or `in_progress`): mid-run that is information, at completion it is a claim the report must either fix or explain as a blocked partial run. Under `--strict` the warning fails the gate like any advisory. A run is only complete when no entry is pending. `blocked` is an execution impediment reported with its reason, not a planning deferral: the item exists, its finding stays open, and the run reports partial completion.
