<!-- docs-qa: ignore-file SLOP001 -->
<!-- 'landscape' is the domain term from competitive analysis, not filler. -->
# PFCT runbook

Operator-facing procedure. The agent follows `AGENTS.md`; this file is for the human who commissioned the run and for the human reading the debris afterwards.

## 1. Preflight

The agent runs these itself, during intake. Nothing on this page is your job unless you want to override an inference.

```bash
TARGET=/path/to/target

# 1. is a git working tree
git -C "$TARGET" rev-parse --is-inside-work-tree

# 2. record the dirty baseline, do not require a clean tree
python3 bin/pfct_check.py --root "$TARGET" fingerprint

# 3. required tools
command -v rg psql jq python3 git

# 4. prior run state
test -f "$TARGET/docs/pfct/_complete" || test -f "$TARGET/docs/pfct/_resumable"

# 5 to 7. credential discovery, connection, read-only check
# Intake walks the ladder in INTAKE.md Step 3. You do not supply a URL.
# Recorded as ok, absent, or refused, and never as a secret.

# 7b. local test services, no containers
pg_isready -h 127.0.0.1 -p 5432
redis-cli -h 127.0.0.1 -p 6379 ping

# 8. constraints
# Intake reads config/CONSTRAINTS.md if present, otherwise infers from the repository.
```

| Failure | Effect | Who decides |
|---|---|---|
| 1, 3 | Abort. Not a git tree, or a required tool is missing. | agent, no override |
| 2 | Record `git_baseline` and `git_dirty`, continue. `plans` fails if the fingerprint moves | agent |
| 4 | Abort with "prior PFCT complete; pass `--force` to overwrite" | agent, `--force` |
| 5, 6 | `standard` coverage, `coverage-debt.md` entry, continue | agent |
| 7 | `refused`, `standard` coverage, continue. Never query a writable connection. | agent, no override |
| 8 | Infer constraints from the repository, continue | agent |

A dirty tree no longer aborts. The fingerprint proves the run added nothing, which is the actual requirement; demanding a clean tree only punished operators for having work in progress.

## 2. Initiation

There is nothing to fill in. Say one sentence:

> Do a PFCT on this repo.

The agent runs the bootstrap first. It is the executable opinion on the preconditions: git tree, stale kit, required tools, prior run state, then the scaffold copy and the git-baseline fingerprint. Exit 0 means proceed.

```bash
python3 bin/pfct_check.py --root "$TARGET" bootstrap
```

A dirty tree passes by being fingerprinted. The bootstrap is deliberately not prose: four runs aborted on a rule the agent re-derived from a document, and a decision moved into code cannot be re-derived.

The agent then runs intake (`INTAKE.md`): stack resolution, credential discovery, constraint inference, competitive landscape research, core job derivation, threshold selection, and the unknowns register. It writes `docs/pfct/intake.yaml` and the landscape note, seeds the artifact tree from `scaffold/`, and starts Phase 0.

Then it runs:

```bash
python3 bin/pfct_check.py --root "$TARGET" intake
```

Three optional overrides exist, and the run is complete without any of them:

| File | Without it | With it |
|---|---|---|
| `config/CONSTRAINTS.md` | constraints inferred from the repository | your constraints win |
| `config/sensitivity.yaml` | the default sensitivity rules | your weights win for named domains |
| `config/quality.yaml` | defaults from `QUALITY.md`, `competitor_count: 5` | your thresholds and pinned competitors |

Credentials come from `pass` first: `PFCT_PASS_ENTRY` if you set it, then the repo convention, then `pass find`. Only if `pass` yields nothing does the agent fall through the `INTAKE.md` ladder: environment, kit file, repository configuration, the deployed `.env` over SSH, platform config, then local peer auth. Every attempt is recorded in `intake.yaml` with its rung and outcome, so the fallback is visible rather than silent.

If the platform uses Keycloak, OpenBao, or SpiceDB, the agent uses the fleet instances read-only (`INTAKE.md` 3.8). Anything it must create carries a `pfct-<run-id>` prefix and is deleted before the item closes. It never stands up a substitute and never starts a container.

The deployed `.env` rung is often the only one that works: the database trusts the application host and not your laptop. The agent reads that file and runs its queries on the host, so the secret never crosses the wire.

Never write a credential to `config/db.env` unless you want to skip discovery entirely. Prefer `pass insert` and pin the entry with `PFCT_PASS_ENTRY`.

Everything the agent decides is recorded with its source in `intake.yaml`. Everything it could not establish becomes an `unknowns` row with the default it took and a `provisional: true` mark on dependent artifacts. `REQUESTS.md` is a report of those decisions, never an inbox: no row may block, and every row carries the default that was taken.

### Skill activation check (per harness upgrade)

After any OpenCode or harness major upgrade, verify the pfct skill still activates: in a scratch git tree, issue the probe sentence `do a PFCT on this repo` and record here the date, harness version, and whether the pfct skill activated. Description vocabulary is pinned by `test_skill_activation_triggers` in the kit suite; this probe is the observed counterpart, because specification conformance alone does not prove activation among competing installed skills.

## 3. Run

```bash
python3 bin/pfct_check.py --root "$TARGET" all
```

The validator does not run phases; the agent does. The validator tells the agent, and you, whether the tree is conformant at each point.

| Invocation | Effect |
|---|---|
| `all` | Run every check: intake, phases in order, lanes, verify, markers, recheck, quality, plans, research, execution, commits, capability, reviews, lengths, secrets, disclosures. |
| `phases` | Phase 0 to 7 checks in order. A phase that fails blocks the rest, because each phase depends on the one before it. |
| `lanes` | The lane checks, on every lane file present. |
| `verify` | The five verification checks. |
| `markers` | Every `_phases/*.done` and `_complete` carries the marker shape. |
| `recheck` | Execute every finding's `verify_cmd` at the target root and report exit codes. A `fixed` finding whose command exits 0 is a regression and fails the run. |
| `--force` | Remove `_phases/*.done`, write `_resumable`, then run the requested checks. Does not delete artifacts (see `README.md`, Running it more than once). |
| `--strict` | Treat structural advisories as failures. |

Phase order is fixed. A phase whose dependency is incomplete is not run.

The validator lives in the kit and is never copied into the target. The artifact tree is declared complete, so a copy under `docs/pfct/` would itself be an undocumented artifact.

## 4. During the run

The agent appends to `docs/pfct/RUN-LOG.md`:

- phase start and end timestamps,
- failed commands and reasons,
- rejected findings and why,
- degradations and reasons,
- questions written to `REQUESTS.md`.

`RUN-LOG.md`, `REQUESTS.md`, and `disclosures.md` are append-only. Do not truncate them between runs; a re-run starts a new `## Run <timestamp>` section.

## 5. Execution

Phases 8 and 9 write the plan; Phase 10 performs it. The tree is expected to be dirty during Phase 10, which is why it runs on `pfct/<run-id>` and why the precondition check is not re-run there.

```bash
python3 bin/pfct_check.py --root "$TARGET" plans --strict
python3 bin/pfct_check.py --root "$TARGET" execution
```

Progress is in `docs/plans/pfct/execution/todo.yaml`. Read `execution/report.md` for the per-item outcome. A blocked item is a legitimate result; a weakened exit test is not. The run ends blocked only when `Run status` in the report says so.

## 6. After the run

| File | Read it for |
|---|---|
| `docs/pfct/README.md` | Verdict, coverage ledger, finding counts by severity and status. Start here. |
| `docs/pfct/99-roadmap.md` | Dependency-ordered phases and the risk-weighted priority table. |
| `docs/pfct/90-architecture.md` | Programme backlog, shared services, non-goals. |
| `docs/pfct/findings.yaml` | The ledger. The only source of truth for status. |
| `docs/pfct/coverage-debt.md` | What the run did not cover, and what is owed. |
| `docs/pfct/manual-checks.md` | Findings that need a human. |
| `docs/pfct/disclosures.md` | Live vulnerabilities found during the review. Act on these first. |
| `docs/pfct/out-of-scope.md` | What was deliberately excluded. |
| `docs/plans/pfct/README.md` | How to use the plan. One page. |
| `docs/plans/pfct/plan.yaml` | Work items with owner, effort, dependency, and exit test. The delivery source of truth. |
| `docs/plans/pfct/milestones.md` | Delivery phases in dependency order. |
| `docs/plans/pfct/W-<nn>.md` | One workstream expanded into tasks. |

## Checking at the right tier (performance without less depth)

Full `all` re-verifies everything, including executing every invariant and finding verify_cmd. That is the milestone/final gate, not the per-change loop. During a run, check at the cheapest tier that can catch the current defect class:

| Tier | Command | When |
|---|---|---|
| One gate | `pfct-check --root . <gate>` | after editing that gate's artifacts |
| Frontier-only phases | `pfct-check --root . phases --frontier-only` | between checkpoints mid-run (later phases are not due; final gates never use this) |
| Shape only | `pfct-check validate --root .` | after writing/editing artifacts, before any gate |
| Full | `pfct-check --root . all` | milestone ends, resume after interruption, final audit |

Execution pools: `probe` and `recheck` run their commands in parallel (`PFCT_PARALLEL`, default 4, clamp 1-16; set 1 for strictly sequential debugging). Results and ledger order are identical either way. Research fetches are the other long pole: fetch independent sources concurrently (researchers per sub-question already parallelise by question; coordinator archiving should batch independent URLs, and large enumerations should shard by prefix across workers rather than paginate serially).

## Local gates

Run `llocal-ci` from the kit root before every push; it runs the research gate, the tests gate, and the secrets gate declared in `ci.toml`, each with a falsification mutation that must fail before the pass counts. Invocation cadence: `llocal-ci --tier fast` during development (research and secrets), the full `llocal-ci` run before pushing. The research gate is therefore the archive integrity cadence: every push re-verifies all 29 archived sources against their sha256 registry values, and no separate schedule exists or is needed.

Optional pre-push hook (copy into `.git/hooks/pre-push` and make it executable; the kit does not install it for you):

```bash
#!/bin/sh
llocal-ci --tier fast || exit 1
```

Hosted CI remains absent by the F-KIT-28 decision (account billing block made GitHub Actions jobs never start; a gate that never runs enforces nothing). Local invocation is the enforcement surface; this section is its record.

## Rendered review position

Rendered review (lane 19) is inventory-only while the kit ships no web UI: zero tsx/jsx routes measured 2026-12-10 (`find . -name '*.tsx'` and `*.jsx` outside venvs both print 0), and the shipped text artefacts carry zero hardcoded hex colours by the lane 19 token census. If a web UI lands, re-run lane 19 in full at 1440x900, 390x844, and 320px before the verdict rises above inventory-only; until then the degradation is re-argued at every run, not inherited silently.

## 7. Recovery

| Symptom | Cause | Action |
|---|---|---|
| `_complete` exists | Prior run finished | Take the recheck route (`prompt.md`), or `--force` for a fresh pass; the run does not stop |
| Phase fails its check | Structural defect in the phase output | Decide: retry differently (fix the artifact or its input), or move on as degraded with `decision: move_on` and a disclosure; the next phase runs |
| Marker exists but phase re-runs | `inputs_hash` mismatch | Expected when upstream inputs changed. Let it re-run. |
| Session died or context exhausted mid-run | Agent process ended between phases or lanes | Nothing for the operator to do: start a new session with `Do a PFCT on this repo`; `_resumable`, phase markers, and `RUN-LOG.md` summaries route it to the first unfinished phase |
| Lane fails only on the em-dash check | Prose used U+2014 | Replace with a comma, colon, or hyphen. Do not disable the check. |
| `unverifiable` status appears | `verify_cmd` produced a result that confirms neither defect nor fix | Inspect manually; the command is probably non-deterministic or environment-dependent |
| `regressed` status appears | A `fixed` finding's defect is back | Treat as a release blocker; the run exits non-zero deliberately |
| Coverage debt grows across runs | Production access or technique preconditions unavailable | Fix access, or accept and record. Entries are resolved, not deleted. |

## Report quality

The run's own reporting is a deliverable with a bar, not a by-product of the gates:

- **Composition.** `docs/pfct/README.md` leads with `## Verdict` (one paragraph: what this is, what is broken, what ships first), then counts by severity and status, then links. `99-roadmap.md` orders work in a priority table (rank, effort, exit criterion). A reader can act on Monday from the first screen.
- **Editing.** Every report file was read end to end after writing and carries its `## Self-review` changes. No placeholder, no superlative without a benchmark id, no count without a command behind it in a lane.
- **Scheduling.** A run's cadence is recorded: session timestamps in evidence, review date ranges in lanes, checkpoint commits per phase. Re-runs are scheduled by change (a new run id per branch), not by editing history; the ledger, not memory, says when judgement happened.
- **Distribution.** One entry point (`docs/pfct/README.md`), truthful counts that match `findings.yaml`, disclosures first when present, and no artifact outside the three roots. If the index and the ledger disagree, the report fails its own check before any reader trusts it.

## 8. What the run must not be used for

- As an implementation completion claim. Lanes are prescriptive. `status: fixed` means a `verify_cmd` now passes, not that a product is finished.
- As a penetration test. The agent records vulnerabilities; it does not exploit them.
- As a substitute for the deepening pass. The validator checks structure; only the reading of code at `file:line` checks truth.
