# Material Components for Android: Motion

- locator-scope: archived extract for src-uiux-q4-mdc-motion
- url: https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: Google, material-components-android
- sha256: 3d83de78e05e32abbc678692a9ad563c8a9cb7ba8355ca3374a699da6313b59f
- raw: docs/research/sources/raw/src-uiux-q4-mdc-motion.md | markdown: docs/research/sources/md/src-uiux-q4-mdc-motion.md

## Passage 1
- locator: "§ Springs, table row 1"

> **?attr/motionSpringFastSpatial** | `damping: 0.9, stiffness: 1400`  | Spring for small components like switches and buttons.

## Passage 2
- locator: "§ Springs, table row 2"

> **?attr/motionSpringFastEffects** | `damping: 1, stiffness: 3800`  | Spring for small component effects like color and opacity.

## Passage 3
- locator: "§ Springs, table row 5"

> **?attr/motionSpringDefaultSpatial** | `damping: 0.9, stiffness: 700` | Spring for animations that partially cover the screen like a bottom sheet or nav drawer.

## Passage 4
- locator: "§ Springs, table row 3"

> **?attr/motionSpringSlowSpatial** | `damping: 0.9, stiffness: 300` | Spring for full screen animations.

## Passage 5
- locator: "§ Overview"

> The physics motion system is available in version `1.13.0` or later. For more

## Claim

Material 3's physics motion is six spring tokens (fast, default, slow by spatial or effects): spatial springs damping 0.9 at stiffness 1400, 700, 300; effects springs damping 1 (no overshoot) at 3800, 1600, 800; easing and duration tokens remain alongside.

## Stop

Android View implementation; Compose and web carry their own copies. Gives no evidence that springs outperform durations for users.

## Conversion

Raw file is markdown; stored markdown is a byte copy.
