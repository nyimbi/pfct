# Q1: What makes people finish a form — length, defaults, labels, elimination

## Question and framing

What does research and large-scale testing say makes people finish a form: length, field order, defaults, grouping, progressive disclosure, labels vs placeholders, autofill, input modes? Framing 2 (evidence on completion) from the topic README.

## Search lanes

- Direct fetch (2026-12-12): NN/g web form design, NN/g placeholders, NN/g EAS framework (all via article URLs; two guessed NN/g slugs 404'd and the sitemap at nngroup.com/sitemap.xml supplied the real ones: form-design-placeholders, eas-framework-simplify-forms).
- Attempted: Baymard form-field article — curl returned a JS application shell (no article text); firecrawl-local scrape with local Chrome (2026-12-12) returned only navigation/testimonial shell (article body is account-gated). Recorded as negative; NN/g carries Q1 instead.

## Findings

| ID | Claim | Sources |
|---|---|---|
| F-FORMS-Q1-01 | Keep forms short: eliminating derivable/deferrable/omittable fields reduces effort and increases completion | src-uiforms-q1-nng-form-design, src-uiforms-q1-nng-eas-forms |
| F-FORMS-Q1-02 | EAS order: eliminate first, automate with existing/inferred data second, simplify (defaults, formatting flexibility) third | src-uiforms-q1-nng-eas-forms |
| F-FORMS-Q1-03 | Placeholders replacing labels strain memory, block pre-submit checking, obstruct error fixing, and masquerade as filled data | src-uiforms-q1-nng-placeholder |
| F-FORMS-Q1-04 | Defaults, inference, and reuse of existing data reduce manual input; design depends on length, context, and data | src-uiforms-q1-nng-form-design, src-uiforms-q1-nng-eas-forms |

## Theory

Completion is serial: a form with fields f1..fn completes with probability P = Π p_i where p_i is the probability of successfully clearing field i (understand, enter, validate). Two consequences bite numerically. First, length costs multiplicatively, not additively: ten fields at p=0.95 each yield 0.60 completion, while cutting three fields yields 0.70 at the same per-field rate — and elimination usually also raises the remaining p_i (less fatigue/confusion), compounding the gain. Second, the cheapest field is the one never asked (p=1 by construction: derive, infer, defer, or reuse account data), which is exactly the EAS ordering. Placeholder-as-label attacks p_i twice: it removes the persistent label (raising misunderstanding) and disappears on input (removing the check-against-label step before submit). Working-memory bound reused from ui-ux Q2: at most ~4 chunks unrehearsed (src-uiux-q2-cowan2001), so a field whose instruction vanishes on typing exceeds the bound precisely when the user needs it.

## Contradictions

"Ask for everything up front" (single-page completeness) vs progressive capture: the completion evidence favours short-first, but account-creation contexts sometimes need identity fields early for security. The brief resolves by job (Q5), not by a universal field count — no fetched source supports a magic maximum (compare ui-ux Q2's rejection of fixed option caps).

## Gaps

Baymard's field-level test data was not fetchable (paywall shell, above); per-field-type rules (dates, numbers, addresses) rest on NN/g + MDN/USWDS guidance in Q4 rather than Baymard measurements. Autofill efficacy has no fetched primary in this corpus.

## Quantities

One priced comparison is in the corpus: Seckler et al. CHI 2014 via NN/g — guideline-compliant forms reached 78% one-try submissions vs 42% for violating forms (guideline compliance overall, not field deletion alone; Passage 3 of the form-design extract). The multiplicative model in Theory is computed here from stated per-field probabilities as an illustration under a per-fiend independence assumption, labelled as arithmetic, not measurement.

## Decisions

- Brief rule: eliminate before automating before simplifying; placeholders never replace labels (hints live outside the field or as persistent hint text); defaults and inference preferred over questions. Evidence: F-FORMS-Q1-01 to 04.
- No fixed field-count cap in the brief; the serial-completion model is the reasoning, per-field necessity is the test.

## Rejected options

- Placeholder-only labelling (space-saving): rejected on F-FORMS-Q1-03's seven documented failure modes.
- Baymard field-type tables as the Q1 backbone: rejected on availability — unfetchable 2026-12-12 despite curl + local-Chrome scrape.

## Negative results

Baymard Institute form articles: paywall/JS shell via curl (183,904-byte app shell, 20 chars of extracted text) and via firecrawl-local scrape (navigation shell only). Guessed NN/g slugs /articles/placeholder-labels/ and /articles/web-form-design/ variants 404'd before sitemap discovery.

## Depth review

Specificity 2 (directional findings, no corpus percentages); Independence 2 (NN/g studies + framework, one research house); Corroboration 2 (form-design and EAS articles converge); Contradiction 2 (universal-cap rejection stated); Completeness 2 (Baymard gap disclosed); Actionability 3 (EAS order is directly briefable). Weakest claim: per-field completion magnitudes are unmeasured in this corpus. What would change it: fetchable Baymard-class field-level data. Fixed during this pass: none — NN/g carries Q1 with the gap named.
