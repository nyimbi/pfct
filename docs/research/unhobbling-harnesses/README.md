# Unhobbling agent harnesses: anti-patterns applied to PFCT itself

**Question:** which scaffolding, rituals, and settings in PFCT's own harness were written for weaker models and now cost tokens without buying accuracy, which must stay regardless, and how is each removal tested?

**Query run (2026-12-10):** the AgentsPulse tutorial itself (user-supplied URL, read in full), summarizing Anthropic's "Unhobbling agent harnesses" playbook and the open-source harness-audit/prompt-audit rulebooks. Benchmark figures are Anthropic's self-reported 44-ticket support-desk results with no independent reproduction; treated as directional (KC-24), never as PFCT constants.

## The nine anti-patterns, judged against PFCT

| Anti-pattern (benchmark) | PFCT verdict |
|---|---|
| Verification rituals (+23%) | **Keep-list, narrowed.** PFCT's re-read/self-review/deepening passes are not generic double-checks: they are the only layer that can catch wrong-but-well-formed content, which deterministic gates structurally cannot. Where a gate *does* cover a claim (counts, sums, scope), the ritual explicitly defers to it instead of re-checking (`VERIFY.md`: gates prove form, judgement checks content). |
| Redundant per-step reviewers (+89%) | **Not present.** PFCT reviews at artifact/phase/item boundaries, never per tool call. Sensitive-path items get a second reader per item, not per step. |
| Reasoning scaffolds (think tools, forced reasoning) | **Not present.** No prompt demands visible reasoning; DSPy signatures ask for one-sentence reasons as output fields, which is a contract, not a scaffold. |
| Fixed process guidance | **Keep-list by design.** PFCT's numbered steps encode safety and completeness invariants gates depend on (files_in_scope reconciliation, escalation sampling). The article's keep list protects exactly this class: fragile sequences for destructive/compliance steps stay low-freedom. |
| Narrow tools | **Not present.** One general CLI (`pfct_check.py` subcommands + `--json`) plus shell/read tools; no single-purpose messaging APIs. |
| Mandatory sub-agent delegation (+55%) | **Not present.** Delegation is optional by harness capability with a sequential fallback; the orchestrator chooses. (Duplicate lookups are prevented by the single-writer registry rule.) |
| Undersized token budgets (−59 pts completion) | **Gap named.** PFCT sets no token budgets at all today, which avoids the anti-pattern but also forfeits pacing. Rule adopted: budgets derive from measured p99 usage only, never guessed; elapsed-time information may be passed, countdown pressure may not be invented. |
| No sense of time | **Partial.** Timestamps exist (evidence sessions, markers, run headers); elapsed-vs-limit pacing information is not surfaced to workers. Recorded as a gap below. |
| Effort boosters in prose (+11%) | **Guarded.** No "be extra careful"/CRITICAL shouting in the prompt bundle (bundle-tested); depth is controlled by routing tiers and harness effort settings, not intensifiers. Prohibitions in `AGENTS.md` are policy-backed safety boundaries (keep-list), not boosters. |

## The four-bucket audit of PFCT's own components

Following the harness-audit taxonomy (Anthropic rulebooks as summarized in the source), PFCT's harness components classify as:

| Bucket | PFCT components | Action rule |
|---|---|---|
| 1. Guards the model now supplies itself | read-every-file ritual where a gate already covers the claim; fixed deepening counts (top-3+P0+random); per-lane self-review format | Candidate for one-at-a-time ablation removal, each tested before deletion |
| 2. Per-model settings | effort tiers and routing, compiled prompt variants, delegation nudges, review cadences | Re-set per model from the target model's evidence; never delete wholesale |
| 3. Measured values | length/substance floors, recheck timeout (120s), DSPy optimizer budgets | Measure only; never guess replacements. Exceptions match the rulebook's: a value the current model rejects, or a budget below measured p99 with no recorded measurement |
| 4. Facts the model cannot supply | fingerprint and dirty-tree state, gate exit codes, file/symbol existence, elapsed time, permissions and scope, evidence sessions, secret redaction state | Keep permanently; removing any of these blinds the harness |

The keep-list equivalents are already PFCT policy and stay regardless of ablation outcomes: deterministic gates, fingerprint/staleness, policy-backed sensitive-path review, detailed tool contracts (subcommand purposes in `--help`/`SKILL.md`), and fragile exact sequences (credential handling, Phase 10 commit discipline).

## Sources

| Source | URL | Kind | Credibility | Archive (extract) | Supports |
|---|---|---|---|---|---|
| Unhobbling Agent Harnesses (AgentsPulse synthesis of Anthropic's playbook and audit rulebooks) | agentspulse.github.io/tutorials/unhobbling-agent-harnesses/ | press | 0.45 | `sources/src-unhobbling.md` | nine anti-patterns with benchmarks, four-bucket audit, keep lists, one-change ablation protocol |

## Limitations

Single secondary source for this note; Anthropic's primary playbook and rulebooks were read only as quoted and summarised there, and the benchmark is self-reported on a toy suite without independent reproduction. PFCT ablation evidence (which rituals actually earn their tokens) does not exist yet: the audit above classifies by argument, and the protocol adopted below requires measuring before removing.
