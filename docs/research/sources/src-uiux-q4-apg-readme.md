# ARIA Authoring Practices Guide: Read Me First

- locator-scope: archived extract for src-uiux-q4-apg-readme
- url: https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/
- fetched: 2026-12-11
- tier: T1 | kind: regulator | credibility: 0.9
- publisher: W3C Web Accessibility Initiative
- sha256: 8c43765e84d88765432c9fd2bb00237a84fc0381665e3b773345e373d15c75a6
- raw: docs/research/sources/raw/src-uiux-q4-apg-readme.html | markdown: docs/research/sources/md/src-uiux-q4-apg-readme.md

## Passage 1
- locator: "§ No ARIA is better than Bad ARIA"

> Functionally, ARIA roles, states, and properties are analogous to a CSS for assistive technologies. For screen reader users, ARIA controls the rendering of their non-visual experience. Incorrect ARIA misrepresents visual experiences, with potentially devastating effects on their corresponding non-visual experiences.

## Passage 2
- locator: "§ Principle 1: A role is a promise"

> Unlike HTML input elements, ARIA roles do not cause browsers to provide keyboard behaviors or styling.

## Passage 3
- locator: "§ Browser and Assistive Technology Support"

> Because the purpose of this guide is to illustrate appropriate use of ARIA 1.2 as defined in the ARIA specification, the design patterns, reference examples, and sample code intentionally **do not** describe and implement coding techniques for working around problems caused by gaps in support for ARIA 1.2 in browsers and assistive technologies.

## Passage 4
- locator: "§ Mobile and Touch Support"

> Currently, this guide does not indicate which examples are compatible with mobile browsers or touch interfaces. While some of the examples include specific features that enhance mobile and touch support, some ARIA features are not supported in any mobile browser. In addition, there is not yet a standardized approach for providing touch interactions that work across mobile browsers.

## Claim

An ARIA role promises keyboard behaviour the author must implement; APG patterns are not workarounds for AT gaps, so implementations must be tested with each relevant browser and assistive technology, and touch support is not covered.

## Stop

APG is a W3C Note of patterns, not a conformance standard; it does not give pass thresholds and does not cover mobile or touch.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
