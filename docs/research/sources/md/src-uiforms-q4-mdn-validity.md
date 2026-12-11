# ValidityState

##
Baseline
Widely available

This feature is well established and works across many devices and browser versions. It’s been available across browsers since July 2015.

The ** ValidityState** interface represents the

*validity states*that an element can be in, with respect to constraint validation. Together, they help explain why an element's value fails to validate, if it's not valid.

## Instance properties

Each validity state is represented by a Boolean property. A value of `true`

indicates that the corresponding validation constraint has failed, except for the `valid`

property, which is `true`

when the element's value obeys all constraints.

`badInput`

Read only-
A boolean value that is

`true`

if the user has provided input that the browser is unable to convert. `customError`

Read only-
A boolean value indicating whether the element's custom validity message has been set to a non-empty string by calling the element's

`setCustomValidity()`

method. `patternMismatch`

Read only-
A boolean value that is

`true`

if the value does not match the specified`pattern`

, and`false`

if it does match. If`true`

, the element matches the`:invalid`

CSS pseudo-class. `rangeOverflow`

Read only-
A boolean value that is

`true`

if the value is greater than the maximum specified by the`max`

attribute, or`false`

if it is less than or equal to the maximum. If`true`

, the element matches the`:invalid`

and`:out-of-range`

and CSS pseudo-classes. `rangeUnderflow`

Read only-
A boolean value that is

`true`

if the value is less than the minimum specified by the`min`

attribute, or`false`

if it is greater than or equal to the minimum. If`true`

, the element matches the`:invalid`

and`:out-of-range`

CSS pseudo-classes. `stepMismatch`

Read only-
A boolean value that is

`true`

if the value does not fit the rules determined by the`step`

attribute (that is, it's not evenly divisible by the step value), or`false`

if it does fit the step rule. If`true`

, the element matches the`:invalid`

CSS pseudo-class. `tooLong`

Read only-
A boolean value that is

`true`

if the value exceeds the specified`maxlength`

for`HTMLInputElement`

or`HTMLTextAreaElement`

objects, or`false`

if its length is less than or equal to the maximum length.*Note: This property is never*If`true`

in Gecko, because elements' values are prevented from being longer than`maxlength`

.`true`

, the element matches the`:invalid`

and`:out-of-range`

CSS pseudo-classes. `tooShort`

Read only-
A boolean value that is

`true`

if the value fails to meet the specified`minlength`

for`HTMLInputElement`

or`HTMLTextAreaElement`

objects, or`false`

if its length is greater than or equal to the minimum length. If`true`

, the element matches the`:invalid`

and`:out-of-range`

CSS pseudo-classes. `typeMismatch`

Read only-
A boolean value that is

`true`

if the value is not in the required syntax (when`type`

is`email`

or`url`

), or`false`

if the syntax is correct. If`true`

, the element matches the`:invalid`

CSS pseudo-class. `valid`

Read only-
A boolean value that is

`true`

if the element meets all its validation constraints, and is therefore considered to be valid, or`false`

if it fails any constraint. If`true`

, the element matches the`:valid`

CSS pseudo-class; the`:invalid`

CSS pseudo-class otherwise. `valueMissing`

Read only-
A boolean value that is

`true`

if the element has a`required`

attribute, but no value, or`false`

otherwise. If`true`

, the element matches the`:invalid`

CSS pseudo-class.

## Specifications

| Specification |
|---|
| HTML> # validitystate> |