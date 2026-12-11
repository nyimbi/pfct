# Modern Web Guidance: Dialog (native element, closedby, focus)

- locator-scope: archived extract for src-mwg-dialog
- url: https://github.com/GoogleChrome/modern-web-guidance/blob/main/guides/ui-components/dialog.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 6b6557396adca4793763452e43828975896956d7a47a1cb5b92dba2e27782a88
- raw: docs/research/sources/raw/src-mwg-dialog.md | markdown: docs/research/sources/md/src-mwg-dialog.md

## Passage 1
- locator: "Overview"

> # Dialog ## Overview Use the native `<dialog>` element for modal and non-modal dialogs. It provides the accessibility semantics, focus handling, top-layer rendering and `Esc` handling that custom overlays have to rebuild by hand. ## Choose the overlay type Pick the first rule that matches. If unsure, use Rule 1. ### Rule 1: The overlay interrupts the user and blocks the page (default) Use for confirmations, forms, sign-in, destructive actions, and any "modal", "dialog", "lightbox" or "popup" request that does not say otherwise.

## Passage 2
- locator: "Guidelines (DON'Ts)"

> ```html <button type="button" command="show-modal" commandfor="confirm">Delete</button> <!-- MANDATORY: no role="dialog" or aria-modal; the native modal already provides them --> <dialog id="confirm" aria-labelledby="confirm-title"> <h1 id="confirm-title">Delete this item?</h1> <form method="dialog"> <button value="cancel" autofocus>Cancel</button> <button value="delete">Delete</button> </form> </dialog> ``` The browser provides: inert page, focus containment, top layer, `::backdrop`, `Esc` and back-gesture dismissal, and focus return to the invoker. - **DON'T** add `role="dialog"`, `aria-modal`, a focus trap, `inert` toggling or an `Esc` handler. - **DON'T** open it with `show()` or the `open` attribute. - **DO** stop the page scrolling behind it with the CSS below. See `prevent-page-scroll-under-modal-dialog` (via `npx -y modern-web-guidance@latest retrieve "prevent-page-scroll-under-modal-dialog"`) for the details. - **DON'T** lock scrolling with `overflow: hidden` or `position: fixed` on `html` or `body`.

## Claim

Native dialog owns modality (inert page, focus containment, top layer, Esc/back dismissal, focus return); hand-rolled role/aria-modal/focus-trap/inert/Esc handling on a native modal is refused, and closedby is chosen deliberately.

## Stop

Guide covers dialog/popover primitives; visual design of dialog content is the product's own brief (prompts/design.md).

## Conversion

Source is a markdown guide file in the GoogleChrome/modern-web-guidance repository (skill version 2026_11_26-0b45137d retrieved 2026-12-12); raw and stored markdown are the same bytes, quotes verbatim, whitespace collapsed.
