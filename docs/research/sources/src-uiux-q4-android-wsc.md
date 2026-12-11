# Use window size classes

- locator-scope: archived extract for src-uiux-q4-android-wsc
- url: https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes
- fetched: 2026-12-11
- tier: T1 | kind: vendor | credibility: 0.6
- publisher: Android Developers (Google)
- sha256: 0eb41f853e5fa9a881c7736a56ecfb5b0dca57a73c2644916bd909987e46a1a0
- raw: docs/research/sources/raw/src-uiux-q4-android-wsc.html | markdown: docs/research/sources/md/src-uiux-q4-android-wsc.md

## Passage 1
- locator: "§ intro"

> Window size classes are a set of opinionated viewport breakpoints that help you design, develop, and test responsive/adaptive layouts. The breakpoints balance layout simplicity with the flexibility of optimizing your app for unique cases.

## Passage 2
- locator: "§ table, compact"

> | Compact width | width < 600dp | 99.96% of phones in portrait |

## Passage 3
- locator: "§ table, medium"

> | Medium width | 600dp ≤ width < 840dp | 93.73% of tablets in portrait,

## Passage 4
- locator: "§ table, expanded"

> | Expanded width | 840dp ≤ width < 1200dp | 97.22% of tablets in landscape,

## Passage 5
- locator: "§ table, extra large"

> | Extra-large width | width ≥ 1600dp | Desktop displays |

## Claim

Android adaptive layout uses window size classes by available window width: compact under 600dp, medium 600 to 840dp, expanded 840 to 1200dp, large 1200 to 1600dp, extra large 1600dp and up.

## Stop

Android guidance; web container queries solve a related but per-component problem.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
