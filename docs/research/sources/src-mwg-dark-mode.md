# Modern Web Guidance: Dark mode (color-scheme on root, light-dark())

- locator-scope: archived extract for src-mwg-dark-mode
- url: https://github.com/GoogleChrome/modern-web-guidance/blob/main/guides/visual-design/dark-mode.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 888869fa83f3966365090c1c152febac416a9ca53f3132e05f18206676e97ccd
- raw: docs/research/sources/raw/src-mwg-dark-mode.md | markdown: docs/research/sources/md/src-mwg-dark-mode.md

## Passage 1
- locator: "Implementation"

> # Dark mode The `color-scheme` property indicates which color schemes (such as light or dark) your page supports. This informs the browser that it can automatically theme native UI elements—like scrollbars, form controls, and the default canvas background—to match your site's design and help minimize white flashes during initial loading. ## Implementation ### 1. Declare supported schemes in HTML MANDATORY: To help prevent a "flash of un-themed content" (FOUC), place a `<meta>` tag in your `<head>` to ensure the browser knows which themes you support before it even starts rendering.

## Passage 2
- locator: "Implementation (MANDATORY root)"

> While this `<meta>` tag helps to avoid FOUC by setting the initial canvas color early, it may not completely eliminate flashes in all browsers or loading conditions. ```html <!-- MANDATORY: Declare support for both light and dark themes --> <meta name="color-scheme" content="light dark"> ``` ### 2. Apply page-wide color scheme to CSS :root or html MANDATORY: Apply the `color-scheme` property to the `html` element or the `:root` pseudo-class. Browsers specifically look to the root element to determine the theme for the entire viewport—including the root scrollbars and the initial "canvas" background. If applied only to the `body`, these global UI surfaces may remain in light mode because the `body` does not control the window's rendering context. ```css /* MANDATORY: Apply color-scheme to :root or html for viewport-wide theming */ :root { /* MANDATORY: Automatically adapt native UI to user system preferences */ color-scheme: light dark; } ``` ### 3.

## Claim

Dark mode is declared with color-scheme on the root element (browsers theme scrollbars, form controls, and canvas from it), tokens defined via light-dark() adapt automatically, and system preference is respected by default.

## Stop

Guide covers mechanism; specific palettes and contrast verification remain the design system's tokens checked under WCAG (src-wcag22).

## Conversion

Source is a markdown guide file in the GoogleChrome/modern-web-guidance repository (skill version 2026_11_26-0b45137d retrieved 2026-12-12); raw and stored markdown are the same bytes, quotes verbatim, whitespace collapsed.
