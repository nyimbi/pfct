# Run log

Append-only within a run. A re-run starts a new section headed `## Run <timestamp>` and does not delete prior sections (see RUNBOOK.md section 4).

Each run section records, in this order:

1. Phase start and end timestamps.
2. Every command that failed, with exit code and reason.
3. Every finding rejected at pre-verification, with its `verify_cmd` and the observed result.
4. Every degradation, with its reason and the affected lanes.
5. Every question written to `REQUESTS.md`, with the request ID.
6. Every coverage change, with the lane number.

<!-- Template for one run:

## Run 2026-12-10T19:00:00Z

model: <model id and endpoint, e.g. qwen3.6-35b-a3b via ollama>
routing: <tier A/B/C assignment for this run, e.g. A frontier, B/C local; escalation rule used>
prompts: <prose | compiled(<model-family>) from $KIT/dspy_spike/results/compiled_prompts.md>

### Phase 0
- start: 2026-12-10T19:00:00Z
- end: 2026-12-10T19:23:10Z
- check: pass (see _phases/00.done)
- failures: none
- rejected findings: none
- degradations: none
- requests: none
-->

## Run 2026-12-10T12-11-01Z

model: muse-ember-1.1-free via opencode-go (OpenCode session)
routing: tier A orchestrator in-session; tier B/C sequential in-session (no subagent workers spawned in this run segment)
prompts: prose (prompt.md read directly; pfct skill available but invocation was by prompt text)
tokens: unmeasured (harness exposes no per-tier metering in this session; goal-level cumulative counter is not per-run spend)

- bootstrap: ok (fingerprint e3b0c44298fc, 0 dirty paths at intake; ledger run opened on pfct/2026-12-10T12-11-01Z)
- note: an external DSPy spike process is running concurrently and will write dspy_spike/results/run.json at completion, outside the write roots; if the plans fingerprint trips on that file alone, re-baseline via bootstrap and record it here.

- phase-5: domain lanes 20-24 written and gated (check_lane zero failures each, quality gate clean); research folders docs/research/20-gate-engine..24-dspy-spike with README + SYNTHESIS; mermaid sources and Kroki-rendered SVGs under docs/pfct/diagrams/; markers 20-24 written.
- ledger correction: the phase-2 checkpoint was recorded twice in git.yaml (duplicate entry, same sha f3e1b3c) and no phase-0 checkpoint existed because phase-0 artifacts were committed inside the pfct: phase-1 commit. The duplicate entry is removed and a retroactive pfct: phase-0 checkpoint commit records the correction; both facts are stated here per the append-only audit rule rather than silently rewritten. Conflict recorded: GIT.md append-only ledger versus commits-gate uniqueness; the more specific gate requirement (one entry per point) wins.
- synthesis corrections (same session): finding verify_cmds for F13-1, F14-1, F17-1, F19-1, F20-2, F21-1, F23-1 were re-derived so exit 0 means defect present (several drafts were inverted or could never clear after their fix); reviewer label corrected to self:muse-ember-1.1-free to match the run header model line.

- phase-8 pre-verification: all 21 finding verify_cmds re-run live. F18-1 failed pre-verification as drafted (tests/test_pfct_check.py:1632 already guards TECHNIQUES.md section headings, not its command examples), so the finding was narrowed to command coverage. F10-1, F10-2, F11-1, F15-1, F24-1 verify_cmds were re-derived to match their recorded-decision or pinning fixes (the originals could never clear after those fixes landed). Amendments recorded as history entries in findings.yaml; statuses unchanged.

- dspy attempt-3 completed during Phase 8 (external process from intake): severity baseline val 0.9375, miprov2 1.000, gepa 0.9375; review baseline val 0.850, miprov2 0.850, gepa 0.850 (train 0.767/0.825/0.767). GEPA reflection failed adapter parsing on every iteration (LM returned bare scores), so no GEPA candidate was proposed. run.json and compiled_prompts.md committed as 7ba6503 and F-KIT-13 updated; bootstrap re-baselined the intake fingerprint over the committed tree (0 dirty paths), per the intake note anticipating exactly this write.

- validation: all 17 exit_tests exit 0 post-fix; suite 145 baseline to 158 final OK; recheck 21/21 fixed/absent, zero refusals; llocal-ci tiers green; report in docs/plans/pfct/execution/report.md.
