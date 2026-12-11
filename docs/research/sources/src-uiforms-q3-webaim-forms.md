# WebAIM: creating accessible forms

- locator-scope: archived extract for src-uiforms-q3-webaim-forms
- url: https://webaim.org/techniques/forms/
- fetched: 2026-12-12
- tier: T2 | kind: review | credibility: 0.7
- sha256: 9beae48b1c5fed9856b4a8d3ac30a29195f3709df06680623f8dd59eb9fd0cea
- raw: docs/research/sources/raw/src-uiforms-q3-webaim-forms.html | markdown: docs/research/sources/md/src-uiforms-q3-webaim-forms.md

## Passage 1
- locator: "Introduction"

> # Creating Accessible Forms General Form Accessibility ## Ensure Forms are Logical and Easy to Use Accessible forms are easy to understand, complete, and submit. Instructions, cues, required form fields, and field formatting requirements must be clearly identified to users. Error recovery must be intuitive and descriptive. Ensure that reading and navigation order are logical and intuitive. This can be problematic if layout tables are employed to create visual "columns." To check the linearized order of items on the page, try navigating your form with just the `Tab` key.

## Passage 2
- locator: "Labels"

> Forms that use JavaScript to manipulate form data, set focus, change form elements, or submit forms, can create interactions that only work with a mouse. Ensure that your web site forms can be understood and operated with the keyboard alone. ## Associate Form Labels with Controls A label describes the function of a form control (i.e., text area, checkbox, radio button, menu, etc.), and generally appears adjacent to it. Sighted users make the connection visually, but others cannot. The `<label>` element programmatically associates a text label to a form control, creating a connection in the code that doesn't rely on vision. ARIA labels (`aria-labelledby` and `aria-label` ) may be used when it is not possible to use `<label>` .

## Claim

Accessible forms make instructions, cues, required fields, and formatting requirements clear, identify errors descriptively for recovery, and tie a label to every control because sighted adjacency does not transfer to non-visual users.

## Stop

Technique guidance summary; the fetched page is concise relative to the linked WCAG criteria it references.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
