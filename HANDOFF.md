# Handoff

Status as of 2026-12-22, branch `main`, pushed, head `8010e82`. Tree clean apart from untracked `.DS_Store` and `uv.lock` (origin unknown, not mine; decide whether to commit or ignore it).

## Done: innovation narratives

Every innovation step now needs a written narrative with a framework diagram
(`docs/innovation-narratives.md`, `pfct_gates/narratives.py`). Domain lanes keep
`docs/pfct/innovation/<lane>/`: one file per lens plus a README. The kit's five
lanes have all 100, marked reconstructed. Open from that work: F-KIT-44 and
F-KIT-45 (F-KIT-43 is fixed) in `docs/findings.md`. Ideas the writers marked "Not in the pool" sit
in the narratives' Discussion sections and have not been added to any pool.

## Done: reset

`pfct-check reset --yes` archives a target's run to `docs/pfct-runs/` so the
next starts at step 1 (`docs/reset.md`).

## Done: `score` requires the narratives

Each `target.yaml` domain needs `docs/pfct/innovation/<domain-id>/` with
`pool.md` (40 candidates, 20 kept) and the lens narratives (F-KIT-46).
`lanes.check_pool` serves both gates. A repository already mid-run will fail
`score` until it writes them.

## Done: innovation lenses and the innovation gate

The owner's rulings, which still govern any follow-up: every lens generates ideas and none only cuts (Kano and working backwards generate too); floors, never caps, so at least 40 candidates and 20 kept per domain with no ceiling, and every candidate that passes the evidence check goes into the plan; the kit's own lanes get real pools, not a legacy exemption.

| Commit | What |
|---|---|
| `35bf166` | Six new lenses in `prompts/innovation.md` (lead users and workarounds, non-consumption, morphological analysis, business model patterns, the 10x question, working backwards), six archived sources and findings F-INNOV-01 to 06, candidate pool format in the lane templates, floors-not-caps wording in `prompts/research.md` |
| `290f286`, `8e3f2ce`, `07723b6`, `b233ae5` | Kit lanes 20, 21, 22, 23 backfilled: 27 to 30 kept candidates each across all 19 lenses, every cited id checked against the registers |
| lane 24 commit | Lane 24 backfilled, 27 kept |
| `dd23824` | `_lane_innovation` in `pfct_gates/lanes.py` replaces the keyword check (F-KIT-40); 40-row exemplar; seven regression tests, each seen to fail against the old gate |

Checks at head: ruff clean, 342 tests OK, `pfct-check --root . all` exit 0, docs-qa 0 errors.

### Commit 8010e82 (19 Dec, not from the innovation session): deepened candidate standard

Adds three optional pool columns (Must-be-true, First test, Risk). `innovation_pool` parses them when present and `_lane_innovation` raises one advisory per lane when kept rows lack them; nothing fails. Reviewed 2026-12-22: ruff clean, 346 tests OK, `all` exit 0, the backward-compat test covers both directions. Consequences:

- Backfilled 2026-12-22: all 141 kept rows in lanes 20 to 24 carry Must-be-true, First test and Risk (written from the item documents; the first tests are proposals, none was run), so the advisory no longer fires on the kit. Before that, all five lanes carried it. `--strict` already failed on unrelated advisories (phases, finding/expect pipes, research SYNTHESIS theory sections), so this is not a new strict blocker, but it is new noise.
- Done 2026-12-22: both template copies and the exemplar carry the nine-column header, the exemplar's 22 kept rows have real Must-be-true, First test and Risk cells, and the tests that assumed a six-column row now select kept rows by cell. New lanes no longer start with the advisory.

### Follow-ups worth doing

1. **Plan items are written, not built.** The 141 kept candidates are 123 pending items, P-101 to P-127 (lane 20, W-05), P-201 to P-226 (21, W-06), P-301 to P-326 (22, W-07), P-401 to P-425 (23, W-08), P-501 to P-519 (24, W-09). Each has a ten-section document under `docs/plans/pfct/items/`, and the plans gate (F-KIT-41) fails if a kept candidate has no item. Their taxonomy keys are not in `capability-taxonomy.yaml` yet: the capability gate also needs a `**capability:**` line in the lane and a model entry, so items cite candidates, not capabilities. Build them in dependency order per `plan.yaml`; P-112 splits the six DEBT gates.
2. **A quality check beyond the gate.** The gate verifies shape: ids exist, lenses are named, floors are met. Whether a candidate is any good is the reviewer's job (`prompts/review.md`). Consider adding pool quality to the foundation reviewer's brief.
3. **Lens coverage keywords** in `GENERATOR_LENSES` match on phrases. A row that names a lens in unusual words will not count. If real lanes hit this, add the phrasing rather than loosening the rule.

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

## Done: end-to-end examination of the loop

F-KIT-47 to 49 in `docs/findings.md` are fixed. The briefs now call the kit by path, not by a `pfct-check` that may not be installed. Checked by running `handoff` and `score` on a throwaway repository; a full loop on a real product has not been run.

Both questions raised there (cost, and floors on document targets) are answered by the run modes below.

## Done: normal and deep modes

Spec and plan in `docs/modes.md`. `target.yaml` `mode` is `normal` (default) or `deep`; document targets drop the new-capability floor and need `pass` records plus a `documents` verdict from the reviewer. `tests/test_score.py` covers the five acceptance items, and the history reset was checked against the real `reset` command.

A run started before this change has no `mode`, so it is now judged as normal. Set `mode: deep` in its `target.yaml` to keep the old floors. The normal-mode lens set and floors are judgement, not measured.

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
