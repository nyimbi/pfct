# Commits

A run is long. Phases 4 and 5 write dozens of lanes, Phase 8 writes a plan, Phase 10 changes code.

Create the branch `pfct/<run-id>` at intake, before the first commit, and never leave it. Every checkpoint in this file lands on that branch, which is why the ledger records it once and the `commits` gate checks it. An uncommitted tree loses all of it to one interrupted shell, and a review that cannot be bisected cannot be trusted to have happened in the order it claims.

So the run commits at every material boundary, and the ledger proves it.

## Checkpoints

| Point | When | Message | Contents |
|---|---|---|---|
| `intake` | Stage 1 start | `pfct: intake` | `docs/pfct/intake.yaml`, registries, research notes |
| `phase-0` to `phase-7` | each phase, after its completion check | `pfct: phase-<n>` | that phase's outputs |
| `plan` | after Phase 8 | `pfct: plan` | `docs/plans/pfct/**` except `execution/` |
| `rationalization` | after Phase 9 | `pfct: rationalization` | corrected plan and `rationalization.md` |
| `item-<id>` | each completed Phase 10 item | `pfct(<id>): <title>` | only that item's declared files |

A phase that has not passed its completion check is not committed. A commit is a claim that the phase is done, and a false claim is worse than an uncommitted tree.

## Scope

- Documentation commits contain only `docs/pfct/` and `docs/plans/pfct/`. Check with `git diff --cached --name-only` before committing.
- Code commits contain only the files named in the item's `## Files touched`, plus the item's todo entry.
- Stage explicit paths. Never `git add -A`, never `git add .`.

## Messages

`pfct: <point>` for documentation, `pfct(<id>): <title>` for an item. Imperative, under 72 characters, no timestamp, no phase number in the id, no AI attribution. No `Co-Authored-By`, no generated-by footer, no robot emoji.

The message is the only thing a future reader has to locate the reason for a change, so it names the point, not the action: `pfct: phase-4`, not `add some files`.

## The ledger

`docs/pfct/git.yaml` is written at intake and appended before each commit, then the commit is made. Append the sha after, so a failed commit leaves no phantom entry.

```yaml
schema_version: 1
runs:
  - run_id: 2026-12-10T19-00-00Z
    branch: pfct/2026-12-10T19-00-00Z
    commits:
      - {point: intake, sha: 1a2b3c4}
      - {point: phase-0, sha: 5d6e7f8}
  - run_id: 2026-12-11T09-30-00Z
    branch: pfct/2026-12-11T09-30-00Z
    commits:
      - {point: intake, sha: 4a5b6c7}
```

`bootstrap` opens a run entry for the branch it finds checked out. One run per branch; a second branch is a second run. The same checkpoint name appears once per run, which is why the ledger is a list of runs rather than a flat list.

The ledger is append-only. A re-run adds points; it never rewrites an earlier sha.

## Push

Commit always. Push only when a remote exists and `config/git.yaml` sets `push: true`; the default is commit-only, because an autonomous run that pushes is publishing before anyone read it.

Never force-push, never rewrite a commit that is already in the ledger, never rebase a published branch.

## Hooks

If a pre-commit hook fails, decide: retry with the cause fixed, or move on (see `AGENTS.md`, Failure handling). Never `--no-verify`, never `--no-gpg-sign` to work around a key. A hook is the repository's own gate and it outranks this process. A second failure ends the commit attempt: record command, exit code, and stderr in `RUN-LOG.md`. An item commit then marks the item `blocked` with `blocker: commit-hook`; a checkpoint commit is recorded as missing in `git.yaml` and `disclosures.md`, with the reason. Do not loop. Keep the checkpoint's files on disk, and continue with the next point.

## When a commit fails

| Cause | Action |
|---|---|
| Hook rejects | Decide: retry the same point with the cause fixed, or move on (item `blocked` with `blocker: commit-hook`, or checkpoint recorded as missing); never `--no-verify` |
| Nothing staged | The phase wrote nothing; the phase check should have caught it. Record in `RUN-LOG.md` |
| Merge conflict | Abort that commit cleanly (never resolve a conflict autonomously), reapply the item's change once on the current HEAD; still conflicting, mark the item `blocked` with `blocker: commit-conflict` and continue with independent items |
| Signing key missing | Bootstrap sets a repo-local identity when none is configured (`ensure_git_identity` in `pfct_check.py`), which resolves the common case unattended. If signing is policy-enforced and still fails, record in `REQUESTS.md`, continue with an unsigned commit only if the repo permits it, and say so in the report |

## Enforcement

`pfct_check.py commits` verifies:

- a checkpoint exists for `intake`, every phase 0 to 7, `plan`, and `rationalization`;
- every `done` execution item has an `item-<id>` checkpoint;
- every sha resolves in the repository;
- every message matches the convention, with no attribution footer;
- the ledger branch is `pfct/<run-id>`.

A run that wrote its artifacts but never committed them fails the gate, and the report says so instead of pretending the work is durable.
