# Handoff

Status as of 2026-12-18, branch `main`. The last pushed commit is `af392b6`. Work in progress is uncommitted in the working tree (listed below), and part of it is staged.

## Task in progress: innovation lenses and the innovation gate

The owner asked for six innovation lenses to be added and the keyword-only innovation gate to be replaced. The owner made three rulings during the work. Follow them exactly:

1. **Every lens generates ideas; none exists only to cut.** Kano and working backwards are generators too.
2. **Floors, not caps.** At least 40 candidates in each domain's pool and at least 20 kept. There is no upper limit: every candidate that passes the evidence check is kept and goes into the plan. A rejected candidate is replaced by generating more, never subtracted from the total.
3. **Backfill the kit's own lanes for real.** `docs/pfct/20` to `24` get genuine pools that meet the floors. No legacy exemption.

The owner also asked for Haiku subagents on mechanical tasks.

### What is done (in the working tree)

| Path | State | Change |
|---|---|---|
| `docs/research/innovation-lenses/README.md`, `SYNTHESIS.md` | staged | Research note and synthesis for the six lenses |
| `docs/research/sources/{,md/,raw/}src-innov-*` | staged | Six archived sources: von Hippel, Christensen Institute, Ritchey, Vogels, BMI Lab, Teller |
| `docs/research/sources.yaml`, `sources/INDEX.md`, `findings.yaml` | staged | Sources registered; findings F-INNOV-01 to 06. The `research` gate passes |
| `prompts/innovation.md` | staged | Six new lenses (lead users and workarounds, non-consumption, morphological analysis, business model patterns, the 10x question, working backwards); Kano is also a generator; sections "Floors, not caps" and "Recording the pool" |
| `prompts/research.md` | staged | Question 5 lists every lens; line 31 now says floors, never caps |
| `docs/pfct/_templates/lane.md`, `scaffold/docs/pfct/_templates/lane.md` | staged | Innovation analysis is now a candidate pool table (the two files stay identical) |
| `pfct_gates/lanes.py` | unstaged | New `_lane_innovation` helper with `GENERATOR_LENSES` (19 lenses), `INNOVATION_MIN_POOL = 40`, `INNOVATION_MIN_KEPT = 20`. It replaces the old keyword check |
| `schemas/lane-exemplar.example.md` | unstaged | A 40-row example pool: 22 kept, 14 rejected, 4 assumptions, all 19 lenses |
| `tests/test_pfct_check.py` | unstaged | Seven new tests in `DomainLaneDeepeningTest`. All seven failed against the old gate and pass against the new one |

**Checks on the full working tree:**

| Check | Result |
|---|---|
| ruff | clean |
| `python3 -m unittest discover -s tests` | 342 tests, OK |
| docs-qa | 0 errors |
| `pfct-check --root . all` | exit 1: the five kit lanes below fail `lane/innovation` (expected until they are backfilled) |

A backup of the pre-change gate is at `/private/tmp/claude-502/-Users-nyimbiodero-src-pjs-tooling-pfct/6e223d0e-f0a6-4b31-a53f-b4f0b519e585/scratchpad/lanes.py.bak`. `git show HEAD:pfct_gates/lanes.py` gives the same file.

### The pool format the gate enforces

Inside each domain lane's `### Innovation analysis` section, a table with these columns, in any order:

```
| Candidate | Pain | Lenses | Evidence | Kano | Verdict |
```

**Facts checked per row:**

- **Pain:** a `P-n` or `J-n` id that exists in `docs/pfct/00-users.yaml`. The kit has P-1 to P-4 and J-1 to J-3.
- **Lenses:** at least one lens that matches `GENERATOR_LENSES` in `pfct_gates/lanes.py`. Use the names there: "TRIZ contradiction", "TRIZ Ideal Final Result", "TRIZ evolution trends", "TRIZ resources", "outcome-driven JTBD", "Blue Ocean ERRC", "Wardley", "SIT ...", "analogy", "technology push", "autopilot", "inversion" or "pre-mortem", "lead users" or "workaround", "non-consumption", "morphological analysis", "business model patterns", "10x question", "Kano", "working backwards".
- **Verdict:** must start with one of:
  - `kept`: the Evidence cell must cite `src-...`, an `F...` finding id (`F-KIT-17`, `F20-1`), `KC-n`, or a backticked file path; the Kano cell must be must-be, performance or delighter.
  - `rejected because <reason>`: the verdict needs at least four words.
  - `assumption: <how it will be tested>`: the verdict must mention test, measure, probe or experiment.

**Pool-level floors:**

- at least 40 rows;
- at least 20 kept;
- every one of the 19 lenses appears on at least one row, or the section has a line `- No candidate from <lens>: <reason of 10 or more words>`.

`schemas/lane-exemplar.example.md` is the worked example.

### Left to do, in order

1. **Commit unit 1, the staged set.** It was being verified in a worktree at `.../scratchpad/wt-u1`: HEAD plus the staged diff, running `all` and the test suite. In that state the old gate is still active, so `all` should pass. Commit it once both pass, with a message like "innovation: six more lenses, floors not caps, candidate pool format". Then remove the worktree with `git worktree remove`.
2. **Backfill the five kit lanes**, one commit per lane:
   - lanes: `docs/pfct/20-gate-engine.md`, `21-protocol-docs.md`, `22-templates-schemas.md`, `23-research-archive.md`, `24-dspy-spike.md`;
   - for each, keep its existing TRIZ paragraph as the intro and add the pool table;
   - draw candidates from that lane's real findings (`F20-1` and so on), the F-KIT findings in `docs/findings.md`, its SOTA baseline, and sources that exist in `docs/research/sources.yaml` (for example `src-judge-bias`, `src-slopcodebench`, `src-harness-effect`, `src-unhobbling`, `src-dspy-gepa`, `src-anthropic-context`, `src-model-routing`, `src-eval-framework`, and the `src-dr-*` and `src-innov-*` sources);
   - candidates must be genuine improvements to PFCT, not filler, because they become the kit's backlog;
   - each lane's pool still passes the old gate, because it names TRIZ and Kano, so these commits are green on their own.
3. **Commit the gate last:** `pfct_gates/lanes.py`, `schemas/lane-exemplar.example.md` and `tests/test_pfct_check.py`. Add an F-KIT-40 row to `docs/findings.md`: the innovation gate passed any section containing "triz" or "kano", with no check of pains, evidence or breadth; fixed by `_lane_innovation`. Chain the commit on ruff, the suite, `all` and docs-qa, each by its own exit status.
4. **Push.**

## Earlier queue (unchanged)

1. **Split the remaining six gates** in `pfct_gates/DEBT.md`, one per commit: `check_quality` (next), `phase0`, `check_execution`, `check_lane`, `cmd_bootstrap`, `check_verify`.
   - Read the whole function first. The `check_research` split turned up a real defect (F-KIT-38); fix any such defect in its own commit, with a failing test, before splitting.
   - `check_lane` now calls `_lane_innovation`, which already lowers its size.
2. **Proof protocol per split:**
   - run the old gate from a `git worktree` at HEAD with `--root` pointed at the same trees as the new gate;
   - `cmp` the outputs on the kit root, a dense fixture that reaches every branch, and a sparse fixture;
   - run an AST audit of message call sites;
   - run ruff, the suite, `all` and docs-qa, chaining the commit with `&&` on their own exit statuses.
3. **Add a docs-qa gate to `ci.toml`** (closes F-KIT-39). It needs a `falsify` mutation and no hard-coded machine path (F-KIT-34).
4. **Final close-out:** full suite, `llocal-ci`, `pfct-check --root . all`, docs-qa, and update `docs/findings.md`.

## Working notes

- Never `git add -A`. Stage explicit paths and check `git diff --cached --stat`.
- No AI attribution in commits (the owner's CLAUDE.md overrides the harness default).
- No em or en dashes anywhere.
- Revert from file backups, never with `git checkout -- <file>`.
- `docs/plans/pfct/IMPLEMENTATION-PROMPT.md` is generated: change `plan.yaml` or `pfct_gates/handoff.py`, then run `python3 bin/pfct_check.py handoff --root .`.
- Archived sources under `docs/research/sources/` must stay byte-identical.
- The test output line `[validate] findings.yaml: findings must be a list, got int` comes from a passing negative fixture.
- `rm -rf` is blocked by a hook; delete specific paths, or use `git worktree remove` for worktrees.
- Firecrawl refuses this network without an API key; use WebSearch and curl.
- Do not commit `.DS_Store` files.
