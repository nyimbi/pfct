# USWDS form patterns (label, hint, error, and disabled-state guidance)

- locator-scope: archived extract for src-uiforms-q4-uswds-forms
- url: https://designsystem.digital.gov/components/form/
- fetched: 2026-12-12
- tier: T1 | kind: regulator | credibility: 0.9
- sha256: d48b887fdedd7f0ae89bcf5f1a649d999d9bc900396b5fdbc9c31ada6e2ef12d
- raw: docs/research/sources/raw/src-uiforms-q4-uswds-forms.html | markdown: docs/research/sources/md/src-uiforms-q4-uswds-forms.md

## Passage 1
- locator: "Form guidance (markup and order)"

> Components # Form A form allows users to enter information into a page. **Note:**If you are a building a form with multiple controls, also consider the accessibility guidelines on the “Form Templates” page. ## Accessibility guidance **Don’t control element order with CSS.**Display form controls in the same order in the HTML as they appear on screen. Don’t use CSS to rearrange the form controls. Screen readers narrate form elements in the order they appear in the HTML.**Align validation with inputs.**Visually align validation messages with the input fields so people using screen magnifiers can read them quickly.**Use proper markup.**Group each set of thematically related controls in a fieldset element.

## Passage 2
- locator: "Avoid disabled states"

> The question text and radio buttons are wrapped in a fieldset, with the question itself being inside the legend tag.**Embed multiple fieldsets and legends for more complex forms.****Use simple vertical layouts.**Keep your form blocks in a vertical pattern. This approach is ideal, from an accessibility standpoint, because of limited vision that makes it hard to scan from right to left. ## Disabled states for components in forms **Avoid disabled states, especially for text inputs.**Disabled states have low color contrast, do not offer meaningful feedback to screen reader users, and keyboard navigators can’t focus on them. These states can also be generally confusing to users. Instead, keep form elements enabled. Offer contextual helper text, tooltips, helpful error messages and inline validation to help people correct mistakes and move through the form.

## Claim

USWDS requires DOM order to match visual order, fieldset/legend grouping, validation messages aligned with inputs, and avoiding disabled states for text inputs because they are low-contrast, unfocusable, and give screen-reader users no feedback.

## Stop

U.S. federal design-system guidance; normative for US government services, portable as practice.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
