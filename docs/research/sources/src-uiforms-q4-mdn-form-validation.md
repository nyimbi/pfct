# MDN: form validation (native HTML validation and JavaScript enhancement)

- locator-scope: archived extract for src-uiforms-q4-mdn-form-validation
- url: https://developer.mozilla.org/en-US/docs/Learn/Forms/Form_validation
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: a90c46195a9871d6697029410b4136b911604ed1316e4514afa2704a2cf8baa4
- raw: docs/research/sources/raw/src-uiforms-q4-mdn-form-validation.html | markdown: docs/research/sources/md/src-uiforms-q4-mdn-form-validation.md

## Passage 1
- locator: "Introduction"

> ## Different types of client-side validation There are two different types of client-side validation that you'll encounter on the web: **HTML form validation**HTML form attributes can define which form controls are required and which format the user-entered data must be in to be valid.**JavaScript form validation**JavaScript is generally included to enhance or customize HTML form validation. Client-side validation can be accomplished with little to no JavaScript. HTML validation is faster than JavaScript, but is less customizable than JavaScript validation. It is generally recommended to begin your forms using robust HTML features, then enhance the user experience with JavaScript as needed. ## Using built-in form validation One of the most significant features of form controls is the ability to validate most user data without relying on JavaScript. This is done by using validation attributes on form elements.

## Passage 2
- locator: "Constraint validation API"

> If the element is invalid, this method also fires an`invalid` event on the element.`reportValidity()` : Reports invalid field(s) using events. This method is useful in combination with`preventDefault()` in an`onSubmit` event handler.`setCustomValidity(message)` : Adds a custom error message to the element; if you set a custom error message, the element is considered to be invalid, and the specified error is displayed. This lets you use JavaScript code to establish a validation failure other than those offered by the standard HTML validation constraints. The message is shown to the user when reporting the problem. #### Implementing a customized error message As you saw in the HTML validation constraint examples earlier, each time a user tries to submit an invalid form, the browser displays an error message.

## Claim

Start forms with native HTML validation (faster, less customizable), then enhance with JavaScript; setCustomValidity is the API that lets script impose failures beyond the built-in constraints.

## Stop

Reference documentation; performance wording (faster) is qualitative, and browser error-UI presentation varies by implementation.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
