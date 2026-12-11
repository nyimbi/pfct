# Modern Web Guidance: Validate input after interaction (:user-invalid)

- locator-scope: archived extract for src-mwg-validate-after-interaction
- url: https://github.com/GoogleChrome/modern-web-guidance/blob/main/guides/forms/validate-input-after-interaction.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 82a6c3f553225e8d4122ef7d2dba83f0254224943420722ec38032c13b19d6d7
- raw: docs/research/sources/raw/src-mwg-validate-after-interaction.md | markdown: docs/research/sources/md/src-mwg-validate-after-interaction.md

## Passage 1
- locator: "The Problem/Solution (:user-invalid)"

> For example, as a user types an email address (e.g., "user@gm") or a password with complex requirements, the field is technically invalid until completion. Standard `:invalid` styling results in an error state appearing immediately, frustrating the user. ## The Solution The `:user-invalid` pseudo-class allows you to defer the error state until the user has "committed" to a value (by modifying and blurring the field) or attempted to submit the form. This ensures validation feedback is provided only after the user has finished interacting with the field. ### Implementation Strategy 1. **HTML Constraint**: DO use standard HTML5 attributes like `type="email"`, `pattern`, and `required` to trigger the browser's built-in validation logic.

## Passage 2
- locator: "Implementation Guide"

> ## The Solution The `:user-invalid` pseudo-class allows you to defer the error state until the user has "committed" to a value (by modifying and blurring the field) or attempted to submit the form. This ensures validation feedback is provided only after the user has finished interacting with the field. ### Implementation Strategy 1. **HTML Constraint**: DO use standard HTML5 attributes like `type="email"`, `pattern`, and `required` to trigger the browser's built-in validation logic. 2. **Visual Feedback**: DO use `:user-invalid` to apply error styling only after interaction. 3. **Positive Reinforcement**: DO optionally use `:user-valid` to give a green "success" indicator once the requirements are met.

## Claim

:user-invalid defers error styling until the user has committed to a value (modified and blurred) or attempted submit, so feedback arrives only after interaction finishes.

## Stop

Guide focuses on the :user-invalid mechanism; wording and placement rules live in the forms guide and ui-ux-forms topic.

## Conversion

Source is a markdown guide file in the GoogleChrome/modern-web-guidance repository (skill version 2026_11_26-0b45137d retrieved 2026-12-12); raw and stored markdown are the same bytes, quotes verbatim, whitespace collapsed.
