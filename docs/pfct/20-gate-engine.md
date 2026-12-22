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

Pain P-1 (success reported on weak evidence) is the driver. TRIZ contradiction: making verification stricter (parameter: assurance) worsens token and time cost (parameter: cost), while loosening it weakens assurance. Resolution by prior action: move checks into the deterministic kernel where they cost milliseconds instead of model turns, which is the separation principle: the tool layer does the work before the model is asked to judge. Every lens in `prompts/innovation.md` was run against this domain. The pool below holds 47 candidates: 30 kept, 11 rejected with reasons, 6 assumptions with a test. Where lenses converged on one idea, the row lists each. Open items F20-1 and F20-2 remain the first two kept rows.

| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |
|---|---|---|---|---|---|---|---|---|
| Recheck executes only commands matching permitted-command shapes, refusing the rest before any subprocess | P-1 | TRIZ contradiction (strictness versus ledger reuse), inversion, pre-mortem (inherited hostile ledger) | F20-1, F-KIT-27, src-owasp-llm01 | must-be | kept | Real verify_cmd lines in ledgers fit a closed grammar, so refusals are rare and each carries one of seven reason codes. | Run the hostile-ledger corpus in tests/test_recheck_shapes.py and assert every refusal names a reason code before any subprocess starts. | A grammar too tight refuses legitimate legacy commands and trains operators to enable the shell escape hatch. |
| Recheck runs argv lists with shell=False for allowlisted shapes; shell strings only behind an explicit flag recorded in the run header | P-1 | SIT attribute dependency (shell semantics depend on a flag) | F20-1, `pfct_gates/verify.py` | must-be | kept | Argv execution already matches the real commands, and few ledgers rely on pipes or process substitution that need a shell. | Count ledger commands refused under argv-only mode with `rg -c shell=True pfct_gates`, then assert the opt-in line appears in RUN-LOG. | The shell flag becomes habitual and its RUN-LOG header line goes unread, silently reopening the F20-1 hole. |
| Recheck subprocess in a scrubbed environment: minimal env, process-group kill on timeout, output size cap | P-1 | analogy (browser and CI sandboxes), pre-mortem (command hangs or floods output) | F20-1, F-KIT-27 | performance | kept | Every allowlisted verification command works with only PATH and PFCT_PARALLEL set, and none reads a credential from the environment. | Run a fixture command that prints its environment and a sleeping grandchild, then assert only five variables appear and the group dies. | A missing variable such as a tool home breaks a command that passed before, producing a false failure. |
| Exit evidence parsed for a recorded exit code token on every done item | P-1 | outcome-driven JTBD (minimize time to decide whether evidence is real) | F20-2, F-KIT-20 | must-be | kept | Agents record exit codes in the exact `exit=N` token form, and done items carry exit=0 whenever the exit test passed. | Add `exit=1: 2 failures` to a done item fixture and assert the execution gate fails on the value, not the shape. | Existing StructuredExitEvidenceTest lists exit=1 as a passing form, so the stricter rule may fail legitimate ledgers. |
| Execution gate re-runs the done item's verification command and compares exit code with the claimed one | P-1 | autopilot (the kernel does what the agent only claims), inversion | F-KIT-20, `pfct_gates/execution.py` | performance | kept | Item exit tests are deterministic and runnable through a module allowlist of unittest and pytest, on a clean tree at the claimed commit. | Run `pfct-check --reverify` against a fixture ledger whose recorded exit=0 is false, and assert a mismatch failure. | Re-running full test suites makes verification slow and flaky, and a dirty tree skips the check silently. |
| Append-only verdict journal per run: gate, check id, result, tree fingerprint, so any green is replayable | P-4 | TRIZ evolution trends (stateless checks to event-sourced record), working backwards (the audit asks which run passed this) | F-KIT-31, src-deepseek-harness-analysis | delighter | kept | A single appended JSON line per gate survives crashes and read-only mounts, and the tree fingerprint reproduces the judged bytes. | Run `pfct-check all` twice and assert the journal gains about 17 lines per run with matching fingerprints and no rewritten lines. | The journal grows without bound in git and merge conflicts on the shared file block concurrent agents. |
| Gate result cache keyed by git blob hashes so unchanged artifacts are not re-parsed | P-4 | 10x question (hook-speed gates), TRIZ resources (git already computes content hashes) | `pfct_gates/git.py`, F-KIT-31 | performance | kept | Most gates read inputs that rarely change between agent edits, and git blob shas are cheap to list for every tracked file. | Time `all` cold and warm after editing one lane file, and assert warm is faster with byte-identical verdicts. | A stale cache entry hides a failure after an edit outside the declared input globs. |
| `all` resumes at the first unmet gate after a dead session instead of restarting | P-4 | TRIZ contradiction (full re-verify cost versus trust in prior green), Kano | F-KIT-31, `pfct_gates/phases.py` | must-be | kept | The journal's latest line per gate for the current fingerprint is trustworthy, and sessions often die mid-run on an unchanged tree. | Kill `all` after gate three on a fixture, then run `all --resume` and assert it starts at gate four. | Resume skips a gate that depended on a file edited after the journalled verdict, hiding a regression. |
| Every failure prints a single next command or file edit that would clear it | J-2 | Kano (every mature linter does this, absence is a must-be), outcome-driven JTBD | `pfct_gates/core.py`, F-KIT-03 | delighter | kept | Each failure has one concrete remedy a prefix table can name, so a hint is a runnable command or edit rather than advice. | Run a fixture test over every ref prefix emitted by the gates and assert each failure record has a non-empty hint. | Prefix defaults give a wrong hint for a specific failure, sending an agent to fix the wrong file. |
| Selftest subcommand mutates a golden tree and proves each gate fails on its defect class | P-1 | inversion (assume the gate is silently dead), working backwards | F-KIT-29, `ci.toml` | must-be | kept | A golden tree passes every gate and each gate has at least one structural mutation that must flip it to failing. | Mutate one required key out of a golden fixture and assert exactly the owning gate fails with its expected ref prefix. | A mutation that fails the wrong gate or none gives a false assurance, and the selftest itself decays unnoticed. |
| Gate x defect-class mutation grid generated from the check registry and run against the suite | P-1 | morphological analysis (gate by mutation operator), SIT multiplication (one fixture copied per mutation) | `tests/test_pfct_check.py`, F-KIT-30 | performance | kept | The registry's input globs fully describe what each gate reads, so a generated grid covers every gate by every mutation operator. | Register a throwaway gate and assert the grid test fails until a mutation row for it exists. | The grid multiplies fixture runs and slows the suite, tempting maintainers to prune operators. |
| Advisory warnings persisted across runs; a warning seen in N consecutive runs promotes to failure | P-1 | Blue Ocean ERRC (raise the cost of ignoring a warning) | F-KIT-30, F-KIT-18 | performance | kept | Advisories keep a stable identity once digits are normalised, and repeated ones really are ignored rather than legitimately pending. | Feed the journal three runs with the same advisory on one tree and assert the third run reports a failure. | Run-state advisories such as frontier notices get promoted and block sessions they were written to guide. |
| Gate registry: gates self-register with metadata and the CLI command list derives from it | J-2 | Wardley (plugin kernel is a commodity pattern), TRIZ evolution trends (monolith to registry) | `pfct_gates/cli.py`, src-deepseek-harness-analysis | performance | kept | The 17 gates share enough metadata that one registry row describes order, inputs, cacheability and phase for every consumer. | Replace the hand-written COMMANDS list with a derived one and assert the CLI help output is unchanged from today's. | The registry becomes a second source of truth that drifts from gate behaviour and special cases in `_main`. |
| Burn down the six noqa-guarded gate functions into named section helpers, one gate per change | P-3 | pre-mortem (a 35-complexity gate hides the next F-KIT-01), Kano | `pfct_gates/DEBT.md`, F-KIT-21 | performance | kept | Each of the six functions splits into named section helpers without changing a verdict, and the suite covers the paths moved. | Run `rg -c 'noqa: C901' pfct_gates` and assert zero after each gate commit while the unittest suite stays green. | A large refactor changes an edge-case verdict that no test pins, and six commits are hard to bisect. |
| Gates read a Tree object so any git revision is verifiable without checkout | P-1 | analogy (functional core with imperative shell), technology push | `pfct_gates/git.py`, F-KIT-17 | delighter | kept | Gates read bytes only through text and load_yaml, so substituting a revision reader yields the same verdicts as a checkout. | Run `pfct-check --rev HEAD~1 verify` on a dirty tree and assert it matches a clean checkout of that revision. | Gates that execute commands cannot run without a real tree, so a revision verdict may cover fewer checks than expected. |
| An `explain` command, given a check id, prints the spec section, the rule's reason and a passing and failing example | J-1 | working backwards (the PR-FAQ answer to why did this fail), Kano | F-KIT-03, `pfct_gates/core.py` | delighter | kept | Every ref prefix maps to a spec section and a concrete passing and failing example that stays accurate as rules change. | Run `pfct-check explain verify/em-dash` and assert the output names the section, reason and two examples. | Examples drift from the live rules, so explain teaches a fix that the gate then rejects. |
| SARIF and JUnit output next to JSON so CI systems annotate failures inline | J-2 | analogy (ruff, semgrep), Wardley (CI report formats are commodity) | F-KIT-26, `pfct_gates/cli.py` | performance | kept | CI systems accept a SARIF subset with locations only when a failure message names a real repository path. | Emit SARIF for a failing fixture and validate it against schemas/sarif-subset.schema.json and a JUnit XML parser. | Wrong or missing locations put annotations on the wrong file, and the subset schema misses a field CI requires. |
| Pre-commit mode runs only the gates whose input files changed | P-3 | lead users (agents re-running the whole suite per step), workaround | F-KIT-17, `pfct_gates/git.py` | performance | kept | The changed-path set maps cleanly onto gate input globs, and cross-file gates are always selected so no joint defect slips by. | Edit one lane file in a fixture, run `pfct-check --changed`, and assert only gates whose globs match plus the ALWAYS set run. | A glob that is too narrow skips a gate that the edit actually broke, giving a false green. |
| Published JSON Schema for the report plus a contract test pinning exit codes 0, 1 and 2 | J-2 | outcome-driven JTBD (harness parses without guessing) | F-KIT-26, `pfct_gates/cli.py` | must-be | kept | The report payload keys are stable enough to freeze, and harness consumers rely on exit codes 0, 1 and 2 as documented. | Run `pfct-check --json verify` on clean and failing fixtures and validate the payload against the published schema with exit codes asserted. | Freezing the schema blocks useful report fields, or consumers depend on the old scraped log field. |
| Determinism self-proof: run every gate twice under varied env and locale and byte-compare reports | P-1 | TRIZ Ideal Final Result (the gate proves it cannot be nondeterministic) | `pfct_gates/core.py`, F-KIT-30 | must-be | kept | Verdicts are free of ordering and locale dependence once sets are sorted, so two runs in different environments are byte-identical. | Run `all --json` in two fresh subprocesses with different PYTHONHASHSEED and LANG on a snapshot and compare stdout bytes. | A rare nondeterministic path appears only at higher thread counts, so the proof passes while a leak remains. |
| Run header records tool version, git sha and a hash of the gate sources | P-1 | analogy (SLSA build provenance), Kano | F-KIT-23, `pfct_gates/handoff.py` | performance | kept | Operators accept one extra required header line, and a hash of the gate sources identifies locally patched engines. | Run a fixture through `check_verify` with and without the `kit:` line and assert the missing line fails and a mismatch warns. | Existing RUN-LOG files lack the line, so every historical run fails verification until migrated. |
| Replace overreaching regex checks with parsed markdown structure (headings, tables, fences) | P-1 | technology push (markdown parser), inversion (where did regex already misfire) | F-KIT-30, F-KIT-37 | performance | kept | A real markdown parser handles every heading, table and fence shape the lane files use, without changing verdicts on today's artifacts. | Run `pfct-check all` before and after the swap on this repository and diff failure sets, plus a fence-heading fixture. | Parsed structure disagrees with a regex the kit relied on, so valid lanes newly fail or defects slip through. |
| Weakened-test detection by Python ast diff: removed asserts, added skips, loosened comparisons | P-3 | inversion (how would an agent cheat past the diff gate), pre-mortem | F-KIT-17, src-slopcodebench | performance | kept | Agents weaken tests through skips, loosened asserts and offsetting additions that an ast diff sees but a line count does not. | Replay a diff turning assertEqual into assertTrue and another adding skipTest, and assert the execution gate fails both. | Legitimate rewrites trip the detector, and the waiver path becomes a rubber stamp. |
| `next` subcommand prints the one unmet gate and the exact command to run | P-4 | autopilot, outcome-driven JTBD | F-KIT-31, `pfct_gates/phases.py` | delighter | kept | The gate that failed last is the right next action, and the hint field names a command an agent can run directly. | Run `pfct-check next` on a fixture with two failing gates and assert exactly three lines naming the first one. | With no hint for a failure it falls back to a re-run line, which tells the agent nothing new. |
| Capped failure digest: first N failures with counts and a full flag, sized for model context | P-4 | TRIZ contradiction (detail versus token cost, separation in scale), 10x question | `pfct_gates/core.py`, src-anthropic-context | performance | kept | Agents act on the first few failures of a defect class, so a capped list with counts loses no needed information. | Generate 30 identical failures, run with the cap, and assert the digest shows N lines plus counts and `--full` shows all 30. | The cap hides a distinct failure behind a repeated class, and JSON consumers could be truncated by mistake. |
| One declarative schema table drives every artifact validator, rejecting unknown keys | P-1 | SIT task unification (one validator does many jobs), Kano | F-KIT-04, `pfct_gates/schemas.py` | must-be | kept | Unknown keys in artifacts are typos rather than deliberate annotations, and an `x-` namespace covers the legitimate extras. | Put `verfy_cmd` in a findings.yaml fixture and assert validation fails naming the unknown key and the nearest valid one. | Strictness rejects existing repository artifacts that carry extra keys, breaking targets upgraded to the new engine. |
| Lane Verification gates blocks executed through the allowlist by the lanes gate | P-1 | lead users (reviewers hand-run the lane's rg lines), workaround | `docs/pfct/20-gate-engine.md`, F-KIT-37 | performance | kept | Lane Verification blocks use commands inside the allowlist after dropping `2>&1`, so static parsing accepts the kit's own lanes. | Run the static parse over all lane files and assert zero refusals, then a lane with a nonexistent command fails. | Lines that run full suites make the opt-in execution slow, and trimmed redirects hide stderr that mattered. |
| Package the engine as an installable `pfct-check` so target repos pin a version | J-2 | business model patterns (distribute the kernel, charge nothing), Wardley | F-KIT-34, `pfct_gates/__init__.py` | performance | kept | Target repos can pin a version in a lockfile, and an older engine misjudging newer rules is detectable from version plus source hash. | Write a pin with version 0.2.0 and assert an older engine fails while a newer minor version only advises. | Version strings match across locally patched builds, so the pin gives false confidence without the source hash. |
| Degraded no-git mode: fingerprint from file hashes when the target is not a repository | J-1 | non-consumption (repos without git cannot use PFCT) | `pfct_gates/git.py`, F-KIT-35 | performance | kept | A fixed directory exclusion list approximates a repository well enough that a file-hash fingerprint is stable between identical trees. | Copy this repository without .git, run `pfct-check fingerprint`, and assert degraded mode runs and `--strict` fails. | The degraded fingerprint skips diff and commit checks, so users treat its green as equal to a git-backed one. |
| Audit every warn call: promote it to failure or delete it, recorded per call | P-1 | SIT subtraction (remove the advisory tier where it carries no signal) | F-KIT-28, F-KIT-30 | performance | kept | Each of the 33 warn call sites is either a defect, noise or a real advisory, and the audit can classify them without losing signal. | Run an ast test comparing `r.warn(` call sites to docs/pfct/warn-register.yaml and assert an unrecorded warn fails. | Promoting a warning to failure breaks existing target runs, and deleting one removes a hint users relied on. |
| Parallel gate execution inside `all` | P-4 | 10x question (wall time under a second) | - | - | assumption: measure `all` wall time sequential versus concurrent.futures on three repos; adopt only if at least 2x and verdicts stay byte-identical | - | - | - |
| Watch mode keeping parsed artifacts warm between agent edits | P-4 | TRIZ evolution trends (batch to continuous), lead users | - | - | assumption: probe cold versus incremental latency on this repo; worthwhile only if cold exceeds 2s | - | - | - |
| Gate runtime budget enforced as a regression check | P-1 | Wardley, Kano | - | - | assumption: measure run-to-run variance of each gate over 20 runs; a budget is viable only if noise is under 20 percent | - | - | - |
| Model-reviewed advisory sidecar that comments on lane quality beside deterministic verdicts | P-1 | technology push, autopilot | - | - | assumption: probe agreement against held-out human verdicts and check judge bias per src-judge-bias before any use | - | - | - |
| Fuzzing the YAML and markdown loaders for tracebacks | P-1 | pre-mortem (malformed artifact crashes a gate), inversion | - | - | assumption: test by running 10000 generated malformed inputs and counting tracebacks; keep if any appear | - | - | - |
| Localized messages for non-English operators | J-1 | non-consumption (operators who do not read English) | - | - | assumption: probe whether any user in 00-users.yaml needs it across the next three intakes | - | - | - |
| Rewrite the engine in Rust or Go | J-2 | technology push | - | - | rejected because gates run in 0.17s and stdlib plus PyYAML is the portability feature (SOTA requirement 15) | - | - | - |
| Hosted gate service with dashboards | J-2 | business model patterns (SaaS) | - | - | rejected because verification must work offline (requirement 15) and no source shows demand | - | - | - |
| LLM judge replacing structural gates | P-1 | autopilot, technology push | - | - | rejected because verdicts must be deterministic (requirement 1) and judges carry bias (src-judge-bias) | - | - | - |
| Delete the --strict mode | J-2 | SIT subtraction | - | - | rejected because the advisory versus failure split is requirement 12 and the final audit depends on it | - | - | - |
| Cryptographically signed verdicts | P-1 | analogy (signed build attestations) | - | - | rejected because the only adversary is the agent holding the same key, so signatures add no assurance locally | - | - | - |
| SQLite ledger replacing findings YAML | J-2 | analogy (build system databases), morphological analysis | - | - | rejected because additive YAML diffs are reviewed in git and no migration pays for itself | - | - | - |
| Colour TUI dashboard for gate runs | J-2 | Blue Ocean ERRC (eliminate visual surface) | - | - | rejected because the CLI is pipe-safe by design and no user job needs a dashboard | - | - | - |
| Third-party gate plugins from a marketplace | J-2 | business model patterns (platform) | - | - | rejected because running third-party gate code reopens the F20-1 code-execution hole | - | - | - |
| User-tunable gate floors in a config file | P-1 | 10x question, Kano | - | - | rejected because tunable floors invite weakening, the pattern F-KIT-28 removed | - | - | - |
| Auto-closing findings when recheck passes | P-3 | autopilot | - | - | rejected because closing a finding is a review judgement, not a command exit | - | - | - |
| Anonymous gate usage telemetry | J-2 | business model patterns (usage data) | - | - | rejected because no network is required to verify a run (requirement 15) | - | - | - |

Retrospective lenses added 2026-12-22, after this lane's pool was built:
- No candidate from quality attributes (ISO/IEC 25010): the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from six paths: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from constraints and waste: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from the threat model: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from mechanism design: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from C-K theory: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from adoption: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from TRIZ Su-Field: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from the Viable System Model: the lens postdates this lane's pool; the next run of this lane applies it.
- No candidate from axiomatic design and DSM: the lens postdates this lane's pool; the next run of this lane applies it.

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
