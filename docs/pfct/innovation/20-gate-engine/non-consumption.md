# Non-consumption: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

This lens looks for people who have the job and use nothing, names the barrier that stops them, and asks what version of the product removes it. The job is J-1, a trustworthy completeness verdict on a repository. A barrier counts only when it blocks someone who has the job, not merely someone who has no interest.

## Process

I read the segments and pains in `00-users.yaml`, `pyproject.toml`, the `_main` and `_run_intake_prelude` code in `cli.py`, `check_commits` in `git.py`, and the lane's internationalization note. I named barriers from code and requirements, since no record of turned-away users exists. Each barrier was then checked for whether a change inside the engine could remove it.

## Analysis

**Barrier: the target is not a git repository.** `_run_intake_prelude` returns without bootstrapping when there is no `.git`, `fingerprint` exits with "not a git working tree", and `check_commits` cannot resolve shas. A document set, an exported source tree or a vendored drop is shut out. F-KIT-35 shows the kit already widened once to reach document targets. The product version computes a fingerprint from file hashes and states plainly that history checks were skipped.

**Barrier: English.** Messages are English only. The primary consumer is a model that reads English, and `00-users.yaml` names no operator who does not.

**Barrier: install.** Python 3.10 or later and PyYAML. `require_yaml` gives an install hint instead of a traceback. This is low.

**Barrier: no agent harness.** A person can run the gates from a terminal but cannot produce the artifacts they check without great effort. The engine alone does not solve that; the protocol does.

Only the first barrier is both real in code and removable inside the engine.

## Options considered

Weighed: degraded mode, requiring `git init` with an initial commit as a documented step (cheap, but writes into someone's tree), and a hosted service that accepts an upload (breaks offline verification, requirement 15). The degraded mode was preferred because it touches nothing in the target tree.

## Considerations

A degraded green is easy to mistake for a full one, so the output must say which checks did not run and `--strict` should fail. The exclusion list that stands in for `.gitignore` will sometimes hash build products and give an unstable fingerprint.

## Outcomes

| Candidate | Verdict |
|---|---|
| Degraded no-git mode: fingerprint from file hashes when the target is not a repository | kept |
| Localized messages for non-English operators | assumption: probe whether any user in 00-users.yaml needs it across the next three intakes |

The no-git mode was kept because the barrier is visible in three code paths and the fix is local. Localisation is an assumption: the barrier is plausible in general and no recorded user hits it, so it waits for one to appear in intake.

## Discussion

The lens is weak here: the engine's non-consumers are mostly non-consumers of the whole protocol. It still found a hard stop the other lenses passed over.

**Not in the pool:** a read-only mode that judges a tree without bootstrapping files into it, for people unwilling to let a tool write.

## Diagram

```mermaid
flowchart LR
  u1["exported or vendored tree"] --> b1["barrier: no git"] --> r1["file hash fingerprint, skipped checks listed"]
  u2["non-English operator"] --> b2["barrier: English messages"] --> r2["probe for demand first"]
  u3["no agent harness"] --> b3["barrier: artifacts too costly by hand"] --> r3["outside the engine"]
```
