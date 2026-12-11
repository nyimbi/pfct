# stylelint-plugin-mozilla: use-design-tokens

- locator-scope: archived extract for src-uiux-q4-mozilla-use-tokens
- url: https://firefox-source-docs.mozilla.org/code-quality/lint/linters/stylelint-plugin-mozilla/rules/use-design-tokens.html
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: Mozilla, Firefox source docs
- sha256: f4192e8ee838b148d3077622b6b0a4750b1a4b0036832a900f0da40798725ccd
- raw: docs/research/sources/raw/src-uiux-q4-mozilla-use-tokens.html | markdown: docs/research/sources/md/src-uiux-q4-mozilla-use-tokens.md

## Passage 1
- locator: "§ intro"

> This rule checks that CSS declarations use design token variables instead of hardcoded values. This ensures consistent design system usage across the application and makes it easier to maintain design system consistency.

## Passage 2
- locator: "§ Token categories, example"

> /* Incorrect: --text-color is a text-color token, which fill doesn't accept directly */

## Passage 3
- locator: "§ Token categories, example"

> /* Correct: --icon-color is an icon-color token */

## Claim

Token use can be enforced mechanically: a stylelint rule fails CSS declarations that use hard-coded values or a token of the wrong category for the property.

## Stop

Mozilla's own rule for Firefox front-end code; proves the check is executable, not that a given token set is good.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
