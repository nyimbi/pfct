# Page evaluation brief

Use this whenever a page is evaluated or designed — alongside `$KIT/prompts/design.md`, which it operationalises per page. The page is a unit of evaluation in its own right: **every page is evaluated whether or not a core job passes through it**, at parity with the forms census (design.md 5a). A page the census missed is a census defect: record it, evaluate it, and plan its fixes like the rest — never a reason to stop the run. This brief is the protocol; design.md carries the design rules it checks against, measure.md turns its facts into executed invariants, and review.md judges its verdicts.

## 1. Census every page first

Before judging any page, list every page in `aim.md` under **Page census**: id, route or render path, surface mode (Operate / Persuade / Read / Experience, design.md §1), the job step it serves (or "none — infrastructure"), and its audiences. Census routes and rendered views alike: app pages, landing and marketing pages, auth pages (sign-in, recovery, invitations), settings and admin pages, help/docs rendered in-product, empty-account first-run pages, and the error pages themselves (not-found, forbidden, session-expired, offline, server-error) as pages in their own right. Include print/PDF renderings where the product produces them. Search the repository for routes, templates, and view components; hand-listed routes from memory are not a census.

## 2. Purpose, audience, and the moment

For each page record: whose page it is (including the first-time user, the user with the wrong role, the empty account, the huge account, the phone, the screen-reader user — the actors review.md step 1 names), what it must achieve in one visit, and its one or two dominant actions (design.md §5). A page with no defensible single purpose, or competing primary actions, is a defect naming the page. Pages serving no core job still get a purpose line; "none" is a finding to defend, not a skip.

## 3. Findability and navigation

The page must be reachable and re-reachable: deep-linkable (refresh and shared URL land in the same state), back/forward safe, linked from where its users actually are, and identifiable (title, heading hierarchy, landmarks). Navigation behaves the same on every page (same placement, labels, order); a control that moves, renames, or changes meaning between pages is a defect. Breadcrumbs or equivalent wayfinding where depth exceeds one level. Orphan pages (reachable only by URL) are recorded with their reason or fixed.

## 4. Every state of the page

Design and check, per page: empty (first run — names the next action), loading (skeleton only where design.md §6 allows), error (what happened, why, what to do next, in place), partial data, offline, overflowing/long content, unauthenticated, forbidden, not-found, session-expired-mid-page (work in progress is not silently lost), at the narrowest and widest widths, in light and dark, and at production cardinality (the 50,000-row list, not the demo dataset). A state that renders blank, generic, or broken is a defect naming page and state.

## 5. Content and words

Plain language, one voice (design.md §7), headings that carry the page's structure, labels as persistent text, button names that keep the same name through the flow. Page metadata is part of the page: correct title, language declaration, and — for Persuade pages — the landing brief's rules apply (prompts/landing.md; any deception is decisive against the page). Numbers on the page are formatted for locale (dates, currencies, units, timezones stated where a datetime is shown); content that only makes sense in one locale or timezone, silently, is a defect.

## 6. Forms and typed inputs on the page

Every form on the page is in the forms census (design.md 5a) and carries its invariants. On this page, additionally: inputs match the data they collect (calendars and linked range pickers for dates/ranges with typed entry retained, constrained choices for enums, record pickers not typed raw IDs, numbers with units and schema bounds), errors sit next to their field in plain words, and the wrong action is structurally hard (constrained choice over free text, preview/undo/confirmation proportionate to irreversibility). Abandonment points observed while completing the form are recorded per page.

## 7. Affordances on the page

At least 20 affordances generated for the page (design.md 5b), each adopted or rejected with a reason in aim.md, adopted ones built as shared patterns that behave identically on every page. The evaluation counts the affordances actually offered, names adopted-but-missing ones as defects, and names same-job-different-behaviour across pages as defects. Padding affordances that slow the job are defects, not compliance.

## 8. Data on the page

Charts follow design.md 5a (position/length encoding, zero-baseline bars, text takeaway plus data equivalent, colour never alone). Operate pages: density is a token scale persisted per user, state spottable preattentively, related columns adjacent with human-readable identifiers, lists virtualized past viewport scale. Every number rendered is traceable to its source data; a rendered value the evaluator cannot reproduce is a defect.

## 9. Accessibility and modern-web floor (executed)

Per page, in a real browser, light and dark: axe-core with no serious/critical violations; contrast 4.5:1 text, 3:1 large text/controls/chart elements; full keyboard walk with visible focus and no trap; targets ≥24×24 CSS px; no horizontal overflow at 320 px; reduced motion honoured; semantic landmarks and heading order; native dialog semantics (`<dialog>`, no hand-rolled focus traps); `color-scheme` declared; validation timing per §6 above. Facts become invariants in measure.md's interface floor — a floor failure is a defect regardless of any verdict.

## 10. Performance of the page

Lab budgets per route (LCP ≤2.5 s, CLS ≤0.1, INP ≤200 ms at p75 per design.md §11) executed, plus the page's hot path at production cardinality with its p95 budget (measure.md Performance). Images/fonts/long tasks are the page's own; a layout shift or blocking task the page introduces is a defect naming the element.

## 11. Security of the page

The page as each actor its trust boundary names — owner, wrong role, unauthenticated, same-tenant different-owner — including session expiry mid-task and data the page source/payload exposes beyond what the actor may see (measure.md Security; PQC inventory horizons for long-lived data the page transmits). A page that renders another actor's data, or whose controls only hide in the interface what the server does not enforce, is a defect naming the page and actor.

## 12. Agentic fitness of the page

Where a third-party agent plausibly acts for the page's users, the page's agent surface is judged with it (design.md 5a, CAPABILITY.md eight clusters): the same jobs reachable as actions without screen-scraping, delegated scoped credentials, structured questions mid-task, attributed audit. Where no agent user exists, record `not_applicable` with its reason in the page record — silence is not a verdict.

## 13. Instrumentation, print, and honesty

The page must not swallow its own failures: errors surface to the user and to the product's logging, and a failed action never reports success. Where the page is printed, saved, or exported, that rendering is evaluated as a state of the page (§4). Dark patterns — confirm-shaming, hidden costs, cancellation harder than signup, consent bundled into unrelated actions — are defects wherever they appear, landing pages included.

## Record and verdict

One record per page in `docs/pfct/page-evaluations.yaml` (schema: `$KIT/schemas/page-evaluation.example.yaml`): census entry, mode, audiences, states checked, forms and affordance counts (generated/adopted/offered), floor and budget evidence, agentic disposition, dimensions each `pass | defect | not_applicable` with its reason, defects linked to finding/invariant ids, and an overall verdict. A dimension with no evidence is not a pass. Use is measured by doing the page's job through it (review.md step 2); look is judged per step 3 where a benchmark page exists. Every defect enters findings/invariants and the plan (grouped by shared pattern, one item building the shared fix for all pages it touches); nothing is deferred because it is "only" a non-job page.
