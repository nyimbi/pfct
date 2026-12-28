# PFCT kit

**Zero-touch, autonomous, evidence-gated platform reviews: from first fingerprint to executed plan, with no human in the loop, no deferrals, and no unverified claims.**

Constitutive documents for the Platform Completeness and Fitness review. The kit is the specification.

Site: https://nyimbi.github.io/pfct/

The manual the kit grew from is in `archive/1-manual.txt`, kept for provenance and never read during a run: its clauses and the kit's rules diverged, and a process with two authorities has none. The complete, operative process is the set of files here.

Every point where the kit departs from the archived manual is recorded in [Decisions](#decisions-against-the-archived-manual), with the reason, so a reader can tell a deliberate choice from a drift.

## What PFCT does

PFCT (Platform Completeness and Fitness Test) is an autonomous protocol that directs a coding agent to make a repository measurably better: to cover its whole domain, beat the best product in it, be well built and be a pleasure to use. You tell an agent "Do a PFCT on this repo." The agent derives the users and their jobs, the competitors and the thresholds itself, records its decisions, and works without asking questions. Its job is to build until the improvement is measurably true, not to write about it.

The work is a loop of six steps (`prompt.md`), on a `pfct/` branch:

1. **Understand.** Research users and their pain, domain requirements, the best products job by job, what this product does today (measured by running it), its architecture, and what should exist that no product offers yet.
2. **Aim.** Set the target: jobs, features, benchmarks, design direction and architecture. A reviewer that did not do the work judges whether it follows from the evidence.
3. **Measure.** Turn the target into checks that execute, and record the baseline with `score` before changing any product code.
4. **Plan.** Plan the whole change in dependency order, with milestones that each leave the product working. A fresh reviewer judges the plan.
5. **Build.** One plan item at a time: tests first, verify, one commit per change.
6. **Judge.** A fresh reviewer does each job in the running product and compares it blind, in both orders, with the benchmarks. Defects and missing jobs go back into the loop.

The run is done when `score` exits 0: every domain's candidate pool and narratives on record, target and plan judged sound, every job working, every check passing, and a review of the latest code preferring this product to each benchmark while adding nothing new. If two build-and-judge rounds in a row make no progress, it stops and reports what is left and why.

Facts are executed; quality is judged. A check proves a job works. It cannot say the job is done well, so that verdict comes from a reviewer with a fresh context who gives reasons.

The run also learns from you: it records what you change in its target, catalog and aim, and writes the lessons to `~/.config/pfct/judgement.md`, which later runs read before they aim.

## Normal and deep

A run is normal unless you ask for a deep one ("do a deep PFCT on this repo"). Both hold the same standard of proof; deep looks for far more that is new.

| Per domain | Normal | Deep |
|---|---|---|
| New capabilities, at least | 5 | 20 |
| Candidates / kept, at least | 15 / 5 | 40 / 20 |
| Innovation lenses | 6 | all 29 |
| Narratives | one | one per lens, plus a summary |

`score` prints the mode. A run committed as deep cannot turn normal without `reset`.

## Innovation

Step 1 generates new ideas through up to 29 lenses (`prompts/innovation.md`): TRIZ contradictions, Ideal Final Result, evolution trends and resources; outcome-driven jobs; Blue Ocean; Wardley mapping; Systematic Inventive Thinking; analogy; technology push; autopilot; inversion; lead users; non-consumption; morphological analysis; business model patterns; the 10x question; Kano; and working backwards. Each lens runs in its own context so that they do not converge on each other.

The pool and kept counts above are floors, not caps. A candidate without evidence of pain is rejected with its reason, or kept as a named assumption with a way to test it.

Each lens's work is written up as a narrative: method, process, analysis, options, considerations, outcomes, discussion, and a diagram in that framework's own form. A README per domain covers the merge, evidence check, refill and selection. They live beside the pool in `docs/pfct/innovation/<domain-id>/` in the target repository (spec: `docs/innovation-narratives.md`). `score` fails unless every domain has its pool there, meeting both floors, with the narratives its mode requires. It cannot judge the thinking; that is the reviewer's job.

## What it is for

- **Making a platform measurably better than its competitors**, not just fixing the ticket queue: the capability model scores what the product should have against what the best implementations do, and the plan closes the gaps.
- **Auditing a repo you did not write** (acquisition, handover, open-source adoption): the evidence tree under `docs/pfct/` is the audit trail, with findings traced to commands and archived sources.
- **Pre-launch hardening across all surfaces at once**: security boundaries probed as the wrong actor, hot paths budgeted at production cardinality, every form and page checked for accessibility, input correctness, and honest error handling.
- **Evaluating agent readiness**: whether third-party agents can discover what a platform does, authenticate under delegated scoped authority, complete core jobs, ask questions mid-task, and be audited (the eight agentic clusters in `CAPABILITY.md`).
- **Deep research as a by-product or standalone**: market, competitor, and technology questions are answered under the nine-stage protocol in `DEEP-RESEARCH.md`, with every source archived in the target repo. How the protocol and the 29 innovation lenses work, how to read their output and how it becomes the plan is explained in `docs/methodology.md`.
- **Evaluating a document set** (business plan, proposal, grant application) instead of a running system: declare `target_type: document` and the same machinery runs in document mode: genre completeness, claim traceability, executed arithmetic, logical coherence as a pass condition (`prompts/document.md`).

It is not for single bugfixes, lint passes, or quick opinions; those are cheaper with a plain review prompt. A PFCT run is long (hours to days of agent time), writes a documentation tree into the target repo, and executes its plan on a branch. If you only want the research without the review machinery, install the `pfct-deep-research` skill alone (below).

## How to use it

1. **Install once** (next section): `./scripts/install.sh` from a PFCT checkout.
2. **Run it**: in the target repository, tell your agent: 

   > Do a PFCT on this repo.

   That sentence is the whole interface. The skill routes the agent to `prompt.md`, the kit's thin router, which loads exactly one stage brief at a time and derives everything else. For a document-set target, declare `target_type: document` with its `genre` in `target.yaml` and say "Do a PFCT on this document set" the router then loads `prompts/document.md` and the run censuses documents instead of routes. The one-sentence version and the manual alternatives are in [Quickstart](#quickstart).
3. **Read the results** in the target repository, under `docs/pfct/`. `catalog.md` and `aim.md` show the jobs, features and benchmarks the run chose; `changes.md` says what it will change and why. Source changes land on a `pfct/` branch.
4. **Steer and re-run**: edit `target.yaml`, `catalog.md` or `aim.md` to redirect the run, and say why in the commit message. A new session resumes from the files and revises what exists. Check progress at any time with `pfct-check --root /path/to/target score`.
5. **Start again** when you want a fresh run rather than a resumed one: `python3 bin/pfct_check.py --root /path/to/target reset` shows what would happen, and adding `--yes` does it. The old run is committed under `docs/pfct-runs/<timestamp>/`. Product code and the archived research in `docs/research/` stay (spec: `docs/reset.md`).

## Connecting your agent

PFCT has no server, daemon, API key, or MCP endpoint of its own. Your agent connects by reading the kit: a skill entry point, the `prompt.md` router, stage briefs under `prompts/`, and the `pfct-check` CLI for mechanical verdicts. The agent needs filesystem and shell access to the target repo and to a PFCT checkout, and `git` in the target.

- **OpenCode**: run `./scripts/install.sh` in the PFCT checkout. It symlinks `skills/pfct` and `skills/pfct-deep-research` into `~/.config/opencode/skill/`, so both skills load automatically. Set `PFCT_KIT` to the checkout path in the environment OpenCode launches from; without it, the deep-research skill resolves the kit root from its own real path. `./scripts/install.sh --apply-agents` additionally appends the PFCT deep-research rule (`integrations/opencode/AGENTS.snippet.md`) to your global OpenCode `AGENTS.md`, so "research X thoroughly" routes to the PFCT protocol in any repo.
- **Claude Code, pi, or another Agent-Skills harness**: symlink `skills/pfct/` into the harness's skills directory (`~/.claude/skills/pfct`, `~/.pi/agent/skills/pfct`), and `skills/pfct-deep-research/` alongside it if you want the standalone research workflow. Then say "Do a PFCT on this repo."
- **No skills support**: paste `prompt.md` to the agent (or point it at the file) with `KIT` set to the checkout directory; it loads stage briefs from `$KIT/prompts/` as the run proceeds. This is the fallback every skill ultimately routes to.
- **Research only**: install just `pfct-deep-research` and ask the agent to research a topic; it runs the nine-stage protocol in the current repo and lands sources, claims, audit trail, synthesis, and a detailed report you can learn the domain from under `docs/research/<topic>/`.

One distinction worth keeping: how *your agent* connects to PFCT (above, file-based) is separate from how PFCT evaluates whether *the target product* is fit for third-party agents. The second is scored output, defined by the eight clusters in `CAPABILITY.md`; PFCT itself never needs the target to expose an MCP server, API, or CLI to be evaluated.

## Tree

```
.
├── archive/1-manual.txt            source material, not part of a run
├── docs/                           the generated site (index.html) and the kit maintainers' research (never copied to targets)
│   ├── index.html                  the Pages site, generated by site/build.py; do not edit by hand
│   ├── research/                   prompting/agents/DSPy, dissection, domain-depth research notes
│   ├── innovation-narratives.md    spec for the innovation narratives
│   ├── pfct/                       the kit's own PFCT run on itself
│   └── findings.md                 defects found in the kit itself, with evidence and disposition
├── README.md                       this file
├── AGENTS.md                       operating contract for the executing agent
├── RUNBOOK.md                      operator procedure: preconditions, flags, recovery
├── INTAKE.md                       zero-touch initiation: every input derived, none supplied
├── DISSECTION.md                   repository to domains/components/subsystems; Phase 3 scoring, batching, escalation
├── USERS.md                        segments, jobs-to-be-done, and pains with evidence (Phase 0)
├── LANES.md                        lane manifest: every lane file and its required sections
├── DOCUMENTS.md                    one entry per artifact: purpose, contract, anti-pattern
├── TASKING.md                      the question behind each artifact, and how to ask it
├── PROMPTS.md                      one complete brief per deliverable: method, standard, self-check
├── TECHNIQUES.md                   the ten cross-cutting recipes: commands, outputs, depth floor
├── PLAN.md                         three roots: evidence, research, executable plan
├── QUALITY.md                      the bar: what "good" means, and how a claim is earned
├── RESEARCH.md                     persist decisions, archive sources, discharge citations
├── DEEP-RESEARCH.md                nine stages behind a market or capability claim
├── VERIFY.md                       judgement at every phase; the record a gate cannot write
├── EXECUTION.md                    the only phase that edits source, and its gates
├── GIT.md                          commit checkpoints, message convention, ledger
├── CAPABILITY.md                   enumerate the universe, record the frontier, join to the plan
├── prompt.md                       thin router: loads exactly one stage brief at a time
├── prompts/                        stage briefs (page.md = per-page protocol; document.md = document-set mode)
├── scripts/
│   └── install.sh                  one-command install: skills, vendored llocal-ci, pfct-check
├── site/
│   ├── build.py                    renders docs/index.html from the lens registry; --check fails when stale
│   ├── content.py                  the page's prose: nine stages, the loop, every lens card
│   └── template.html               page shell and styles
├── tools/
│   └── llocal-ci/                  vendored CI runner (see its VENDORED.md)
├── integrations/opencode/          AGENTS.md snippet for the global deep-research rule
├── bin/
│   └── pfct_check.py               CLI entry point; re-exports the gate API
├── pfct_gates/                     the completion checks, one module per kit section
│   ├── DEBT.md                     over-complex gates still awaiting decomposition
│   └── cli.py                      gate registry and the --json wrapper
├── pyproject.toml                  pfct-gates package: pfct-check entry point + ruff rules
├── pyrefly.toml                    strict type-check settings and the include list
├── tests/
│   ├── test_pfct_check.py          gate regression tests (python3 -m unittest discover -s tests)
│   └── test_vocabulary_spec.py     spec vocabularies match the code constants
├── skills/
│   ├── pfct/SKILL.md                 PFCT run entry point (progressive disclosure into prompt.md)
│   │   └── pfct-deep-research/         standalone deep-research skill (nine-stage protocol)
├── dspy_spike/                       offline prompt-compilation spike (DSPy signatures + checker-wired metrics;
│                                     compiled prompts export as text for OpenCode agents; never a runtime dependency)
├── schemas/                        annotated, parseable examples of each artifact
│   ├── inventory.example.yaml           C.6  00-inventory.yaml
│   ├── users.example.yaml               USERS.md 00-users.yaml
│   ├── controls.example.yaml            C.7  01-controls.yaml
│   ├── evidence-session.example.yaml    C.3  evidence/<session>.yaml
│   ├── lanes.example.yaml               C.8  03-lanes.yaml
│   ├── findings.example.yaml            C.1  findings.yaml
│   ├── benchmarks.example.yaml          QUALITY.md benchmarks.yaml
│   ├── quality.example.yaml             QUALITY.md quality.yaml
│   ├── intake.example.yaml              INTAKE.md  intake.yaml
│   ├── competitive-landscape.example.md INTAKE.md  docs/research/competitive-landscape/README.md
│   ├── plan.example.yaml                PLAN.md    docs/plans/pfct/plan.yaml
│   ├── workstream.example.md            PLAN.md    docs/plans/pfct/W-<nn>.md
│   ├── source-index.example.md          RESEARCH.md docs/research/sources/INDEX.md
│   ├── research.example.yaml            RESEARCH.md docs/research/findings.yaml
│   ├── reviews.example.yaml             VERIFY.md  docs/pfct/reviews.yaml
│   ├── plan-item.example.md             PLAN.md    docs/plans/pfct/items/<id>.md
│   ├── lane-exemplar.example.md         PROMPTS.md 6 docs/pfct/NN-<domain>.md (complete passing lane)
│   ├── execution-todo.example.yaml      EXECUTION.md execution/todo.yaml
│   ├── git-ledger.example.yaml          GIT.md     docs/pfct/git.yaml
│   ├── capability-model.example.yaml    CAPABILITY.md docs/pfct/capability-model.yaml
│   ├── capability-taxonomy.example.yaml C.2  capability-taxonomy.yaml
│   ├── governance.example.yaml          C.4  governance.yaml
│   ├── sources.example.yaml             C.10 sources.yaml
│   ├── services.example.yaml            C.9  90-services.yaml
│   ├── dedup.example.yaml               10.2 90-dedup.yaml
│   ├── completion-report.example.yaml   C.12 99-completion-report.yaml
│   └── phase-marker.example.yaml        3.3  _phases/<NN>.done
└── scaffold/
    └── docs/pfct/                  copy this into the target repository
        ├── _templates/
        │   ├── lane.md                 B.2  domain lane
        │   └── cross-cutting.md        B.1  cross-cutting lane
        ├── config/
        │   ├── CONSTRAINTS.md          operator constraints (overrides inference)
        │   ├── sensitivity.yaml        optional sensitivity overrides (7.2)
        │   ├── quality.yaml            the bar: competitors, thresholds, core jobs
        │   └── db.env.example          copy to db.env, git-ignored
        ├── RUN-LOG.md                  append-only
        ├── REQUESTS.md                 append-only
        ├── coverage-debt.md            accumulates, entries resolved not deleted
        ├── out-of-scope.md
        ├── manual-checks.md
        ├── disclosures.md              append-only
        ├── evidence/.gitkeep
        ├── diagrams/.gitkeep
        └── _phases/.gitkeep
    └── research/                     shared source archive (scaffold/docs/research/)
        └── sources/{raw,md}/.gitkeep
```

`scaffold/docs/` holds all three write roots: `pfct/`, `plans/pfct/`, and `research/`. One `cp -R scaffold/docs "$TARGET/"` creates all of them. (`bootstrap` does this with `--ignore-existing`.)

`scaffold/docs/pfct/` contains only files that are legitimate blank state. Anything that would have to lie to exist (a `findings.yaml` with zero findings, a completion report claiming `result: complete`) lives in `schemas/` as an example instead, so no artifact in the tree can pass a check it did not earn.

## Quickstart

One sentence. Nothing to fill in.

> Do a PFCT on this repo.

or, spelled out:

```
Do a PFCT on this repo.

Read <pfct checkout>/prompt.md and follow it exactly.
Make every decision yourself. Ask me nothing and wait for nothing.
```

`score` is the definition of done:

```bash
python3 bin/pfct_check.py --root /path/to/target score
```

The earlier document pipeline (intake, phases 0 to 10, lanes, plans) is archived in `archive/prompt-v1.md`. Its gates still run under `pfct_check.py all`, and its documents remain useful references for research, credentials and dissection.

Every input is derived: stack, credentials, constraints, competitors, core jobs, thresholds, domains/components/subcomponents, users/jobs/pains. Three overrides exist and all are optional:

| File | Absent means |
|---|---|
| `config/CONSTRAINTS.md` | constraints inferred from the repository |
| `config/sensitivity.yaml` | the default sensitivity rules |
| `config/quality.yaml` | defaults from `QUALITY.md` |

To pre-seed the tree instead of letting the agent create it:

```bash
cp -R scaffold/docs /path/to/target/
```

The validator stays in the kit. The artifact tree is declared complete, so a copy under `docs/pfct/` would itself be an undocumented artifact.

## Installation

PFCT is self-contained in this repository: clone it anywhere, run the installer, and nothing else on the machine is assumed beyond the prerequisites below.

```bash
git clone <this repo> pfct && cd pfct
./scripts/install.sh             # skill symlinks, vendored llocal-ci, pfct-check entry point
./scripts/install.sh --apply-agents   # optional: PFCT block in ~/.config/opencode/AGENTS.md
pfct-check --root . all          # the kit's own gates, from any working directory
llocal-ci                        # the kit's ci.toml gates (tests/research/secrets/types/lint/site)
```

The installer is idempotent, `--dry-run` prints every action, and it refuses to overwrite a non-symlink file at a link target (`--force` relinks symlinks pointing elsewhere). `scripts/install.sh --help` lists the flags.

Bad artifacts are prevented at write time, not just caught at phase gates: `bootstrap` also installs the JSON Schemas for every artifact shape (`docs/pfct/schemas/*.schema.json`, generated from the single contract in `pfct_gates/schemas.py`), a `.vscode/settings.json` associating them with the artifact files so editors flag shape errors as you write, and a `.githooks/pre-commit` hook running the fast gates on staged artifact changes (`PFCT_SKIP_HOOK=1` bypasses for a recorded waiver). On demand, `pfct-check validate --root . [--file PATH]` checks artifact shapes in milliseconds; the same contracts back the hardening fuzz tests in `tests/test_hardening.py` and `tests/test_schemas.py`.

| Requirement | Needed for | Absent means |
|---|---|---|
| Python >= 3.10 + PyYAML | gates (`pip install -e .` via the installer provides both the dependency and the `pfct-check` command) | nothing runs; the checker exits with the install instruction |
| `git` | run checkpoint commits, fingerprints | no PFCT run can start |
| `llocal-ci` | this repo's `ci.toml` gates | vendored in `tools/llocal-ci/`; the installer installs it (`uv tool install`, else `pip --user`). No sibling checkout is needed or assumed |
| An LLM agent harness (OpenCode recommended) | executing runs | the kit is text; any harness that can read files and run shell works |
| `pandoc`, `trafilatura`, `pdftotext` | research archiving conversions (RESEARCH.md §4) | those conversions degrade to the next listed converter; archiving reports the gap |
| `firecrawl-local` | fetching JS-rendered pages during research | curl/trafilatura lanes only; JS-only pages are recorded as fetch gaps |
| `ruff`, `pyrefly` | the lint and types gates | the matching gate fails when it runs, so neither reports a pass it did not check |
| `rg`, `psql`, `jq`, `uv` | technique census, production probes, tool installs | the matching gate/coverage degrades and bootstrap reports it; never a silent pass |
| An OpenAI-compatible local LM endpoint | `dspy_spike/` only (compiled-prompt experiments) | the spike is skipped; PFCT runs unaffected. Configure via `PFCT_LM_BASE_URL` / `PFCT_LM_MODEL` (see `dspy_spike/.env.example`); no endpoint is baked into any gate |

To deploy as a skill instead of pasting the prompt, symlink `skills/pfct/` into your harness's skills directory: Claude Code `~/.claude/skills/pfct`, OpenCode `~/.config/opencode/skill/pfct` (or `<repo>/.opencode/skill/pfct` per project), pi `~/.pi/agent/skills/pfct`. The installer does the OpenCode links (both `pfct` and `pfct-deep-research`) for you. Then "do a PFCT" in any of them starts a run. The skill is an entry point only; it routes to `prompt.md` in this kit, so the kit checkout must remain on disk at the resolved path. Set `PFCT_KIT` to the checkout path in the environment that loads the deep-research skill; the skill otherwise resolves the kit root from its own real path.

## Three invariants the kit enforces

1. **No em dash (U+2014) anywhere under `docs/pfct/`.** Every lane check fails on it. This README, the templates, and the schemas follow the same rule so that copying them cannot fail a later check.
2. **Templates satisfy their own structural checks.** `_templates/lane.md` and `_templates/cross-cutting.md` pass every check that applies to a blank template: the section list, the heading list, the findings table header, the capability triplet shape, `coverage:`, `signoff:`, and the em-dash prohibition. Substance floors fail on their placeholders, by design: a template that passed them would be teaching padding. Technique sections are per-lane (see `LANES.md`) and are hard failures when missing or unmeasured; templates omit them because the lane number chooses them. A template that cannot pass its own structural check teaches drift.
3. **Checks are mechanical, not editorial.** A gate can assert that an artifact has its shape, or execute a command and report what happened. It cannot judge whether a finding is true or a design is good. That stays with a reviewer.

## Validator

```bash
python3 bin/pfct_check.py score      # is the product done? jobs, checks and independent verdicts
python3 bin/pfct_check.py reset      # archive the previous run so the next starts fresh (--yes to do it)
python3 bin/pfct_check.py probe      # run the target's invariants and keep them from regressing
python3 bin/pfct_check.py phases     # sections 4.7 to 11.10, in order
python3 bin/pfct_check.py lanes      # 8.3 (10 to 19) and 9.6 (20 to 59)
python3 bin/pfct_check.py verify     # the five checks in 11.9
python3 bin/pfct_check.py recheck    # run every verify_cmd, flag regressions
python3 bin/pfct_check.py quality    # benchmark integrity, ranking rule, the seven rows
python3 bin/pfct_check.py plans      # plan items trace to findings, dependencies are a DAG
python3 bin/pfct_check.py research   # every cited source archived, every note carries its decisions
python3 bin/pfct_check.py execution  # one commit per item, dependencies closed, no phantom done
python3 bin/pfct_check.py commits    # a checkpoint per phase, messages on convention, shas real
python3 bin/pfct_check.py bootstrap   # seed the artifact tree, record the git fingerprint, open the ledger run
python3 bin/pfct_check.py fingerprint # print the dirty-tree fingerprint intake records
python3 bin/pfct_check.py capability # four enumerations recorded, archived frontier where required, sixteen clusters present, core capabilities mapped to plan items
python3 bin/pfct_check.py reviews     # judgement record per phase (VERIFY.md), second opinions carry their basis
python3 bin/pfct_check.py markers     # every _phases/*.done and _complete carries the marker shape
python3 bin/pfct_check.py secrets     # credential-shaped strings in authored artifacts (archived raw bytes excluded by design)
python3 bin/pfct_check.py disclosures # disclosure status vs findings ledger consistency
python3 bin/pfct_check.py lengths     # every document above its non-whitespace floor
python3 bin/pfct_check.py handoff    # write the prompt that resumes building from the plan
python3 bin/pfct_check.py fix        # repair malformed artifact shapes, with a backup
python3 bin/pfct_check.py all
python3 bin/pfct_check.py --root /path/to/target all
python3 bin/pfct_check.py --root /path/to/target --force all
```

Exit 0 only when everything requested passes. Failures print the spec section, the file, and the assertion, so a failure is actionable without re-reading the spec. `--strict` also fails on advisories and, for `plans`, requires the Phase 9 rationalization artifact.

## Kit development

The kit is developed against its own gates:

```bash
llocal-ci --tier fast                        # inner loop: research + secrets gates
llocal-ci                                    # full: + the regression suite and the types gate
python3 -m unittest discover -s tests        # the same suite, direct
python3 site/build.py --check                # the Pages site matches the lens registry and site/content.py
pyrefly check                                # types: strict preset over pfct_gates, bin and tests
ruff check --no-cache pfct_gates bin tests   # the lint gate, direct
dspy_spike/.venv/bin/python dspy_spike/run_spike.py --optimizers miprov2,gepa   # offline prompt compilation
```

`pyrefly.toml` sets the strict preset. It leaves out `tools/llocal-ci/` (a vendored snapshot refreshed from upstream, so a fix here is dropped on the next refresh), `dspy_spike/` (a research spike against dspy, which is not a dependency and runs in its own virtualenv) and the archived third-party sources under `docs/research/sources/raw/`. The `types` gate in `ci.toml` runs `pyrefly check pfct_gates bin`: the falsification copy has no virtualenv, and only the tests import PyYAML, so the tests are typed by the same config in development rather than in that gate.

The site is published at https://nyimbi.github.io/pfct/ from `docs/` on `main`. `site/build.py` renders it from `pfct_gates/lanes.py` and `site/content.py`, so a lens added to the kit fails the build until its card exists.

`docs/` holds maintainer research and the kit findings register (`docs/findings.md`); new defects found by auditing the kit are filed there with evidence, and fixed only when a test proves it. `dspy_spike/` compiles PFCT prompts per model family offline (default target: the locally configured Qwen3.6-35B-A3B via the OpenAI-compatible endpoint); PFCT runs consume the exported text and need no DSPy at runtime.

## Running it more than once

Yes. Each run is a branch and a ledger entry.

| Invocation | What happens |
|---|---|
| new branch, `bootstrap` | a new run entry; the review re-runs against the current tree |
| `--force` on the same branch | markers cleared, phases re-run, artifacts overwritten, findings keep history |
| no force, markers present | resume: a phase whose inputs match is skipped |
| `recheck` | statuses recomputed from `verify_cmd`, no re-review |

Persisted across runs: findings and their history, evidence sessions, archived sources, disclosures, the run log, the commit ledger. Regenerated: lanes, plan, capability model, and the judgement record. Superseded lane files from a prior run's partition are deleted when regenerating (the `lanes` gate fails any domain lane file not assigned in the current `03-lanes.yaml`), and plan item IDs stay stable by finding/capability trace so todo and ledger history join across runs.

## The bar

`QUALITY.md` defines what "good" means for this process: state of the art, leading, stable, reliable, robust, ergonomic, beautiful. Six are properties with a threshold. The seventh, "better than all", is a relation, so it is reduced to a test:

- every `leads` position needs a `benchmarks.yaml` row that names two or more competitors, states a unit, method, and direction, and shows the platform strictly better by more than the stated noise;
- every `behind` position needs a finding link, so the gap is actionable;
- with no competitors configured, every position is `unproven` and the gate still passes, because making no claim is honest and making an unearned one is not.

The reviewer's own prose is subject to the same test: a superlative without a benchmark id on the line is reported as theatre. That check exists because "world-class" is the most common way a weak review hides a weak platform.

Findings, gaps, and positions are separate objects with separate machinery, and the verdict depends on all three. A platform with zero P0 findings and a `behind` position on its core capability is not good.

## Decisions against the archived manual

Provenance, not authority. Each row records a place where the kit departs from `1.md`, what the manual said, and what the kit does instead. The kit's documents are the process; this table exists so a reader can tell a deliberate decision from a drift.

| # | Where in the manual | What it said | What the kit does |
|---|---|---|---|
| 1 | 3.6 vs 13.3 | 3.6 calls `--force` "the only permitted CLI argument"; 13.3 introduces `--recheck` as another mode flag | Two flags. `--force` clears `_phases/*.done` and sets `_resumable`; `--recheck` runs Phase 7 only. Precondition 4 depends on `--force` alone. |
| 2 | Appendix A, 4.0 | Appendix A lists `_templates/cross-cutting.md`, but Phase 0's completion check requires only `_templates/lane.md` | Both shipped. `lane.md` is the domain template (B.2); `cross-cutting.md` is B.1. |
| 3 | 7.6 rule 4 | Unreachable. Minimum `risk_score` is 20 (sensitivity 10 + user_impact 10 + mutation 0 + liveness 0), so `risk_score < 20` never holds and the `inventory-only` batch can never be assigned by this rule | `inventory-only` remains reachable through 12 (technique precondition failure) and 14.2 (degradation). Rule 4 is implemented literally and is dead code; coverage debt is still populated from those two paths. |
| 4 | 11.10 vs 3.3 | 11.10 writes `_complete` with "timestamp and a hash of the artifact tree"; 3.3 defines a schema for phase markers only | `_complete` uses the `phase-marker.example.yaml` shape with `phase: complete` plus `tree_hash`. |
| 5 | 2 row 8 vs 2.1 vs Appendix A | Appendix A calls `config/CONSTRAINTS.md` agent-created "only if absent"; 2.1 defines inference when it is absent; 2 row 8 only requires it to be readable if present | 2.1 inference is authoritative. The shipped `CONSTRAINTS.md` is an operator override, never an agent output. |
| 6 | 1.5.4 | `required_fix` must name a path matching a fixed extension list that excludes `.css`, `.html`, `.vue`, `.php`, `.kt`, `.swift` | Findings against non-listed stacks cannot be written. The agent must route such fixes through an adjacent listed file (a test, config, or migration) or mark the finding `manual`. |
| 7 | 9.6 | Requires `### Method`, which also matches `#### Method`; 8.3 requires `## Method` | Templates use the exact depths so both checks are unambiguous. |
| 8 | 2 row 2 | `git status --porcelain \| grep -v '^.. docs/pfct/' \| wc -l` returns 0 only when nothing outside `docs/pfct/` is dirty; untracked files inside are tolerated | Kit override: the filter excludes both write roots, `grep -vE '^.. docs/(pfct\|plans/pfct)/'`. With the original filter, a resumed run would abort because the previous run created a plan. |
| 9 | 9.2 vs 6.3 | Domain lanes are told to "run the measurement queries from Phase 2", but Phase 2 truncates to 20 rows and the lane needs counts | Lanes cite session IDs and may re-run the same deterministic queries; new results go to the same session file as new measurement IDs, never overwriting. |
| 10 | Appendix B vs 8.3 / 9.6 | Both Appendix B templates write `signoff:` as a block scalar with indented keys. The lane checks run `grep -q "^signoff: "`, which requires a trailing space, so the template's own signoff block fails its own check | The templates use a single-line flow mapping, `signoff: {reviewed_by: pfct-agent, ...}`, which satisfies the grep and parses as YAML. A block scalar with a trailing space would also pass but is invisible and fragile. |
| 11 | Appendix B.2 vs 9.6 | B.2 writes the gap triplet as Markdown bullets (`- **New capability:**`). The 9.6 check anchors each line with `^`, so bullets make all three counts zero and the equality test passes vacuously, disabling the only test for missing capabilities | The counted triplet sits at column 0 with no bullet. Keep it that way; the validator also warns when a domain lane has zero gaps. |
| 12 | 1.2.3 vs E.5, E.13 | The permitted-command list is read-only shell, but E.5 requires executing `<typecheck>`, `<lint>`, and `<test>`, and E.13 uses `node -e` and `du -sh` | Appendix E commands are specific grants layered on the global allowlist. The one limit that does not bend: no technique writes outside `docs/pfct/`. Lane 14 runs gates only when their output paths are gitignored and the tree is still clean afterwards; otherwise it degrades to `inventory-only` rather than reverting. See `LANES.md`. |
| 13 | 1.5.2 vs 1.6.4 | 1.6.4 detects regressions from `verify_cmd` exiting 0. But the spec's own canonical command pipes into `wc -l`, so the exit code is `wc`'s, which is 0 whenever `wc` runs. Regression detection is vacuous for every piped command | `recheck` treats `expect` as a second, independent signal: a `fixed` finding is regressed when the command exits 0 or when its stdout fails an evaluable `expect`. An unscorable piped command is reported as an advisory, because no mechanical signal remains. |
| 14 | Appendix A vs QUALITY.md | Appendix A claims the artifact tree is complete, but the bar needs two machine-readable files (`benchmarks.yaml`, `quality.yaml`) that no `1.md` section produces | Declared extension. Appendix A remains complete for `1.md`. The kit adds two artifacts and names them in `QUALITY.md` and in this table, so the tree is extended explicitly rather than quietly. |
| 15 | 1.2.3 vs deployed `.env` | The SSH allowlist names only `systemctl`, `crontab`, and `journalctl`. The deployed instance's credential lives in an environment file that none of those read, and the database often trusts the host rather than the reviewer | Reading that file and running read-only SQL over the same session is a specific grant, bounded by the same rules: redaction and queries both run on the host, nothing crosses the wire, and `sudo` is never used. |
| 16 | 1.2.1 vs PLAN.md | Section 1.2 says artifacts go under `docs/pfct/` and nothing is written outside it. The operator requires a second root for the executable plan | Operator override, scoped: `docs/pfct/` for evidence and diagnosis, `docs/plans/pfct/` for prescription and execution, nothing else. `PLAN.md` defines the partition and the rule that plan items must cite an existing finding or capability. |
| 17 | 1.md 9.5 vs RESEARCH.md | 9.5 defines the research note as searches, URLs, negative results, enumeration, and the four-way classification. It says nothing about decisions, rejected options, or archiving | 9.5 is a floor. `RESEARCH.md` adds `## Decisions`, `## Rejected options`, `## Citation discharge`, and the requirement that every source has an archive under `docs/research/sources/`. The old sections remain mandatory. |
| 18 | 1.md 1.2 vs EXECUTION.md | 1.2 forbids modifying source, config, and migrations. Phase 10 exists to implement the plan, which means editing exactly those | Operator override, bounded: Phase 10 runs only after `plans --strict` passes, on branch `pfct/<run-id>`, one commit per item, and only the files named in each item. `EXECUTION.md` lists the prohibitions. Phases 0 to 9 remain read-only |
| 19 | 1.md 1.2 vs GIT.md | 1.2 forbids `git add` and `git commit` outright. A ten-phase run that never commits cannot survive an interruption, and its artifacts cannot be bisected | Operator override: the run commits at every phase boundary and at every executed item, with the ledger in `docs/pfct/git.yaml`. History-changing commands stay forbidden, and push is opt-in |
| 20 | Appendix B.2 vs CAPABILITY.md | The domain lane template lists ten SOTA requirements. Ten is one per line of a vendor brochure and does not force the four enumerations to be read | Operator override: twenty. The template carries twenty placeholders and the `lanes` gate rejects a domain lane with fewer. |
| 21 | 2 row 2 vs INTAKE.md | Row 2 aborts on any dirty path outside `docs/pfct/`, which blocks a review because the operator had a branch in progress. The requirement is that the run change nothing, not that the tree be pristine | Fingerprint instead of abort: intake records a hash of status, diff, and untracked content outside the three roots, and `plans` fails if it moved. Cleaning, stashing, and committing stay forbidden. |
| 22 | PLAN.md machine-check column vs `pfct_check.py plans` | The table claimed path-exists-or-new, acceptance-equals-exit_test, algorithm-cites-source, and context-cites checks; the gate performed none of them, so rationalization rested on prose | The gate now performs all four, plus requires `owner`. A machine-check column nothing checks teaches trust in prose, which is the failure the column exists to prevent |
| 23 | Findings schema invariants vs phase-7 gate | The schema header claimed axes, evidence-strength, and manual-checks enforcement; the gate checked id, severity presence, status, and history only | The gate validates the severity enum, the four axes against closed sets, `evidence_strength`, the P0-requires-measured cap, and manual findings appearing in `manual-checks.md` (measured findings without evidence ids warn) |
| 24 | DEEP-RESEARCH credibility table vs intake gate | `vendor_blog` and `review_platform` were documented kinds (one with mandatory `publisher_sells`) that the intake gate rejected as "not a source class", and the credibility ceilings were unenforced | Both kinds admitted, `publisher_sells` required for `review_platform` too, and credibility capped per kind at base plus best documented adjustment. Corroboration raises a claim, not a source |
| 25 | AGENTS.md permitted commands vs GIT.md, RESEARCH.md, lane 19 | Checkpoint commits, research fetch/convert, scaffold seeding, and browser rendering were required by other kit documents but absent from the allowlist, leaving the agent to choose between two authorities | Specific grants added in the `LANES.md` pattern, each bounded (explicit paths only, output under `docs/research/sources/`, read-only rendering). The forbidden list is unchanged |
| 26 | Archived 7.2/7.6 lane scoring vs operative kit docs | `risk_score` bands, batching rules, and domain derivation existed only in the archived manual; operative docs offered "first path segment" and no Phase 3 brief, so lane assignment was improvised per run and unverifiable | `DISSECTION.md` defines the derivation ladder, component map, hotspot method, scoring bands, batching, deferral, and escalation sampling; `phase-0`/`phase-3` gates enforce derivation, confidence, reconciliation sums, risk arithmetic, and assigned-or-deferred completeness |
| 27 | Per-domain depth vs sampled lanes | Domain lanes sampled code, had no UI/UX section, no innovation method, and no user/pain artifact, so SOTA claims rested on skimmed files and invented jobs | Domain lanes now require every in-scope file read and dispositioned (`files_in_scope:` reconciled against the table), a UI/UX analysis (WCAG 2.2, i18n, states, including reporting surfaces), a TRIZ/Kano/ERRC innovation analysis grounded in `00-users.yaml` pains, and source-tagged SOTA requirements; Phase 0 requires the users artifact and Phase 7 requires a verdict-led report |
| 28 | Lane as audit memo vs module documentation | Domain lanes carried findings and baselines but no theory, no diagrams, no per-component SOTA, and no integration contracts; platform duplication was a late name-based dedup | Lanes now require Theoretical underpinnings with a conformance table, architecture and control-flow mermaid rendered to committed SVGs, and an Integration subsection; Phase 6 requires the platform diagram, a maintainability scorecard, and duplication sets grounded in three passes (capability names, algorithm idioms, dependency hubs) |
| 29 | Kit research with no home | Research done on the kit lived in chat history, uncited and unfindable, while the kit demands archived sources from every run it directs | `docs/` in the kit root holds maintainer research notes and a findings register for the kit itself; it is development record, never copied to targets (only `scaffold/docs/` is), and incomplete retroactive archiving is tracked openly as F-KIT-14 rather than claimed complete |
| 30 | Deterministic platform vs AI-native expectation | Lanes documented theory, diagrams, and files but never asked where intelligence belongs, at what token cost, or with what guardrails, so AI opportunities were slogans and token spend undesigned | Every domain lane now carries an AI-native analysis per component (deterministic-first, pain-anchored in `00-users.yaml`, token/context economics with model routing, evaluation and human-approval guardrails, local-first data boundary), gate-enforced on table, token, and job/pain references; principle and research in `CAPABILITY.md` and `docs/research/ai-native-platforms.md` |
| 31 | Lindela lane scope vs PFCT lane scope | Lindela lanes worked against explicit module/component/subcomponent registries enumerated exhaustively in Scope; PFCT lanes scoped by domain name and flat file lists, so accountability stopped at the domain label and batched lanes hid their units | `DISSECTION.md` fixes a four-level unit taxonomy (domain, module, component, subcomponent) enumerated in Phase 0 and gated at `phase-0`; every lane (domain and cross-cutting) carries a Unit registry and the file-by-file table names its component, so coverage is auditable unit by unit |
| 32 | Audit-trail research notes vs synthesis documents | Research produced audit trails (sources, searches, decisions) but no integrated knowledge product, so synthesised understanding lived in chat history and framing, theory, and history were optional | Every research topic now pairs its audit note with a `SYNTHESIS.md` knowledge product (executive synthesis, problem framing, historical context and evolution, theoretical underpinnings, SOTA synthesis, contested questions, implications, gaps), required by the `research` and `intake` gates with substance floors; the kit's own `docs/research/` dogfoods the format |
| 33 | Theory named vs theory explicated | Theoretical underpinnings sections could name a model ("token bucket", "double-entry") without stating it, making conformance unverifiable | Lane and synthesis theory sections must state claims mathematically where the theory admits it (invariant, bound, complexity, probability, cost identity, worked instance) or record why it does not formalise; both gates enforce a mathematical marker or the explicit qualitative escape |
| 34 | Prose slop restraint vs mechanical detection | Execution restraint was exhortation (read the diff, do not weaken tests) with no gate looking inside the diff; long-horizon agent degradation (structural erosion, verbosity) is empirically the default outcome | `EXECUTION.md` defines AI slop mechanically (hallucinated surface, duplication, scaffold debris, over-abstraction, boilerplate bloat, test slop, style drift); the `execution` gate scans done commits for markers and net assertion removal and requires a slop audit in the report; search-first reuse, baseline recording, and lint/typecheck are item-loop duties |
| 35 | P0/P1-only completeness vs four-ledger completeness | Plan completeness was gated only for P0/P1 findings; P2/P3 deferrals, quality/theory failures, file dispositions, and the rationalization artifact itself were prose obligations no gate checked | Completeness now walks four ledgers (findings all severities, capabilities, quality/theory failures, file dispositions): `plans --strict` requires `rationalization.md` with six mandated sections, uncovered findings must be recorded there, dispositions must cite finding/capability keys, and non-terminal execution entries warn until the run is actually complete |
| 36 | Deferral ledger vs no-deferral (supersedes the deferral half of 35) | Decision 35 allowed uncovered non-P0/P1 findings to be recorded as deferrals in `rationalization.md` and optional capabilities to stand on a `deferral_reason`; operator direction 2026-12-10 rejects deferral for anything that needs development at any severity | No deferral disposition exists: every finding not `fixed`/`disputed`/`unverifiable` must have a plan item (P3 included), and every optional capability below frontier must be joined and sequenced; exemptions are evidentiary (fixed, disputed, unverifiable), never temporal. Blocked execution remains a reported impediment, not a planning deferral |
| 37 | Quality by exhortation vs quality as falsifiable evidence | Execution quality rested on free-text `exit_output` and self-read diffs; lint/typecheck were prose duties, no reviewer was recorded, and credentials in code matched no gate | Every done item now carries structured `quality_output` (repo lint/typecheck commands and results), the gate scans commit diffs for credential-shaped strings, and the report must record a per-item code review with second-opinion passes for sensitive-path items where the harness allows; `EXECUTION.md` Quality gates per item tabulates what each gate proves and what it cannot |
| 38 | Scattered code-quality checks vs a canonical dimension list | Quality checks existed as fragments (slop scan, lint record, maintainability scorecard, lane censuses) with no complete enumeration, so whole dimensions (complexity, duplication density, observability, API ergonomics, generated-UI accessibility, rollback exercise, portability) could be skipped silently | `QUALITY.md` now carries a fifteen-dimension code-quality taxonomy (ISO/IEC 25010 spine, SIG code-level measures) mapping each dimension to its evidence and its PFCT enforcement strength (gate, recorded, or review); lane 14 censuses the dimensions or records tool-absent as unproven, and the diff scan also refuses debug-output calls in product code |
| 39 | Self-asserted judgement vs evidenced judgement | The non-deterministic layer (self-review, deepening, second opinions, code review) was real protocol but verified only format: a `second-opinion:` name needed no basis, domain lanes could skip the deepening pass, and a code review could be claimed with no reviewer named | Second-opinion reviews must carry `second_opinion_basis` (what was re-derived blind), the Deepening pass is required in both lane kinds, and the execution report must name a reviewer token per the code-review record; disagreement recording is mandated in `VERIFY.md` because perfect agreement is itself a smell |
| 40 | Prose-prompted execution vs AI-native execution | PFCT prescribed AI-native design for target platforms while its own execution ran on uncompiled prose prompts with implicit routing and no provenance, so its token economics and prompt quality were undesigned and unimprovable as a system | Execution is now specified as an AI system in `AGENTS.md`: deterministic gates first, tier routing (local-first, frontier escalation on evidence), context assembly by reference with research reuse, compiled prompts per model family preferred where measured, gate outcomes feeding prompt revision, and a `verify`-enforced RUN-LOG provenance header (`model:`/`routing:`/`prompts:`); the DSPy spike is the compilation pipeline |
| 41 | Autonomy by assertion vs autonomy by audit | "Never ask a human" was stated repeatedly, but grep found three residual human-required points (secret rotation mid-run, merge-conflict phase stop, unset git identity) with no dispositions | Every stop/ask/human point in the protocol now has a pre-committed autonomous disposition in the `AGENTS.md` Autonomy contract matrix; the only operator acts left are invocation, environment preconditions a run cannot self-fix, and post-run-owned actions (rotation, manual checks, branch deletion); bootstrap remediates git identity locally |
| 42 | Docs-only distribution vs skill packaging (extends 41) | PFCT reached agents only when an operator pasted `prompt.md`; gate results were human prose a harness had to scrape, and the harness contract was implicit in scattered sections | PFCT now ships an Agent Skill (`skills/pfct/SKILL.md`, progressive disclosure into the kit documents), a machine-readable `--json` gate interface with unchanged exit codes, and an explicit harness-design contract in `AGENTS.md` (deterministic kernel, workflow-first control, skill entry point, state/observability, harness self-evaluation) |
| 43 | Unguarded tool execution vs fail-closed pipeline (DeepSeek Harness) | Studying DeepSeek Harness (dsh) exposed that PFCT's `recheck` executed arbitrary shell from the findings ledger and its technique registry was prose-checked only; PFCT also lacked named capability seams and a session-record invariant | `recheck` now refuses destructive `verify_cmd` patterns without executing them (monotonic guard, later stages cannot re-allow); the technique registry is test-verified against `TECHNIQUES.md`; `AGENTS.md` Harness design names the seams (checker CLI, model endpoint, prompts/skills), the session-record invariant (what the model saw reconstructable from the log), and the staged fail-closed pipeline, while deliberately not adopting a plugin runtime or self-modifying gates |
| 44 | Accumulated scaffolding vs audited harness (unhobbling) | PFCT's rituals and floors accumulated without provenance checks; Anthropic's measurements show stale guards costing 11-89% per task with no accuracy gain, and invented token budgets actively destroying completion, while indiscriminate deletion breaks keep-list structures (deterministic checks, staleness facts, policy-backed safety review, detailed tool contracts, fragile sequences) | The kit adopts the four-bucket unhobbling audit as standing maintenance: classification with provenance, keep-list protection, one-change ablation scored by cost per completed task with the original failure re-injected, measured-values-only budgets, and effort controlled by routing parameters rather than prose intensifiers (bundle-tested); research archived in `docs/research/unhobbling-harnesses/` |
| 45 | Hosted CI badge vs local evidence | A GitHub Actions workflow was added for presentation, but the account's billing block meant no job ever started: a badge reporting failure for a reason unrelated to the code, while the same commands passed locally | GitHub Actions removed; CI is `llocal-ci` (`ci.toml` at repo root: tests, research, secrets, types, lint and site gates, each with a falsify mutation and `require_falsification`, so a gate that has never been seen to fail blocks the run). The repo's evidence is produced on the machine that wrote it and can be watched |
| 46 | Prompt bundle vs gates drift | The operator prompt and per-deliverable briefs accumulated their own stale copies of the rules (write roots, completion definition, fingerprint semantics, deepening selection, must-contain lists), so an agent following the prompt faithfully could fail gates it never violated in spirit | The bundle is now regression-tested as a bundle (`PromptBundleTest`): write roots, fingerprint filter, definition of done, report numbering, branch-creation permission, Phase 3 brief existence, deepening selection, and users-artifact delivery are asserted against the gate behaviour they describe |
| 47 | Lexical regex policing vs precision-tiered verification | Several gates enforced vocabulary instead of evidence: a placeholder pattern that fired on inequalities, an `either ... or` ban that flagged legitimate rejected-alternative prose, and a mathematical-marker regex that hard-failed honest qualitative theory while passing symbol name-drops | Regex verifications are now precision-tiered (`VERIFY.md`): hard-fail only for structure, safety patterns in executed/committed content, and unambiguous open-decision phrases; semantic proxies (superlatives, math markers) are advisory with judgement passes assessing the substance; every new pattern must survive a false-positive example |
| 48 | Completion by diligence vs completion by contract | A run could report success on a green `all` while `_complete` was unwritten (advisory only), todo items were still pending (advisory only), and nothing persistent carried the objective across turns within a session | Phase 7 hard-fails a complete result without `_complete`; `prompt.md` defines a Final audit sequence (`all`, `plans --strict`, `execution --strict`, `commits`, marker test) that must be green before reporting, and an OpenCode goal contract (objective = the Definition of done, persisted plan, close only on Final audit evidence, unmet-with-blocker for environment preconditions) layered over the existing cross-session markers record |
| 49 | Re-derivation vs prior-research leverage | Bootstrap preserved an existing `docs/research/` tree, but intake never inventoried it, so prior landscapes, ADRs, and audits were re-bought with fresh searches and could be silently contradicted | Intake now inventories prior research into a gated `prior_research` block (searched paths, topics with kind/use, existence-checked) before the landscape is re-derived; archived sources are reused by id after sha verification (refresh only stale/dead, decision recorded), prior conclusions are treated as leads to re-verify rather than findings, and ADRs count as rung-1 dissection evidence |
| 49 | Rerun by overwrite vs rerun by reconciliation | Re-runs regenerated artifacts by overwriting, but superseded lane files from a prior partition accumulated on disk and passed gates as current evidence; item identity across regenerations was unstated | Reruns now reconcile: the `lanes` gate fails stale lane files not assigned in the current `03-lanes.yaml` (delete them with their diagrams), plan item IDs are stable by finding/capability trace, `closing` items map to `skipped` todo entries, and the fingerprint baseline resets per run by design |
| 50 | Monolith decision (F10-1): single-file checker retained | bin/pfct_check.py is 2,872 lines at 2026-12-10 (24 gate/phase functions; largest check_intake at 301 lines by AST walk; lane 10 census method), suite 1,886 lines. | Decision: the single-file CLI stays until a trigger fires: the file passes 3,500 lines, a third F-KIT-01-class gate escape ships, or a second programmatic consumer of gate functions appears. Revisit by re-running the lane 10 census. |
| 51 | Test-file decision (F10-2): single test file retained | tests/test_pfct_check.py is 1,886 lines at 2026-12-10 (32 test classes, 158 test methods by rg census), suite wall time about 3 seconds. | Decision: one test file stays while the checker is monolithic (P-003), organized one class per gate area; split by gate area when the file passes 2,500 lines or the suite passes 60 seconds (time python3 -m unittest discover -s tests). |
| 52 | Monolith decision (row 50) superseded | Row 50 kept the checker in one file until a trigger fired. | The engine has since been split into `pfct_gates/`, one module per kit section; `bin/pfct_check.py` is a shim over it. Row 51's size trigger has also been met (the test file is past 2,500 lines) and is open as F-KIT-45. |

## Scope note

This kit is tooling. It does not assert that any PFCT run has occurred, it does not modify a target repository, and it holds no production credentials. `db.env.example` exists so the operator can create `db.env` locally; that file is ignored by the target's `.gitignore` and must never be committed.

Two shipped artifacts deserve note. `docs/research/sources/raw/` archives vendor pages verbatim by design (sha256 evidence chain, `RESEARCH.md` §4); two of those pages carry credential-shaped strings in their own published page script, which is why the `secrets` gate scans authored artifacts but exempts archived raw bytes (see decision in `RESEARCH.md` §7 and F-KIT-16 in `docs/findings.md`). And `dspy_spike/results/` holds compilation run outputs (JSON plus exported prompts); run logs are gitignored as ephemeral.
