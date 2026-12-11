# The WebAIM Million: 2026 report

- locator-scope: archived extract for src-uiux-q4-webaim-million
- url: https://webaim.org/projects/million/
- fetched: 2026-12-11
- tier: T1 | kind: review | credibility: 0.8
- publisher: WebAIM, Utah State University
- sha256: e4586b32e8643d1c4b1a854b78ab182a9fd218d5ecb9f21ebeb782ba6511a88c
- raw: docs/research/sources/raw/src-uiux-q4-webaim-million.html | markdown: docs/research/sources/md/src-uiux-q4-webaim-million.md

## Passage 1
- locator: "§ Summary, errors per page"

> **Across the one million home pages, 56,114,377 distinct accessibility errors were detected—an average of 56.1 errors per page**. The number of detected errors increased 10.1% since the 2025 analysis which found 51 errors/page. "Errors" are WAVE-detected accessibility barriers having notable end user impact, and which have a very high likelihood of being WCAG 2.2 Level A/AA conformance failures.

## Passage 2
- locator: "§ Summary, failure rate"

> **95.9% of home pages had detected WCAG 2 failures.** This number increased from 94.8% in 2025—reversing a trend of small improvements each of the previous 6 years. Because only automatically detectable WCAG failures were considered, this suggests that the rate of full WCAG 2 A/AA conformance was certainly lower than 4.1%.

## Passage 3
- locator: "§ ARIA"

> 82.7% of the one million home pages used ARIA (excluding ARIA landmark roles), up from 79.4% in 2025. **Home pages with ARIA present had significantly more errors (59.1 on average) than pages without ARIA (42 on average)**. While ARIA is intended to improve accessibility, one would expect to encounter an additional 17 potential barriers on home pages with ARIA present.

## Claim

In February 2026, 95.9% of the top million home pages had automatically detected WCAG 2 failures (56.1 errors per page, low contrast on 83.9%); pages using ARIA averaged 59.1 errors against 42 without.

## Stop

Automated WAVE scan of home pages only; correlation, not causation, for ARIA; cannot see failures automation misses.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
