# MDN: ValidityState (constraint validation states)

- locator-scope: archived extract for src-uiforms-q4-mdn-validity
- url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.6
- sha256: 6bc50322cf4225ed5074814c9d88af7331a91b571b4dbe285e5e5834df996a8f
- raw: docs/research/sources/raw/src-uiforms-q4-mdn-validity.html | markdown: docs/research/sources/md/src-uiforms-q4-mdn-validity.md

## Passage 1
- locator: "Description"

> ## Baseline Widely available This feature is well established and works across many devices and browser versions. It’s been available across browsers since July 2015. The ** ValidityState** interface represents the *validity states*that an element can be in, with respect to constraint validation. Together, they help explain why an element's value fails to validate, if it's not valid. ## Instance properties Each validity state is represented by a Boolean property. A value of `true` indicates that the corresponding validation constraint has failed, except for the `valid` property, which is `true` when the element's value obeys all constraints. `badInput` Read only- A boolean value that is `true` if the user has provided input that the browser is unable to convert.

## Passage 2
- locator: "Validity concepts"

> The ** ValidityState** interface represents the *validity states*that an element can be in, with respect to constraint validation. Together, they help explain why an element's value fails to validate, if it's not valid. ## Instance properties Each validity state is represented by a Boolean property. A value of `true` indicates that the corresponding validation constraint has failed, except for the `valid` property, which is `true` when the element's value obeys all constraints. `badInput` Read only- A boolean value that is `true` if the user has provided input that the browser is unable to convert. `customError` Read only- A boolean value indicating whether the element's custom validity message has been set to a non-empty string by calling the element's `setCustomValidity()` method.

## Claim

ValidityState enumerates the constraint-validation states an element can be in, so script can explain exactly why a value fails to validate.

## Stop

API reference; it defines state semantics, not validation timing or message wording practice.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion, whitespace collapsed.
