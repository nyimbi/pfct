# Human Interface Guidelines: Dark Mode

- locator-scope: archived extract for src-uiux-q4-apple-hig-dark-mode
- url: https://developer.apple.com/design/human-interface-guidelines/dark-mode
- fetched: 2026-12-11
- tier: T1 | kind: vendor | credibility: 0.6
- publisher: Apple Developer
- sha256: cf352a73655e616568441efefb295802ade3e7f34980f33c35f0ee778cf4f3e7
- raw: docs/research/sources/raw/src-uiux-q4-apple-hig-dark-mode.json | markdown: docs/research/sources/md/src-uiux-q4-apple-hig-dark-mode.md

## Passage 1
- locator: "§ Dark Mode colors"

> The color palette in Dark Mode includes dimmer background colors and brighter foreground colors. It’s important to realize that these colors aren’t necessarily inversions of their light counterparts: while many colors are inverted, some are not. For more information, see Specifications.

## Passage 2
- locator: "§ Dark Mode colors, contrast"

> Aim for sufficient color contrast in all appearances. Using system-defined colors can help you achieve a good contrast ratio between your foreground and background content. At a minimum, make sure the contrast ratio between colors is no lower than 4.5:1. For custom foreground and background colors, strive for a contrast ratio of 7:1, especially in small text. This ratio ensures that your foreground content stands out from the background, and helps your content meet recommended accessibility guidelines.

## Passage 3
- locator: "§ Best practices, testing"

> Test your content to make sure that it remains comfortably legible in both appearance modes. For example, in Dark Mode with Increase Contrast and Reduce Transparency turned on (both separately and together), you may find places where dark text is less legible when it’s on a dark background. You might also find that turning on Increase Contrast in Dark Mode can result in reduced visual contrast between dark text and a dark background. Although people with strong vision might still be able to read lower contrast text, such text could be illegible for many. For guidance, see Accessibility.

## Passage 4
- locator: "§ iOS, iPadOS"

> In Dark Mode, the system uses two sets of background colors — called base and elevated — to enhance the perception of depth when one dark interface is layered above another. The base colors are dimmer, making background interfaces appear to recede, and the elevated colors are brighter, making foreground interfaces appear to advance.

## Claim

Dark Mode colours are not inversions of light ones; use semantic adaptive colours, at least 4.5:1 contrast and 7:1 for custom small text, base and elevated backgrounds for depth, and test with Increase Contrast and Reduce Transparency.

## Stop

Apple platforms; web has no elevated-background system, so the principle transfers but not the API.

## Conversion

Raw is the DocC JSON (https://developer.apple.com/tutorials/data/design/human-interface-guidelines/dark-mode.json); markdown produced by the local flattener docc2md.py.
