# GOV.UK Design System: error summary component

- locator-scope: archived extract for src-uiforms-q2-govuk-error-summary
- url: https://raw.githubusercontent.com/alphagov/govuk-design-system/main/src/components/error-summary/index.md
- fetched: 2026-12-12
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: 09407b66217e3be8349225ad18fd67d606e0f0860589a69f26baf0b41aa496b1
- raw: docs/research/sources/raw/src-uiforms-q2-govuk-error-summary.md | markdown: docs/research/sources/md/src-uiforms-q2-govuk-error-summary.md

## Passage 1
- locator: "How it works"

> --- title: Error summary description: Use an error summary when there is a validation error section: Components aliases: discussionId: 6252 layout: layout-pane.njk --- {% from "_example.njk" import example %} Use this component at the top of a page to summarise any errors a user has made. When a user makes an error, you must show both an error summary and an [Error message component](/components/error-message/) next to each answer that contains an error. {{ example({ group: "components", item: "error-summary", example: "default", html: true, nunjucks: true, open: false, size: "s", loading: "eager" }) }} ## When to use this component Always show an error summary when there is a validation error, even if there’s only one.

## Passage 2
- locator: "How it works"

> ## How it works You must: - move keyboard focus to the error summary (the govuk-frontend javascript will do this for you) - include the heading ‘There is a problem’ - link to each of the answers that have validation errors - make sure the error messages in the error summary are worded the same as those which appear next to the inputs with errors As well as showing an error summary, follow the [Validation pattern](/patterns/validation/) - for example, by adding ‘Error: ’ to the beginning of the page ` ` so screen readers read it out as soon as possible. And [make your error messages clear and concise](/components/error-message/#be-clear-and-concise). There are 2 ways to use the error summary component. You can use HTML or, if you are using [Nunjucks](https://mozilla.github.io/nunjucks/) or the [GOV.UK Prototype Kit](https://prototype-kit.service.gov.uk), you can use the Nunjucks macro. {{ example({ group: "components", item: "error-summary", example: "default", html: true, nunjucks: true, open: false, size: "s", titleSuffix: "second" }) }} ### Linking from the error summary to each answer You must link the errors in the error summary to the answer they relate to.

## Claim

On any validation error, show both an error summary at the top of the page and an error message next to each faulty answer; summary links jump to the field and screen readers announce the summary first.

## Stop

Component documentation for the GOV.UK Service Manual design system; rules are normative for UK government services and evidence-based practice elsewhere.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
