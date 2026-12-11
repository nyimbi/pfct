# Q1: published agent skills for UI and UX

Researcher note for sub-question Q1 of `README.md` in this folder. Research date 2026-12-11. Register rows: `fragments/q1-sources.yaml` (18 new sources, plus `src-wcag22` reused after sha256 check) and `fragments/q1-findings.yaml` (F-UIUX-Q1-01 to 14).

Local skill files are cited by path with kind `repo`, not archived. `B` below means `/Users/nyimbiodero/src/ml/skills/skill-bundle/skills`.

## Question and framing

**Question.** What do the best published agent skills and guideline sets for UI and UX do, and where are they wrong, thin or untested?

**Framing.** A skill is a prompt plus, sometimes, tools. It can contribute three things to PFCT: craft knowledge (rules and taste), procedure (how a run decides, builds and reviews), and executed checks. For each skill I asked what it covers, by what method, on what evidence, what is worth reusing, and what is wrong or missing. "Wrong" means contradicted by a standard, by research, or by the skill's own later version; "thin" means asserted without evidence; "untested" means no measurement of whether following the skill helps.

**Hidden assumption I tested.** That popular skills are good skills. GitHub stars (impeccable 125,363; ui-ux-pro-max 162,526) measure adoption, not effect. The only controlled evidence found (OpenSkillEval) says popular skills often do not beat a no-skill baseline.

**Scope.** Included: Anthropic frontend-design (current and 2025 versions, plus Anthropic's blog post), impeccable 4.7.0 (SKILL.md and 13 reference files read), ux-excellence, ai-design-check 0.7.0, ui-ux-pro-max (SKILL.md, issue tracker, Tessl evaluation), Vercel Web Interface Guidelines (AGENTS.md and web page), OneRedOak design-review agent, shadcn/ui skill. Screened and not archived: Figma MCP skills, Apple's SwiftUI agent skill and community SwiftUI skills, community Material 3 skills (see Rejected options).

## Search lanes

Lane 1 (native WebSearch) for discovery; direct fetch with `curl` and the GitHub API (`gh api`) for primary files, because Firecrawl search is blocked from this network. Conversions with trafilatura 2.0.0. All on 2026-12-11.

| # | Engine | Query (verbatim) | Hits | Used |
|---|---|---|---|---|
| 1 | WebSearch | `Claude Code design review agent workflow playwright skill OneRedOak` | 18 links | OneRedOak agent |
| 2 | WebSearch | `shadcn agent skill SKILL.md official` | 18 | shadcn docs page |
| 3 | WebSearch | `Figma agent skills MCP "SKILL.md" design system implement` | 18 | lead only |
| 4 | WebSearch | `comparison frontend-design skill impeccable ui-ux-pro-max evaluation benchmark` | 16 | claudeskills.info, Tessl |
| 5 | WebSearch | `Anthropic blog improving frontend design through skills distributional convergence` | 10 | Anthropic blog |
| 6 | WebSearch | `ui-ux-pro-max-skill github issue contradictory recommendations` | 18 | none direct; led to `gh` issue search |
| 7 | WebSearch | `Apple Xcode agent skill SwiftUI Human Interface Guidelines AGENTS.md OR Google Material 3 agent skill official` | 16 | lead only |
| 8 | WebSearch | `nngroup three-click rule myth study` | 10 | NN/g article |
| 9 | WebSearch | `controlled evaluation agent design skill effect on UI quality human raters 2026 frontend generation "skill"` | 10 | OpenSkillEval |
| 10 | WebSearch | `Material Design 3 official AI agent guidelines llms.txt Google design agent skill` | 19 | negative (no official skill) |
| 11 | WebSearch | `Joshua Porter "Testing the Three-Click Rule" UIE 2003` | 10 | Wikipedia (original not retrievable) |
| 12 | gh api | `gh issue list -R nextlevelbuilder/ui-ux-pro-max-skill --state all --limit 200` | 200 issues (cap) | #428, #446, #611, #613 |
| 13 | gh api | `repos/anthropics/skills/commits?path=skills/frontend-design/SKILL.md` | 4 commits | dated versions |
| 14 | gh api | `repos/pbakaus/impeccable/git/trees/main?recursive=1`, grep `eval|bench|reliab|agreement|human.?rat|calibrat` | 5,940 paths; 0 reliability hits | negative result |
| 15 | gh api | repo stats for six repositories (stars, last push) | 6 | Quantities |

Direct fetches: the ui-ux-pro-max SKILL.md, Vercel AGENTS.md and web page, frontend-design at `main` and at commit `00756142`, the NN/g response-times article, arXiv 2605.23657v2 HTML. One fetch failed as evidence: `articlesdev.uie.com/?p=17` returned a site shell without Porter's article, so it was deleted and Wikipedia used as the weaker corroboration.

PRISMA count: about 145 search links identified; 15 primary documents fetched; 2 discarded (Porter shell, OpenSkillEval abstract page superseded by full HTML); 18 archived; 8 skills or guideline sets in the matrix.

## Findings

Credibility per DEEP-RESEARCH stage 4. "Observed" means I read it in the file or measured it; "inferred" means a conclusion drawn from what was or was not found.

### What each skill is

| Skill | Covers | Method | Evidence cited | Strength worth reusing | Weakness |
|---|---|---|---|---|---|
| frontend-design (Anthropic, 71 lines) | visual direction, type, motion restraint, copy | taste prose; two-pass plan (4 to 6 hex tokens, type roles, ASCII wireframe), then review the plan for genericness before code | none; names Bringhurst | grounding in the subject; "would a similar prompt land here too?" self-test; the copy section (action names persist from button to toast) | trait list reversed within a year (F-03); floor is one unverified sentence; no states, no checks |
| impeccable 4.7.0 (95-line SKILL.md, about 61,500 words of references) | the whole lifecycle: shape, init, critique, audit, polish, harden, delight, native iOS and Android | commands, persistent PRODUCT.md and DESIGN.md, surface modes, executed detector and browser overlay, critique snapshots with trend | Nielsen heuristics, Cowan (2001), peak-end rule | judge isolated from detector (F-14); mode-scaled ambition; degraded-run banner; "verify by looking at the render"; browser surfaces (selection, caret, scrollbars) as craft | heuristic totals treated as measurements with no reliability data; "most real interfaces score 20 to 32 of 40" unevidenced; at most 4 visible options misapplies working memory to recognition (F-07) |
| ux-excellence (508 lines) | audit and remediation across tokens, state, motion, content, emotion, a11y, cross-platform | long checklist, output contract, P0 to P3, confidence field, state-union type mandate | named laws (Fitts, Hick, Doherty, Miller), WCAG 2.2, APCA, RAIL | state union with exhaustive rendering; cognitive walkthrough four questions; `deferred(research-required)` instead of faking telemetry | 44 px stated as AA (F-04); three-click rule (F-05); Doherty misattribution (F-06); confetti and mascots as default fixes (F-11); invented ROI estimates; Nielsen scale inverted against impeccable's (0 = no issue, 4 = catastrophic) |
| ai-design-check 0.7.0 | mechanical floor: 75 rules, 49 checked, 26 review | zero-dependency Node checker over source, exit codes, baseline, inline ignores, `narrow` 320 px render, `inventory` | WCAG criteria for a11y rules; 16 Dribbble and Behance shots for newer rules | severity times enforcement grading; baseline adoption; canary record; known false-positive surfaces documented | contrast is review-only; Dribbble popularity is not usability (its own RESEARCH.md says so); "we recognise words by shape" is a contested reading theory |
| ui-ux-pro-max | direction by retrieval: styles, palettes, fonts, 141 UX rules, 23 stacks, DTCG token export | Python search over CSVs, priority table, master plus page override files | none in SKILL.md | DTCG export; refuse-to-fabricate on empty search; RTL levels | self-contradicting output (#428), wrong surface (#613), regression report (#446), wrong WCAG numbers in sibling skills (#611) |
| Vercel Web Interface Guidelines | web implementation details: keyboard, forms, URL state, motion, content resilience, performance, theming | 108 MUST/SHOULD/NEVER lines (72 MUST); companion review skill | links to WAI-ARIA APG and APCA; no rationale | most precise, most mechanisable rule set found (paste not blocked, `transition: all` banned, URL reflects state, unsaved-change warning) | prefers APCA over WCAG 2 (F-08); no direction, critique or testing; web only |
| OneRedOak design-review | PR review on a live preview | seven phases with Playwright, three viewports, four-level triage | none | live environment first; console check; states and overflow stress | WCAG 2.1 not 2.2; mandated positive opening invites leniency; no scale, no reliability |
| shadcn/ui skill | component library usage | runs `shadcn info --json`, injects config, enforces composition rules | none | grounding the agent in the real component system | no design judgement at all |

### Cross-cutting findings

| ID | Claim | Sources (credibility) | Status |
|---|---|---|---|
| F-UIUX-Q1-01 | No skill reports an evaluation of its own judgements against humans, outcomes or repeat runs. impeccable's tests cover CLI plumbing and detector fixtures; ai-design-check's canary covers 14 planted violations. | openskilleval (0.8), tessl (0.8), impeccable tree search (measured) | inferred |
| F-UIUX-Q1-02 | Design skills raised judged visual-design scores in about half of web settings, at 3 to 5 times the tokens, and sometimes lowered completeness. | openskilleval (0.8) | observed in paper |
| F-UIUX-Q1-03 | frontend-design 2025 prescribed a staggered page-load reveal and scroll surprises; 2026 calls section entrances a generated-page tell. | two archived versions (0.7), Anthropic blog (0.5) | observed |
| F-UIUX-Q1-04 | 44x44 is WCAG 2.2 AAA; AA is 24x24. ux-excellence says 44 is AA. Vercel gets it right (24, 44 on mobile as a design choice). | src-wcag22 (0.9), vercel-agents (0.7) | observed |
| F-UIUX-Q1-05 | The three-click budget is unsupported. | nng-3click (0.7), wiki-3click (0.3); corroborated, 0.8 | observed |
| F-UIUX-Q1-06 | "Doherty threshold" tiers are Miller and Card response-time limits; NN/g says a percent-done bar can be overkill for 2 to 10 s waits. | nng-response-times (0.7, foundational 1993) | observed |
| F-UIUX-Q1-07 | Choice-count limits conflict: 4 (impeccable), 7 (ux-excellence), 5 for bottom nav (ui-ux-pro-max). NN/g calls fixed count limits myths that push designers between equally poor tradeoffs. | nng-3click (0.7) | unresolved |
| F-UIUX-Q1-08 | Preferring APCA over WCAG 2 lets an agent ship text that fails the conformance standard. | vercel-agents, vercel-guidelines, src-wcag22 | inferred |
| F-UIUX-Q1-09 | Retrieval-first design generation contradicts itself and mismatches surface type. | issues #428, #613, #446 (0.3 each), claudeskills-compare (0.4); max 0.4 + 0.1 = 0.5 | observed in issues |
| F-UIUX-Q1-10 | Only impeccable and ai-design-check execute floor checks. | local files; claudeskills-compare (0.4) | observed |
| F-UIUX-Q1-11 | Skills disagree on delight and motion (confetti and spring bounce versus no manufactured celebration and no bounce). | local files; frontend-design (0.7) | observed |
| F-UIUX-Q1-12 | No skill runs task-based usability testing with success, time or error measures. | oneredoak (0.3), openskilleval (0.8, which itself uses agent browsing to test function) | inferred |
| F-UIUX-Q1-13 | Skill-shipped numbers propagate unverified into user design systems (#611). | issue #611 (0.3), src-wcag22 (0.9) | observed |
| F-UIUX-Q1-14 | impeccable keeps the model's review and the detector apart until both finish, to avoid anchoring; nothing else separates judge from evidence. | local critique.md; claudeskills-compare (0.4) on the same architecture | observed |

## Capability matrix

Scores: 0 absent; 1 mentioned; 2 a procedure an agent can follow; 3 a procedure with an executed tool or evidence behind it. FD frontend-design, IMP impeccable, UXE ux-excellence, ADC ai-design-check, UUPM ui-ux-pro-max, VWIG Vercel guidelines, ORO OneRedOak design-review, SHAD shadcn skill.

| Capability | FD | IMP | UXE | ADC | UUPM | VWIG | ORO | SHAD |
|---|---|---|---|---|---|---|---|---|
| Direction setting | 2 | 3 | 0 | 0 | 2 | 0 | 0 | 0 |
| Critique | 1 | 3 | 2 | 0 | 1 | 1 | 2 | 0 |
| Heuristic evaluation | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| Accessibility | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 0 |
| Motion | 1 | 2 | 2 | 2 | 2 | 2 | 0 | 0 |
| Content design | 2 | 2 | 2 | 3 | 1 | 1 | 1 | 0 |
| Design tokens | 1 | 3 | 2 | 2 | 3 | 0 | 1 | 2 |
| State coverage | 0 | 2 | 2 | 1 | 1 | 2 | 2 | 0 |
| Executed floor checks | 0 | 3 | 1 | 3 | 0 | 0 | 2 | 1 |
| Responsive and performance | 1 | 2 | 2 | 3 | 2 | 2 | 2 | 0 |
| Localisation | 0 | 1 | 1 | 3 | 1 | 2 | 0 | 0 |
| Usability testing | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| Delight | 1 | 2 | 2 | 0 | 1 | 1 | 0 | 0 |
| Native platforms | 0 | 2 | 1 | 2 | 2 | 0 | 0 | 0 |
| Evidence per rule | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 |
| Evaluation reliability | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |

Row sources: local files for FD, IMP, UXE, ADC; archived SKILL.md, issues and Tessl for UUPM; archived AGENTS.md and page for VWIG; archived agent file for ORO; archived docs for SHAD. UUPM's 1 on reliability is the third-party Tessl score, not the skill's own.

Reading the matrix: impeccable plus ai-design-check plus Vercel's rules cover the most ground between them. The bottom three rows are where every column is weak, and those are the rows PFCT's definition of done depends on.

## Contradictions

Between skills:

| Topic | Side A | Side B |
|---|---|---|
| Choice count | impeccable: at most 4 visible options, 5 top-level nav items | ux-excellence: flag more than 7; ui-ux-pro-max: bottom nav at most 5 |
| Heuristic scale | impeccable: 4 = excellent | ux-excellence: 4 = catastrophic |
| Fluid type | impeccable operate.md: fixed rem, not fluid, for product UI | ux-excellence: `clamp()` fluid type, flags static sizes |
| Success feedback | ux-excellence: spring bounce, chime, confetti, mascot | impeccable delight.md: no manufactured celebration; ai-design-check: no bounce easing |
| List entrances | ux-excellence: staggered entry for lists | frontend-design 2026: fade-and-slide entrances read as AI-generated |
| Contrast model | Vercel: prefer APCA over WCAG 2 | ai-design-check, impeccable, OneRedOak: WCAG 4.5:1 |
| Review tone | OneRedOak: always open positive | impeccable: do not soften criticism |

Skills against research and standards:

| Skill claim | Evidence against | Source |
|---|---|---|
| 44 px target is WCAG 2.2 AA (ux-excellence) | 44 is AAA (2.5.5); AA is 24 (2.5.8) | src-wcag22 |
| Core task at most 3 clicks (ux-excellence) | no published support; Porter found no effect on drop-off or satisfaction | src-uiux-q1-nng-3click, src-uiux-q1-wiki-3click |
| Doherty threshold tiers (ux-excellence) | tiers are Miller 1968 and Card et al.; progress bar may be overkill under 10 s | src-uiux-q1-nng-response-times |
| Prefer APCA over WCAG 2 (Vercel) | WCAG 2.2 is the published conformance standard | src-wcag22 |
| At most 4 options because working memory holds 4 (impeccable) | visible options are recognition, not recall; fixed count limits are unsupported | src-uiux-q1-nng-3click (count limits); the Cowan citation itself is not archived here, left to Q2 |
| Staggered page-load reveal creates delight (Anthropic 2025) | the same publisher calls it a tell in 2026 | src-uiux-q1-frontend-design-2025, -upstream |
| Large text is 18 px (ui-ux-pro-max sibling skills, since fixed) | WCAG large text is 18 pt regular or 14 pt bold | src-uiux-q1-uupm-issue-611 |

## Gaps

What no skill does, in order of consequence for PFCT:

1. **Know how often its own verdict is right.** No skill measures agreement between runs, between model and human raters, or between verdict and task outcome. A critique score of 28/40 is a number with unknown variance. Measure: repeat the same critique N times and report the spread; compare against a small human-rated set. (Q3 owns the method.)
2. **Task-based usability testing.** No skill gives an agent user a task, a success criterion, a time and error log, and reports completion rate. Personas in impeccable are walkthroughs by the same model that built the screen. OpenSkillEval's evaluator already does agent browsing for function, which shows it is feasible.
3. **Regression against the incumbent.** Nothing compares before and after on a redesign before declaring it better; #446 is the predictable result. Measure: pairwise blind preference, old versus new, plus floor checks on both.
4. **Rule provenance.** No skill links each rule to a source and a stop. That is why wrong numbers (F-04, F-13) and myths (F-05) persist unnoticed.
5. **Conflict resolution between skills.** Running two of these together gives contradictory instructions (table above) with no rule for which wins. Impeccable's surface modes are the nearest thing and could be the arbiter.
6. **Aesthetic and delight outcomes.** Delight is prescribed as patterns (confetti, signature interaction) and never measured, for instance by blind preference against named benchmark products.
7. **Contrast as an executed check.** ai-design-check leaves it to review; impeccable's detector reads pixel contrast only when a rendered page is available (browser overlay or CDP), not in a source scan. A rendered contrast computation across states and themes is cheap and missing as a gate.

## Quantities

| Quantity | Value | Unit | Source | Date |
|---|---|---|---|---|
| anthropics/skills stars | 207,047 | stars | `gh api repos/anthropics/skills` (not archived, measurement) | 2026-12-11 |
| pbakaus/impeccable stars | 125,363 | stars | `gh api` | 2026-12-11 |
| nextlevelbuilder/ui-ux-pro-max-skill stars, forks | 162,526; 17,061 | count | `gh api` | 2026-12-11 |
| vercel-labs/web-interface-guidelines stars | 1,389 | stars | `gh api` | 2026-12-11 |
| OneRedOak/claude-code-workflows stars | 3,928 | stars | `gh api` | 2026-12-11 |
| enmerasoftware/ai-design-check stars | 296 | stars | `gh api` | 2026-12-11 |
| ai-design-check rules | 75 total, 49 checked, 26 review | rules | B/ai-design-check/RULES.md | 0.7.0 |
| ai-design-check empirical base | 16 | designs (12 Dribbble, 4 Behance) | B/ai-design-check/RESEARCH.md | 2026-10-31 |
| Vercel AGENTS.md rules | 108 (72 MUST, 30 SHOULD, 6 NEVER) | lines | src-uiux-q1-vercel-agents | 2026-12-11 |
| ui-ux-pro-max database | 141 UX rules, 194 palettes, 74 font pairings, 23 stacks | entries | src-uiux-q1-uiuxpromax-skill | 2026-12-11 |
| ui-ux-pro-max issues | at least 200 (list capped) | issues | `gh issue list` | 2026-12-11 |
| ui-ux-pro-max Tessl effect | 1.86x over baseline | ratio, 3 scenarios | src-uiux-q1-tessl-uiuxpromax | 2026-12-11 |
| OpenSkillEval scope | 600+ tasks, 30 skills, 8 web-design skills | count | src-uiux-q1-openskilleval | 2026-05 |
| Token cost of skills | 3 to 5 times no-skill | multiplier | src-uiux-q1-openskilleval | 2026-05 |
| frontend-design length | 1,516 | words | src-uiux-q1-frontend-design-upstream | 2026-09-03 |
| ux-excellence length | 4,130 | words | B/ux-excellence/SKILL.md | read 2026-12-11 |
| impeccable reference corpus | about 61,500 | words | B/impeccable/reference/*.md | 4.7.0 |
| Human-judged effect of any of these skills on usability | unknown | | no study found (queries 4, 9) | |
| Inter-run agreement of any skill's critique score | unknown | | no data published (query 14) | |

## Decisions

| Skill | Adopt | Adapt | Reject | Reverses if |
|---|---|---|---|---|
| frontend-design | subject grounding; written token and layout plan reviewed for genericness before code; copy rules (action names persist, errors give the fix) | the generated-design cluster list, as a dated list PFCT re-derives per model rather than permanent bans | treating trait bans as quality evidence | a blind preference study shows the bans improve ratings across model versions |
| impeccable | surface modes as the arbiter between conflicting rules; judge isolated from detector until both finish; degraded-run banner; persistent PRODUCT.md and DESIGN.md; verify on the render; browser surfaces as craft | Nielsen 0 to 4 scoring kept as vocabulary, but totals reported with run-to-run spread before any gate uses them | fixed option-count limit; the "20 to 32 is typical" calibration claim | repeat-run data shows heuristic totals stable to within one band |
| ux-excellence | state union with exhaustive rendering; cognitive walkthrough questions; marking missing research as deferred instead of guessing | content checks, minus Flesch for microcopy | three-click budget; 44 px as AA; Doherty attribution; confetti and mascot defaults; ROI estimates without data | none of the rejected items has supporting evidence today; a study would be needed for each |
| ai-design-check | as the floor gate, run on source; severity times enforcement grading; baseline adoption; `narrow` at 320 px | contrast promoted to an executed rendered check; Dribbble-derived rules relabelled as taste priors, not floor | running it on built bundles (its own documented false positives) | false-positive rate on PFCT targets above a few percent per rule |
| ui-ux-pro-max | refuse-to-fabricate rule; DTCG token export idea | retrieval as a candidate generator for direction, followed by a consistency check (style, palette, mode agree) and a mode filter | as art director; any number it ships without verification | its issue tracker stops showing self-contradiction after a consistency layer lands |
| Vercel guidelines | MUST rules as the implementation checklist for web, many to be mechanised | none | APCA in place of WCAG 2.2 AA; APCA only as an extra signal | WCAG 3 adopts APCA-like contrast as normative |
| OneRedOak | live environment first; three viewports; console and overflow stress | "problems over prescriptions" for review-only roles | mandated positive opening; WCAG 2.1 baseline | evidence that positive framing does not raise leniency in model reviewers |
| shadcn and Figma skills | project-context injection from the real component system (hand to Q4) | | | |

## Rejected options

- **Merging all skills into one PFCT super-prompt.** The contradictions table shows the merge would carry conflicting rules; OpenSkillEval shows more instruction can lower completeness and costs 3 to 5 times the tokens.
- **Ranking skills by stars or registry scores.** Stars measure adoption; Tessl's 1.86x is three automated scenarios.
- **Including Figma, Apple SwiftUI and Material 3 skills in the matrix.** Figma's skills translate Figma files to code and need a Figma file, which PFCT runs rarely have; Apple's Xcode 27 SwiftUI skill was found only through secondary sources, and the Material 3 skills found are community-made. None was archived, so none is scored.
- **Using the UX Planet hands-on tests.** Paywalled single-prompt reviews; leads only.

## Negative results

- No controlled human-rated study of any UI/UX skill's effect (queries 4 and 9). The best available is OpenSkillEval, VLM-judged.
- No reliability evaluation in impeccable's 5,940-path repository (query 14): tests found cover CLI storage and detector fixtures, not critique agreement.
- No official Google Material agent skill (query 10).
- No archivable copy of Porter's 2003 three-click study; Wikipedia and NN/g summaries used instead.
- No issue in the ui-ux-pro-max tracker reporting a measured improvement in user outcomes.

## Depth review

Scores before repair, then after.

| Axis | Before | After | Sentence |
|---|---|---|---|
| Specificity | 2 | 2 | Most claims carry rule ids, thresholds, counts and dates; the frequency of each skill's failures is still unmeasured. |
| Independence | 3 | 3 | W3C, NN/g and an arXiv study sell nothing into the list, and all three disagree with at least one skill. |
| Corroboration | 1 | 2 | The three-click claim rested on NN/g alone; Wikipedia added an independent kind, and the ui-ux-pro-max failure claim now rests on three issues plus a comparison. F-02 still has one source. |
| Contradiction | 3 | 3 | Seven skill claims contradicted by standards or research, and seven skill-to-skill conflicts, each cited. |
| Completeness | 2 | 2 | Sixteen capability rows cover PFCT's job (direction to evaluation reliability); native platform rows rest on local files, and three screened skill families are unscored. |
| Actionability | 2 | 2 | Each gap names a measurement (repeat-run spread, pairwise blind preference, task completion rate); none yet names a threshold, which belongs to Q3 and Q6. |

1. **Weakest claim.** F-UIUX-Q1-02, that design skills help in only about half of web settings. It rests on one preprint whose judge is a model validated by NLP researchers, not designers, and which did not test impeccable, frontend-design or ai-design-check.
2. **What would change the conclusion.** A human-rated or task-outcome study showing impeccable or frontend-design reliably improves interfaces would move "untested" to "tested" for that skill; published repeat-run agreement for impeccable's critique would lift its reliability score.
3. **Not checked.** ui-ux-pro-max's full `quick-reference.md` (141 rules) and its CSV data; impeccable's detector rule list; the full text of Apple's SwiftUI skill; ux-excellence's focus-indicator thickness claim against WCAG 2.4.13 (the archived WCAG conversion lost that criterion's text). Time, and the archive gap for the last one.
4. **Fixed after asking.** Added the Wikipedia corroboration for the three-click finding; narrowed F-04 to the target-size claim I could verify in the archive and dropped the unverified focus-appearance claim; replaced the OpenSkillEval abstract page with the full paper so the half-of-settings and token numbers are quoted from source; removed the failed Porter fetch rather than cite an empty page.
