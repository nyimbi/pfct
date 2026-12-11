# Synthesis: Information density and expert long-term use for PFCT

Research dates: 2026-12-11 to 2026-12-12. Audit trail: `README.md` and `q1-density.md` to `q5-domains.md` in this folder. Claims: `F-DENSITY-Q1-01` to `F-DENSITY-Q5-02` in `docs/research/findings.yaml`.

## Executive synthesis

Density is not a vibe; it is three separable costs — ocular (hours of close work strain eyes; breaks help, but the famous 20-20-20 numbers are absent from the fetched AAO page and must not be quoted as sourced fact), cognitive (grouping/proximity structure, not item count, governs parsing cost), and throughput (expert performance compounds only on stable layouts). The density spectrum therefore belongs in tokens: Carbon's five-size row scale (24/32/40/48/64px, 40px medium default, F-DENSITY-Q4-03), real tables with adjacent related columns for comparison work (F-DENSITY-Q4-01/02), virtualization for long lists (F-DENSITY-Q4-04). Persisting density/filter/sort choices per user is an author practice rule by analogy to layout stability — unmeasured in this corpus and not cited to Q4-01..04. Novice-first design is correct for transient public surfaces; its non-transfer to captive daily-use tools is an author extension scoped by captivity (F-DENSITY-Q3-01, supported extrapolation — the source supports daily-use/mission-critical exceptions, now Passage 3 of its extract). The honest gap: no fetched primary prices density against expert throughput, clutter, or night-shift consoles; those numbers are compositions of the evidenced parts and are labelled extrapolations (F-DENSITY-Q5-02, unresolved).

## Problem framing

Question: what must the brief say so Operate surfaces serve hours-long expert use without fatigue, error, or resentment, instead of marketing whitespace applied to a tool? Chosen framing: fatigue/error evidence first (what density costs), expert workflows second (what else the surface must carry), spectrum last (where each surface sits). Rejected spectrum-first: a spacing preference with no evidence is taste. Hidden assumptions: PFCT products include Operate surfaces used daily as livelihood tools; the dominant generated-tool failure is misfit (too airy, too few rows, too much chrome, too slow), not ugliness; one layout cannot serve novice and expert without modes. Decision served: `prompts/design.md` Operate-mode guidance and executed density/target checks.

## Historical context and evolution

| Date | Development | Why it mattered |
|---|---|---|
| 1990s | NN/g information-overload writing (edited vs unedited streams) | Overload framed as filtering failure, not reader failure |
| 2006 | NN/g F-pattern finding enters folklore | Scanning evidence becomes a design input — and a misquoted one |
| 2010s | Gestalt proximity and disclosure patterns codified in design systems; Carbon density tokens (24-48px) | Density becomes a token decision with named sizes |
| 2020s | NN/g revisits F-pattern: plural patterns, F as failure signal (source: identified 2006, recent research; no year asserted) | Accommodating the F is replaced by preventing it |
| 2026-12-12 | This topic: AAO (no 20-20-20 numbers on fetched page), NN/g tables/disclosure/experts, Carbon/TanStack archived | Folklore falsified against its supposed source; gaps named instead of filled |

Dead ends not re-proposed: 20-20-20 as sourced numbers; F-shaped layouts; novice-first as universal law. Forcing functions: WCAG target-size floors binding dense rows; design systems tokenizing density.

## Theoretical underpinnings

1. **Serial grouping cost** (Gestalt, via NN/g): perceived objects form by proximity, so parsing a dense screen costs by group, not by item. Whitespace is a grouping signal; unstructured density is what exhausts.
2. **Power law of practice** (author rule by analogy, unmeasured in this corpus — no fetched primary states the law; F-DENSITY-Q2-02's source contains no power law): T_n = T_1 · n^-alpha used qualitatively only. Layout instability is treated as resetting practice toward n=1, and first-use testing measures only T_1 (F-DENSITY-Q2-02).
3. **Working-memory adjacency** (bound ~4 chunks, ui-ux src-uiux-q2-cowan2001 reused): co-visible comparison operands cost O(1) held chunks (in practice zero: both operands stay on screen); scattered operands cost held chunks up to the ~4 bound or O(n) serial refixations per comparison. Worked instance: comparing columns 1 and 20 (NN/g's example) forces either 2 held chunks or repeated saccades per comparison — at queue-processing volumes this is the dominant per-record cost.
4. **Target-size floor**: WCAG 2.5.8 AA = 24x24 CSS px minimum. Carbon xs rows are exactly 24px, so the densest token sits on the floor — inline controls need independent checks (executed, not assumed).
5. **Ocular fatigue** (qualitative, AAO): sustained close accommodation produces symptoms; distance looks relieve. The 20-20-20 quantification is absent from the fetched source and is treated as folklore (F-DENSITY-Q1-02).

## SOTA synthesis

| Practice | Frontier | Common (generated default) | Delta |
|---|---|---|---|
| Density control | Token scale (24/32/40/48/64) with per-user persisted choices (author rule) | Fixed airy spacing, designer-chosen | Rows/screen and target compliance both decidable |
| Tables | Real tables, adjacent related columns, readable IDs | Card grids for record data | Comparison without memory storage (F-DENSITY-Q4-01) |
| Long lists | Virtualized windows with estimated scroll ranges | Render-all DOM lists | Nodes O(viewport) vs O(rows) |
| Audiences | Disclosure + density state serve novice and expert on one surface | One compromise layout | First-use cost vs routine cost traded explicitly |
| Stability | Layout/order/filter persistence as requirements | Redesign-per-release churn | Power-law compounding preserved |

Pattern: frontier density is *controlled variance* (tokens + user state + stability), while the generated default is uniform airiness that taxes experts on every record.

## Contested and open questions

- **Density vs expert throughput** (open): no fetched primary prices rows/screen against expert task time; guidance composes grouping + adjacency + practice-law evidence. Settling evidence: a Rosenholtz-class clutter/throughput study or table-density experiment.
- **20-20-20 efficacy** (unverified here): numbers absent from fetched AAO page; other AAO pages/studies may state them. Settling evidence: the primary stating numbers with method.
- **Console/night-shift specifics** (open): alarm standards and field studies not fetched; brief labels console figures as extrapolation (F-DENSITY-Q5-02).
- Negative knowledge: PMC clutter searches returned off-topic records; Material/MUI density docs unfetchable (404/JS shell); search engines anomaly/noise-blocked.

## Implications for design

For `prompts/design.md` Operate mode: density as token scale with a comfortable default and denser options, persisted per user (author rule by analogy, unmeasured; token scale itself F-DENSITY-Q4-03); real tables with adjacent related columns and human-readable IDs for compare/edit (F-DENSITY-Q4-01/02); virtualization beyond viewport-scale lists (F-DENSITY-Q4-04); layout/order/filter stability as requirements, layered-scanning headings (extrapolation from F-DENSITY-Q2-01 by analogy; Q2-02 does not cover headings); progressive disclosure with a defended budget, safety actions never hidden (author rule; no corpus primary); grouping by proximity instead of whitespace volume (F-DENSITY-Q1-03); no 20-20-20 numbers (F-DENSITY-Q1-02). Executed checks (`prompts/review.md`): 24px targets inside dense rows, density token present, persisted state present, table semantics real. Per-domain composition (mode × captivity × consequence) with console figures flagged as extrapolation (F-DENSITY-Q5-01/02). No new taxonomy keys.

## Gaps and next research

- Rosenholtz-class clutter/throughput primary; AAO primary stating break numbers with method.
- ISA/EEMUA-class alarm/console standards or field studies for high-stakes surfaces.
- Disclosure/density-toggle experiments on operate-class tools; virtualization scroll-performance measurements.
- Re-review trigger: any of the above fetched, WCAG target-size revision, or 12 months from 2026-12-12.
