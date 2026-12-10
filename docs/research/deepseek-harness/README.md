# DeepSeek Harness: what PFCT adopts, and the full adoption audit

**Question:** what does the design and implementation of DeepSeek Harness (dsh, open-sourced August 2026) teach that PFCT should adopt, and which earlier agentic-engineering / prompt / harness / skill learnings are genuinely implemented in PFCT today versus still partial?

**Queries run (2026-12-10):** "DeepSeek agent harness design coding agent framework implementation"; "DeepSeek R1 GRPO verifiable rewards rejection sampling majority voting self-consistency technique"; "DeepSeek TUI terminal coding agent GitHub harness tools". Primary sources read: the official repository and a technical architecture analysis (archived below). Earlier research rounds are in `../prompting-agents-dspy/`, `../ai-native-platforms/`, and `../agentic-harness-skill-design/`.

## Findings from DeepSeek Harness

**Everything is a plugin on a microkernel.** dsh is built on Cordis: plugins contribute services, typed events, and reversible side effects to a shared context; unmounting rolls back registrations. There is no privileged kernel to patch — models, tools, skills, sessions, storage, sandboxes, and scheduling are all replaceable compositions (profiles stack bundles, patches overlay in a stated order). PFCT's equivalents already exist in embryo: techniques are a registry (validated against the checker by test), gates are subcommands, skills/prompts are files, model providers swap behind the OpenCode configuration. What dsh adds as a lesson is treating the *extension points* as the designed surface, with a registry the harness itself verifies, instead of conventions scattered across documents.

**The session log is the invariant.** Anything the model sees must be reconstructable from an append-only SessionEvent log; a runtime assertion enforces it. New model-visible inputs require new event types. Replay, resume, fork, transcript, and telemetry all derive from the one stream. PFCT's analogue is partial: RUN-LOG records decisions and failures, markers and ledgers record state, lane files record evidence — but the exact prompts and tool outputs a given step saw are not reconstructable after the fact. The transferable principle is the invariant itself, applied at PFCT's granularity: if a later reader cannot reconstruct what was decided from what evidence, the run record is incomplete.

**Capability seams separate definition, provider, and presentation.** Each replaceable capability (Bash is the worked example) has a service definition, a provider implementation, and a model-facing consumer. Swapping the provider (local shell to remote sandbox) changes the whole product without touching tools or the loop. PFCT's seams are already the right shape and are now named as such: the checker CLI (definition+provider), prompts/skills (presentation), and the configured model endpoint (provider) can each change independently.

**The tool pipeline is staged and fail-closed.** Calls pass pre-policy checks, monotonic irreversible safety guards (a rejection cannot be re-allowed by later plugins), execution, post-processing, cleanup, and notification. Read-only calls declared concurrency-safe run in parallel; anything mutating or indeterminate is a serialization barrier. Security defaults to workspace-write with approval for expansion, and refuses to run when isolation cannot be confirmed rather than degrading silently. PFCT maps onto this directly: allowlist (pre-policy), scope/slop/secrets scans (guards), one-item-at-a-time execution (barrier), parallel read-only lane workers (concurrency-safe), fail-closed gates (default deny).

**Modes are compositions, not forks.** Standard, Code (tools composed by model-written code in one call), Minimal (two tools, reduced context burden), and Creation (self-referential runtime inspection, explicitly high-trust) share one runtime assembled differently. The PFCT analogue: tiered worker packets are minimal-mode compositions; deliberately *not* adopted is self-modification of the gates during a run — PFCT's kernel is outside the target's write roots by design, and a run that can edit its own gates has no gates.

## Adoption audit: every earlier learning, honestly graded

| Learning (source note) | PFCT status | Evidence |
|---|---|---|
| Context engineering: curate, externalize, retrieve just-in-time (`prompting-agents-dspy`) | **implemented** | worker packets by reference, handoff summaries, research reuse rule (`AGENTS.md` Delegation) |
| Multi-agent only where it pays (`prompting-agents-dspy`) | **implemented** | orchestrator/worker split, sequential fallback, single-writer registries |
| Judge-bias mitigations: blind re-derivation, named reviewers, disagreement recording (`prompting-agents-dspy`, `VERIFY.md`) | **implemented**, calibration partial | gates enforce basis/reviewer/deepening; agreement *rates* unmeasured until runs accumulate |
| Prompt-injection defense (`prompting-agents-dspy`) | **implemented, hardened this round** | Untrusted content protocol; `recheck` now refuses destructive `verify_cmd` patterns without executing (monotonic guard) |
| DSPy prompt compilation (`prompting-agents-dspy`) | **partial** | baselines measured (severity .938/.938, review .767/.850 held-out); optimizer rerun in flight after optuna + ScoreWithFeedback fixes; consumption path (compiled prompts preferred where they exist) already in protocol |
| Token economics and model routing (`ai-native-platforms`) | **partial** | tiers, escalation rule, provenance gate implemented; per-lane token spend and routing accuracy still unrecorded anywhere |
| Skill design: progressive disclosure (`agentic-harness-skill-design`) | **implemented, activation untested** | `skills/pfct/SKILL.md` shipped and bundle-tested; discovery among many installed skills unverified |
| Harness: deterministic kernel + `--json` interface (`agentic-harness-skill-design`) | **implemented** | checker subcommands, structured results, identical exit codes, regression tests |
| Harness: state, observability, evaluation loop (`agentic-harness-skill-design`) | **partial** | markers/ledgers/RUN-LOG/reviews implemented; token observability gap named in `AGENTS.md`; evaluation loop documented, automation is prompt-revision-by-agent plus offline DSPy |
| Slop/quality/dissection/users/theory/diagrams/synthesis gates (session rounds) | **implemented** | each mechanism is a named checker gate with regression tests (116 tests at time of writing, now more) |
| Session-log reconstructability (this note) | **partial** | decisions/failures/gates are logged; exact model-visible inputs per step are logged only where lanes/reviews cite them |
| Fail-closed tool pipeline (this note) | **implemented this round for `recheck`** | destructive-pattern refusal; allowlist + scope gates predate it |
| Extension registries verified by the harness (this note) | **implemented this round** | technique registry cross-checked against `TECHNIQUES.md` by test |

## Sources

All sources archived per `RESEARCH.md` section 4 under `../sources/`; fetched 2026-12-10. Claims KC-22/KC-23 in `../findings.yaml`.

| Source | URL | Kind | Credibility | Archive (extract) | Supports |
|---|---|---|---|---|---|
| DeepSeek Harness official repository | github.com/deepseek-ai/deepseek-harness | vendor | 0.60 | `sources/src-deepseek-harness-repo.md` | plugin architecture, Cordis substrate, capability inventory |
| A Look Inside DeepSeek Harness (TorchTree analysis) | torchtree.com/en/post/deepseek-harness-architecture-analysis | press | 0.45 | `sources/src-deepseek-harness-analysis.md` | session-log invariant, seams, tool pipeline, fail-closed design, modes |

## Limitations

dsh is a developer preview (v0.1) whose interfaces are explicitly expected to break; specifics here are a snapshot. The analysis source is secondary; load-bearing claims rest on the archived analysis plus the repository itself, both credited accordingly. PFCT does not adopt dsh's runtime, language, or plugin mechanics, only the transferable design principles checked against PFCT's own constraints (single-file checker, harness-agnostic documents, target-repo write roots).
