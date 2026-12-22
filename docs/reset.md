# Starting a run again

## Requirement

A repository that has had a PFCT run can be reset, so a new run starts from step 1.

`python3 $KIT/bin/pfct_check.py --root $REPO reset` lists what would happen and exits 1. With `--yes` it:

- moves `docs/pfct/` to `docs/pfct-runs/<UTC timestamp>/`, ignored files included;
- commits that move and nothing else, leaving other staged and unstaged work as it was.

It keeps product code, `docs/research/` (the archived sources), the branch, and the owner's judgement file. It refuses when there is no `docs/pfct/`, when `--root` is not the top of a git repository, and when it is the kit itself, whose `docs/pfct/` holds templates the kit uses. If the commit fails, the files go back.

`score` compares each review round with its first committed form. That comparison restarts only at a commit that archives a `review.yaml` under `docs/pfct-runs/`, so deleting and rewriting the file still fails.

Non-goals: undoing the product changes an earlier run made (use git); deleting old runs.

Review log:

- Round 1: a plain delete left the old rounds in git history, so the next run's first review would fail forever. Added the restart rule.
- Round 2: archive instead of delete; `score` must not count `docs/pfct-runs/` as a product change.

## Steps

1. Failing tests in `tests/test_reset.py`.
2. `pfct_gates/reset.py` with `cmd_reset(root: str, yes: bool) -> int`; `reset` and `--yes` in `pfct_gates/cli.py`.
3. `pfct_gates/score.py`: the restart rule and the exclusion.
4. `prompt.md` and `README.md`.

Review log:

- Round 1: the command is not part of `all`; it changes the repository.
- Round 2: the preview exits 1 so that an agent cannot take it for a completed reset.

Rollback: `git revert` the reset commit in the target, or the feature commit in the kit.
