# Synthesis: UI and UX capability for PFCT

Sources: the five researcher notes in this folder (`q1-skills.md` to `q5-delight.md`), 119 archived sources (`src-uiux-q1-*` to `src-uiux-q5-*`, plus reused [src-wcag22](https://www.w3.org/TR/WCAG22/), [src-nng-heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [src-judge-bias](https://arxiv.org/html/2410.21819v1)), and 99 findings (`F-UIUX-Q1-01 [[src-uiux-q1-openskilleval](https://arxiv.org/html/2605.23657v2), [src-uiux-q1-tessl-uiuxpromax](https://tessl.io/registry/skills/github/nextlevelbuilder/ui-ux-pro-max-skill/ui-ux-pro-max), [src-uiux-q1-frontend-design-upstream](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md), [src-uiux-q1-uiuxpromax-skill](https://raw.githubusercontent.com/nextlevelbuilder/ui-ux-pro-max-skill/main/.claude/skills/ui-ux-pro-max/SKILL.md)]` to `F-UIUX-Q5-21 [[src-uiux-q5-mittal-2023](https://link.springer.com/article/10.1007/s11002-023-09671-w)]`) in `docs/research/findings.yaml`. Research date 2026-12-11.

## Executive synthesis

PFCT's interface quality rests on model judgement, and the evidence says that judgement is good at some things and at chance on others. Models judging static screens agree with people about 64 to 78% of the time on aesthetics and appeal, but at chance (47 to 51%) on ease of use, and at chance on which variant won a real A/B test once image order is controlled (F-UIUX-Q3-01 [[src-uiux-q3-mllm-ui-judge](https://arxiv.org/html/2510.08783v1), [src-uiux-q3-uiclip](https://arxiv.org/html/2404.12500v1)], Q3-03). Beauty also misleads people: before use it predicts judged usability at r = 0.59, and after use poor usability drags beauty down while beauty does not lift usability (Q2-02, Q2-03). So PFCT must measure use by doing tasks, judge look under a strict pairwise protocol, and run every fact (accessibility, contrast, keyboard, performance, states, tokens) as an executed check.

Beauty still earns its place. A preregistered 2026 meta-analysis puts its effect on task performance at g = 0.29 across 18,794 participants (Q2-01), and Material 3 Expressive cut task time by 20% by giving each screen one or two dominant actions (Q2-08). It lost where it added colour or broke familiar patterns, and a strong minority preferred calmer designs (Q2-07, Q5-06).

No published agent skill has evaluated its own verdicts against people or outcomes (Q1-01). The skills are useful as craft knowledge and floors, and several of their rules are wrong: 44 px as WCAG AA, the three-click rule, the 400 ms Doherty threshold, APCA in place of WCAG 2 (Q1-04 to Q1-06). Delight is real but comes last: the worst moment and the end of a job shape memory most (Q5-01), surface delight does not rescue weak function (Q5-06), and in AI features explanations raise acceptance whether the AI is right or wrong (Q5-12).

## Problem framing

The question was what PFCT's prompts and checks must contain so a run reliably produces interfaces that are usable, beautiful, delightful, curated and nuanced. Three framings were weighed (README): skill teardown, evidence first, evaluation first. Evaluation first was chosen because PFCT's definition of done is a reviewer verdict; if the verdict is unreliable, every downstream improvement is unverified. The answer therefore has three layers: what is a fact and must be executed; what is taste and must be judged, and how to judge it reliably; and what is design knowledge the builder needs before either.

## Historical context and evolution

Usability engineering (1980s to 1990s) gave response-time limits (Miller 1968, Card et al.), Fitts' law for pointing, Nielsen's heuristics and ISO 9241-11's effectiveness, efficiency and satisfaction. Around 2000 the aesthetic-usability effect (Kurosu and Kashimura, Tractinsky) suggested beauty makes things seem easier; later work (Tuch et al. 2012) showed the arrow mostly points the other way after use. First-impression studies (Lindgaard 2006, Tuch 2012, Reinecke 2014) found judgements form in 17 to 50 ms and favour low complexity and genre conventions. Accessibility moved from guidelines to law (WCAG 2.0 in 2008, 2.2 in 2023, ISO/IEC 40500:2025); WCAG 3 is a Working Draft (2026-09-10) that does not replace 2.2. Design systems moved from style guides to tokens (DTCG format stable 2025.10). From 2024, models began generating interfaces and judging them, and benchmarks (MLLM as UI Judge, WiserUI-Bench, UICrit, FigmaEval, AUV-Bench, DesignPref) began measuring how far their judgement can be trusted. Agent design skills (frontend-design, impeccable, ui-ux-pro-max, Vercel guidelines) appeared in 2025 and 2026, untested against people.

## Theoretical underpinnings

**Pointing.** Fitts: T = a + b log2(D/W + 1). A 24 px target 600 px from the pointer has index log2(26) ≈ 4.7 bits; doubling it to 48 px drops that to log2(13.5) ≈ 3.8 bits, about 0.9 bits less, roughly 90 to 140 ms at b = 100 to 150 ms per bit. Frequent actions get size and proximity. Hick's law, T = b log2(n + 1), describes choice time among equally likely options and does not justify a fixed cap on option counts in real menus (Q2-12, Q1-07).

**Memory and time.** Short-term memory holds about 3 to 5 chunks (Cowan 2001), so a flow must not make users carry more than about three items between steps. Feedback within 0.1 s feels instant, within 1 s keeps flow, and beyond 10 s needs progress and cancel.

**Judgement as a noisy classifier.** A judge that picks the second-shown image with probability p regardless of content has accuracy bounded near chance on close pairs. Judging both orders and accepting only agreement converts position bias into ties: with independent order errors e, Pr[false verdict] ≤ e², at the cost of more `even` results. Several judges from different families reduce shared bias further; self-preference within a model family is a correlated error that averaging does not remove (Q3-19). A verdict is only informative when the true gap exceeds the judges' disagreement; DesignPref shows designers themselves agree at Krippendorff's α ≈ 0.25 on close pairs (Q3-20), which bounds what any judge can achieve there.

**Memory of experience.** Retrospective ratings weight the peak and the end about as much as the mean of all moments, while duration barely counts (r = 0.581, 174 effect sizes, Q5-01). Design effort is better spent on the hardest step and the ending of a job than spread evenly.

**Floor versus ceiling.** Automated accessibility tools catch issues under only 16 of 50 WCAG 2.1 AA criteria, and focus order, visible focus and reading order are found by hand (Q4). Executed checks bound the floor; they say nothing about the ceiling, so passing them is necessary, never sufficient.

## SOTA synthesis

**Executed facts (Q4).** In a controlled browser on every route and declared state, light and dark: axe-core with no serious or critical violations; contrast 4.5:1 text and 3:1 large and non-text; a scripted keyboard walk (all reachable, no trap, visible focus); targets at least 24 by 24 CSS px; no horizontal overflow at 320 px; no non-essential motion under reduced motion; lab LCP ≤ 2.5 s and CLS ≤ 0.1 with Total Blocking Time as the lab stand-in for INP and scripted INP ≤ 200 ms where interactions are scripted; no hard-coded design values outside tokens; every data-bound view rendering empty, loading, error, partial and offline; pinned visual regression baselines; fallbacks for features not yet widely supported.

**Measured use (Q3, Q2).** Do each job in ours and the benchmark: steps, decisions, errors, recoveries, dead ends and time, with named failure points per step and the whole journey in context. Agents finishing a job is necessary but not proof a person can: agents report about 0.6 failure points per run against 7.5 per human (Q3-09).

**Judged look (Q3).** Pairwise and blind, both orders, at least two judges from different families that did not build the product, an anchored rubric per screen before the overall call, full pages in several states, and `even` unless there is a clear gap. FigmaEval's anchored rubric raised agreement with designers from 65.6% to 76.6% (Q3-05). Calibrate with the owner's own past rulings as references.

**Design knowledge (Q1, Q2, Q5).** Surface modes decide which rules apply (impeccable: Persuade, Operate, Read, Experience). One or two dominant actions per screen; genre conventions kept, novelty in styling not structure; lower complexity on first-contact screens. Three-tier tokens in DTCG format, designed dark mode, headless accessible components (React Aria first), spring motion from tokens with a designed reduced variant. Deep before surface delight; design the peak and the end of each job; curate where overload evidence applies (novices, many attributes, uncertain preferences) rather than by a fixed count; defaults with an owner and one-step reversal; user-controlled personalisation over self-rearranging layouts; plain language and errors that say what happened, why and what to do. For AI features: disclosure, stated limits, inline edit, undo, retry, calibrated confidence only, specific progress while generating, a non-AI fallback, and never satisfaction or thumbs-up alone as evidence of quality (Q5-16).

## Contested and open questions

- **Size of the aesthetic effect.** g = 0.29 (2026) against 0.12 (2019), with high heterogeneity; direction is settled, size is not.
- **Material 3 Expressive.** One study, by the design system's owner, first exposure only; an independent critic accepts it with a colour caveat. Google's "four times faster" claim has no published method.
- **Accessibility automation coverage.** Deque reports 57% of issues caught automatically; GDS (2017) found 29% of seeded barriers missed by all tools. They count different things.
- **Peak-end in software.** Strong in general; Cockburn et al. 2017, the key interactive test, could not be fetched, and earlier interactive tests were inconclusive.
- **Model judges on 2026 models.** The ease-of-use and A/B negatives rest on 2024 models; AUV-Bench shows 2026 models better on aesthetics. No study covers a model judging work built by its own family, which is PFCT's case.
- **Rules against "AI-looking" design** change between model generations (Q1-03): Anthropic's 2025 skill recommended a staggered reveal its 2026 version lists as a generated tell.
- **Spring motion** has no independent evidence of superiority over eased durations.
- **Latency and perceived quality in AI replies.** One study found 2 s replies rated less thoughtful than 9 or 20 s.

## Implications for design

1. **Reviewer (`prompts/review.md`).** Use is measured by doing jobs in both products, with steps, errors, recoveries, failure points and time, never judged from screenshots. Look keeps the blind pairwise comparison under the protocol above. Delight becomes named moments confirmed by use. Landing pages are judged on checkable items, never predicted conversion. Design intent claimed in `catalog.md` or `aim.md` is verified in the product.
2. **Design brief (`prompts/design.md`).** Rewritten from evidence: surface mode first; people and moment; studied references; a direction with a written token, type, colour, space and motion plan critiqued for genericness before code; dominant actions, conventions and complexity; states and the peak and end of each job; content and voice; AI-native patterns where relevant; a calmer variant where the audience is broad; verification on the render.
3. **Executed floor (`prompt.md` step 3).** The Q4 checks become a standard set of invariants for any product with a screen, run in light and dark on every route and state.
4. **Skills.** Use ai-design-check as a floor and impeccable as a second critic when present, with the detector kept apart from judgement until both finish; never treat any skill's verdict as the definition of good; do not use ui-ux-pro-max as an art director; correct the wrong rules (24 px AA, no three-click rule, no 400 ms threshold, WCAG 2 contrast).
5. **Reporting.** Any usability score names its instrument and benchmark (SUS 68 average, 80.8 for A; SEQ about 5.5); simulated scores are labelled simulated and never compared with human norms.

## Gaps and next research

- Rerun the ease-of-use and A/B judgement tests on 2026 models, including same-family judging; PFCT could do this itself on its own runs against owner rulings.
- Archive Cockburn et al. 2017 and test peak-end on software tasks.
- Find controlled evidence on error-message wording and on plain language for expert users.
- Independent replication of Material 3 Expressive, and long-term rather than first-exposure effects.
- Native test tooling (XCUITest, Espresso, Accessibility Scanner) for products that are not web.
- Recall of visual-diff tools, and offline-state design guidance.
- A human-rated study of agent design skills' effect, which none has.
