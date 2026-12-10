# 90 Architecture: PFCT kit as a platform

## Dependency graph

```mermaid
graph TD
  Harness[Agent harness] --> Skill[skills/pfct]
  Skill --> Prompt[prompt.md / PROMPTS.md]
  Prompt --> Checker[bin/pfct_check.py]
  Checker --> Scaffold[scaffold/docs]
  Checker --> Schemas[schemas examples]
  Checker --> Archive[docs/research archive]
  Spike[dspy_spike] --> Checker
  Spike -. compiled prompts .-> Prompt
```

| Domain | Volume signal | Duplication | Hotspot concentration | Coupling out/in (files) | Maintainability driver |
|---|---|---|---|---|---|
| gate-engine | 2 files, 4,600 lines with tests | 1 monolith (F10-1) | bin/pfct_check.py 2,772 lines, largest function 301 lines | out 4 / in 17+3 | split-or-record decision (F10-1) |
| protocol-docs | 21 files, ~4,100 lines | prompt bundle is the single source | README churn 12 commits, no size risk | out 17 / in 2 | drift pinned by bundle tests |
| templates-schemas | 47 files | exemplar vs schemas duplication risk | none (small files) | out 4 / in 4 | schema smoke coverage (F22-1) |
| research-archive | 19 authored files + ~6 MB evidence | none known | findings register churn 10 commits | out 3 / in 0 | freshness + retention (F23-1/2) |
| dspy-spike | 6 files | metrics import fallback (F12-1) | none yet | out 3 / in 2 | lockfile + tests (F24-1/2) |


Measured coupling behind the table: the checker is imported by path from the test suite (`importlib.util.spec_from_file_location` in `tests/test_pfct_check.py`), so every gate signature is a published interface the suite pins. The spike imports checker constants (`FINDING_AXES`) through a sys.path insertion in `dspy_spike/pfct_dspy/metrics.py`, which is the single coupling from spike to engine and the reason fixture labels cannot drift from gate vocabularies silently. Protocol documents name checker subcommands in 17 of 21 files (`rg -l pfct_check --glob '*.md'`), making the CLI the contract surface between prose and code; bundle tests pin the prompt bundle subset of that surface. Scaffold feeds targets at bootstrap only (copy-missing, verified live at this run's intake with the fingerprint staying clean), so templates have no runtime coupling back into the kit. The research archive couples outward only through source ids cited in lanes and findings; removing any single archived source breaks exactly the claims that cite it, which the research gate enumerates per run.

## Programme backlog

1. Shared kernel first: nothing extracts until F10-1's split-or-record decision lands; every other improvement inherits the monolith's blast radius until then.
2. Evidence structure next: F20-1 allowlist execution and F20-2 structured exit tokens (gate-engine, small diffs).
3. Measurement closes: F21-1 token accounting and F23-2 freshness marking convert designed-but-unmeasured disciplines into recorded ones.
4. Tail polish in any order: template skeleton (F22-2), schema smoke (F22-1), spike lock+tests (F24-1/2), preflight (F16-1), hoist (F17-1), invocation point (F14-1), drift guard (F18-1), render trigger record (F19-1), budget note (F23-1), intake side-effect doc (F11-1), fallback warning (F12-1), test-file split decision (F10-2).


Sequencing rationale beyond dependency order: P-001 precedes every other engine change because it bounds what an inherited `findings.yaml` can execute during any later item's validation recheck; landing it after other items would mean those items' rechecks ran arbitrary ledger shell in the interim. P-003 (monolith decision) is deliberately not first despite F10-1's P2 severity, because splitting 2,772 lines before P-001 and P-002 land would entrench the current execution path in new module boundaries and force the split to be redone around the new code. Measurement items (P-004, P-009, P-010, P-011) cluster second because three of the four are one-line records whose absence compounds: every run without token lines or stale flags is evidence the calibration data will never exist. The tail items are independent by construction (each touches a disjoint file set), so their internal order carries no risk and is left as listed.

## Non-goals

- No plugin runtime: the kit stays documents plus one CLI; extension points are registries and skills, not code loading.
- No hosted CI: local llocal-ci is the enforcement surface by decision (F-KIT-28).
- No web UI: rendered review stays inventory-only until a UI exists.
- No database: YAML ledgers plus git are the storage layer, deliberately.
