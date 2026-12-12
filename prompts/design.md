# Design brief

Use this when the product has a screen, before building any of it, and again whenever the reviewer says ours does not yet look or work better than its benchmark. The evidence behind each rule is in `$KIT/docs/research/ui-ux/SYNTHESIS.md`, extended for data displays by `$KIT/docs/research/ui-ux-viz/SYNTHESIS.md`, for forms by `$KIT/docs/research/ui-ux-forms/SYNTHESIS.md`, and for dense operational surfaces by `$KIT/docs/research/ui-ux-density/SYNTHESIS.md`, and for modern-web conformance by `$KIT/docs/research/modern-web/SYNTHESIS.md`.

## The bar

An interface a design lead would be proud to ship: one with a point of view, whose every detail looks decided, and which people get their work done in with less effort, doubt and error than in any alternative. Beauty is not decoration: attractive interfaces measurably improve task performance. But beauty is not evidence of usability either: people judge a beautiful screen easier before they use it, and poor usability drags beauty down after. So design both, and verify use by doing the work, never by looking at a picture.

## 1. Decide the surface mode

Each surface is mainly one of: **Operate** (a tool used for hours: density, speed, keyboard, calm), **Persuade** (a page that must earn a decision: argument, proof, one action), **Read** (long text or data: type, measure, hierarchy), **Experience** (something people choose for its own sake: expression, motion, surprise). The mode decides which rules weigh most when they conflict. Write the mode for each surface in `docs/pfct/aim.md`.

## 2. Understand the people and the moment

Who uses it, for how long, under what pressure, with what expertise, on what device, in what light, in what language? Write what they feel when they open it and what they need to feel when they close it. Preferences differ by age, culture and education, and a strong minority prefers calmer designs: for operational, financial or broad audiences, default calm or offer a calmer mode.

## 3. Study, then archive

Look at the benchmarks, then at the best interfaces outside this domain that solve a similar problem of attention: an instrument panel, a newspaper, a trading terminal, a well-set book, a transit map. Save the ones you learn from under `docs/research/design/` with a line each on what it does that you want. Take principles, not copies.

## 4. Decide the direction, and critique it before code

Write it in `docs/pfct/aim.md`:

- **Feeling.** Three or four words for how it should feel, and three it must never feel like.
- **System, as tokens.** One token source in code, in three tiers (primitive values, semantic roles, component tokens), in the W3C design tokens format where the stack allows. Type (faces, scale, figures), colour (what each colour is allowed to mean; a dark theme designed with its own elevation, not inverted), space (base unit and rhythm), motion (what moves, why, and how: springs or eased durations from tokens, with a designed reduced-motion variant).
- **Signature.** The one detail people will remember and show a colleague, drawn from the domain, not from decoration.

Then critique the plan as a generator's default: for each decision, would a generic model have chosen the same thing for any product? If so, justify it from these people and this domain, or change it. Lists of banned "AI-looking" traits go out of date with each model generation; reasoning from the subject does not.

## 5. Shape every screen

- **One or two dominant actions per screen,** marked by size, colour, containment and placement within easy reach; nothing else competes. Keep emphasis to one accent hue (a heuristic threshold from the evidence, not a measured rule).
- **Conventions in structure, novelty in styling.** Lists stay lists, navigation sits where the platform puts it, actions keep text labels unless the icon is universal. Expressive designs lost where they broke familiar patterns or added colour.
- **Low complexity on first contact** (landing, onboarding, empty states): first impressions form in as little as 17 ms, well within 50 ms, and favour simple, typical layouts.
- **Size and place frequent targets by Fitts' law:** bigger and closer for what is used most.
- Do not make people carry more than about three items from one step to the next (short-term memory holds three to five chunks; this is a conservative inference): show the reference values where they are needed.
- **Curate where overload is real:** for novices, many-attribute choices, and uncertain preferences, cut, group or recommend. Do not apply a fixed limit on options elsewhere; order and group instead.
- **Every default is a decision with an owner:** the choice most users would make for themselves, visible, reversible in one step, never serving the business against the user.
- **Personalisation the user controls** beats layouts that rearrange themselves; primary controls never move.

## 5a. Data displays, forms, and density

Apply these wherever a screen shows data, asks for input, or is worked in for hours; the evidence and their limits are in the syntheses named at the top. First, census every form.

- **Charts encode by accuracy, not habit.** Quantitative comparison uses position on a common scale or length; angle (pie) and area encodings are for labelled gestalt only, never precision reading. Bars start at zero — a truncated bar axis manufactures ratios. No 3-D data reading; dual axes are refused by construction pending primary evidence (labelled unresolved in the viz synthesis).
- **Every chart carries its takeaway in visible text** plus a non-visual equivalent (data table or download) where the surface allows; colour never encodes alone (pair it with labels, shape, or position); chart elements meet 3:1 contrast.
- **Operate surfaces:** state that must be spotted is encoded preattentively (colour, shape, grouping) and confirmed by position/length; analytical surfaces optimize exact comparison and tables are welcome there.
- **Design the agentic interface alongside the UI.** Wherever a third-party agent plausibly acts for a user, design its surface with the same care as a screen: a discoverable catalog of what it may do, delegated scoped credentials with the agent's own identity, every core job reachable as an action (not screen-scraping), a channel to ask structured questions mid-task, and audit attribution on every action. The mechanism is the product's choice (MCP, API, CLI, events); the fitness questions are in CAPABILITY.md's eight agentic clusters, and the checks are in section 11. An agent is a user segment (USERS.md), never invisible traffic.
- **Census every form before judging any of them.** Search the whole repository for form elements and form-library fields (`<form`, input/select/textarea elements, and framework form bindings), including controls that sit outside a `<form>` wrapper, and list every one in `aim.md` (id, file or route, field count, the job it serves). Every censused form is evaluated against the rules below, whether or not a core job passes through it. A form found later that is not in the census is a census defect: record it, evaluate it, and plan its fixes like the rest — never a reason to stop the run.
- **Forms: eliminate, automate, simplify, in that order.** Derive or infer before asking; defaults over questions; no fixed field-count cap — justify each field by the job step that needs it.
- **Labels are persistent text, never placeholders.** Hints sit outside the field. Validate on blur; never show errors mid-typing (instant success or strength feedback on complex fields such as passwords is permitted); clear resolved errors on input, style with `:user-invalid` rather than bare `:invalid`, and on submit move focus to the first invalid field or the summary; errors sit next to the field in plain words that say what to fix; after submit, a linked summary at the top plus per-field messages. Password rules stay visible while the field is selected, with as few technical restrictions as the threat model allows.
- **Inputs match the data they collect.** Dates get calendars/date pickers (ranges get two linked calendars or a range picker, ordered range validated, timezone stated for datetimes); times and durations get time/stepper controls with units; numbers get numeric input with locale formatting, currency/percent symbols, and min/max/step from the data model; bounded quantities get sliders or steppers paired with numeric entry; limited sets (statuses, categories, priorities) get selects, radio groups, or segmented controls — never free text the schema will reject; references to existing records get autocomplete/record pickers, never typed raw IDs; addresses get structured fields with autocomplete where the platform offers it; files get drag-and-drop plus browse with type/size shown before upload; colour gets a picker with hex entry. Typed entry stays possible alongside every picker (keyboard and assistive-technology users must not be forced through a calendar widget), constraints come from the data model (min/max/pattern/enum shown inline), and the same data type gets the same input pattern on every page (5b consistency).
- **Form mechanics:** native HTML constraints first, JavaScript only where native cannot express the rule, server re-validates everything. DOM order equals visual order; group related controls in fieldset/legend; never disable text inputs — guide instead.
- **Density is a token, not a mood.** Operate surfaces use a density scale (comfortable default, denser options) with density/filter/sort choices persisted per user (author practice rule by analogy to stability, unmeasured in the density corpus); real tables with adjacent related columns and human-readable identifiers for compare/edit work; virtualize lists past viewport scale. Layout, order, filters, and sorts stay stable across sessions: frequent layout churn is treated as a defect risk for expert users (author rule by analogy to practice effects, pending a practice-law primary — see the density synthesis).
- **Disclosure serves both audiences:** few options first, specialized set on request, with the initial set defended at every release; safety-critical and destructive actions are never hidden behind disclosure (author rule; no corpus primary).

## 5b. Affordances on every page

For every page and form you evaluate or design, generate **at least 20 affordances** — concrete cues, conveniences, and ergonomic enhancements that make the expected action obvious and the wrong action hard. An affordance is not decoration: it is a specific aid tied to a step of a job, such as a persistent label, a smart default, autocomplete/autofill with a visible source, constrained choices instead of free text, input formatting, inline help at the moment of need, preview before commit, undo after it, a confirmation proportionate to irreversibility, recents and frequent choices promoted, bulk action where operators repeat themselves, search/filter that narrows as you type, an empty state that names the next action, an error that links to its fix, or AI assistance that suggests, completes, or summarises — always with accept/edit/dismiss control and a visible undo, never an invisible auto-apply.

Record the generated list per page in `aim.md` (affordance, job step it serves, disposition). Disposition every candidate: **adopt** into the design (and the plan builds it), or **reject with a reason** (already present, conflicts with a constraint, cost exceeds the friction it removes). Twenty generated with reasons is the floor; twenty adopted regardless of sense is padding, and padding affordances that distract or slow the job are defects, not compliance.

**Consistency is the system.** The same affordance works the same way on every page: same component, same placement, same keyboard behaviour, same wording conventions, same defaults logic. Build affordances as shared components and tokens (the form patterns of 5a, the token system of section 4), never as per-page improvisations — an autocomplete that behaves differently on two pages is a defect, because users and agents learn patterns once and transfer them. Where an affordance must differ per page, the aim.md list says why.

## 6. Design every state, and the peak and the end of every job

Design the states before the happy path: empty, loading, error, partial, offline, overflowing, at the narrowest and widest widths, in light and dark. Then, for each core job in the jobs table, name its hardest moment and fix it first, and design its ending: a clear done state, what changed, and an undo window. People remember the worst moment and the end about as much as the average of every moment, and hardly at all the duration (a meta-analysis over 174 effect sizes; mostly non-software studies, so treat as a strong prior, not a measurement).

Time is designed too: feedback within 0.1 s of any input, a busy state from 1 s, specific progress and a way to cancel from 10 s. Progress that speeds up at the end feels faster; never stall near the end. Skeletons only for whole regions that take over about a second, matching the final layout. Optimistic updates only where the action is reversible, with a visible failure.

## 7. Write the words

Plain language everywhere, including expert tools. One voice; tone follows the user's state. Buttons name the action and keep the same name through the flow. Errors say what happened, why, and what to do next, in place. No humour where money, loss, security or failure is at stake.

## 8. AI features, where there are any

Say what is AI, what it can and cannot do, before first use. Give inline edit, undo, retry and dismiss, each with a visible effect. Show confidence only when it is calibrated. Show specific progress while generating, and stream where possible. Keep a path that works without the AI. Do not rely on explanations to build trust: they raise acceptance of wrong answers as much as right ones. For consequential decisions, ask the user to commit or check before the AI's answer is accepted. Never treat thumbs-up or satisfaction alone as evidence an AI feature is good; pair it with a correctness check.

## 9. Delight, last

Deep before surface: delight is work that turns out easier, clearer or kinder than expected. Animation, witty copy and imagery cannot rescue a weak job, so add them only once the jobs pass. Name each delight as a concrete moment (a transition that explains what changed, copy that answers the user's real worry, a default that saves a step) so a reviewer can find it by using the product.

## 10. Build it properly

Tokens only: no hard-coded colour, spacing, radius, type or motion values. Native elements first; accessible headless components (React Aria, Radix, Ark) for composite widgets, never a hand-rolled ARIA widget without the WAI-ARIA pattern's behaviour. Container queries for components. WCAG 2.2 AA is the floor: contrast 4.5:1 for text and 3:1 for large text, controls, and chart elements (the WCAG 2 ratio; APCA only as advice), targets at least 24 by 24 CSS px (44 pt on Apple, 48 dp on Android for native screens), no horizontal scrolling at 320 px, visible focus, reduced motion honoured. Features not yet widely supported by browsers get a fallback.
- **Modern platform first, conformance checked.** Use the native mechanisms the platform owns: `<dialog>` for overlays (`showModal()`, deliberate `closedby`; no hand-rolled `role="dialog"`/focus-trap/`inert` plumbing), container queries for component adaptation (not viewport-only media queries), `color-scheme` on `:root` with `light-dark()` tokens respecting the system preference, and native validation constraints before JavaScript. Baseline Widely Available features need no fallback; Newly Available features follow the guide's fallback or feature detection, unless the target repository states its own browser-support policy. Slice long tasks at 50ms with yields between slices and batch DOM reads before writes, so INP budgets hold.

## 11. Verify on the render

Pages are evaluated whole under `$KIT/prompts/page.md` — census, purpose, findability, every state, forms and typed inputs, affordances, data, accessibility/modern-web and performance floors, security, agentic fitness — with one record and verdict per page in `docs/pfct/page-evaluations.yaml`. This section lists the executed floor checks that protocol runs.

The facts are executed checks in `invariants.yaml` (`$KIT/prompts/measure.md`): accessibility scan, contrast (including chart elements at 3:1), keyboard walk, target size (including controls inside dense rows), reflow, reduced motion, Core Web Vitals (LCP at most 2.5 s, INP at most 200 ms, CLS at most 0.1 at p75, per route), modern-web conformance (native dialog semantics, responsive-table sticky/container adaptation, validation timing, long-task slicing, `color-scheme` declaration), token lint (including density tokens), form checks (census complete in aim.md; per censused form: tied labels, error linkage and announcement, validation timing, DOM order, disabled-input census), performance checks (per hot path at stated cardinality: p95 budget executed, pagination/batching present, no unbounded load-all), security checks (per trust boundary: wrong-actor and unauthenticated probes through the real interface, session expiry/rotation, input-boundary fuzz or negative cases, secrets scan, cryptographic inventory with post-quantum migration readiness for long-lived data), agentic checks (catalog discoverable without docs scraping, delegated-auth scopes enforced, core jobs completable through the agent interface, elicitation round-trip recorded, agent actions attributed in audit), chart checks (text alternative present, zero-baseline bars, colour never sole encoding), architecture dossier (diagrams present as code + explained in the standalone HTML artifact, spot-checked against source), state matrix and visual regression, on every route and declared state, in light and dark.

Then look. Render each screen in each state, narrow and wide, and compare it with the references you archived; if it does not hold up beside them, it is not done. Then do each job yourself through the interface and count the steps, decisions and mistakes; fix the worst moment you find.

If design-craft skills are available, use them as second critics, never as the definition of good: `ai-design-check` for the mechanical floor, `impeccable` for critique and polish. Finish your own judgement before reading a detector's output, so it cannot steer you. Some published rules are wrong and must not be followed: 44 px is not the AA target size (it is AAA), there is no "three clicks" rule, and there is no 400 ms productivity threshold.
