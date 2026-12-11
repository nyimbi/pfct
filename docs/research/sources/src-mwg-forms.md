# Modern Web Guidance: Forms (constraints, validation timing, focus)

- locator-scope: archived extract for src-mwg-forms
- url: https://github.com/GoogleChrome/modern-web-guidance/blob/main/guides/forms/forms.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 520189142652662313fd4107ee20232cddc89f33a9e99dedb8d789275367f9c3
- raw: docs/research/sources/raw/src-mwg-forms.md | markdown: docs/research/sources/md/src-mwg-forms.md

## Passage 1
- locator: "Constraints and Validation"

> - **DO** use CSS pseudo-classes `:user-invalid` for non-intrusive styling. - **DO** use the ValidityState API (`setCustomValidity`) for custom messaging and write clear error messages that explain how to fix the issue. - **DO** move focus to the first invalid field (or an error summary) when a form submission fails validation. - **DON'T** use the raw `:invalid` CSS pseudo-class alone for error styling to ensure empty required fields are not marked as invalid before the user interacts with the form. - **DON'T** disable submit buttons to block validation; let users submit and highlight errors. However, **DO** disable the button *after* a valid submission is clicked to prevent double-posts.

## Passage 2
- locator: "Constraints and Validation (DON'Ts)"

> - **DON'T** disable submit buttons to block validation; let users submit and highlight errors. However, **DO** disable the button *after* a valid submission is clicked to prevent double-posts. - **DON'T** trigger validation errors or `aria-live` error announcements on every keystroke while the user is typing (validate on submit or `blur`, and clear errors on `input` once resolved). ### Code Example ```html <label for="code">Activation Code (4 digits):</label> <input type="text" id="code" name="code" required pattern="\d{4}"> <script> const input = document.getElementById('code'); input.addEventListener('invalid', () => { input.setCustomValidity('Please enter exactly 4 digits.'); }); input.addEventListener('input', () => { input.setCustomValidity(''); }); </script> ``` ### Validation Event Timing Matrix | Event Trigger | Phase | Action Allowed | UX / Accessibility Logic | | :--- | :--- | :--- | :--- | | **`input`** | Active Typing | **Clear** existing errors only.

## Claim

Validation runs on blur and submit (never announced on every keystroke), errors clear on input once resolved, submit failure moves focus to the first invalid field or error summary, and native constraints come first.

## Stop

Guide is vanilla HTML/CSS/JS; framework adaptations (types, SSR) are the skill's application notes, not this file's content.

## Conversion

Source is a markdown guide file in the GoogleChrome/modern-web-guidance repository (skill version 2026_11_26-0b45137d retrieved 2026-12-12); raw and stored markdown are the same bytes, quotes verbatim, whitespace collapsed.
