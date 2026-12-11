# Playwright: Visual comparisons

- locator-scope: archived extract for src-uiux-q4-playwright-snapshots
- url: https://playwright.dev/docs/test-snapshots
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: Microsoft, Playwright
- sha256: 32e95ed75d3e746f90a0e253770c2cb726bd30183365be9262bd8df0fd23423c
- raw: docs/research/sources/raw/src-uiux-q4-playwright-snapshots.html | markdown: docs/research/sources/md/src-uiux-q4-playwright-snapshots.md

## Passage 1
- locator: "§ Example, environment note"

> Browser rendering can vary based on the host OS, version, settings, hardware, power source (battery vs. power adapter), headless mode, and other factors. For consistent screenshots, run tests in the same environment where the baseline screenshots were generated.

## Passage 2
- locator: "§ Snapshot name"

> - the browser name and the platform. Screenshots differ between browsers and platforms due to different rendering, fonts and more, so you will need different snapshots for them. If you use multiple projects in your configuration file, project name will be used instead of`chromium`

## Passage 3
- locator: "§ Example, first run"

> Playwright Test includes the ability to produce and visually compare screenshots using `await expect(page).toHaveScreenshot()`

## Claim

Playwright's toHaveScreenshot compares against stored baselines with pixelmatch (threshold default 0.2, maxDiffPixels unset); baselines are per browser and platform and must be generated in the same environment as the run.

## Stop

A mechanism, not a judgement: it detects change, not whether the change is better or worse.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
