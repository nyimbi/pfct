# The quality bar

The review answers "what is broken". This file answers "is it good". They are different questions with different evidence, and a platform can score zero on the first and still fail the second.

The bar, as given: state of the art, better than all competitors, stable, reliable, robust, ergonomic, beautiful.

Seven words, but only six are properties. **"Better than all" is a relation**, and a relation with no comparator is a slogan. This file turns it into a measurement, and refuses to let a lane assert it otherwise.

## Definitions and defaults

| Property | Operational question | Default threshold | Disqualifying failure |
|---|---|---|---|
| State of the art | Is the capability at the best published practice for its discipline? | maturity >= Medium-high against a T1 requirement | a named competitor ships it and the platform does not |
| Leading | Does the platform beat the best competitor on the declared axis? | platform value > every competitor value, margin > 0 | tie, loss, or no benchmark |
| Stable | Does behaviour hold over time without a deploy? | no unexplained change in 30 days | unexplained drift |
| Reliable | Does it meet its SLO under stated load? | p95 <= 300 ms, error budget <= 0.1% | budget exhausted |
| Robust | Does it fail safe? | timeout on every external call, 0 swallowed errors, idempotent mutations, defined degraded mode | a silent wrong answer, or corruption |
| Ergonomic | Can a new user complete each core job in few steps? | <= 3 interactions, complete keyboard path | more steps than the best competitor for the same job |
| Beautiful | Does the surface conform to its own system and state matrix? | 0 hardcoded colours, 0 off-scale spacing, AA contrast, 4 states per surface, reduced motion honoured | hardcoded values, missing states, contrast failure |

Defaults live in `config/quality.yaml` so a target can tighten them. Tightening is allowed; omitting a property is not.

The first row applies per capability, and only where the platform claims to lead. Hygiene and management capabilities are the exception: they are always in scope and always compared against the best selected competitor, never merely present. `CAPABILITY.md` lists the sixteen clusters. A domain table-stakes capability, meaning the ones a credible product in this category must have, targets parity, not state of the art: `CAPABILITY.md` sets which is which, and judging hazard ingest against the frontier produces ceremony instead of warnings.

## Findings, gaps, position, verdict

Three different objects, three different tests. Conflating them is how a review ends up calling a broken platform excellent.

| Object | Question | Machinery | Magnitude |
|---|---|---|---|
| Finding | Does this cause harm? | `findings.yaml`, four-axis severity | P0 to P3 |
| Gap | What capability is missing? | lane gap analysis, maturity bands | Absent to Mature |
| Position | Where does it sit against competitors? | `quality.yaml`, this file | leads, parity, behind, unproven |

The verdict is a function of all three. A platform with zero P0 findings and a `behind` position on its core capability is not good. A platform that leads on every axis but swallows errors is not good either. Neither statement is expressible if you only read the finding ledger.

## The ranking rule

A lane may write `leads`, or any synonym, only when all of the following hold:

1. `benchmarks.yaml` has a row for the capability.
2. The row names at least two competitors.
3. The row states a unit, a method, and a direction (`higher_is_better` or `lower_is_better`).
4. The platform's value is strictly better than every competitor's, in the row's direction.
5. The margin exceeds the measurement's stated noise.
6. The claim states its source's conditions and discharges them against this platform, per `RESEARCH.md` section 5. A citation to a label is not a citation.
7. Every competitor id in the row is a configured competitor: selected at intake or pinned in `config/quality.yaml`. A value against an unnamed or unconfigured competitor is not evidence about the market, and `pfct_check.py quality` rejects it.

Otherwise the position is `unproven`, and the prose says so. "Better than all competitive platforms" is a claim about a set; the set must be named, and the ordering must be measured. A claim without a row is not ambition, it is theatre, and lane 14 exists precisely because theatre is the failure mode this process was built to catch.

Two competitors is a floor, not a target. One competitor is a comparison, not a market.

## What each property costs to prove

| Property | Cheap evidence | Expensive evidence | Never admissible |
|---|---|---|---|
| State of the art | T1 standard plus grep for the idiom | a working reference implementation read line by line | "industry standard" with no source |
| Leading | benchmark row with unit and date | independent re-measurement | a competitor's marketing page |
| Stable | production timestamps across 30 days | change correlation against deploys | "it has been fine so far" |
| Reliable | SLO with an error budget | load test at stated concurrency | a single happy-path request |
| Robust | timeout audit, error-handling census | fault injection, killed dependency | "it usually works" |
| Ergonomic | task walkthrough with interaction count | moderated first-use test | a screenshot of the happy path |
| Beautiful | token census, contrast ratios, state matrix | rendered review at 3 viewports | one polished hero page |

Every row in the right-hand column is a phrase that has appeared in a real review and has never closed a gap.

## Code quality dimensions

The seven properties above judge the platform as a product. Code quality judges the units it is built from, and completeness there matters because a platform can pass product properties today while accumulating code that makes tomorrow's changes expensive and dangerous. The canonical list has fifteen dimensions. Its spine is ISO/IEC 25010:2023's nine product-quality characteristics (functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility, safety), specialised to code level with the SIG maintainability properties (volume, duplication, unit size and complexity, coupling) where ISO speaks at product level.

| # | Dimension | Question | Evidence | PFCT enforcement |
|---|---|---|---|---|
| 1 | Functional correctness | Does it do the stated thing on edge cases, not only the happy path? | Exact-value tests, invariants from the lane theory table, `verify_cmd` per finding | gate (plans Detail, execution tests) |
| 2 | Test adequacy | Do tests pin behaviour, cover new code, run deterministically, and never weaken? | Assertion delta per commit; repo coverage where defined, recorded in `quality_output` | gate (assertion weakening) + recorded coverage |
| 3 | Complexity and unit size | Are units small enough and branching simple enough to reason about? | Largest-file census (lane 10), complexity tool where the repo defines one | recorded (`quality_output`); review against the theory bound |
| 4 | Duplication | Is the same logic written once and reused? | Clone/duplication tooling where defined; Phase 6 dedup sets | recorded + dedup gate at platform level |
| 5 | Dead code and scaffold debris | Is everything present used, with no markers, commented blocks, or debug output? | Unused-code lint rules; diff marker scan | gate (slop markers, debug output in product files) |
| 6 | Coupling, cohesion, architecture conformance | Do new dependencies follow the declared interfaces and dependency direction? | Phase 0 dependency edges vs item `## Interfaces` | review (rationalization Correctness resolves symbols; dedup audit catches kernel abuse) |
| 7 | Security | Secrets absent, injection and authorisation patterns sound, dependencies declared? | Diff credential scan; sensitive-path second review; lane 15 posture | gate (diff secrets) + review |
| 8 | Reliability and failure semantics | Timeouts, no swallowed errors, idempotent retries, defined degraded mode, rollback exercised where claimed? | Lane 12 census; item failure behaviour; migration rollback in `## Migration and rollback` | review + recorded rollback evidence for migration items |
| 9 | Performance and resource economics | Hot paths within their theoretical bound, queries bounded, AI token budgets stated? | Theory conformance table; exit tests where the item budgets; token strategy in AI-native analysis | recorded; gate where the item asserts a budget |
| 10 | Readability and style conformance | Does it read like the surrounding code: naming, formatting, honest comments? | Repo lint/format in `quality_output` | recorded (gate fails absent `quality_output`) |
| 11 | Observability | Can the new path be diagnosed: logs, metrics, traces, audit events? | Lane 12/14 evidence; item Interfaces logging contract | review |
| 12 | API and interface ergonomics | Is the surface hard to misuse, consistent in errors and versioning? | Lane 11 contract ladder; item Interfaces verbatim | review (plans substance gate) |
| 13 | Accessibility and internationalization | Generated UI meets WCAG 2.2 AA and externalizes strings/locales? | UI/UX analysis; axe or equivalent where the repo defines it, recorded | recorded + lane 19 census |
| 14 | Documentation and traceability | Public surfaces documented, decisions linked to findings/capabilities? | Lane/plan traceability gates throughout | gate (plans, capability, lanes) |
| 15 | Portability and determinism | No undeclared environment, time, locale, or randomness assumptions; tests reproducible? | Suite reruns identical; baseline comparison at validation | recorded + recheck |

Enforcement is deliberately uneven and labelled as such: dimensions 1, 2 (weakening), 5 (markers/debug), 7 (diff secrets), and 14 are mechanical gates; 3, 4, 9, 10, 13 are recorded-evidence dimensions (the tool must exist in the repo or its absence is recorded as unproven, never as pass); 6, 8, 11, 12, 15 are review dimensions with named evidence sources. A dimension with no tool and no review evidence is `unproven` in the lane that owns it, following the same honesty rule as the seven properties. "All dimensions considered" is itself checked only by this table existing and being walked; a lane or item that silently skips a dimension has a discoverable gap a reviewer can name by number.

## Anti-theatre

<!-- docs-qa: ignore SLOP001 -->
These words are rejected unless the same line carries a benchmark id: world-class, best-in-class, world class, industry-leading, industry leading, cutting-edge, cutting edge, revolutionary, seamless, unrivaled, unrivalled, second to none.

The list is deliberately short and multi-word. Single words like "best" collide with ordinary prose and with the column heading "Best competitor", which trains reviewers to ignore the check.

## Artifacts this adds

Two files, both under `docs/pfct/`, both additions to the artifact tree, named here so nobody has to guess.

| Path | Produced | Contents |
|---|---|---|
| `config/quality.yaml` | operator, optional | thresholds, `competitor_count`, and any competitor pins. Absent means defaults. |
| `docs/pfct/intake.yaml` | agent, intake | the discovered and scored competitor set, with sources. This is the competitor list unless the operator pins one. |
| `docs/pfct/benchmarks.yaml` | agent, Phases 3 and 7 | measurement rows: capability, axis, unit, method, direction, platform value, competitor values |
| `docs/pfct/quality.yaml` | agent, Phases 3 and 7 | per-capability position, verdict, benchmark id, finding link |

The domain lane template carries a `## Quality bar` section with one row per property. That section is required by `pfct_check.py quality`, not by the `lanes` check, so the two gates stay separable: `lanes` asks whether the document conforms, `quality` asks whether the claim is earned.

## Defaults a reasonable target will change

- `reliability.p95_ms` is 300 for an interactive product and wrong for a batch pipeline. Set it to whatever the product promises, then hold the platform to that.
- `ergonomics.max_interactions_per_core_job` of 3 is aggressive. It is meant to be. A job that takes 9 interactions has 6 to justify.
- `beauty.required_states` of 4 is the floor: loading, empty, error, success. A list view also needs "too many" and "partial".
- `leading` has no default competitor list, because naming a competitor is a research judgement, not a technical one. The set comes from intake (`INTAKE.md` Step 5), scored and ranked. When intake finds none, the set is empty, every position is `unproven`, and the gate still passes. The platform is allowed to make no claim; it is not allowed to make an unearned one.
