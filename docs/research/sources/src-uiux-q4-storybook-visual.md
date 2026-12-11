# Storybook: Visual tests

- locator-scope: archived extract for src-uiux-q4-storybook-visual
- url: https://storybook.js.org/docs/writing-tests/visual-testing
- fetched: 2026-12-11
- tier: T2 | kind: vendor | credibility: 0.6
- publisher: Storybook (Chromatic)
- sha256: 1c0811f6eecc6a1a021fd7e495590266f20a3488aae6acfaefc159a6831bfb7f
- raw: docs/research/sources/raw/src-uiux-q4-storybook-visual.html | markdown: docs/research/sources/md/src-uiux-q4-storybook-visual.md

## Passage 1
- locator: "§ Visual tests"

> Visual tests are the most efficient way to test your components. With the click of a button you can take snapshots of every story in your Storybook and compare those snapshots to baselines — last known “good” snapshots. Not only does this allow you to check the appearance of your components, but they are also able to check a large subset of component functionality without having to write or maintain any test code!

## Passage 2
- locator: "§ Visual tests, Chromatic"

> Storybook supports cross-browser visual testing natively using Chromatic, a cloud service made by the Storybook team. When you enable visual testing, every story is automatically turned into a test. This gives you instant feedback on UI bugs directly in Storybook.

## Passage 3
- locator: "§ Review changes"

> If the changes are intentional, ✅ accept them as baselines locally. If the changes aren't intentional, fix the story and rerun the tests using the rerun button.

## Claim

Storybook turns every story into a visual test against accepted baselines; changes are reviewed and accepted by a person.

## Stop

Written by the team that sells Chromatic; the 'most efficient' claim is unmeasured.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
