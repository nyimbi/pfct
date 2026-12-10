# Synthesis: repository dissection

## Executive synthesis

A PFCT run is only as correct as its partition of the repository, and partitions must be *derived and reconciled*, not assumed. The workable method combines three independent signals, explicit structure, route/data organization, and change history, into a four-level unit taxonomy (domain, module, component, subcomponent), records confidence per boundary where signals agree or disagree, and then makes Phase 3 lane assignment arithmetic from that map. Hotspots (size × churn) prioritize depth of attention; shared kernels are detected from dependency in-degree rather than asserted. Confidence is high that enumeration-plus-reconciliation beats first-segment heuristics, medium on hotspot transfer across stacks, and low on any claim that a one-shot partition stays correct without escalation sampling.

## Problem framing

The decision this research informs: how Phase 0 cuts a repository into reviewable parts and how Phase 3 converts that cut into lanes, so that later optimization and correction proceed per part with measurable before/after states. Rejected framings: "domain equals top-level directory" (fails on version prefixes, aliases, shared libraries, UI-only areas) and "one lane per file" (inverse failure: hundreds of trivia lanes, cross-cutting concerns orphaned). Scope boundary: dissection derives *accountability units*; it does not redesign the architecture, which is Phase 6's job using dissection evidence.

## Historical context and evolution

Software architecture recovery emerged when long-lived systems outlived their documentation: recovering the module view from source became a research field (clustering by dependency and context, iterated with human judgement). In parallel, empirical maintenance research found that change risk is concentrated, not uniform: a minority of files (large and frequently changed) attract a disproportionate share of future bug-fix touches, which CodeScene productized as hotspot analysis. The SIG maintainability programme (running since the 1990s, model updated 2024) benchmarked code properties across thousands of real systems. Diagrams followed the same path as code: from drawing tools to diagrams-as-code, where the text source is reviewed in version control and the rendered artifact is regenerated, never hand-edited.

## Theoretical underpinnings

Modularity theory: a good partition minimizes between-part coupling relative to within-part cohesion; dependency edges are the measurable proxy, and high in-degree modules are shared kernels by definition, whatever the directory says. Concentration: defect and change distributions over files are heavy-tailed, so sampling uniformly wastes review budget; churn×size hotspots are the efficient frontier of attention. Maintainability as priced properties: SIG's eight properties (volume, duplication, unit size/complexity, coupling/cohesion among them) treat maintainability as measurable source attributes benchmarked against comparable systems, with remediation priced as debt. Confidence itself is formalized here as signal agreement: two independent rungs agreeing (measured) is a different epistemic object than one rung (inferred), and the gate keeps them distinct.

Formally: per-domain coupling ρ = E_out / max(1, E_in) over Phase 0 dependency edges (lower is more decoupled, ρ ≥ 1 marks a domain others should rarely depend on); hotspot concentration CR5 = churn(top-5 files) / churn(domain), with CR5 ≥ 0.5 flagging concentrated change risk. Phase 3 scoring is an identity, risk_score = sensitivity + user_impact + mutation_weight + liveness_weight over the documented bands, so a scoring dispute is an arithmetic dispute about one band's measurement, resolvable by re-measuring that band rather than re-arguing the total.

## SOTA synthesis

Best practice converges on enumeration-first coverage: Lindela's run (the direct ancestor of this kit) enumerated route/page/plugin surfaces exhaustively, built the coverage ledger from Phase 0 counts, and assigned every enumerated unit to exactly one lane. Architecture recovery adds clustering signals where names lie. Hotspot analysis adds the time dimension static structure misses. Diagrams-as-code adds the documentation discipline: `.mmd` source committed, SVG rendered and committed beside it, regenerated atomically. The frontier practice PFCT adopts combines all four: ladder-derived domains, taxonomy enumeration, hotspot prioritization, dependency-graph evidence, and reconciled arithmetic enforced by gates.

## Contested and open questions

Whether clustering-based recovery outperforms naming-and-structure heuristics enough to justify its tooling on typical PFCT targets (unsettled; the ladder uses clustering signals only as corroboration); hotspot transfer beyond the studied JavaScript corpora; and SIG threshold calibration for stacks SIG benchmarks thinly cover. Evidence that would change the design: a PFCT run where measured-confidence domains repeatedly prove wrong at lane time, which escalation sampling is designed to surface.

## Implications for design

`DISSECTION.md` now specifies: the four-rung derivation ladder with alias-merge evidence rules; the unit taxonomy with exactly-one-component assignment and shared-kernel marking; hotspot commands and shallow-history honesty; Phase 3 bands (risk arithmetic, coverage thresholds, batching that never hides deep domains, deferred list); escalation sampling of the least-reviewed parts before lane numbers freeze; and improve-by-parts re-measurement. Anti-patterns are named in the protocol: first-segment domains, forced ownership of shared tables to make sums pretty, sensitivity scored from names against evidence, and settling the partition without sampling the deferred remainder.

## Gaps and next research

Primary architecture-recovery papers remain paywalled (see the audit note); the encyclopaedia summary caps those claims at reported. SIG star thresholds are proprietary and deliberately not imported. Next research trigger: first real PFCT run whose escalation sampling overturns a Phase 3 assignment, which will show whether confidence labels predict boundary correctness.
