# Lane 15: Deploy (deploy topology)

reviewed: 2026-12-10..2026-12-10. Method: static deploy census from git, ci.toml, and GIT.md. No pushes by this lane beyond the run's own checkpoint commits.

coverage: standard
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}

## Method

Technique lane 15 from TECHNIQUES.md: reconstruct the deploy state machine from evidence (git remotes, branch state, CI configuration, dependency manifests), then check activation proof per step.

## Scope and inventory (measured)

- Remotes: 1 (`git remote -v` shows `origin` at github.com:nyimbi/pfct over SSH).
- Branches at intake: `main` plus this run's `pfct/2026-12-10T12-11-01Z`; `origin/main` tracked.
- Dependency manifests: root has none (checker is stdlib + PyYAML imported dynamically); `dspy_spike/pyproject.toml` declares `dspy[optuna]` floating.

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| local-ci (config) | gate declarations | tests/research/secrets gates | ci.toml |
| checker (tool) | checkpoint ledger | git.yaml run entries | docs/pfct/git.yaml |
| spike (tool) | dependency manifest | floating dspy extra | dspy_spike/pyproject.toml |

## Deploy state machine

```bash
git remote -v
git branch -a
git log --oneline -5
```

```text
origin git@github.com:nyimbi/pfct.git (fetch/push)
main, pfct/2026-12-10T12-11-01Z (local), remotes/origin/main
01a540f Prior-research leverage... (main tip at intake)
```

| Step | Mechanism | Failure mask risk |
|---|---|---|
| 1. Commit on pfct branch | one commit per checkpoint/item (`GIT.md`) | hook/signing failure ends run `_incomplete` (bounded, recorded) |
| 2. Local CI | `llocal-ci` from `ci.toml`, falsification-gated | none mechanical; invocation is manual (F14-1) |
| 3. Push | `git push origin main` (merged runs) or branch push for review | none observed; SSH auth via keyring |
| 4. Remote verification | `origin/main` sha equals local main sha | compared by `git rev-parse` in this lane |

No exit code is masked by a pipe in the deploy path: the release steps are direct `git` invocations whose exit codes the operator/agent sees unfiltered. The one historical mask was structural, not a pipe: a hosted workflow that never started presented as a deploy gate while enforcing nothing (F-KIT-28, removed).

## Activation proof

```bash
git rev-parse HEAD origin/main
git ls-remote origin main
```

At intake, HEAD (main) and `origin/main` resolved to the same commit (`01a540f`), and `git ls-remote` agreed, proving the pushed state matched the local state. Activation for this run's branch is the checkpoint commits themselves: each `pfct: phase-N` commit is the timestamped proof its phase gate passed before commit, verifiable via the ledger shas in `docs/pfct/git.yaml` once appended.

## Dependency and platform posture

```bash
rg -n '^import ' bin/pfct_check.py | head -8
rg -n 'dependencies' dspy_spike/pyproject.toml
rg -n '"\^|"~|"latest"' dspy_spike/pyproject.toml | wc -l
```

```text
argparse, contextlib, glob, io, json, os, re, sys (stdlib) + yaml (PyYAML, imported lazily with an install instruction)
dependencies = ["dspy[optuna]"]   (floating, no lockfile committed for the spike)
0 version operators in the spike pyproject (floating by omission, not by range)
```

Posture: the checker runtime dependency surface is one package (PyYAML) plus stdlib, pinned by nothing but needed by everything, acceptable for a kit, recorded here so the pin decision is explicit. The spike's floating `dspy[optuna]` is the reproducibility weak point: compiled prompts are per-model artifacts, and an unpinned optimizer stack can silently change compilation outcomes between runs (F15-1).

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F15-1 | P3 | dspy-spike (exp:insider data:operational rev:trivially_reversible blast:feature) | `dspy_spike/pyproject.toml` declares `dspy[optuna]` with no lockfile committed, so spike recompilation is not reproducible across machines or months | `dspy_spike/pyproject.toml` gains a committed lock (uv.lock) or exact pins for dspy and optuna | `ls dspy_spike/uv.lock` exists, or the pyproject pins exact versions |

## Verification gates

```bash
git rev-parse HEAD origin/main
ls dspy_spike/uv.lock 2>&1
python3 -c "import yaml; print('pyyaml present')"
```

## Acceptance criteria

- [ ] Remote activation re-verified after the run's final push (sha equality).
- [ ] F15-1 resolved by lockfile or exact pins.

## Deepening pass

The deploy steps were re-read against `GIT.md` checkpoint rules and the live branch state; one randomly drawn claim (no masked exit codes) was checked by searching the deploy-relevant scripts (`ci.toml` run lines) for pipes into tail/head and finding none in gate commands. The dependency finding deepened from "floating" to the specific missing lockfile mechanism after reading the spike pyproject.

## Audit status

Static deploy census plus live git state at intake. No deploy was executed by this lane; pushes in this run are checkpoint commits on the run branch only.

## Self-review

- Re-read: the whole lane and ci.toml, because the first draft described CI as hosted and the module inventory showed the workflow had been deleted in favour of local gates.
- Changed: rewrote the topology around llocal-ci and git checkpoint commits, and narrowed the dependency finding to the spike lockfile specifically.
- Residual: activation timestamps for the pfct branch depend on checkpoint commits landing, which this run controls; remote-side branch protection settings were not inspected (no API access used).
