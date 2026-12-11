# Skeleton Screens 101

- locator-scope: archived extract for src-uiux-q4-nng-skeleton
- url: https://www.nngroup.com/articles/skeleton-screens/
- fetched: 2026-12-11
- tier: T2 | kind: review | credibility: 0.7
- publisher: Nielsen Norman Group
- sha256: 2d80111c102f8b57ee8a1ff7e9c089ba8901734721dfd46620312c15c96f6981
- raw: docs/research/sources/raw/src-uiux-q4-nng-skeleton.html | markdown: docs/research/sources/md/src-uiux-q4-nng-skeleton.md

## Passage 1
- locator: "§ Waiting-Period Lengths Matter"

> Spinners or wait animations provide feedback to users that the system is working but don’t give any indication on how long users will have to wait; therefore, they are best used when the page takes 2–10 seconds to load. Similarly, skeleton screens should be used with a wait time that’s under 10 seconds. On the other hand, progress bars are strongly recommended for any page that takes longer that 10 seconds to load because they give users a sense of the state of the system and of how much longer they have to wait. Anything above 10 seconds requires an explicit estimation of duration.

## Passage 2
- locator: "§ No Skeleton Screens or Spinners for Quick Page Loads"

> If a page takes less than 1 second to load, skeleton screens or spinners aren’t necessary, as they likely won’t make a difference to the users’ experience. Using a skeleton screen in such situations can be annoying because the quick flashing page can cause users to feel like they can’t keep up.

## Passage 3
- locator: "§ Conclusion"

> Users generally get impatient by long loading periods. Skeleton screens ease the pain of waiting for medium-length durations by showing the page structure in a gradual manner, through placeholders and subtle animations. While skeleton screens are useful, they do not replace performance-optimization efforts. Skeleton screens are simply one extra tool for improving the wait users sometimes have to experience when content is loading.

## Claim

Use no indicator under 1 s, skeletons (full page) or spinners (one module) from about 1 to 10 s, and a progress bar beyond 10 s or for processes; frame-only skeletons are not recommended.

## Stop

Guidance article citing one study (Mejtoft et al. 2018); time bands are heuristics, not measured thresholds.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
