# Handoff

Status as of 2026-12-18, branch `main`, head `13f667d`, pushed. Tree clean apart from untracked `.DS_Store` files.

## Done this session

| Commit | What |
|---|---|
| `c168ff7` | `check_plans` split into named section helpers, `noqa` removed (was uncommitted at the last handoff) |
| `b6439a2` | Real defect fixed in the research gate, F-KIT-38: a source with a missing extract was checked against the previous source's quotes (false failures blaming the wrong source), or crashed the gate with `NameError` as the first source. Regression tests `ResearchQuoteScopeTest` in `tests/test_pfct_check.py`, both seen to fail before the fix |
| `3cc38fe` | `pfct_gates/handoff.py` generated a dash in the implementation prompt header; fixed and `docs/plans/pfct/IMPLEMENTATION-PROMPT.md` regenerated |
| `9343cfe` | F-KIT-39: 1538 docs-qa errors (em and en dashes) had reached `main` across 86 files, including `prompt.md` and the prompts, because `ci.toml` runs no docs-qa gate. Normalised on flagged lines only; three placeholder-link false positives marked with inline ignores; the findings table's missing Status cells added. docs-qa now 0 errors |
| `13f667d` | `check_research` split into named section helpers, `noqa` removed |

Every split was proven the same way: byte-identical output and exit codes, old (HEAD) against new, on the kit root, an error-dense fixture that reaches every branch, a sparse fixture and an empty fixture. An AST audit confirmed the multiset of emitted message call sites is unchanged. `ruff check pfct_gates/` is clean, the full test suite is green, `pfct-check --root . all` passes and docs-qa has 0 errors.

## Left to do

1. **Split the remaining six gates** in `pfct_gates/DEBT.md`, one per commit:

   | Function | Module | Complexity | Statements |
   |---|---|---|---|
   | `check_quality` | quality | 35 | 100 |
   | `phase0` | phases | 28 | 94 |
   | `check_execution` | execution | 30 | 93 |
   | `check_lane` | lanes | 20 | 92 |
   | `cmd_bootstrap` | bootstrap | 18 | 68 |
   | `check_verify` | verify | 16 | under limit (complexity only) |

   Next: `check_quality`. Read the whole function before splitting: the `check_research` split turned up a variable carried across loop iterations (F-KIT-38). Fix any such defect first in its own commit, with a failing test, so the split is proven against correct behaviour.
2. **Proof protocol per split**:
   - back up the module to the scratchpad;
   - run the old gate from a `git worktree` at HEAD with `--root` pointed at the same trees as the new gate (a worktree checkout changes some raw-file hashes, so do not run the old gate on the worktree's own tree);
   - compare with `cmp` on the kit root, a dense fixture that reaches every branch (confirm by listing the distinct messages), and a sparse fixture;
   - run the AST message-site audit;
   - run `ruff check pfct_gates/`, `python3 -m unittest discover -s tests`, `python3 bin/pfct_check.py --root . all` and docs-qa, chaining the commit on their own exit statuses (`&&`), never on a `| tail`.
3. **Add a docs-qa gate to `ci.toml`** (F-KIT-39 is only half closed without it). The gate needs a `falsify` mutation (`require_falsification = true`) and must not hard-code a machine path (F-KIT-34): resolve the script from an environment variable or vendor it.
4. **Final close-out** once `DEBT.md` is empty: full suite, `llocal-ci`, `pfct-check --root . all`, docs-qa, and update `docs/findings.md` for any defect found along the way.

## Working notes

- Kit development is gated by its own checks; `llocal-ci` runs the full local CI (`ci.toml`: tests, research, secrets).
- `docs/plans/pfct/IMPLEMENTATION-PROMPT.md` is generated: change `plan.yaml` or `pfct_gates/handoff.py`, then run `python3 bin/pfct_check.py handoff --root .`. Never edit the output.
- Archived research sources under `docs/research/sources/` are excluded from docs-qa and must stay byte-identical; never edit raw bytes.
- The test output line `[validate] findings.yaml: findings must be a list, got int` comes from a passing negative fixture, not a failure.
- Do not commit `.DS_Store` files.
