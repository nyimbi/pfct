# Lane 20: Gate engine (bin/pfct_check.py)

reviewed: 2026-12-10..2026-12-10. Method: static review of the checker and its suite, command censuses, this run's own gate executions. No source edits in this lane.

coverage: deep
signoff: {reviewed_by: pfct-agent, verdict: pass_with_notes, date_range: 2026-12-10..2026-12-10}
files_in_scope: 3

## Scope and inventory

- Engine: `bin/pfct_check.py`, 2,772 lines, 24 gate/phase functions, 19 subcommands. Command: `rg -c '^def (check_|phase)' bin/pfct_check.py` printed 24.
- Suite: `tests/test_pfct_check.py`, 1,828 lines, 31 test classes, 136 test methods (`rg -c 'def test_'`).
- CI declaration: `ci.toml`, 3 gates (tests, research, secrets) under llocal-ci with falsification proofs.

### Unit registry

| Module | Component | Subcomponent | Paths |
|---|---|---|---|
| checker (tool) | phase and intake gates | bootstrap and fingerprint | bin/pfct_check.py |
| checker (tool) | lane and quality gates | lane structure checks | bin/pfct_check.py |
| checker (tool) | lane and quality gates | quality bar checks | bin/pfct_check.py |
| checker (tool) | plan and execution gates | plans and rationalization checks | bin/pfct_check.py |
| checker (tool) | plan and execution gates | execution, commits, recheck safety | bin/pfct_check.py |
| test-suite (module) | regression tests | gate test classes | tests/test_pfct_check.py |
| local-ci (config) | gate declarations | llocal-ci gates | ci.toml |

## SOTA baseline

Twenty requirements for a verification-gate engine that an autonomous agent must trust, each traced to the enumeration source that justifies it:

1. Identical inputs produce identical verdicts; no randomness, wall-clock, or environment leakage into check outcomes (standards: deterministic build verification practice).
2. Missing or malformed artifacts fail closed with recorded failures, never tracebacks or silent passes (own platform: load_yaml failure-recording design).
3. Every failure names the spec section, the file, and the assertion, so it is actionable without re-reading the protocol (own platform: Report format).
4. Safety refusals are monotonic: a refused execution cannot be re-allowed by a later stage (literature: fail-closed policy composition).
5. Executed commands from artifact content are pattern-refused before execution, never run on trust (incident record: F-KIT-27 recheck shell execution).
6. Evidence claims are structured fields, not free text, where a harness must consume them (standards: machine-readable CI reporting practice).
7. Every gate is falsifiable: a mutation exists that makes it fail, and falsification is recorded (own platform: ci.toml require_falsification).
8. Checkers of checkers: the gate engine is itself tested against synthetic trees including failure modes (own platform: test suite design).
9. Scope enforcement is mechanical: what changed is computed from git, not declared by the agent (own platform: fingerprint design).
10. Severity and status vocabularies are closed sets validated on read (own platform: findings gate).
11. Arithmetic in artifacts is recomputed, never trusted (literature: reconciliation controls).
12. Advisory versus failure is a deliberate, labelled distinction with a strict mode (own platform: Report warn/ok design).
13. Exit codes form a stable contract documented for callers (standards: CLI exit-code conventions, own platform).
14. The checker runs in well under a second on typical trees so it can gate every step (own platform: measured gate runtimes).
15. No network access is required to verify a run (own platform: stdlib-plus-PyYAML dependency surface).
16. Human-readable and machine-readable outputs carry identical verdicts (own platform: --json parity by construction).
17. Destructive patterns in executed content are refused by pattern before any subprocess starts (incident record: F-KIT-27).
18. Every gate function is reachable through the public CLI; no dead check code ships (own platform: command registry census).
19. Test fixtures exercise failure modes, not only happy paths (own platform: SlopGateTest and safety tests).
20. The engine's own defects are filed in a public register with evidence (own platform: docs/findings.md discipline).

## Prod read-only evidence

No production database or deployed service exists for this repository (02-prod-evidence.md, degraded standard). Evidence here is execution evidence from this session: `python3 -m unittest discover -s tests` printed OK (136 test methods), `python3 bin/pfct_check.py --root . research` passed 763 checks at its last full run before this run's additions, and `llocal-ci` reported 3 passed, 0 failed.

## Quality bar

| Property | Threshold | Measured | Verdict |
|---|---|---|---|
| state of the art | maturity >= medium-high against a T1 requirement | Deterministic kernel plus JSON harness interface and falsification proofs match current harness practice (DeepSeek Harness analysis, archived); monolith structure diverges from plugin-kernel practice | fail |
| leading | platform value better than every competitor on gate runtime | No benchmark row exists; gate runtimes measured locally only (research gate 0.17s) | unproven |
| stable | no unexplained change in 30 days | All history is same-day; stability over time is unmeasurable in this window | unproven |
| reliable | p95 <= 300 ms, error budget <= 0.1% | p95 latency is not applicable to an offline CLI; suite pass is the reliability evidence available | unproven |
| robust | timeout on every call, 0 swallowed errors, idempotent mutations | Recheck refuses destructive patterns but still executes arbitrary non-destructive shell from the ledger (F20-1); load_yaml records parse failures rather than swallowing them | fail |
| ergonomic | <= 3 interactions per core job, keyboard path complete | One command per gate from a terminal; keyboard path is the only path | pass |
| beautiful | 0 hardcoded colours, AA contrast, 4 states per surface | No visual surface exists (text CLI and documents); criterion not applicable as measured here | unproven |

## UI/UX analysis

The user surface of this domain is a terminal CLI plus its text and JSON reports. Task flow for the verify job (J-2) is one command; error guidance is structured (spec reference, file, assertion) in both modes; state coverage is success (exit 0), failure (exit 1 with findings), and contract error (exit 2), loading and empty states do not apply to a synchronous CLI. Internationalization: messages are English-only plain text and JSON keys are ASCII identifiers, so no locale surface exists beyond untranslated prose, recorded as a limitation for non-English operators. Reporting surfaces: gate reports compose verdict-first in the summary lines, are edited by no one (machine-written), are scheduled by invocation (no daemon), and distribute as stdout or JSON documents, with access control inherited from the filesystem.

| Area | Surface or job | Measured state | Verdict |
|---|---|---|---|
| Task flow | Run a gate (J-2) | 1 command, `python3 bin/pfct_check.py --root . lanes` | pass |
| States | CLI exit states | 0 success, 1 gate failure, 2 contract error, separated in JSON | pass |
| Accessibility | Terminal output | Plain text and JSON; no colour dependence (pipe-safe) | pass |
| Internationalization | Messages and keys | English only; identifiers ASCII | unproven |
| Reporting | Gate reports | Composed by the Report class; scheduled per invocation; distributed as stdout/JSON | pass |

## Theoretical underpinnings

| Component | Theoretical claim | Implemented | Conformance |
|---|---|---|---|
| Gate verdicts | Determinism: identical inputs yield identical verdicts, formalized as verdict = f(artifact tree) with no hidden state | Pure functions over files plus git queries; the only nondeterminism is `recheck` subprocess execution of ledger commands | Partial: verdicts on structural gates are deterministic; recheck outcomes depend on the target environment by design |
| Fail-closed composition | Serial pipeline success P = Π p_i over stages, so the weakest stage bounds the whole; a refusal at any stage must dominate (monotonic lattice deny over allow) | Destructive-pattern refusal in recheck continues past the finding without executing; gate failures block phase progression in `run_phases` | Conforms for refusals; diverges nowhere currently known |
| Recheck execution | Executing artifact-supplied commands is code execution from data: safety requires the command set to be a subset of the allowlist, formally L(commands) ⊆ Allowlist | Destructive patterns are refused; the remaining command space is still arbitrary shell from the ledger | Diverges: refusal covers destructive patterns, not the allowlist subset claim (F20-1) |
| Evidence fields | A claim someone must act on must be structured to be checkable: exit_output ∈ free text has no decidable predicate, quality_output does | `quality_output` presence is gated; its content is not parsed | Partial: presence is decidable, content quality is review-assessed (F20-2) |

Worked instance of the serial bound: with 19 commands and a conservative per-command false-pass probability of 0.01, end-to-end false-pass probability is at most 1 − (0.99)^19 ≈ 0.17, so P_success >= 0.83 even at that optimistic per-stage rate, which is why the Final audit re-runs the composed `all` plus strict variants instead of trusting individual greens.

## Architecture and control flow

```mermaid
graph TD
  Agent[Agent harness] --> CLI[pfct_check.py CLI]
  CLI --> Load[YAML loading with recorded failures]
  Load --> Gates[Gate functions]
  Gates --> Report[Report: text or JSON]
  CLI --> Git[git queries: fingerprint, scope, commits]
  Gates --> Artifacts[docs_pfct artifacts]
```

```mermaid
sequenceDiagram
  participant Harness
  participant CLI
  participant Gates
  participant Report
  Harness->>CLI: subcommand with --root and optional --json
  CLI->>Gates: dispatch to check functions
  Gates-->>CLI: verdicts recorded on Report
  CLI-->>Harness: exit code plus text or JSON report
```

### Integration

| Component | Direction | Contract | Evidence |
|---|---|---|---|
| Agent harness | Inbound | One CLI invocation per gate; `--json` for structured consumption; exit codes 0/1/2 | `--help` output and JsonOutputTest |
| Target repository | Inbound | Read-only except bootstrap seeding and ledger writes under docs roots | fingerprint exclusions in dirty_fingerprint |
| llocal-ci | Outbound | Gates invoked as shell commands from ci.toml; exit codes feed local CI verdict | ci.toml gate declarations |

## Findings

| ID | Sev | Area | Finding (evidence) | Required fix (exact) | Done when (test/metric) |
|---|---|---|---|---|---|
| F20-1 | P2 | gate-engine (exp:authenticated data:operational rev:recoverable_with_effort blast:domain) | `recheck` still executes arbitrary non-destructive shell from `findings.yaml` verify_cmd strings (`shell=True` in check_recheck); only destructive patterns are refused, so any inherited ledger is code execution on `all` | `bin/pfct_check.py` recheck execution requires verify_cmds to match the permitted-command allowlist shapes, or runs them with an explicit opt-in flag recorded in the run header | `rg -n 'shell=True' bin/pfct_check.py` no longer exits 0 untreated, or the allowlist check demonstrably runs before subprocess |
| F20-2 | P3 | gate-engine (exp:insider data:operational rev:trivially_reversible blast:feature) | `exit_output` remains free text: any non-empty string satisfies the done check, so exit evidence is weaker than the structured `quality_output` beside it | `bin/pfct_check.py` parses exit_output for a recorded exit code token (for example a trailing `exit=N` pair) on done items | A done item whose exit_output lacks the token fails `execution` in tests |

## Prescriptive target architecture

### Security contract (apply to all checker invocations)

- Parse inputs with recorded failures, never tracebacks on malformed artifacts.
- Execute nothing from artifact content outside the destructive-pattern refusal and the allowlist direction in F20-1.
- Keep the CLI surface at 19 subcommands with text/JSON parity; new gates join as subcommands with tests in the same change.

### Required migrations

None. No database exists; ledger formats evolve only by additive fields (as `quality_output` did).

### SLOs

| Indicator | Target | Measurement |
|---|---|---|
| Gate suite runtime | under 5s on this tree | `time python3 bin/pfct_check.py --root . research` |
| Test suite | green on clean tree | `python3 -m unittest discover -s tests` |

## Verification gates

```bash
python3 -m unittest discover -s tests 2>&1 | tail -3
python3 bin/pfct_check.py --root . --json verify
rg -n 'shell=True' bin/pfct_check.py
```

## Acceptance criteria

- [ ] F20-1 allowlist direction lands or is recorded as accepted residual risk with the ledger-trust assumption stated.
- [ ] F20-2 exit-token parsing lands or the free-text field is renamed to make its weakness explicit.
- [ ] Gate runtimes re-measured within the SLOs above.

## Immediate execution order

1. F20-1 first: it bounds what a future inherited ledger can execute during any run.
2. F20-2 second: small parser addition beside the existing done-item checks.

## Deep capability research

### Method

Gate-engine requirements were enumerated from the checker’s own contracts, the harness literature archived in `docs/research/` (DeepSeek Harness analysis, unhobbling audit, prompting synthesis), and this repository’s defect register, before re-reading checker internals for the inventory. Sources are cited by archive id in the SOTA baseline and theory table.

### Existing capability inventory

Present with consumers: 19 subcommands with text/JSON parity (harnesses), fingerprint and scope computation (plans gate), destructive-pattern refusal (recheck), falsification-proven local CI gates (llocal-ci runs), and a 136-method regression suite (this lane's own evidence). Absent: an allowlist shape check for executed commands (F20-1), structured exit-evidence parsing (F20-2), and any module boundary inside the checker file (cross-lane F10-1).

### SOTA capability research

Frontier practice in agent harnesses (archived analysis): deterministic kernels with staged tool pipelines, monotonic safety guards, event-sourced session records, and machine-readable tool results. PFCT's checker matches the first three structurally; it diverges on kernel modularity (single file versus plugin packages) and on command execution from ledger content (pattern refusal versus allowlist execution). Requirement 4 (monotonic refusal) is already implemented; requirement 5 is the open divergence.

### Gap analysis

Two gaps survive the existence test. Execution safety: the destructive refusal stops irreversible patterns but the executed command set remains arbitrary shell from a data file, so requirement 5 fails by construction against any ledger inherited from an untrusted source. Evidence structure: `exit_output` is the last free-text field in the done-item contract, so requirement 6 fails for the primary evidence field while its sibling `quality_output` passes by presence only.

**New capability:** Allowlist-shaped recheck execution, so ledger commands run only in shapes the permitted-command policy already sanctions.
**capability:** gates.recheck_allowlist
**Link:** F20-1

**New capability:** Structured exit evidence, parsing a recorded exit code from done items instead of accepting any non-empty text.
**capability:** gates.structured_exit_evidence
**Link:** F20-2

### Capability maturity assessment

Gate determinism is mature (used by every run, falsification-proven). Execution safety is partial: refusals exist, allowlist does not. Evidence structure is partial: `quality_output` is structured by presence only, `exit_output` unstructured. Maturity was assessed per requirement against code reads, not against the gate list's own claims.

### Prioritized new capability backlog

| Priority | Capability | Effort | Evidence |
|---:|---|---|---|
| 1 | gates.recheck_allowlist | medium | F20-1, shell=True call site with pattern-only refusal |
| 2 | gates.structured_exit_evidence | low | F20-2, free-text exit_output acceptance |

### Capability gap summary

Two findings, two capabilities, one file. The engine's determinism and fail-closed behaviour are proven daily by its own gates; its execution boundary and evidence structure are the remaining places where trust is asserted rather than checked. Both gaps close inside `bin/pfct_check.py` without interface change.

### Recommended implementation sequence

F20-1 first because it bounds inherited-ledger execution for every future run; F20-2 second because it is a parser addition beside existing done-item checks. Re-run the full suite and the safety tests after each, since both touch the execution path every other gate depends on.

### Innovation analysis

Pain P-1 (success reported on weak evidence) is the driver. TRIZ contradiction: making verification stricter (parameter: assurance) worsens token and time cost (parameter: cost), while loosening it (cost) weakens assurance. Resolution by prior action: move checks into the deterministic kernel where they cost milliseconds instead of model turns, which is the separation principle, the work is done by the tool layer before the model is asked to judge. Kano: deterministic verdicts are must-be; JSON parity is performance; compiled prompts for the reviewer module are excitement (measured in the DSPy spike, not yet adopted because optimizer results are pending).

### AI-native analysis

| Component | Intelligence embedded | User value | Token and context strategy | Guardrail and evaluation | Verdict |
|---|---|---|---|---|---|
| gate verdicts | none: deterministic kernel | J-2 (verify a run mechanically) | zero model tokens; CLI output only | falsification-proven gates; suite regression | deterministic instead |
| lane review | compiled reviewer prompts (spike) | J-1 (trustworthy verdicts) | compiled prompt per model family; local 35B-A3B routing in spike | held-out fixture scores; blind re-derivation where harness allows | pilot |
| severity adjudication | compiled adjudicator (spike) | J-2 | same compiled path; baseline already 0.938 held-out so compilation must beat prose to ship | golden fixture set from AGENTS floors; regression on model change | pilot |

## File-by-file analysis

files_in_scope: 3

| Path | Component | Disposition | Evidence |
|---|---|---|---|
| bin/pfct_check.py | gate functions | correct | shell=True execution site and free-text exit_output are F20-1/F20-2; monolith shape is F10-1 |
| tests/test_pfct_check.py | regression tests | correct | exit_output fixture text is the F20-2 evidence; suite structure itself is the gate |
| ci.toml | local-ci gates | no change | Read end to end; three falsification-proven gates, no defect pattern matched |

## Deepening pass

F20-1 was deepened by reading check_recheck in full: the refusal runs before subprocess, and the remaining execution is `subprocess.run(cmd, shell=True)` with a 120s timeout and captured output, confirming the allowlist gap is the whole residual. F20-2 was confirmed at the done-item checks (non-empty string is the only predicate). One randomly drawn gate (`check_lengths`) was re-read and held: its floors are data, not code paths, so no finding arose.

## Audit status

Static review of the checker and suite plus live gate executions this session. No source edits in this lane.

## Self-review

- Re-read: the whole lane, then check_recheck and the done-item checks in bin/pfct_check.py, because the first draft described recheck execution as guarded without distinguishing pattern refusal from allowlist execution.
- Changed: split the execution-safety claim into the implemented refusal and the missing allowlist, and demoted the leading quality row to unproven for lack of a benchmark row.
- Residual: gate runtime SLOs rest on single-machine timings from this session, not a distribution.
