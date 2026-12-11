# Web Vitals

- locator-scope: archived extract for src-uiux-q4-cwv
- url: https://web.dev/articles/vitals
- fetched: 2026-12-11
- tier: T1 | kind: vendor | credibility: 0.6
- publisher: Google, web.dev
- sha256: edeeb950be6c21b28a4e6a21afb82c2ef92da74985838576b8ce1302c4b14ab7
- raw: docs/research/sources/raw/src-uiux-q4-cwv.html | markdown: docs/research/sources/md/src-uiux-q4-cwv.md

## Passage 1
- locator: "§ Core Web Vitals, thresholds"

> **Largest Contentful Paint (LCP)**: measures*loading*performance. To provide a good user experience, LCP should occur within**2.5 seconds**of when the page first starts loading.**Interaction to Next Paint (INP)**: measures*interactivity*. To provide a good user experience, pages should have a INP of**200 milliseconds**or less.**Cumulative Layout Shift (CLS)**: measures*visual stability*. To provide a good user experience, pages should maintain a CLS of**0.1.**or less.

## Passage 2
- locator: "§ Core Web Vitals, percentile"

> To ensure you're hitting the recommended target for these metrics for most of your users, a good threshold to measure is the **75th percentile** of page loads, segmented across mobile and desktop devices.

## Passage 3
- locator: "§ Lifecycle, Stable"

> Stable metrics are actively supported, and can be subject to bug fixes and definition changes. Stable Core Web Vitals metrics won't change more than once per year. Any change to a Core Web Vital will be clearly communicated in the metric's official documentation, as well as in the metric's changelog. Core Web Vitals are also included in any assessments.

## Passage 4
- locator: "§ Lab tools"

> Lab measurement is the best way to test the performance of features during development—before they've been released to users. It's also the best way to catch performance regressions before they happen.

## Claim

Good Core Web Vitals are LCP at most 2.5 s, INP at most 200 ms and CLS at most 0.1, judged at the 75th percentile of page loads split by mobile and desktop; stable metrics change at most once a year.

## Stop

Field metrics for web pages; lab measurement approximates them (INP needs real interactions). Says nothing about native apps or perceived performance techniques.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
