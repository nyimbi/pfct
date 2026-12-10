# Research: gate engine

**Question:** what evidence governs the gate engine domain's claims in lane 20?

**Queries and sources:** Prior kit research topics prompting-agents-dspy, agentic-harness-skill-design, and unhobbling-harnesses were reused by id after sha verification; no new fetches were needed for this lane.

## Sources

| Source | Archive | Use in this lane |
|---|---|---|
| src-deepseek-harness-analysis | `sources/src-deepseek-harness-analysis.md` | staged tool pipeline and fail-closed guards (F20-1 context) |
| src-unhobbling | `sources/src-unhobbling.md` | verification-ritual costs and keep-list rationale |
| src-judge-bias | `sources/src-judge-bias.md` | reviewer bias mitigations in lane review design |

## Decisions

Adopted: destructive-pattern refusal as the recheck safety tier (already shipped, F-KIT-27) and treated allowlist execution as the remaining gap (F20-1). Rejected: removing the refusal as redundant with the permitted-command allowlist, because recheck executes ledger content where the allowlist is prose, not code.

## Rejected options

Rejected treating exit_output presence as sufficient evidence (F20-2): a structured token is cheap and removes a whole ambiguity class. Rejected splitting the checker in this lane: the monolith decision is F10-1's to make with its own evidence.

## Negative results

Searched for any existing allowlist-shape validation of verify_cmd in the checker: none exists beyond the destructive-pattern refusal. Searched for per-gate runtime budgets: none recorded.

## Search lanes

Corpus lane throughout: all sources were already archived under docs/research/sources from development-time research. No new search lane was needed; verification was by sha256 through the research gate.

## Citation discharge

Requirement: executed commands from artifact content must be refused when destructive (archived src-deepseek-harness-analysis, tool pipeline guards). Conditions: (1) command originates from ledger data, (2) execution is automatic in recheck, (3) refusal cannot be overridden downstream. Discharge: (1) holds for verify_cmd strings, (2) holds in check_recheck, (3) holds by construction of the refusal branch. Derivation: F20-1 stands as the residual allowlist gap. Stop: the source says nothing about PFCT's specific command shapes.

## Depth review

Weakest claim: that allowlist-shaped execution is feasible without breaking legitimate verify_cmds, which no prototype here tested. What would change it: a trial allowlist regex set run against every verify_cmd in this kit's fixtures. Fixed after review: the monolith finding was cross-referenced to lane 10 (F10-1) instead of duplicated.
