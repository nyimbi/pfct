# Outcome-driven jobs to be done: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Jobs to be done breaks a job into steps, scores how well each is served now, and aims effort at important steps served badly. The job here is J-2 from `00-users.yaml` as it meets the engine: an agent must produce gated, evidence-backed work without asking anyone mid-run.

## Process

I read the jobs and pains in `00-users.yaml`, then `cli.py`, `core.py` and `execution.py`. I split the gate part of the job into six steps and scored each from 1 (badly served) to 5 (well served). The scores are my judgment from reading code, not from watching users.

## Analysis

| Job step | Served today by | Score |
|---|---|---|
| Choose what to run | 26 subcommand names, help text lists them without guidance | 2 |
| Run the check | one command, stdlib plus PyYAML | 5 |
| Read the result | failures with `[ref]` prefixes, pass count | 4 |
| Decide what to do | message text only | 2 |
| Prove the fix | `exit=N` token, `quality_output` present | 2 |
| Consume it in a harness | `--json` object built by scraping the text | 3 |

The low steps are where the four credited rows sit. An agent that fails a gate has no command that says which gate is first and what to type next; `run_phases` computes a frontier and reports it as an advisory, which covers phases only. A failure message usually says what is wrong and not what edit clears it. For evidence, `_exit_token_ok` accepts any `exit=N`, so an item marked done with `exit=1: 2 failures` passes, and a test asserts that it should. For consumption, `main` captures printed lines, recovers failures by their two-space prefix and finds the pass count with a regular expression. The payload has stable keys but no published schema, and `schemas/` holds many shapes but none for this report.

## Options considered

I considered scoring internationalisation (the lane marks it unproven, but no job step here depends on it) and a richer report format as its own step. I also considered merging `next` with the per-failure hint; they stay apart because one orders gates and the other repairs a single check.

## Considerations

Scores without observation can favour what is easy to see in code. The exit value rule collides with `StructuredExitEvidenceTest`, which lists `exit=1: 2 failures` as a passing form, so tightening it is a contract change and existing ledgers may break.

## Outcomes

| Candidate | Verdict |
|---|---|
| Exit evidence parsed for a recorded exit code token on every done item | kept |
| Every failure prints a single next command or file edit that would clear it | kept |
| Published JSON Schema for the report plus a contract test pinning exit codes 0, 1 and 2 | kept |
| `next` subcommand prints the one unmet gate and the exact command to run | kept |

Each kept row raises one weak step: `next` for choosing and deciding, hints for deciding, the exit token for proving, the report schema for consumption. The strong steps (run, read) produced nothing, which is how the method is meant to behave.

## Discussion

The token row's first half already exists in `execution.py`; what remains is judging the value of N. This lens found that where trend and resource lenses did not.

**Not in the pool:** emit failures from the `Report` object directly into JSON with `ref` and message as separate fields, ending the scrape of printed text.

## Diagram

```mermaid
journey
  title Agent job with the gate engine, scored by judgment
  section Verify
    Choose the job step command: 2: Agent
    Run the gate: 5: Agent
    Read the failures: 4: Agent
  section Repair
    Decide the next edit: 2: Agent
    Prove the fix with exit evidence: 2: Agent
    Parse the JSON report: 3: Harness
```
