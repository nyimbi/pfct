# Human Interface Guidelines: Motion

- locator-scope: archived extract for src-uiux-q4-apple-hig-motion
- url: https://developer.apple.com/design/human-interface-guidelines/motion
- fetched: 2026-12-11
- tier: T1 | kind: vendor | credibility: 0.6
- publisher: Apple Developer
- sha256: 957268c323af4617dabb6c0449d0920248c995159d54f76c691aa180ceb72a61
- raw: docs/research/sources/raw/src-uiux-q4-apple-hig-motion.json | markdown: docs/research/sources/md/src-uiux-q4-apple-hig-motion.md

## Passage 1
- locator: "§ Best practices, paragraph 1"

> Add motion purposefully, supporting the experience without overshadowing it. Don’t add motion for the sake of adding motion. Gratuitous or excessive animation can distract people and may make them feel disconnected or physically uncomfortable.

## Passage 2
- locator: "§ Best practices, paragraph 2"

> Make motion optional. Not everyone can or wants to experience the motion in your app or game, so it’s essential to avoid using it as the only way to communicate important information. To help everyone enjoy your app or game, supplement visual feedback by also using alternatives like haptics and audio to communicate.

## Passage 3
- locator: "§ Providing feedback, cancel"

> Let people cancel motion. As much as possible, don’t make people wait for an animation to complete before they can do anything, especially if they have to experience the animation more than once.

## Passage 4
- locator: "§ visionOS, oscillation"

> Avoid showing objects that oscillate in a sustained way. In particular, you want to avoid showing an oscillation that has a frequency of around 0.2 Hz because people can be very sensitive to this frequency. If you need to show objects oscillating, aim to keep the amplitude low and consider making the content translucent.

## Claim

Apple requires motion to be purposeful, optional (never the only carrier of information), brief, cancellable and rare on frequent interactions; system components adapt motion to accessibility settings.

## Stop

Gives no numeric durations or spring values for apps (only 30 to 60 fps for games and 0.2 Hz oscillation in visionOS).

## Conversion

Raw is the DocC JSON behind the JS-only HIG page (https://developer.apple.com/tutorials/data/design/human-interface-guidelines/motion.json); markdown produced by a local flattener (docc2md.py) that concatenates the inline text of each block in order.
