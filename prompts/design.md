# Design brief

Use this when the product has a screen, before building any of it, and again whenever the reviewer says ours does not yet look or work better than its benchmark. The evidence behind each rule is in `$KIT/docs/research/ui-ux/SYNTHESIS.md`.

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

Tokens only: no hard-coded colour, spacing, radius, type or motion values. Native elements first; accessible headless components (React Aria, Radix, Ark) for composite widgets, never a hand-rolled ARIA widget without the WAI-ARIA pattern's behaviour. Container queries for components. WCAG 2.2 AA is the floor: contrast 4.5:1 for text and 3:1 for large text and controls (the WCAG 2 ratio; APCA only as advice), targets at least 24 by 24 CSS px (44 pt on Apple, 48 dp on Android for native screens), no horizontal scrolling at 320 px, visible focus, reduced motion honoured. Features not yet widely supported by browsers get a fallback.

## 11. Verify on the render

The facts are executed checks in `invariants.yaml` (`prompt.md` step 3): accessibility scan, contrast, keyboard walk, target size, reflow, reduced motion, Core Web Vitals, token lint, state matrix and visual regression, on every route and declared state, in light and dark.

Then look. Render each screen in each state, narrow and wide, and compare it with the references you archived; if it does not hold up beside them, it is not done. Then do each job yourself through the interface and count the steps, decisions and mistakes; fix the worst moment you find.

If design-craft skills are available, use them as second critics, never as the definition of good: `ai-design-check` for the mechanical floor, `impeccable` for critique and polish. Finish your own judgement before reading a detector's output, so it cannot steer you. Some published rules are wrong and must not be followed: 44 px is not the AA target size (it is AAA), there is no "three clicks" rule, and there is no 400 ms productivity threshold.
