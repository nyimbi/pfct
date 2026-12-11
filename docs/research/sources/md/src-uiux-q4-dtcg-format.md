Copyright © 2025 the Contributors to the Design Tokens Resolver Module 2025.10 Specification, published by the Design Tokens Community Group under the W3C Community Final Specification Agreement (FSA). A human-readable summary is available.

This document describes the technical specification for a file format to exchange design tokens between different tools.

This specification was published by the Design Tokens Community Group. It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the W3C Community Final Specification Agreement (FSA) other conditions apply. Learn more about W3C Community and Business Groups.

This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C Community Group reports and the latest revision of this report can be found in the W3C Community Group reports index at https://www.w3.org/community/reports/.

This document was published by the DTCG as a Candidate Recommendation following the definitions provided by the W3C process. Contributions to this draft are governed by Community Contributor License Agreement (CLA), as specified by the W3C Community Group Process.

While not a W3C recommendation, this classification is intended to clarify that, after extensive consensus-building, this specification is intended for implementation.

**This specification is considered stable**. Further
updates will be provided in superseding specifications.

GitHub Issues are preferred for discussion of this specification.

As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative. Everything else in this specification is normative.

The key words *MAY*, *MUST*, *MUST NOT*, *SHOULD*, and *SHOULD NOT* in this document
are to be interpreted as described in
BCP 14
[RFC2119] [RFC8174]
when, and only when, they appear in all
capitals, as shown here.

*This section is non-normative.*

Design tokens are a methodology for expressing design decisions in a platform-agnostic way so that they can be shared across different disciplines, tools, and technologies. They help establish a common vocabulary across organizations.

There is a growing ecosystem of tools for design system maintainers and consumers that incorporate design token functionality, or would benefit from doing so:

It is often desirable for design system teams to integrate such tools together, so that design token data can flow between design and development tools.

For example:

While many tools now offer APIs to access design tokens or the ability to export design tokens as a file, these are all tool-specific. The burden is therefore on design system teams to create and maintain their own, bespoke "glue" code or workflows. Furthermore, if teams want to migrate to different tools, they will need to update those integrations.

This specification aims to facilitate better interoperability between tools and thus lower the work design system teams need to do to integrate them by defining a standard file format for expressing design token data.

These definitions are focused on the technical aspects of the specification, aimed at implementers such as design tool vendors. Definitions for designers and developers are available at designtokens.org.

A (Design) Token is information associated with a human readable name, at minimum a name/value pair.

For example:

`color-text-primary: #000000;`

`font-size-heading-level-1: 44px;`

The name may be associated with additional Token Properties.

Information associated with a token name.

For example:

Additional metadata may be added by tools and design systems to extend the format as needed.

A design tool is a tool for visual design creation and editing.

For example:

Design token translation tools translate token data from one format to another.

For example:

A documentation tool is a tool for documenting design tokens usage.

For example:

A token's type is a predefined categorization applied to the token's value.

For example:

Token tools can use Types to infer the purpose of a token.

For example:

A group is a set of tokens belonging to a specific category.

For example:

Groups are arbitrary and tools *SHOULD NOT* use them to infer the type or purpose of design tokens.

A design token's value can be a reference to another token. The same value can have multiple names or *aliases*.

The following Sass example illustrates this concept:

```
$color-palette-black: #000000;
$color-text-primary: $color-palette-black;
```


The value of `$color-text-primary`

is `#000000`

, because `$color-text-primary`

*references $color-palette-black*. We can also say

`$color-text-primary`

is an `$color-palette-black.`

A design token whose value is made up of multiple, named child values. Composite tokens are useful for closely related style properties that are always applied together. For example, a typography style might be made up of a font name, font size, line height, and color.

Here's an example of a composite shadow token:

```
{
"shadow-token": {
"$type": "shadow",
"$value": {
"color": {
"$type": "color",
"$value": {
"colorSpace": "srgb",
"components": [0, 0, 0],
"alpha": 0.5,
"hex": "#000000"
}
},
"offsetX": { "value": 0.5, "unit": "rem" },
"offsetY": { "value": 0.5, "unit": "rem" },
"blur": { "value": 1.5, "unit": "rem" },
"spread": { "value": 0, "unit": "rem" }
}
}
}
```


Design token files are JSON (https://www.json.org/) files that adhere to the structure described in this specification.

JSON was chosen as an interchange format on the basis of:

When serving design token files via HTTP / HTTPS or in any other scenario where a media type (formerly known as MIME type) needs to be specified, the following MIME type *SHOULD* be used for design token files:

`application/design-tokens+json`

However, since every design token file is a valid JSON file, they *MAY* be served using the JSON media type: `application/json`

. The above, more specific media type is preferred and *SHOULD* be used wherever possible.

Tools that can open design token files *MUST* support both media types.

When saving design token files on a local file system, it can be useful to have a distinct file extension as this makes them easier to spot in file browsers. It may also help to associate a file icon and a preferred application for opening those files. The following file extensions are recommended by this spec:

`.tokens`

`.tokens.json`

The former is more succinct. However, until this format is widely adopted and supported, the latter might be useful to make design token files open in users' preferred JSON editors.

Tools that can open design token files *MAY* filter available files (e.g. in an open file dialog) to only show ones using those extensions. It is recommended to also provide users with a way of opening files that do not use those extensions (e.g. a "show all files" option or similar).

Tools that can save design token files *SHOULD* append one of the recommended file extensions to the filename when saving.

The group is currently exploring the addition of a JSON Schema to support the spec.

A concern about file size limitations of JSON files was raised by one of the vendors. The working group continues to gather feedback about any limitations the JSON format imposes.

An object with a ** $value** property is a token. Thus,

`$value`

is a reserved word in our spec, meaning you can't have a token whose name is "$value". The parent object's key is the token name.A token's name *MUST* be a valid JSON string as defined in [RFC8259].

The example above therefore defines 1 design token with the following properties:

Name and value are both **required**.

Token names are case-sensitive, so the following example with 2 tokens in the same group whose names only differ in case is valid:

However, some tools *MAY* need to transform names when exporting to other languages or displaying names to the user, so having token names that differ only in case is likely to cause identical and undesirable duplicates in the output. For example, a translation tool that converts these tokens to Sass code would generate problematic output like this:

Tools *MAY* display a warning when token names differ only by case.

All properties defined by this format are prefixed with the dollar sign (`$`

). This convention will also be used for any new properties introduced by future versions of this spec. Therefore, token and group names *MUST NOT* begin with the `$`

character.

Furthermore, due to the syntax used for token aliases the following characters *MUST NOT* be used anywhere in a token or group name:

`{`

(left curly bracket)`}`

(right curly bracket)`.`

(period)While `$value`

is the only required property for a token, a number of additional properties *MAY* be added:

A plain text description explaining the token's purpose can be provided via the optional `$description`

property. Tools *MAY* use the description in various ways.

For example:

The value of the `$description`

property *MUST* be a plain JSON string, for example:

Design tokens always have an unambiguous type, so that tools can reliably interpret their value.

A token's type can be specified by the optional `$type`

property. If the `$type`

property is not set on a token, then the token's type *MUST* be determined as follows:

`$type`

property, then the token's type is inherited from the closest parent group with a `$type`

property.`$type`

property, the token's type cannot be determined and the token Tools *MUST NOT* attempt to guess the type of a token by inspecting the contents of its value.

The `$type`

property can be set on different levels:

The `$type`

property *MUST* be a plain JSON string, whose value is one of the values specified in this specification's respective type definitions. The value of `$type`

is case-sensitive.

For example:

The optional ** $extensions** property is an object where tools

In order to maintain interoperability between tools that support this format, teams and tools *SHOULD* restrict their usage of extension data to optional meta-data that is not crucial to understanding that token's value.

Tool vendors are encouraged to publicly share specifications of their extension data wherever possible. That way other tools can add support for them without needing to reverse engineer the extension data. Popular extensions could also be incorporated as standardized features in future revisions of this specification.

The extensions section is not limited to vendors. All token users can add additional data in this section for their own purposes.

The ** $deprecated** property

| Value | Explanation |
|---|---|
`true` |
This token is deprecated (no explanation provided). |
`String` |
This token is deprecated AND this is an explanation. |
`false` |
This token is NOT deprecated (may override group defaults). |

Tool makers *MAY* augment the string when it contains aliases such as the one given as an example. A tool could potentially resolve the token, and link to docs, code, or render a visual representation of it and link to the new token inside a UI. For example, “Please use {button.activeBorder} instead“ could be output in JS as:

Or

Groups organize design tokens into logical collections and provide a hierarchical structure for token files. Groups are arbitrary and tools *SHOULD NOT* use them to infer the type or purpose of design tokens.

A group is identified as a JSON object that does NOT contain a `$value`

property. Groups *MAY* contain:

`$value`

property`$value`

property`$`

(e.g., `$description`

, `$type`

)**Important:** The presence of a `$value`

property definitively identifies an object as a token. If an object contains both `$value`

and child tokens/groups, this creates an invalid structure where the object cannot be both a token and a group simultaneously. Tools *MUST* report this as an error.

Groups *MAY* contain a **root token** alongside child tokens and nested groups. A root token provides a base value for the group while allowing for variants or extensions.

Groups support root tokens using the reserved name `$root`

as the token name:

**Rationale:** Using `$root`

as a reserved token name eliminates ambiguity between group references and token references while maintaining clear, explicit syntax. The `$`

prefix prevents naming conflicts with user-defined tokens and aligns with other reserved properties in the specification.

Groups *MAY* include the following properties:

| Property | Required | Description |
|---|---|---|
`$description` |
No | A plain JSON string describing the group's purpose |
`$type` |
No | Acts as a default type for tokens within the group that do not explicitly declare their own type. Type inheritance applies to nested groups and their tokens unless overridden |
`$extends` |
No | Inherits tokens and properties from another group. See Extending Groups for details |
`$deprecated` |
No | Marks the group as deprecated. Value can be `true` , `false` , or a string explanation |
`$extensions` |
No | Vendor-specific extensions where tools MAY add proprietary data |

Groups *MAY* include an optional `$deprecated`

property to mark the entire group as deprecated. This extends to all child tokens within the group unless explicitly overridden.

| Value | Explanation |
|---|---|
`true` |
This group is deprecated (no explanation provided) |
`string` |
This group is deprecated AND this is an explanation |
`false` |
This group is NOT deprecated (may override parent group defaults) |

Groups *MAY* include an optional `$extensions`

property where tools *MAY* add proprietary, user-, team- or vendor-specific data. Each tool *MUST* use a vendor-specific key whose value *MAY* be any valid JSON data.

Groups *MAY* include an optional `$extends`

property to inherit tokens and properties from another group. `$extends`

*MUST NOT* reference a token. The `$extends`

property is syntactic sugar for JSON Schema's `$ref`

keyword and follows the same semantic behavior as defined in [json-schema-2020-12].

The `$extends`

property is semantically equivalent to JSON Schema's `$ref`

keyword as specified in [json-schema-2020-12] and later versions. The following two group definitions are functionally identical:

**Using $extends (Design Token syntax):**

```
{
"button-primary": {
"$extends": "{button}",
"background": {
"$value": {
"colorSpace": "srgb",
"components": [0.8, 0, 0.4],
"hex": "#cc0066"
}
},
"focus": {
"$value": {
"colorSpace": "srgb",
"components": [1, 0.2, 0.6],
"hex": "#ff3399"
}
}
}
}
```


**Using $ref (JSON Schema syntax):**

```
{
"button-primary": {
"$ref": "#/button",
"background": {
"$value": {
"colorSpace": "srgb",
"components": [0.8, 0, 0.4],
"hex": "#cc0066"
}
},
"focus": {
"$value": {
"colorSpace": "srgb",
"components": [1, 0.2, 0.6],
"hex": "#ff3399"
}
}
}
}
```


Extension resolution follows a straightforward process:

`$extends`

reference to locate the target groupThis creates a new resolved group that combines inherited and local content according to the override rules above.

Group extension follows **deep merge** behavior where local properties override inherited properties at the same path:

**Override Rules:**

**Result for input-amount:**

| Token | Final Value |
|---|---|
`field.width` |
`"100px"` (local override wins) |
`field.background` |
`{"colorSpace": "srgb", "components": [1, 1, 1], "hex": "#ffffff"}` (inherited, no local override) |

**Multi-level Override Example:**

**Result for extended:**

| Token | Final Value | Source |
|---|---|---|
`extended.color` |
`#e60d00` |
overridden |
`extended.spacing` |
`16px` |
inherited |
`extended.border` |
`1px solid #e60d00` |
added |

Groups *MUST NOT* create circular inheritance chains. The following patterns are **invalid**:

**Valid inheritance patterns:**

`$extends`

supports the same reference formats as design token aliases.

`$extends`

error handling follows JSON Schema `$ref`

error patterns:

Tools *MUST* implement the same error detection and reporting patterns used by JSON Schema validators for `$ref`

resolution.

Tools implementing design token parsing *MAY* choose to:

`$ref`

:`$extends`

to standard JSON Schema `$ref`

syntax and use existing JSON Schema libraries for validation`$extends`

directly using the same algorithms as JSON Schema `$ref`

processingRegardless of implementation approach, the semantic behavior *MUST* be equivalent to JSON Schema `$ref`

as specified in JSON Schema 2020-12 or later.

This specification defines `$extends`

as syntactic sugar for JSON Schema's `$ref`

keyword, providing design token-specific reference syntax while maintaining equivalent behavior. The deep merge semantics described above align with how JSON Schema 2020-12 handles `$ref`

with sibling properties.

For implementers familiar with JSON Schema, the `$extends`

behavior is equivalent to:

`"$extends": "{group}"`

to `"$ref": "#/group"`

`$ref`

resolution with sibling property evaluationTools implementing this specification *MAY* choose to:

`$extends`

to `$ref`

and use JSON Schema librariesRegardless of implementation approach, the user-visible behavior *MUST* match the deep merge semantics described in this specification.

Groups *MAY* be empty (contain no tokens or nested groups). While they may appear to serve no immediate purpose, they:

`$description`

, `$extensions`

)The current token reference syntax using curly braces (`{group.token}`

) is maintained for backward compatibility and developer ergonomics. However, tools *MAY* also support JSON Pointer notation for advanced use cases.

Tools *MUST* support JSON Pointer references as defined by [rfc6901], using the `$ref`

property:

When processing groups, tools *MUST* follow this resolution order:

`$value`

properties`$root`

names`$extends`

(if not overridden)Token paths are constructed by concatenating group names and token names with periods (`.`

). The reserved token name `$root`

is included in the path to maintain explicit, unambiguous references.

Examples:

| Location | Path | Notes |
|---|---|---|
`/color/accent/$root` |
`color.accent.$root` |
Token path |
`/color/accent/light` |
`color.accent.light` |
Token path |
`/color/accent` |
— | Invalid for token resolution, valid for groups |

Type resolution follows these rules in order of precedence:

`$type`

property`$type`

property`$type`

property**Type Resolution with Extensions:**
Since `$extends`

follows JSON Schema `$ref`

semantics, type inheritance behavior is determined by constraint validation rather than explicit merge rules. Local type constraints are evaluated alongside inherited constraints according to JSON Schema validation patterns.

In this example, the group `extended`

must satisfy both its local `$type: "dimension"`

constraint and any applicable constraints from the referenced `base`

group, following JSON Schema constraint resolution rules.

Tools *MUST* detect and throw an error on circular references in:

`{token}`

references)`$extends`

references)`$ref`

properties, if supported)Circular reference detection for `$extends`

follows the same requirements as JSON Schema `$ref`

circular reference detection. Tools *SHOULD* implement the same algorithms used by JSON Schema validators for cycle detection.

Tools *MUST* report this as an error affecting groups `a`

, `b`

, and `c`

.

This specification is designed to be backward compatible with existing design token files. Tools implementing this specification:

**Resolved tokens:**

`{input-amount.field.width}`

→ `{ "value": 100, "unit": "px" }`

(overridden)`{input-amount.field.background}`

→ `#ffffff`

(inherited from input)This demonstrates the key use case where a component extends a base component but overrides specific tokens while inheriting others.

This structure creates tokens accessible as:

| Token Reference | Resolved Value |
|---|---|
`{color.brand.$root}` |
`{"colorSpace": "srgb", "components": [0, 0.4, 0.8], "hex": "#0066cc"}` |
`{color.brand.strong}` |
`{"colorSpace": "srgb", "components": [0.2, 0.533, 0.867], "hex": "#3388dd"}` |
`{color.semantic.success.$root}` |
`{"colorSpace": "srgb", "components": [0, 0.8, 0.4], "hex": "#00cc66"}` |
`{color.semantic.error.subdued}` |
`{"colorSpace": "srgb", "components": [0.6, 0, 0], "hex": "#990000"}` |

Tools that let users pick or edit tokens via a GUI *MAY* use the grouping structure to display a suitable form of progressive disclosure, such as a collapsible tree view.

Token names are not guaranteed to be unique within the same file. The same name can be used in different groups. Also, translation tools *MAY* need to export design tokens in a uniquely identifiable way, such as variables in code. Translation tools *SHOULD* therefore use design tokens' paths as these *are* unique within a file.

For example, a translation tool like Style Dictionary might use the following design token file:

...and output it as Sass variables like so by concatenating the path to create variable names:

Instead of having explicit values, tokens can reference the value of another token. To put it another way, a token can be an alias for another token. This spec considers the terms "alias" and "reference" to be synonyms and uses them interchangeably.

Aliases are useful for:

Design tokens support two distinct syntaxes for referencing content within token files:

The curly brace syntax is specifically designed for referencing **complete token values** and always resolves to the `$value`

property of the target token.

In this example, `{colors.blue}`

resolves to the entire color object `{"colorSpace": "srgb", "components": [0, 0.4, 0.8], "hex": "#0066cc"}`

.

**Important:** Curly brace references can ONLY target complete tokens (objects with `$value`

properties), not individual properties within token values or arbitrary document locations.

For advanced use cases requiring access to specific properties within token values or other parts of the document structure, tokens *MUST* support JSON Pointer notation as defined by [rfc6901], using the `$ref`

property. Tools implementing this specification *MUST* support JSON Pointer syntax.

In this example:

`"$ref": "#/colors/blue/$value"`

is equivalent to `"{colors.blue}"`

`"$ref": "#/colors/blue/$value/components/0"`

accesses just the red component (0) of the blue color**Key Differences:**

| Aspect | Curly Brace `{token}` |
JSON Pointer `$ref` |
|---|---|---|
Targets |
Complete tokens only | Any document location |
Implicit path |
Always appends `/$value` |
Explicit full path required |
Use case |
Token-to-token references | Property-level references |
Syntax |
`{group.token}` |
`#/group/token/$value` |

When a tool needs the actual value of a token it *MUST* resolve the reference - i.e. lookup the token being referenced and fetch its value. Tools *SHOULD* preserve references and therefore only resolve them whenever the actual value needs to be retrieved. For instance, in a design tool, changes to the value of a token being referenced by aliases *SHOULD* be reflected wherever those aliases are being used.

**For Curly Brace References:**

`{group.token}`

`["group", "token"]`

`$value`

property`$value`

content**For JSON Pointer References:**

`#/path/to/target`

`~0`

, `~1`

)Aliases *MAY* reference other aliases. In this case, tools *MUST* follow each reference until they find a token with an explicit value.

In this example, `{semantic.link}`

resolves to the same color value as `{base.primary}`

by following the chain: `semantic.link`

→ `semantic.brand`

→ `base.primary`

.

References *MUST NOT* be circular. If a design token file contains circular references, then the value of all tokens in that chain is unknown and an appropriate error or warning message *SHOULD* be displayed to the user.

Tools *MUST* detect and report this as an error affecting all tokens in the circular chain.

JSON Pointer syntax enables references to specific properties within composite tokens, not just entire token values. This enables fine-grained reuse of token components while maintaining semantic relationships.

**Important:** Property-level references require JSON Pointer syntax (`$ref`

) and cannot be expressed using curly brace syntax.

In this example:

`layout.small`

uses the same numeric value as `base.spacing`

(16) but with a different unit (`rem`

)`layout.large`

uses the same unit as `base.spacing`

(`px`

) but with a different numeric value (32)In this example:

`fontFamily`

and `lineHeight`

from `base.text`

`fontSize`

and `fontWeight`

JSON Pointer syntax provides direct access to any location within the design token document structure, following standard JSON Pointer rules as defined by [rfc6901].

`#/`

(refers to the document root)`/`

separates each level (e.g., `#/group/token/$value`

)`#/color/$value/components/0`

)`~`

becomes `~0`

`/`

becomes `~1`

Since design tokens store their values in `$value`

properties, JSON Pointer paths to token values follow a predictable pattern:

| JSON Pointer | Equivalent Curly Brace Reference | Description |
|---|---|---|
`#/colors/blue/$value` |
`{colors.blue}` |
Complete token value |
`#/colors/blue/$value/hex` |
N/A | Hex property of color |
`#/colors/blue/$value/components/0` |
N/A | First component of color |
`#/colors/blue/$type` |
N/A | Token type metadata |

`#/path/to/target`

`~0`

, `~1`

)`{group.token}`

`["group", "token"]`

`$value`

property`$value`

contentTools *MUST* report errors for:

| Token Path | JSON Pointer | Curly Brace Syntax |
|---|---|---|
| Root token "primary" | `#/primary` |
`{primary}` |
| Nested token | `#/colors/blue` |
`{colors.blue}` |
| Array element | `#/color/components/0` |
not supported |
| Property with space | `#/brand colors/primary` |
`{brand colors.primary}` |
| Property with slash | `#/my~1group/token` |
`{my/group.token}` |

**Clear resolution:**

| Reference | Result | Notes |
|---|---|---|
`#/ambiguous/data/0` |
`10` |
JSON Pointer array index |
`{ambiguous.metadata.0}` |
`"Info about first item"` |
curly brace object property |
`{ambiguous.data.0}` |
Error | curly braces cannot access array indices |
`{ambiguous.metadata.2}` |
Error | property "2" doesn't exist |

Tools *MUST* report errors for:

The reference syntax defined in this specification provides compatibility with JSON Schema patterns while serving the specific needs of design token authoring:

**Important:** While JSON Pointer references (`$ref`

) in design tokens follow the same syntax as JSON Schema `$ref`

, curly brace references (`{token}`

) are design token-specific and provide different semantics (automatic `$value`

resolution and token-only targeting) compared to standard JSON Schema references.

*This specification provides a flexible, standards-based approach to token references that balances author ergonomics with technical precision, enabling both simple token aliases and sophisticated property-level relationships.*

Many tools need to know what kind of value a given token represents to process it sensibly. Translation tools *MAY* need to convert or format tokens differently depending on their type. Design tools *MAY* present the user with different kinds of input when editing tokens of a certain type (such as color picker, slider, text input, etc.). Style guide generators *MAY* use different kinds of previews for different types of tokens.

This spec defines a number of design-focused types and every design token *MUST* use one of these types. Furthermore, that token's value *MUST* then follow rules and syntax for the chosen type as defined by this spec.

A token's type can be set directly by giving it a `$type`

property specifying the chosen type. Alternatively, it can inherit a type from one of its parent groups, or be an alias of a token that has the desired type.

If no explicit type has been set for a token, tools *MUST* consider the token invalid and not attempt to infer any other type from the value.

If an explicit type is set, but the value does not match the expected syntax then that token is invalid and an appropriate error *SHOULD* be displayed to the user. To put it another way, the `$type`

property is a declaration of what kind of values are permissible for the token. (This is similar to typing in programming languages like Java or TypeScript, where a value not compatible with the declared type causes a compilation error).

Represents a color in the UI. For details on how to represent colors, see the Color module.

Represents an amount of distance in a single dimension in the UI, such as a position, width, height, radius, or thickness. The `$type`

property *MUST* be set to the string `dimension`

. The value *MUST* be an object containing a numeric `value`

(integer or floating-point) and `unit`

of measurement (`"px"`

or `"rem"`

).

| Key | Type | Required | Description |
|---|---|---|---|
`value` |
`number` |
Y | An integer or floating-point value representing the numeric value. |
`unit` |
`string` |
Y | Unit of distance. Supported values: `"px"` , `"rem"` . |

For example:

`$value.unit`

may only be `"px"`

or `"rem"`

.`dp`

and iOS is `pt`

. Translation tools `$value.unit`

is still required even if `$value.value`

is `0`

.A naive approach like the one below may be appropriate for the first stage of the specification, but this could be more complicated than it seems due to platform/OS/browser restrictions.

Represents a font name or an array of font names (ordered from most to least preferred). The `$type`

property *MUST* be set to the string `fontFamily`

. The value *MUST* either be a string value containing a single font name or an array of strings, each being a single font name.

For example:

Represents a font weight. The `$type`

property *MUST* be set to the string `fontWeight`

. The value must either be a number value in the range [1, 1000] or one of the pre-defined string values defined in the table below.

Lower numbers represent lighter weights, and higher numbers represent thicker weights, as per the OpenType `wght`

tag specification. The pre-defined string values are aliases for specific numeric values. For example `100`

, `"thin"`

and `"hairline"`

are all the exact same value.

| numeric value | string value aliases |
|---|---|
`100` |
`thin` , `hairline` |
`200` |
`extra-light` , `ultra-light` |
`300` |
`light` |
`400` |
`normal` , `regular` , `book` |
`500` |
`medium` |
`600` |
`semi-bold` , `demi-bold` |
`700` |
`bold` |
`800` |
`extra-bold` , `ultra-bold` |
`900` |
`black` , `heavy` |
`950` |
`extra-black` , `ultra-black` |

Number values outside of the [1, 1000] range and any other string values, including ones that differ only in case, are invalid and *MUST* be rejected by tools.

Example:

Represents the length of time in milliseconds an animation or animation cycle takes to complete, such as 200 milliseconds. The `$type`

property *MUST* be set to the string `duration`

. The value *MUST* be an object containing a numeric `value`

(either integer or floating-point) and a `unit`

of milliseconds (`"ms"`

) or seconds (`"s"`

). A millisecond is a unit of time equal to one thousandth of a second.

| Key | Type | Required | Description |
|---|---|---|---|
`value` |
`number` |
Y | An integer or floating-point value representing the numeric value. |
`unit` |
`string` |
Y | Unit of time. Supported values: `"ms"` (millisecond), `"s"` (second). |

For example:

`$value.unit`

may only be `"ms"`

or `"s"`

Represents how the value of an animated property progresses towards completion over the duration of an animation, effectively creating visual effects such as acceleration, deceleration, and bounce. The `$type`

property *MUST* be set to the string `cubicBezier`

. The value *MUST* be an array containing four numbers. These numbers represent two points (P1, P2) with one x coordinate and one y coordinate each [P1x, P1y, P2x, P2y]. The y coordinates of P1 and P2 can be any real number in the range [-∞, ∞], but the x coordinates are restricted to the range [0, 1].

For example:

Represents a number. Numbers can be positive, negative and have fractions. Example uses for number tokens are gradient stop positions or unitless line heights. The `$type`

property *MUST* be set to the string `number`

. The value *MUST* be a JSON number value.

*This section is non-normative.*

Types still to be documented here are likely to include:

The types defined in the previous chapters such as color and dimension all have singular values. For example, the value of a color token is *one* color. However, there are other aspects of UI designs that are a combination of multiple values. For instance, a shadow style is a combination of a color, X & Y offsets, a blur radius and a spread radius.

Every shadow style has the exact same parts (color, X & Y offsets, etc.), but their respective values will differ. Furthermore, each part's value (which is also known as a "sub-value") is always of the same type. A shadow's color must always be a color value, its X offset must always be a dimension value, and so on. Shadow styles are therefore combinations of values *that follow a pre-defined structure*. In other words, shadow styles are themselves a type. Types like this are called **composite types**.

Specifically, a composite type has the following characteristics:

`color`

values) or references to other design tokens that have the sub-value's type (e.g. `"{some.other.token}"`

).When a composite type contains array properties, each element in the array may be either an explicit value or a reference to a token of the appropriate type. References in arrays resolve to single values and do not cause array expansion or flattening. This allows for flexible composition where some array elements are references while others are explicit values.

Array aliasing follows these principles:

For example, a shadow token with an array value can mix references to other shadow tokens with explicit shadow objects:

```
{
"layered-shadow": {
"$type": "shadow",
"$value": [
"{base.shadow}",
{
"color": "{brand.accent}",
"offsetX": { "value": 4, "unit": "px" },
"offsetY": { "value": 4, "unit": "px" },
"blur": { "value": 8, "unit": "px" },
"spread": { "value": 0, "unit": "px" }
}
]
}
}
```


A design token whose type happens to be a composite type is sometimes also called a composite (design) token. Besides their type, there is nothing special about composite tokens. They can have all the other additional properties like `$description`

or `$extensions`

. They can also be referenced by other design tokens.

At first glance, groups and composite tokens might look very similar. However, they are intended to solve different problems and therefore have some important differences:

Represents the style applied to lines or borders. The `$type`

property *MUST* be set to the string `strokeStyle`

. The value *MUST* be either:

`stroke-linejoin`

, `stroke-miterlimit`

and `stroke-dashoffset`

attributes)?
String stroke style values *MUST* be set to one of the following, pre-defined values:

`solid`

`dashed`

`dotted`

`double`

`groove`

`ridge`

`outset`

`inset`

These values have the same meaning as the equivalent "line style" values in CSS. As per the CSS spec, their exact rendering is therefore implementation specific. For example, the length of dashes and gaps in the `dashed`

style may vary between different tools.

Object stroke style values *MUST* have the following properties:

`dashArray`

: An array of dimension values and/or references to dimension tokens, which specify the lengths of alternating dashes and gaps. Each element in the array must be either an explicit dimension value or a reference to a dimension token. If an odd number of values is provided, then the list of values is repeated to yield an even number of values.`lineCap`

: One of the following pre-defined string values: `"round"`

, `"butt"`

or `"square"`

. These values have the same meaning as those of the `stroke-linecap`

attribute in SVG.The string and object values are mutually exclusive means of expressing stroke styles. For example, some of the string values like `inset`

or `groove`

cannot be expressed in terms of a `dashArray`

and `lineCap`

as they require some implementation-specific means of lightening or darkening the *color* for portions of a border or outline. Conversely, a precisely defined combination of `dashArray`

and `lineCap`

sub-values is not guaranteed to produce the same visual result as the `dashed`

or `dotted`

keywords as they are implementation-specific.

Furthermore, some tools and platforms may not support the full range of stroke styles that design tokens of this type can represent. When displaying or exporting a `strokeStyle`

token whose value they don't natively support, they should therefore fallback to the closest approximation that they do support.

The specifics of how a "closest approximation" is chosen are implementation-specific. However, the following examples illustrate what fallbacks tools *MAY* use in some scenarios.

Represents a border style. The `$type`

property *MUST* be set to the string `border`

. The value *MUST* be an object with the following properties:

`color`

: The color of the border. The value of this property `width`

: The width or thickness of the border. The value of this property `style`

: The border's style. The value of this property Represents a animated transition between two states. The `$type`

property *MUST* be set to the string `transition`

. The value *MUST* be an object with the following properties:

`duration`

: The duration of the transition. The value of this property `delay`

: The time to wait before the transition begins. The value of this property `timingFunction`

: The timing function of the transition. The value of this property Represents a shadow style. The `$type`

property *MUST* be set to the string `shadow`

. The value *MUST* be either:

When the value is an array, each element must be either an explicit shadow object or a reference to another shadow token. References in the array resolve to single shadow objects and do not cause array flattening.

Each shadow object (whether explicit or referenced) *MUST* have the following properties:

`color`

: The color of the shadow. The value of this property `offsetX`

: The horizontal offset that shadow has from the element it is applied to. The value of this property `offsetY`

: The vertical offset that shadow has from the element it is applied to. The value of this property `blur`

: The blur radius that is applied to the shadow. The value of this property `spread`

: The amount by which to expand or contract the shadow. The value of this property `inset`

: (optional) Whether this shadow is inside the containing shape (“inner shadow”), rather than a “drop shadow” or “box shadow” which is rendered outside the container (default, or `false`

).Represents a color gradient. The `$type`

property *MUST* be set to the string `gradient`

. The value *MUST* be an array of gradient stop objects and/or references to gradient tokens. Each element in the array must be either an explicit gradient stop object or a reference to a gradient token. References resolve to single gradient objects and do not cause array flattening.

Each gradient stop object (whether explicit or referenced) *MUST* have the following structure:

`color`

: The color value at the stop's position on the gradient. The value of this property `position`

: The position of the stop along the gradient's axis. The value of this property If there are no stops at the very beginning or end of the gradient axis (i.e. with `position`

0 or 1, respectively), then the color from the stop closest to each end should be extended to that end of the axis.

Represents a typographic style. The `$type`

property *MUST* be set to the string `typography`

. The value *MUST* be an object with the following properties:

`fontFamily`

: The typography's font. The value of this property `fontSize`

: The size of the typography. The value of this property `fontWeight`

: The weight of the typography. The value of this property `letterSpacing`

: The horizontal spacing between characters. The value of this property `lineHeight`

: The vertical spacing between lines of typography. The value of this property `fontSize`

.Is the current specification for typography styles fit for purpose? Should the `lineHeight`

sub-value use a number value, dimension or a new lineHeight type?

**Referenced in:**
