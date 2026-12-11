# PFCT brief

## If you are the agent reading this

You are executing a Platform Completeness and Fitness review. Work autonomously. Do not ask for confirmation, scope, credentials, competitors, or thresholds. Every input is derived; `INTAKE.md` is how.

### Resolve two paths first

**REPO** is the target: `git -C "$PWD" rev-parse --show-toplevel`. If that fails, stop and say so. Do not review a directory that is not a git working tree.

**KIT** is this process, and it is the directory containing the file you are reading. Confirm with `test -f "$KIT/bin/pfct_check.py"`. If that file is absent, try `~/src/pjs/tooling/pfct`. If the kit is nowhere on the machine, stop and say so: a run without the gates is not this process.

```bash
REPO=$(git -C "$PWD" rev-parse --show-toplevel)
KIT=<directory containing this file>
```

### Do not read the archive

`$KIT/archive/` holds the manual the kit grew from. Its preconditions contradict the kit's, and reading it is how a run aborts on a working tree the kit fingerprints and proceeds past. Confirm it is out of the way before anything else:

```bash
test -f "$KIT/1.md" && echo "stale kit: 1.md is still at the root" && exit 1
```

### Read, in this order

1. `$KIT/AGENTS.md`, `$KIT/TASKING.md`, `$KIT/PROMPTS.md`: the contract, the question behind each artifact, the full brief for each, and the rule to read every file you write.
2. `$KIT/INTAKE.md`: how every input is derived without a human.
3. `$KIT/DISSECTION.md`: how Phase 0 cuts the repository into domains, components, and subsystems, and how Phase 3 scores lanes from that cut.
4. `$KIT/USERS.md`: segments, jobs, and pains with evidence, produced in Phase 0 before any ergonomic verdict.
5. `$KIT/DOCUMENTS.md`: one entry per artifact, with its contract and its usual failure.
6. `$KIT/DEEP-RESEARCH.md`: the nine stages a market or capability claim has to survive.
7. `$KIT/QUALITY.md`: what "good" means, and how a leadership claim is earned.
8. `$KIT/RESEARCH.md`: persist decisions, archive every source, discharge every citation.
9. `$KIT/CAPABILITY.md`: enumerate the capability universe, record the frontier, join it to the plan.
10. `$KIT/PLAN.md`: the depth contract a plan item must satisfy.
11. `$KIT/EXECUTION.md`: the only phase that edits source, and its gates.
12. `$KIT/GIT.md`: the commit checkpoints. Commit at every one.
13. `$KIT/LANES.md` and `$KIT/TECHNIQUES.md` before writing any lane.
14. `$KIT/VERIFY.md` before closing any phase.

### Then execute

Three stages, in order. Each gate must pass before the next stage starts.

### Set an OpenCode goal first (where supported)

If your harness supports persistent goals (OpenCode `/goal`, or the `create_goal` tool), set one before Stage 1. The prompt text stays the specification; the goal is the completion contract that keeps the run going across turns until evidence closes it. Objective:

```
/goal Complete a PFCT run on $REPO per $KIT/prompt.md to the Definition of done below: intake and phases 0-9 artifacts gated clean, plans --strict green, Phase 10 items done or blocked with reasons, every finding that needs development planned at every severity, _complete written, completion report complete or complete_with_degradation.
```

Persist a plan mirroring the three stages plus the Final audit, and close the goal only after the Final audit passes (below). A goal is the in-session persistence layer; `_complete`, markers, and `RUN-LOG.md` remain the cross-session record it complements, never replaces. If an environment precondition blocks completion, close the goal unmet with that blocker named (honest termination), never pause it indefinitely awaiting input: autonomy rules still apply in full.

**Stage 1, review.** Answer the question each artifact exists for (`TASKING.md`), then write it. Create the branch, then run the bootstrap, then start the work. The bootstrap evaluates the preconditions, seeds the tree without clobbering it, records the git baseline, and decides. Exit 0 means proceed; any non-zero exit names the one check that failed.

```bash
git -C "$REPO" checkout -b "pfct/$(date -u +%Y-%m-%dT%H-%M-%SZ)" 2>/dev/null || git -C "$REPO" switch -c "pfct/$(date -u +%Y-%m-%dT%H-%M-%SZ)"
python3 "$KIT/bin/pfct_check.py" --root "$REPO" bootstrap
```

Do not re-derive a cleanliness gate from any document, and do not evaluate preconditions yourself. Bootstrap is the only opinion that counts, and it accepts a dirty tree by recording it.

If a document you open mentions section 2, a precondition row, or an abort on a dirty tree, you are reading the archived manual. Close it and continue.

Then run intake, then phases 0 to 7. Intake writes `$REPO/docs/pfct/intake.yaml`. Execution is AI-native per `AGENTS.md`: route work by tier (local model by default, strongest available for Tier A calls), use compiled prompts where they exist for your model family, and open the `RUN-LOG.md` run header with `model:`/`routing:`/`prompts:` lines, which the `verify` gate checks.

**Stage 2, plan.** Phases 8 and 9 compose the plan at `$REPO/docs/plans/pfct/` and then rationalize it: verify every path and symbol against the codebase, run every exit test, remove every open decision.

**Stage 3, execute.** Phase 10 implements the plan on branch `pfct/<run-id>`, one commit per item, tracked in `$REPO/docs/plans/pfct/execution/todo.yaml`.

```bash
python3 "$KIT/bin/pfct_check.py" --root "$REPO" intake
python3 "$KIT/bin/pfct_check.py" --root "$REPO" all
python3 "$KIT/bin/pfct_check.py" --root "$REPO" capability
python3 "$KIT/bin/pfct_check.py" --root "$REPO" plans --strict
python3 "$KIT/bin/pfct_check.py" --root "$REPO" execution
python3 "$KIT/bin/pfct_check.py" --root "$REPO" commits
```

Stage 3 is the only stage that edits source. Read `$KIT/EXECUTION.md` before it, and treat its prohibitions as absolute.

### Prior state

- `$REPO/docs/pfct/_complete` exists: the run is finished. Run `recheck`, update statuses, report. Do not silently re-run.
- `$REPO/docs/pfct/_resumable` exists: resume from the first phase without a matching marker.
- Neither: start at intake.

### Definition of done

- `pfct_check.py --root "$REPO" all` exits 0.
- `$REPO/docs/pfct/_complete` exists.
- `$REPO/docs/plans/pfct/plan.yaml` exists, and every finding that needs development has a plan item (all severities; `fixed`/`disputed`/`unverifiable` exempt by status with evidence).
- Every plan item has `items/<id>.md` with closed decisions and an executable acceptance test.
- `pfct_check.py capability` exits 0: every differentiating capability has a frontier with an archived source, all sixteen hygiene and management clusters are modelled, and every critical, table_stakes and differentiating capability (plus any hygiene or management capability below parity and any optional capability below frontier/beyond) reaches a plan item or a finding.
- `pfct_check.py plans --strict` exits 0 after rationalization, with no source change in the tree.
- Every done item's commit touches only the files that item declared.
- `pfct_check.py execution` exits 0, and every todo entry is terminal: `done`, or `blocked`/`skipped` with a reason.
- `pfct_check.py commits` exits 0: every checkpoint has a ledger entry, and every message follows the convention.
- `$REPO/docs/pfct/99-completion-report.yaml` has `result: complete` or `complete_with_degradation`.

Anything less is an incomplete run. Say which check failed and why; do not report success.

### Final audit

`all` exiting 0 is necessary but not sufficient on its own. Run the full completion sequence and require every line green before reporting success or closing any goal:

```bash
python3 "$KIT/bin/pfct_check.py" --root "$REPO" all
python3 "$KIT/bin/pfct_check.py" --root "$REPO" plans --strict
python3 "$KIT/bin/pfct_check.py" --root "$REPO" execution --strict
python3 "$KIT/bin/pfct_check.py" --root "$REPO" commits
test -f "$REPO/docs/pfct/_complete"
```

Write `_complete` only when the gate lines pass, then re-run `all`: phase 7 fails a complete result without the marker, so exit 0 afterward means the marker exists. If any line fails, the run is incomplete: record the failing check in `RUN-LOG.md`, write `_incomplete` where the failure protocol requires it, and report exactly that.

### What you write

Stages 1 and 2: only under `$REPO/docs/pfct/`, `$REPO/docs/research/`, and `$REPO/docs/plans/pfct/`. No source edits, no config. Commit at each checkpoint in `$KIT/GIT.md`.

Stage 3: source edits are permitted, but only the files named in each item's `## Files touched`, only on branch `pfct/<run-id>`, and only through a commit per item. `$KIT/EXECUTION.md` bounds this. Nothing outside the plan gets touched.

In every stage, no migrations that are already applied, no dependency upgrades not named in an item, and no AI attribution in commits.

The fingerprint ignores all three roots. Changed paths outside them are compared against the intake baseline by `plans`; a non-zero count at intake is pre-existing dirt, recorded, not fatal:

```bash
git status --porcelain | grep -vE '^.. docs/(pfct|plans/pfct|research)/' | wc -l
```

### What you report

1. Anything in `disclosures.md`, first.
2. Verdict: complete, complete_with_degradation, or failed at phase N.
3. Counts by severity and by status, from `findings.yaml`.
4. Every P0, with ID and one line.
5. Coverage debt, with the reason for each entry.
6. The top three items from `99-roadmap.md`.
7. Execution: items done, blocked, skipped, commits, and the reason for each blocked or skipped item.

---

## If you are a human issuing this

Point an agent at this file from inside the target repository, or paste the block below.

```
Do a PFCT on this repo.

Read ~/src/pjs/tooling/pfct/prompt.md and follow it exactly.
Make every decision yourself. Ask me nothing and wait for nothing.
```

With the kit on PATH or in context, the file is the whole instruction. Nothing else is needed, by design: no YAML to fill, no competitors to name, no credential to paste.

## Deliberate omissions

| Omitted | Why |
|---|---|
| Competitors | Intake scores and ranks them (`INTAKE.md` Step 5). Naming one reintroduces the manual step |
| Credentials | Intake resolves them through the `pass` ladder (`INTAKE.md` Step 3). Pasting a secret puts it in the transcript |
| Thresholds | `QUALITY.md` defaults apply unless the repository states its own SLO |
| Repo path | Derived from the working directory, so the same file works on any target |

## Failure modes this file is written against

| Failure | Guard |
|---|---|
| Agent asks a question and stalls | The autonomy clause, repeated in `AGENTS.md` |
| Agent reviews the kit instead of the repo | `REPO` derived from `$PWD`, `--root "$REPO"` on every call |
| Agent writes outside the write roots | The write clause plus the fingerprint check in `plans`, which fails when the tree moves |
| Agent claims success on a failed check | Definition of done is a zero exit code, not a summary |
| Agent re-runs a finished review | The `_complete` branch routes to `recheck` |
| Agent hardcodes the kit path | `KIT` is the directory containing this file |
