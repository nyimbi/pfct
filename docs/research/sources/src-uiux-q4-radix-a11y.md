# Radix Primitives: Accessibility

- locator-scope: archived extract for src-uiux-q4-radix-a11y
- url: https://www.radix-ui.com/primitives/docs/overview/accessibility
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: Radix (WorkOS)
- sha256: 189514696306d47e458ea5bfbea8b9c082358c58444c5e5b5ba1f84c63332b3b
- raw: docs/research/sources/raw/src-uiux-q4-radix-a11y.html | markdown: docs/research/sources/md/src-uiux-q4-radix-a11y.md

## Passage 1
- locator: "§ opening"

> Radix Primitives follow the WAI-ARIA authoring practices guidelines and are tested in a wide selection of modern browsers and commonly used assistive technologies.

## Passage 2
- locator: "§ Focus management"

> Proper keyboard navigation and good labelling often go hand-in-hand with managing focus. When a user interacts with an element and something changes as a result, it's often helpful to move focus with the interaction so that the next tab stop is logical depending on the new context of the app. And for screen reader users, moving focus often results in an announcement to convey this new context, which relies on proper labelling.

## Claim

Radix primitives handle roles, focus management and basic APG keyboard support, but leave labelling to the developer.

## Stop

Does not list which AT combinations are tested, nor publish results.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
