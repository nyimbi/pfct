# Research: DSPy spike

**Question:** what evidence governs the DSPy spike domain's claims in lane 24?

**Queries and sources:** Archived DSPy primary documentation and the GEPA comparison reused by id; attempt logs in dspy_spike/results are the local evidence.

## Sources

| Source | Archive | Use in this lane |
|---|---|---|
| src-dspy-miprov2 | `sources/src-dspy-miprov2.md` | joint instruction+demo optimization mechanics |
| src-dspy-gepa | `sources/src-dspy-gepa.md` | reflective evolution and Pareto selection |
| src-gepa-compare | `sources/src-gepa-compare.md` | optimizer comparison (reported, KC-05 unresolved) |
| src-harness-effect | `sources/src-harness-effect.md` | token-economics framing for rollout budgets |

## Decisions

Adopted: held-out adoption rule (compile only ships on measured wins over prose). Rejected: treating attempt-2 optimizer errors as model-quality evidence; both causes were setup defects (missing optional dependency, wrong feedback type), fixed before attempt 3.

## Rejected options

Rejected quoting published GEPA-vs-MIPROv2 percentages as PFCT expectations (KC-05): secondary numbers on other tasks do not transfer. Rejected pinning the spike to a hosted model for convenience: local-first is the design constraint the spike exists to test.

## Negative results

Searched the spike tree for tests: none outside .venv. Searched for a lockfile: absent. Searched attempt logs for a completed optimizer stage: none in attempt 2; attempt 3 in flight at writing.

## Search lanes

Corpus lane (archived DSPy docs) plus local endpoint calls recorded in run.json and run.log; no web search lanes used.

## Citation discharge

Requirement: a compiled prompt replaces prose only on held-out evidence (own platform: AGENTS.md compiled-prompt rule). Conditions: (1) baseline measured on held-out fixtures, (2) compiled variant measured on the same fixtures, (3) delta exceeds baseline variance. Discharge: (1) holds (severity .9375, review .85 held-out); (2) and (3) are pending attempt 3, so adoption is correctly blocked today. Stop: the rule says nothing about which optimizer wins in general.

## Depth review

Weakest claim: that attempt 3's fixes make optimizer completion likely; the adapter truncation class could still bite at proposal time. What would change it: attempt 3 completing either optimizer stage. Fixed after review: reported baselines and pending status separately instead of implying a comparison exists.
