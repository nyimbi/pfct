# Q3: Serving novices and experts on one surface — disclosure, modes, density control

## Question and framing

What must an operational surface do to serve both novices and experts (progressive disclosure, modes, density toggles, help that does not slow experts), from design-system guidance and novice-expert research? Depends on Q1, Q2.

## Search lanes

- Direct fetch (2026-12-12): NN/g progressive disclosure; NN/g novice vs expert users.
- Prior corpus reuse: ui-ux surface modes and complexity findings (src-uiux synthesis; sha-verified).

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-DENSITY-Q3-01 | Novice-first optimization is correct for public websites (users rarely become true experts of one site) and does not transfer to captive daily-use tools | src-uidensity-q3-nng-novice-expert |
| F-DENSITY-Q3-02 | Progressive disclosure shows only the few most important options first and reveals the specialized set on request | src-uidensity-q3-nng-progressive-disclosure |

## Theory

The dual-audience problem is a two-point optimization: a surface with disclosure level d costs novices C_n(d) (rising with d) and experts C_e(d) (falling with d, until completeness saturates). Progressive disclosure moves the tradeoff from layout to interaction: default view sits near the novice optimum while expert capability remains one gesture away, converting a fixed compromise into a per-user choice. The print-dialog cautionary tale in the source (initial dialogs bloat over releases) is the failure mode: disclosure budgets must be defended at release time, or d drifts to expert-maximal by accretion. Density toggles (Q4, Carbon sizes) are the same move on the spatial axis: coarse/fine density as user state, not designer fiat. Boundary: disclosure fails when the hidden set contains safety-critical actions — operational surfaces must not hide destructive or alarm actions behind disclosure (see Q5).

## Contradictions

NN/g's novice-first conclusion (F-DENSITY-Q3-01) vs expert-surface needs (Q2): resolved by captivity — where users cannot leave and must become experts (internal tools, consoles), novice-only design taxes every hour after the first; where users are transient, expert density taxes every first visit. The brief decides by surface mode and captivity, per ui-ux.

## Gaps

No fetched experiment measures disclosure-vs-mode performance for operational tools; NN/g criteria are practice synthesis. Density-toggle usability specifically (discoverability of the toggle itself) not fetched.

## Quantities

None corpus-measured for Q3.

## Decisions

- Brief dual-audience rules: progressive disclosure for option sets (few first, specialized on request, budget defended); density and column visibility as persisted user state; help/docs reachable without leaving the task; safety-critical actions never disclosure-hidden. Evidence: F-DENSITY-Q3-01, F-DENSITY-Q3-02, Q2 stability rule.

## Rejected options

- Separate novice and expert products: rejected — maintenance duplication for a disclosure problem.
- Expert-maximal density as the Operate default: rejected — first-use and occasional-user costs (Q2 testing evidence) plus the bloat failure mode.

## Negative results

None new in Q3; the disclosure-bloat observation is the source's own negative example, retained as the monitoring rule.

## Depth review

Specificity 2; Independence 2; Corroboration 2; Contradiction 3 (novice-first scoped by captivity); Completeness 2; Actionability 3. Weakest claim: disclosure benefit magnitudes unmeasured for operational tools. What would change it: a disclosure experiment on an operate-class surface. Fixed during this pass: none.
