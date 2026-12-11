# Execution report: PFCT run 2026-12-10T12-11-01Z (self-review of the PFCT kit)

## Outcome

Run status: complete with degradation

All 17 plan items done, none blocked, none skipped. Every finding that needed development (21 of 21, P2 and P3 included) is fixed and recheck-verified absent. Completion result: `complete_with_degradation` (degradations carried from Phase 2 static-only evidence, lane 19 inventory-only rendered review, unproven competitor positions, and the DSPy optimizer attempt in flight at intake, since completed and recorded at commit 7ba6503).

## Per item

| Item | Status | Commit | Exit evidence |
|---|---|---|---|
| P-001 Allowlist-shaped recheck execution | done | 452d6e0 | exit=0 RecheckSafetyTest 9 OK; recheck F20-1 absent |
| P-002 Structured exit evidence token | done | 59d7588 | exit=0 StructuredExitEvidenceTest 3 OK |
| P-003 Checker monolith decision record | done | 4863219 | exit=0 decision row 50 in README.md |
| P-004 RUN-LOG skeleton provenance and token line | done | 482fda4 | exit=0 scaffold tokens line present, model: count 2+ |
| P-005 Schema smoke coverage | done | 0178cd6 | exit=0 SchemaSmokeTest OK over 28 files |
| P-006 Spike dependency pins and offline tests | done | 28e0b8b (+corrective 6f7e7e3) | exit=0 spike suite OK offline, root suite OK |
| P-007 Spike preflight probe | done | 47133a3 | exit=0 live preflight printed 3 ok lines against local endpoint |
| P-008 Hoist findings load in check_execution | done | 6d4b062 | exit=0 behavioral probe passes |
| P-009 Archive source freshness marking | done | 10fa1ab | exit=0 research gate 970 checks OK |
| P-010 Archive retention budget record | done | 242a16c | exit=0 budget plus 6,648 KB recorded |
| P-011 Skill activation check record | done | 85cfed6 | exit=0 PromptBundleTest activation case OK |
| P-012 TECHNIQUES.md command drift guard | done | 2f43bc0 | exit=0 test_technique_commands_exist OK |
| P-013 Document intake seeding side effect | done | 9c99f3e | exit=0 --help shows seed epilog |
| P-014 Loud GEPA feedback fallback | done | 5517a08 | exit=0 spike suite 12 OK at its close |
| P-015 Local CI invocation and archive cadence | done | 5b240db | exit=0 llocal-ci --doctor clean |
| P-016 Test-file coupling decision record | done | 95ba48f | exit=0 decision row 51 in README.md |
| P-017 Rendered-review trigger record | done | 144fc6c | exit=0 inventory-only trigger in RUNBOOK.md |

## Validation

- Recheck: all 21 findings read `fixed, verdict absent`; zero refusals on live verify_cmds under the new allowlist executor; zero regressions. One advisory remains (finding/expect piping note for F11-1, F13-1, F23-1): exit codes still drive those verdicts, the advisory is about expect-string scoring only.
- Exit tests: all 17 plan exit_tests re-run post-fix, every one exits 0 (pre-fix Phase 9 run: 16 exit 1 on their assertions, P-001 exit 0 on pre-existing cases with its new rg clause failing pre-fix).
- Suite vs baseline: baseline at P-001 start 145 tests OK; final 158 tests OK (13 added: 7 RecheckSafety, 3 StructuredExitEvidence, 1 SchemaSmoke, 2 PromptBundle). No test was deleted or weakened; assertion counts per commit are machine-checked by the execution gate.
- Local CI: `llocal-ci` tiers (tests, research, secrets) green; no repo-defined lint or typecheck configuration exists at the root (verified: no pyproject.toml, ruff.toml, or pyrefly.toml), recorded per item in quality_output instead of invented commands.
- Live probes: P-007 preflight against the local Qwen endpoint printed `preflight ok: optuna import`, `preflight ok: gepa feedback`, `preflight ok: lm probe`.

## Slop audit

Per-item diffs were self-audited line by line before commit: no TODO/FIXME/XXX markers, no debug calls, no commented-out blocks added in any item commit (the execution gate's marker scan over added lines passes per commit). No new dependencies were introduced; P-006 pins two existing ones at installed versions. No existing helper was duplicated: P-005 reuses the suite KIT constant, P-012 extends PromptBundleTest's existing read helper, P-008 deletes code. Assertion delta: net added assertions in every test-touching commit (gate-checked). One corrective commit outside the item sequence (6f7e7e3) fixed the P-006 pin spec from `dspy[optuna]==3.5.0` to explicit `dspy==3.5.0` after recheck showed the literal pin grep could not match; disclosed here and in its message. Two plan deviations recorded in todo quality_output: P-005 test discovers schemas by glob via the suite KIT constant (F22-1 verify_cmd amended to the behavioral form in the P-011 commit with a history note), and P-011 pins the phrasings actually present in SKILL.md rather than the plan literal `PFCT run`, which SKILL.md does not contain. Phase-9 amendments declared `docs/pfct/git.yaml` and `docs/pfct/findings.yaml` in every item and the spike test file in P-014/P-007 before execution began.

## Code review

reviewer: self:muse-ember-1.1-free for every item. Each diff was re-read against its item file before commit (files touched, interfaces, steps) and the relevant test class run green before the commit was made. No second-opinion pass was spawned in this harness session; that residual is recorded honestly rather than dressed as independent review, and the sensitive-path item (P-001, recheck execution boundary) rests on the same self-review plus the extended RecheckSafetyTest cases (9 cases including refusal-without-execution proofs with marker files).

## Residual risk

- Allowlist executor (P-001) is pattern-plus-grammar defence, not a proof: `python3 -c` payloads face a deny list, so a novel payload shape inside an allowlisted argv0 is the known residual, bounded by the deny list and the refusal-first ordering.
- The lexer's constructor form (`shlex.shlex(..., punctuation_chars=True)`) replaced the plan's `shlex.split(..., punctuation_chars=True)` spelling, which this Python version does not accept; behaviour matches the plan grammar exactly (verified by the 9-case suite).
- F11-1/F13-1/F23-1 pipe-shaped verify_cmds carry the expect-scoring advisory noted under Validation.
- Tokens line in the run header reads unmeasured: this harness exposes no per-tier metering for the session, and the goal-level cumulative counter is not per-run spend, so the honest marker was kept over an invented figure.
- DSPy compiled-prompt adoption (severity MIPROv2 held-out 1.000 vs 0.938 baseline at attempt 3) is recorded in docs/findings.md F-KIT-13; wiring compiled prompts into PROMPTS.md consumption is future work outside this run plan, tracked there rather than silently dropped.
