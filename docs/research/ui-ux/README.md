# UI and UX capability for PFCT

Audit trail for the research behind PFCT's UI and UX analysis, recommendation and implementation. Protocol: `DEEP-RESEARCH.md` and `RESEARCH.md`. Research dates: 2026-12-11 onward.

## Market definition

**Question.** What must PFCT's prompts and checks contain so that a run reliably produces interfaces that are usable, beautiful, delightful, curated and nuanced, better than what today's best published agent skills produce?

**Hidden assumptions.**

- The agents doing the work are language models; no human designer or real user is in the loop during a run, except the owner.
- Most quality judgements in a run are made by models looking at screens or using the product, so their reliability bounds the whole capability.
- Products vary: operational tools, persuasive pages, reading surfaces, native apps. One recipe will not fit all.
- "Delightful" and "nuanced" are partly cultural and personal; evidence about them is thinner than evidence about usability.

**Framings considered.**

1. *Skill teardown:* collect the best published agent skills and guidelines and combine them. Fast, but skills encode their authors' opinions; combining opinions does not make them true.
2. *Evidence first:* what human-computer interaction research shows actually improves task success, speed, satisfaction and perceived beauty, and how it is measured.
3. *Evaluation first:* how an agent can know, reliably, whether an interface is excellent, since every other improvement depends on that judgement being right.

**Chosen:** 3, then 2, then 1. PFCT's definition of done rests on reviewer verdicts, so the reliability of AI judgement of interfaces is the load-bearing question. Evidence then decides which practices deserve a place, and the skill teardown supplies craft knowledge and a baseline to beat. Framing 1 alone was rejected because it cannot tell a good opinion from a popular one.

## Sub-questions

| # | Sub-question | What it settles | Depends on |
|---|---|---|---|
| Q1 | What do the best published agent skills and guideline sets for UI and UX do, and where are they wrong, thin or untested? | The baseline to beat; craft knowledge to reuse | none |
| Q2 | What does research show improves usability, aesthetics and their interaction (task success, time, errors, satisfaction, perceived beauty), and which standards define the floor? | Which practices are evidenced; the floor | none |
| Q3 | How reliable are models as judges and testers of interfaces (screenshot judgement, pairwise preference, simulated users, agent usability testing), and what protocols make them more reliable? | How PFCT's reviewers must work, and what they cannot be trusted with | none |
| Q4 | What is the state of the art in building interfaces well: design tokens, component architecture, accessibility in code, motion, performance, responsive and native platform practice, visual regression? | What the implementation and its executed checks require | Q2 |
| Q5 | What makes experiences delightful, curated and nuanced: emotional design, microinteractions, content design, peak moments, personalisation, and patterns for AI-native products? | How PFCT designs beyond usable | Q2, Q3 |

Q6, synthesis: what PFCT should change, derived from Q1 to Q5.

## Method

Plan written before searching. Each sub-question gets its own researcher with its own context, given this README, `DEEP-RESEARCH.md`, `RESEARCH.md` and its question only.

**Prior corpus first.** `docs/research/domain-depth-ux-innovation/` (2026-12-10) already archives WCAG 2.2, Nielsen's heuristics, a heuristic audit protocol, TRIZ and JTBD sources. Reuse them by id after checking their sha256; do not refetch.

**Source classes per sub-question** (at least one independent of any vendor):

| Sub-question | Classes |
|---|---|
| Q1 | The skills' own repositories and files (primary), independent reviews or comparisons, issue trackers showing their failures |
| Q2 | Peer-reviewed HCI papers (CHI, UIST, CSCW, TOCHI), standards (W3C WCAG, ISO 9241), research-led practitioners (Nielsen Norman Group, Baymard), design-system research (Google Material, Apple HIG) |
| Q3 | arXiv and conference papers on model judges and simulated users, benchmarks built from human ratings or A/B outcomes |
| Q4 | Standards and specifications (W3C Design Tokens, WAI-ARIA Authoring Practices, Core Web Vitals), maintained open-source libraries and their docs, browser vendor documentation |
| Q5 | Peer-reviewed research on emotion, aesthetics and engagement; established texts (Norman, Saffer) via reputable summaries; design-system guidance on motion and voice |

**Inclusion.** Primary sources; research with stated method and sample; standards; maintained open-source projects. Published or substantially updated within five years, except foundational work, which is labelled as such.

**Exclusion.** Listicles and SEO pages as evidence (leads only); vendor claims without method; AI-written pages; any single source used alone to support a decision.

**Archiving.** `RESEARCH.md` section 4: raw bytes, converted markdown and an extract with two or more located verbatim passages, a claim and a stop, under `docs/research/sources/`, with sha256. Each researcher writes its register rows to `docs/research/ui-ux/fragments/<q>-sources.yaml` and `<q>-findings.yaml`, merged afterwards, so parallel researchers do not overwrite each other.

## Search lanes

Lane 1, native web search (WebSearch), plus direct page fetch (Firecrawl scrape). Firecrawl's search endpoint refused requests from this network on 2026-12-11; its scrape endpoint works. Each researcher logs its queries verbatim in its note.

Each researcher's verbatim queries, engines, dates and hit counts are in the `## Search lanes` section of its note.

## Sources

119 sources, each with raw bytes, full markdown, a located extract and sha256, listed in `docs/research/sources.yaml` and `docs/research/sources/INDEX.md` under ids `src-uiux-q1-*` to `src-uiux-q5-*`. Reused after a sha256 match: `src-wcag22`, `src-nng-heuristics`, `src-judge-bias`. Local skills (frontend-design, impeccable, ux-excellence, ai-design-check) are cited by path in `q1-skills.md` as kind `repo`. Per-question tables with tier, credibility and `publisher_sells` are in each note and in `fragments/`. Findings: `F-UIUX-Q1-01` to `F-UIUX-Q5-21` in `docs/research/findings.yaml`.

## Decisions

| Decision | Evidence | Rejected alternative | Reverses if |
|---|---|---|---|
| The reviewer measures *use* by doing each job in ours and the benchmark (steps, errors, recoveries, failure points, time), never from screenshots | Q3-01, Q3-03, Q2-02 | Blind A/B screenshot verdicts on use (the current `review.md`) | Order-consistent screenshot judgement of ease of use beats chance on 2026 models in a replication |
| *Look* stays blind and pairwise, judged in both orders, by two or more judges from different families with an anchored rubric, `even` unless the gap is clear | Q3-04, Q3-05, Q3-19, Q3-20 | Single judge, single order; absolute scores against a fixed bar | Agreement on close pairs exceeds designers' own agreement |
| Accessibility, contrast, keyboard, target size, reflow, reduced motion, Core Web Vitals, tokens, states and visual regression are executed checks, in light and dark, on every route and declared state | Q4 D1 to D12, `src-wcag22` | Judging them from screenshots | None expected; thresholds track WCAG and Web Vitals revisions |
| The design brief is rebuilt on evidence: surface mode, dominant actions, conventions, complexity, peak and end, deep before surface delight, curation by moderator, content, AI-native patterns, calmer variant | Q2-01, Q2-08, Q5-01, Q5-06, Q5-03, Q5-12 | Keep the five-step taste brief | Evidence against the specific practice, per each note's table |
| Skills are inputs, not judges: ai-design-check as a floor, impeccable as a second critic with detector and judgement kept apart; the wrong rules are corrected in PFCT's own text | Q1-01 to Q1-07 | Adopt a skill wholesale; ui-ux-pro-max as art director | A skill publishes a human-rated evaluation of its verdicts |
| Usability scores name instrument and benchmark; simulated scores are labelled and never compared with human norms | Q2 decisions, Q3-09 | Reporting agent-run SUS as if human | Simulated scores shown to calibrate to human norms |

## Rejected options

- **A design database as the source of direction** (ui-ux-pro-max): its own issues show contradictory output (Q1). Retrieval may suggest candidates; the brief decides.
- **Fixed option-count caps** (4, 5 or 7 by skill): not supported; overload depends on moderators (Q2-12, Q5-03).
- **APCA as the contrast standard:** removed from the WCAG 3 draft in 2023; advisory only.
- **Banning "AI-looking" traits as quality evidence:** the lists flip between model generations (Q1-03). The brief asks for subject-grounded decisions instead.
- **Predicting conversion of landing pages by model judgement:** A/B winner prediction is at chance (Q3-03).

## Negative results

Not found or not fetchable, recorded in the notes: independent replication of Material 3 Expressive; Google's method for "four times faster"; Cockburn et al. 2017 on peak-end in software (blocked on every host); Porter's 2003 three-click study (empty shell); several primary papers behind paywalls (claims capped at `reported`); any causal evidence that delight raises retention; any human-rated study of agent design skills; independent evidence that spring motion beats eased durations; any study of a model judging interfaces built by its own family.

## Citation discharge

```
Requirement: 2024 MLLMs judging static UI pairs agree with humans at chance on ease of use (src-uiux-q3-mllm-ui-judge, Table 4: Claude 3.5 47.0%, GPT-4o 51.0%).
Conditions: (1) judgement from static screens; (2) the factor judged is perceived ease of use; (3) pairwise preference.
Discharge: PFCT's review.md step 2 asks the reviewer to judge "use" from "screenshots or recordings", pairwise: (1), (2), (3) hold for screenshots; recordings are not covered.
Derivation: use verdicts from screenshots carry no information beyond chance, so use must be measured by doing the job.
Stop: 2024 models, 30 interfaces, Western professional designs; 2026 models are better on aesthetics (Q3-15) and untested here on ease of use.
```

```
Requirement: in WCAG 2.2, the AA target size minimum is 24 by 24 CSS px (2.5.8); 44 by 44 is AAA (2.5.5) (src-wcag22).
Conditions: (1) web content; (2) conformance claimed at AA.
Discharge: PFCT products with a web screen claim AA: both hold.
Derivation: the executed check uses 24 px, and the prompts must not state 44 px as AA.
Stop: native platforms set their own minimums (44 pt Apple, 48 dp Android), which apply to native screens.
```

```
Requirement: retrospective judgements weight the peak and the end about as much as the mean of all moments (src-uiux-q5-alaybek-2022, r = 0.581, 174 effect sizes).
Conditions: (1) a bounded experience with distinguishable moments; (2) a later summary judgement.
Discharge: a PFCT job has a trigger and a done outcome (1); users later rate, return or recommend (2).
Derivation: the brief asks for each core job's hardest moment and its ending to be designed first.
Stop: pooled studies are mostly not software; the interactive test (Cockburn 2017) was not read.
```

## Depth review

Scores across the five notes after their own repairs, then for the synthesis as a whole.

| Axis | Q1 | Q2 | Q3 | Q4 | Q5 | Synthesis |
|---|---|---|---|---|---|---|
| Specificity | 2 | 3 | 3 | 3 | 3 | 3: thresholds, effect sizes and ids throughout |
| Independence | 3 | 2 | 2 | 2 | 3 | 2: Material 3 Expressive and parts of Q4 lean on vendors |
| Corroboration | 2 | 2 | 2 | 2 | 2 | 2: six Q3 findings and several Q5 findings rest on one source |
| Contradiction | 3 | 3 | 3 | 3 | 3 | 3: contested section names each dispute |
| Completeness | 2 | 2 | 2 | 2 | 2 | 2: native tooling and offline states thin |
| Actionability | 2 | 3 | 3 | 3 | 3 | 3: every decision names its prompt change and reversal |

**Weakest claim.** That 2026 models are still at chance judging ease of use from screens. It rests on 2024 models; AUV-Bench shows 2026 models improved on aesthetics. The decision survives either way, because doing the job measures use directly and costs little more.

**What would change the conclusion.** An order-controlled replication on 2026 models showing screenshot judgement of ease of use well above chance would let the reviewer use screenshots as a cheap first pass; it would not remove task measurement.

**Not checked.** Native mobile test tooling; visual-diff recall; same-family judging; peak-end on software tasks.

**Fixed during review.** Synthesis finding ids corrected after checking each against `findings.yaml` (eight were misattributed); a finding marked `contradicted` on one source re-marked `supported` (it is supported by its source; the contradiction was with a local skill); Q4's INP threshold qualified, since INP needs interactions: lab runs report Total Blocking Time and scripted INP.

## Independent review

`REVIEW.md` (2026-12-11): verdict "sound with repairs". Twenty-three spot-checked claims verified against the archived extracts and stored markdown, and every cited source id resolves to an archive. Five wording repairs were required and applied to `prompts/design.md` and `prompts/review.md`: overstatement of the peak-end effect, the model-generation boundary on the ease-of-use result, the provenance of the "quarter of stated rationales" figure, two heuristics stated as rules, and the first-impression timing. No decision changed.

**Missing questions, ranked by impact on PFCT's output:** data visualisation and charts (zero coverage in this research); forms and validation (the core of operational tools); information density and expert long-term use (the Operate mode has no evidence base); typography. Each is a candidate for a later topic folder, `docs/research/ui-ux-viz/`, `-forms/`, `-density/`.

## Status

Plan written, research done and synthesised 2026-12-11. Independent review: `REVIEW.md`, written and applied 2026-12-11.
