# Kit research index

Deep-research notes behind PFCT protocol decisions. Each note records the question, the queries actually run, findings, a sources table scored per `DEEP-RESEARCH.md` stage 4, and limitations.

| Note | Question | Protocol sections it shaped |
|---|---|---|
| `prompting-agents-dspy/` | What is current best practice for prompting, agent orchestration, judging, injection defense, and prompt compilation? | `AGENTS.md` (Untrusted content, Delegation/context/effort), `VERIFY.md` (judge failure modes), `dspy_spike/` |
| `repository-dissection/` | How should a repository be cut into domains, components, and subsystems so review and improvement can proceed by parts? | `DISSECTION.md`, Phase 0/3 gates |
| `domain-depth-ux-innovation/` | How deep should per-domain analysis go: files, UI/UX, users and pains, innovation method, reporting? | `USERS.md`, domain-lane sections (UI/UX, Theoretical underpinnings, Architecture and control flow, Innovation analysis, File-by-file), `RUNBOOK.md` Report quality |
| `ai-native-platforms/` | How should intelligence be embedded per component: token economics, model routing, evaluation and guardrails, realm expansion? | `CAPABILITY.md` AI-native capabilities, domain-lane `### AI-native analysis` (gate-enforced) |
| `agentic-harness-skill-design/` | Agentic engineering, prompt engineering, harness design, and skill design applied to PFCT's own execution | `AGENTS.md` Harness design, `skills/pfct/SKILL.md`, checker `--json` harness interface |
| `deepseek-harness/` | DeepSeek Harness (dsh) design: plugin microkernel, session-log invariant, capability seams, fail-closed tool pipeline; full PFCT adoption audit | `AGENTS.md` Harness design (seams, session record, fail-closed pipeline), `recheck` safety guard, technique-registry test |
| `unhobbling-harnesses/` | Anti-pattern costs of stale scaffolding; four-bucket static audit; keep lists; one-change ablation protocol, applied to PFCT itself | `AGENTS.md` Unhobbling audit, effort-via-parameter rule, measured-values-only budgeting |

Status: sources archived per `RESEARCH.md` section 4 on 2026-12-10 (`sources.yaml` registry, `sources/raw/`, `sources/md/`, located extracts, `sources/INDEX.md`, claims ledger in `findings.yaml`); `python3 bin/pfct_check.py --root . research` exits 0 against this folder. Research done after this date is archived at write time, not retroactively.

## Retention budget

Raw corpus measured 2026-12-10: 6,648 KB (`du -sk docs/research/sources/raw`, 29 archived sources). Working budget: 25,000 KB raw. Crossing the budget triggers a downsizing review: re-derive extracts and record `archive_exception` entries for superseded raw files; archived bytes are never edited or silently deleted, because the sha256 registry verifies them. Conversions and extracts add roughly 1.2x on top of raw volume. Re-measure at every freshness sweep (see `RESEARCH.md` Freshness sweeps) and update the number above in the same commit.
