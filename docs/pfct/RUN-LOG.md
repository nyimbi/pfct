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

- bootstrap: ok (fingerprint e3b0c44298fc, 0 dirty paths at intake; ledger run opened on pfct/2026-12-10T12-11-01Z)
- note: an external DSPy spike process is running concurrently and will write dspy_spike/results/run.json at completion, outside the write roots; if the plans fingerprint trips on that file alone, re-baseline via bootstrap and record it here.
