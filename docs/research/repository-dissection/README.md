# Repository dissection: domains, components, subsystems

**Question:** how should a repository be cut into reviewable parts (domains, components, subsystems) so that analysis, optimization, and correction can proceed per part, with the partition itself verifiable?

**Queries run (2026-12-10):** "software architecture recovery modularization clustering codebase domains decomposition"; "code churn hotspots change risk complexity maintenance research CodeScene"; "software maintainability index SIG model maintainability metrics thresholds"; "mermaid diagram as code architecture documentation rendering SVG CI best practice".

## Findings

**Architecture recovery is systematic, not impressionistic.** The literature's module-view recovery clusters components by dependency structure and contextual information, iteratively, and treats the algorithm's output as a hypothesis to refine, not ground truth. PFCT adaptation (`DISSECTION.md`): a four-rung derivation ladder (explicit modules, normalized route grouping, data ownership, UI reconciliation) where agreement between independent rungs is recorded as confidence, and disagreement is a named boundary doubt rather than smoothed over.

**Risk concentrates where size and churn coincide.** Hotspot research (CodeScene's model, corroborated by independent holdout studies): files that are both large/complex and frequently changed attract a disproportionate share of later bug-fix touches. Dissection therefore records per-domain hotspots (90-day git churn intersected with file size) as first-class inventory, and Phase 3 sampling escalates by churn. Shallow history is recorded as a limitation, never back-filled with invented churn.

**Maintainability is measurable in eight largely independent properties.** The SIG maintainability model (2024 update; SQRBOK summary) rates volume, duplication, unit size, unit complexity, coupling/cohesion and related properties against benchmarks of real systems, and prices remediation. PFCT's scorecard uses the signals a run can actually measure (volume, duplication sets, largest units, hotspot concentration, dependency degree, test adjacency, dead components) and puts the worst rows into the programme backlog with owners.

**Diagrams are code.** Diagrams-as-code practice (mermaid source committed, SVG rendered as a build artifact, regenerated atomically with source changes) is why PFCT lanes carry mermaid source plus committed SVGs under `docs/pfct/diagrams/`, with the gate checking both exist. A stale SVG is a wrong diagram; the protocol treats regeneration as part of editing the source.

## Sources

All sources archived per `RESEARCH.md` section 4 under `docs/research/sources/` (raw bytes, converted markdown, located extract, sha256 in `sources.yaml`); fetched 2026-12-10. Claims ledger: `docs/research/findings.yaml`.

| Source | URL | Kind | Credibility | Archive (extract) | Supports |
|---|---|---|---|---|---|
| Software architecture recovery (encyclopaedia survey of the clustering literature) | en.wikipedia.org/wiki/Software_architecture_recovery | repo | 0.30 | `sources/src-arch-recovery-wiki.md` | module-view recovery, dependency clustering; primary ACM/IEEE papers were paywalled (403) at fetch and are cited only through this summary, capped at reported |
| Code Hotspots: Where Complexity and Churn Meet (2026) | kmaxat.com/blog/code-hotspots.html | press | 0.55 | `sources/src-hotspots-kmaxat.md` | holdout evidence that hotspots predict later bug-fix touches |
| SIG Maintainability Model 2024 update | softwareimprovementgroup.com/blog/maintainability-model-2024-update/ | vendor | 0.60 | `sources/src-sig-maintainability.md` | benchmarked maintainability model, updated 2024 |
| SQRBOK, Measuring maintainability | sqrbok.github.io/content/attributes/maintainability/measurement.html | oss | 0.60 | `sources/src-sqrbok-maintainability.md` | eight SIG properties explained independently |
| Rendering Mermaid diagrams to SVG (diagrams-as-code pipeline) | sempervent.github.io/tutorials/diagrams/mermaid-to-svg-workflow-pipeline/ | vendor_blog | 0.35 | `sources/src-mermaid-svg.md` | committed .mmd source plus rendered SVG artifact workflow |

## Limitations

Architecture-recovery claims rest on an encyclopaedia summary (credibility 0.30) because the primary ACM/IEEE papers were paywalled at fetch time; the method they support is also load-bearing in `DISSECTION.md`'s own consolidation rules, which are protocol, not findings. SIG threshold values are proprietary; PFCT's scorecard records raw signals rather than importing star ratings it cannot compute honestly.
