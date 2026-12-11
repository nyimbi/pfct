# React Aria: Accessibility

- locator-scope: archived extract for src-uiux-q4-react-aria
- url: https://react-spectrum.adobe.com/react-aria/accessibility.html
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: Adobe, React Spectrum
- sha256: ef6253bb1d03e92a91f20b783d6c300850a11c66257dea484176fcfbd23947b7
- raw: docs/research/sources/raw/src-uiux-q4-react-aria.html | markdown: docs/research/sources/md/src-uiux-q4-react-aria.md

## Passage 1
- locator: "§ Accessibility"

> React Aria provides built-in support for screen readers and keyboard navigation, following the WAI-ARIA and ARIA Authoring Practices guidelines. It supplies the correct semantics via ARIA roles and attributes, handles keyboard and pointer events, manages focus, and provides screen reader announcements. React Aria components are tested across a wide variety of devices, browsers, and screen readers.

## Passage 2
- locator: "§ Accessibility, design note"

> Be sure to create an accessible visual design with meaningful labels, sufficient color contrast and hit target sizes, visible focus rings, and respect motion preferences. The WCAG guidelines are a good resource to reference when designing and building components with React Aria.

## Passage 3
- locator: "§ Automated testing"

> Automated accessibility testing tools sometimes catch false positives in React Aria. These are documented in our wiki.

## Claim

React Aria implements APG semantics, keyboard, pointer, focus management and announcements, tested on VoiceOver, JAWS, NVDA and TalkBack; labels, contrast, target size, focus rings and motion preferences remain the author's job.

## Stop

Maintainer documentation; publishes the AT matrix but not test results. Does not cover visual design quality.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
