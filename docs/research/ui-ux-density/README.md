# Information density and expert long-term use for PFCT

Audit trail for the research behind PFCT's guidance for Operate surfaces used by experts for hours. Protocol: `DEEP-RESEARCH.md` and `RESEARCH.md`. Research dates: 2026-12-11 onward. Part of the UI/UX capability series; sibling folders: `ui-ux/`, `ui-ux-viz/`, `ui-ux-forms/`.

## Market definition

**Question.** What must PFCT's design brief say about information density and expert long-term use so a run produces operational surfaces that experts can work in for hours without fatigue, error or resentment, rather than the airy marketing layout applied to a tool?

**Hidden assumptions.**

- PFCT products include Operate surfaces: dashboards, queues, tables, admin tools, consoles, used daily by people whose job depends on them.
- The dominant failure of generated operational tools is not ugliness but misfit: too much whitespace, too few rows visible, too much chrome, too slow, and a layout designed for a first glance rather than a whole shift.
- Experts and novices want different things from the same screen; one layout cannot serve both without modes or progression.

**Framings considered.**

1. *Density spectrum:* from airy to dense, where on it a given surface belongs, and what changes at each step (row height, font size, chrome, information per screen).
2. *Evidence on fatigue and error:* what research on screen work, information density, visual clutter, and long-term use says about productivity, error and fatigue, and where the popular claims (20/20/20, information overload) hold or fail.
3. *Expert workflows:* what expert long-term use demands beyond density: speed, keyboard, muscle memory, state persistence, scan patterns, glanceability, recovery from mistakes, and the difference between first-use and routine use.

**Chosen:** 2, then 3, then 1. The evidence decides what density costs and buys; the expert-workflow framing decides what else the surface must carry; the density spectrum then places each surface. Framing 1 alone was rejected because a spectrum without the evidence is a style preference.

## Sub-questions

| # | Sub-question | What it settles | Depends on |
|---|---|---|---|
| Q1 | What does research on information density, visual clutter and screen work say about productivity, error and fatigue, and which popular claims hold (information overload, clutter effects, whitespace and reading, 20/20/20 rule)? | The evidence on density | none |
| Q2 | What does research and expert practice say about expert long-term use: scan patterns, glanceability, muscle memory, keyboard and speed, state persistence, error recovery, and the difference between first-use and routine use of the same screen? | The expert-workflow requirements | none |
| Q3 | What must an operational surface do to serve both novices and experts (progressive disclosure, modes, density toggles, help that does not slow experts), and what do design systems and established practice say? | The dual-audience rules | Q1, Q2 |
| Q4 | What is the state of the art in building dense operational surfaces in code (tables, virtualisation, row height and target size together, keyboard navigation, sticky headers, column control, density as a token, performance budgets for long lists)? | The implementation practice | Q1 to Q3 |
| Q5 | How should density fit the domain and the job (a night-shift plant console vs an analyst's dashboard vs a rare admin form vs a reading surface), and what do the established guides and research on operational tools say about each? | The per-domain guidance | Q1 to Q4 |

Q6, synthesis: what PFCT should change, derived from Q1 to Q5.

## Method

Plan written before searching. Each sub-question gets its own researcher with its own context, given this README, `DEEP-RESEARCH.md`, `RESEARCH.md` and its question only.

**Prior corpus first.** `docs/research/ui-ux/` (2026-12-11) already archives the surface modes, Fitts, memory, and the executed floor; reuse any that bear on density by id after checking their sha256.

**Source classes per sub-question** (at least one independent of any vendor):

| Sub-question | Classes |
|---|---|
| Q1 | Peer-reviewed work on density, clutter and screen work; large-scale studies with method; established critiques of popular claims |
| Q2 | Peer-reviewed work on expert use, scan patterns and muscle memory; established practice documentation (air traffic, trading, emergency, industrial consoles); human-factors handbooks |
| Q3 | Design-system guidance on operational tools; peer-reviewed work on novice-expert interfaces; established texts |
| Q4 | Maintained library documentation (table and virtualisation libraries), browser capabilities, performance guidance with method |
| Q5 | Established guides and human-factors case studies of operational domains; peer-reviewed field studies |

**Inclusion.** Primary sources; research with stated method; standards; maintained open-source projects; human-factors handbooks and case studies. Published or substantially updated within ten years, except foundational work, which is labelled as such.

**Exclusion.** Listicles as evidence; vendor claims without method; AI-written pages; any single source used alone to support a decision.

**Archiving.** `RESEARCH.md` section 4: raw bytes, converted markdown and an extract with two or more located verbatim passages, a claim and a stop, under `docs/research/sources/`, with sha256. Each researcher writes its register rows to `docs/research/ui-ux-density/fragments/<q>-sources.yaml` and `<q>-findings.yaml`, merged afterwards.

## Search lanes

Lane 1, native web search (WebSearch), plus direct page fetch (Firecrawl scrape). Each researcher logs its queries verbatim in its note.

## Sources

10 new archived sources (raw bytes, converted markdown, located extracts, sha256 in `docs/research/sources.yaml` and `docs/research/sources/INDEX.md`, ids `src-uidensity-q1-*` to `src-uidensity-q4-*`), plus reuse after sha verification: `src-uiux-q2-cowan2001` (working-memory bound, via ui-ux) and the ui-ux surface-mode synthesis. One further source is cross-cited from the viz topic (`src-uiviz-q5-nng-dashboards`, F-DENSITY-Q5-01). Per-question register rows are in `fragments/`; findings `F-DENSITY-Q1-01` to `F-DENSITY-Q5-02` (15 claims) are in `docs/research/findings.yaml`.

PRISMA (this topic): identified 14 candidate URLs; screened out 3 at fetch (wrong-topic Wikipedia page, Material JS shell, MUI 404 slug); excluded 2 unfetchable primaries (Rosenholtz-class clutter studies, console/alarm primaries); included and archived 10.

| Question | Sources archived | Independent of vendor? |
|---|---|---|
| Q1 density evidence | src-uidensity-q1-aao-computers, src-uidensity-q1-nng-whitespace, src-uidensity-q1-nng-overload | yes (professional academy + NN/g) |
| Q2 expert use | src-uidensity-q2-nng-f-pattern, src-uidensity-q2-nng-testing-experts | yes (NN/g) |
| Q3 dual audience | src-uidensity-q3-nng-progressive-disclosure, src-uidensity-q3-nng-novice-expert | yes (NN/g) |
| Q4 building | src-uidensity-q4-nng-data-tables, src-uidensity-q4-carbon-data-table, src-uidensity-q4-tanstack-virtual | yes (NN/g studies; systems docs normative) |
| Q5 domains | cross-cited src-uiviz-q5-nng-dashboards + this topic's Q1-Q4 | yes |

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| No 20-20-20 numbers and no raw whitespace volumes in the brief; grouping/proximity and break guidance specified qualitatively | F-DENSITY-Q1-02, F-DENSITY-Q1-03 | Repeating popular eye rules as sourced fact | An AAO-class primary states the numbers with evidence |
| Operate stability: layout/order persistence, persisted filters/sorts/columns, layered-scanning headings | F-DENSITY-Q2-01, F-DENSITY-Q2-02 | Accommodating F-pattern layouts; first-use-only evaluation | Expert longitudinal studies contradict |
| Dual audience by disclosure + density tokens as persisted user state; novice-first only for transient surfaces | F-DENSITY-Q3-01, F-DENSITY-Q3-02 | Expert-maximal default; separate products | Disclosure experiments on operate-class tools |
| Real tables for compare/edit; adjacent related columns; density token scale (40px-class default) with independent 24px target checks; virtualize long lists | F-DENSITY-Q4-01 to Q4-04 | Card grids; density by ad-hoc spacing | Table/virtualization measurements at scale |
| Per-domain density composed from mode × captivity × consequence; console figures labelled extrapolation | F-DENSITY-Q5-01, F-DENSITY-Q5-02 | Copied console folklore numbers | Domain primaries fetched (ISA/EEMUA-class) |

## Rejected options

- **20-20-20 as sourced advice:** the fetched AAO page does not contain the numbers (F-DENSITY-Q1-02).
- **F-pattern-shaped layouts:** the pattern is a failure signal to prevent, not a template (F-DENSITY-Q2-01).
- **Novice-first as universal law:** correct for transient public web, wrong frame for captive daily-use tools (F-DENSITY-Q3-01).

## Negative results

Not fetched after named attempts (2026-12-12): Rosenholtz-class visual-clutter primaries (PMC eutils searches returned off-topic records; Wikipedia lookalike was urban pollution, discarded); night-shift console / alarm-standard primaries (none located in the fetched corpus); Material data-tables (m3 404, m2 JS shell — dropped); MUI density slug (404 — dropped). DuckDuckGo anomaly-blocked after one query; Firecrawl cloud search requires sign-in (not used).

## Citation discharge

```
Requirement: the popular 20-20-20 rule (20 feet, 20 seconds, every 20 minutes) — checked against the fetched AAO page (src-uidensity-q1-aao-computers): the numbers do not appear; the page advises looking at a distance periodically.
Conditions: (1) claim attributed to AAO; (2) numbers specific (20/20/20).
Discharge: (1) is the folk attribution being tested; (2) fails on the fetched text.
Derivation: the brief carries no 20-20-20 numbers and flags the rule as unverified folklore in this corpus (F-DENSITY-Q1-02, unresolved).
Stop: other AAO pages or studies may state the rule; this discharge covers the fetched page only.
```

```
Requirement: related columns adjacent and identifiers human-readable so comparison operands are co-visible (src-uidensity-q4-nng-data-tables).
Conditions: (1) task is compare/edit records; (2) operands must be held or re-fixated otherwise.
Discharge: operational tables ask users to compare records (1); scattered columns force memory/fixation costs (2).
Derivation: brief mandates real tables with adjacent related columns and human-readable first-column IDs for compare/edit surfaces.
Stop: find-only tasks (lookup) are governed by the same article's find guidance, not by adjacency alone.
```

```
Requirement: row density tokens must still satisfy target-size minimums for interactive row elements (WCAG 2.2 sc 2.5.8, 24px AA, src-wcag22; Carbon xs row = 24px, src-uidensity-q4-carbon-data-table).
Conditions: (1) dense rows contain buttons/checkboxes; (2) conformance claimed at AA.
Discharge: dense operational tables contain row actions (1) and PFCT claims AA (2).
Derivation: density token and per-element target checks are separate executed checks; xs density does not exempt inline controls.
Stop: inline, spacing, and equivalent-target exceptions in WCAG 2.5.8 may apply case-by-case; the check flags, a human waives with reason.
```

## Depth review

| Axis | Q1 | Q2 | Q3 | Q4 | Q5 | Synthesis |
|---|---|---|---|---|---|---|
| Specificity | 2 | 2 | 2 | 3 | 2 | 2 |
| Independence | 2 | 2 | 2 | 2 | 2 | 2 |
| Corroboration | 1 | 2 | 2 | 2 | 2 | 2 |
| Contradiction | 3 | 3 | 3 | 2 | 3 | 2 |
| Completeness | 1 | 2 | 2 | 2 | 1 | 2 |
| Actionability | 2 | 3 | 3 | 3 | 2 | 3 |

**Weakest claim.** F-DENSITY-Q1-02 is an absence claim about one fetched page, and F-DENSITY-Q5-02 is an absence claim about the corpus — both honest, both narrow. The load-bearing density rules (Q4) rest on NN/g task studies plus design-system norms, not on measured throughput.

**What would change the conclusion.** A fetchable clutter/density throughput study (Rosenholtz-class) or console field evidence would let the brief price density instead of composing it.

**Not checked.** Clutter primaries (search returned off-topic); ISA/EEMUA alarm standards; keyboard-accelerator throughput measurements; disclosure experiments on operate-class tools.

**Fixed during research.** Wrong-topic Wikipedia fetch deleted; Material/MUI fetches dropped; the whitespace article re-scoped from forms to the general proximity principle with its context named.

## Independent review

`REVIEW.md` (2026-12-12): verdict "not sound as written", sound after repairs. The two load-bearing prompt rules — persisted density/layout stability and the power law of practice — had no fetched source and are now labelled author practice rules by analogy, unmeasured in this corpus, in the synthesis and both prompts; Carbon scale corrected to five sizes including 64px xl; F-pattern heading rule labelled extrapolation; safety-hidden rule labelled author norm; Cowan registered on F-DENSITY-Q4-01. The AAO 20-20-20 absence was independently re-verified. Residual: density-vs-throughput and console evidence remain open (F-DENSITY-Q1-02, F-DENSITY-Q5-02 unresolved).

## Status

Plan written 2026-12-11. Research executed, archived, and synthesised 2026-12-12: notes `q1-density.md` to `q5-domains.md`, `SYNTHESIS.md`, registers merged into `docs/research/sources.yaml`/`findings.yaml` with per-question fragments retained. Independent review: `REVIEW.md`.
