Copyright © 2025 the Contributors to the Design Tokens Resolver Module 2025.10 Specification, published by the Design Tokens Community Group under the W3C Community Final Specification Agreement (FSA). A human-readable summary is available.

This specification extends the format and describes a method to work with design tokens in multiple contexts (such as “light mode” and “dark mode” color themes).

This specification was published by the Design Tokens Community Group. It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the W3C Community Final Specification Agreement (FSA) other conditions apply. Learn more about W3C Community and Business Groups.

This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C Community Group reports and the latest revision of this report can be found in the W3C Community Group reports index at https://www.w3.org/community/reports/.

This document was published by the DTCG as a Candidate Recommendation following the definitions provided by the W3C process. Contributions to this draft are governed by Community Contributor License Agreement (CLA), as specified by the W3C Community Group Process.

While not a W3C recommendation, this classification is intended to clarify that, after extensive consensus-building, this specification is intended for implementation.

**This specification is considered stable**. Further
updates will be provided in superseding specifications.

GitHub Issues are preferred for discussion of this specification.

*This section is non-normative.*

Consumers of design tokens often need to express alternate values that apply in different contexts. Such examples include, but are not limited to:

However, these alternate contexts are susceptible to combinatorial explosion, making storage and management unwieldy.

This format describes a mechanism for deduplicating all repeat values of tokens across all contexts as well as enumerating all permutations of contexts.

*This section is non-normative.*

A trait describing two or more contexts that each operate on exclusive tokens, i.e. do not overlap. Modifiers *MAY* be orthogonal, but it are not required to be.

Making modifiers orthogonal as much as possible reduces cognitive load and reduces user error.

A permutation is a single possible permutation of a resolver document. A permutation maps 1:1 to an input, but the term “input” emphasizes the modifier contexts used, where “permutation” emphasizes the final set of tokens.

A resolver document *MUST* use standard JSON syntax ([RFC8259]).

Tools *MAY* support extensions such as JSONC or JSON5 so long as the document may be converted to normal JSON without affecting token values.

Users *SHOULD* use the `.resolver.json`

file extension to name resolver documents.

When transmitting a resolver document over HTTP, users *SHOULD* use the expected `application/json`

MIME type ([RFC6838]) in the `Content-Type`

header ([RFC1341]). Users *SHOULD NOT* use a custom or unexpected MIME type.

A resolver document contains the following properties at the root level:

| Name | Type | Required | Description |
|---|---|---|---|
name |
`string` |
A short, human-readable name for the document. | |
version |
`YYYY.MM` |
Y | Version. Must be `2025.10` . |
description |
`string` |
A human-readable description for this document. | |
sets |
Map[`string` , Set] |
Definition of sets. | |
modifiers |
Map[`string, Modifier] | Definition of modifiers. | |
resolutionOrder |
`(ReferenceObject | Set | Modifier)[]` |
Y | Resolution of sets and modifiers. |
$schema |
`string` |
Optional URL of a JSON Schema schema. |

The document *MAY* provide a human-readable `name`

at the root level. This is helpful to distinguish one resolver document from another, in case the filename itself isn’t enough.

The document *MUST* provide a version at the root level, and it *MUST* be `2025.10`

. This is reserved for future versions in case breaking changes are introduced.

The document *MAY* provide a `description`

at the root level. This may be used to add additional explanation or context not present in name.

A set is a collection of design tokens in DTCG format. A set *MUST* contain a `sources`

array with tokens declared directly, or a reference object pointing to a JSON file containing design tokens, or any combination of the two.

A set *MAY* include a `description`

describing the purpose of the set.

If the array declares multiple sources, they will be merged in array order, meaning if a token is declared multiple times, the last occurrence in the array will be the final value. Tools *MUST* respect array ordering.

A modifier is similar to a set, but allows for conditional inclusion via the contexts map.

A modifier *MUST* declare a `contexts`

map of a `string`

value to an array of token sources. The array of tokens sources *MUST* be a ReferenceObject, inline tokens, or any combination of the two.

A modifier *SHOULD* have two or more `contexts`

, since one is the equivalent of a set. A modifier *MUST NOT* have an empty `contexts`

map. Tools *SHOULD* throw an error for modifiers with only 1 context. Tools *MUST* throw an error for modifiers with 0 contexts.

Like sets, array order *MUST* be respected such that in case of conflict, the last occurrence of a token in the array produces the final value.

A modifier *MAY* reference a set inside a context value. However a modifier *MUST NOT* reference any other modifier, not even another context inside the same modifier.

A modifier *MAY* declare a human-readable `description`

.

A modifier *MAY* declare a `default`

value that *MUST* match one of the keys in `contexts`

. Tools *MUST* throw an error if the value is not present in `contexts`

.

The number of possible resolutions a document may generate may be predicted with the product of all `contexts`

across all modifiers.

The `resolutionOrder`

key is an array of sets and modifiers ordered to produce the final result of tokens. The order is significant, with tokens later in the array overriding any tokens that came before them, in case of conflict.

In `resolutionOrder`

, a set or modifier *MAY* be declared inline, so long as `name`

and `type`

keys are added to the object:

| Property | Type | Required | Description |
|---|---|---|---|
name |
`string` |
Y | A unique name that MUST NOT conflict with any other `name` in `resolutionOrder` . |
type |
`"set" | "modifier"` |
Y | MUST be `"set"` or `"modifier"` according to the type. |

Tools *MUST* throw an error in the case where `name`

or `type`

are missing from an inline object, or if `name`

is duplicated among any objects.

Inline sets and modifiers *MUST NOT* be referenced in any way. Tools *SHOULD* throw an error when a reference object points to a resolution order item.

*This section is non-normative.*

The `resolutionOrder`

array allows for any ordering of sets and modifiers to the user’s choosing. However, in the scenario that many sets must appear after the modifiers to resolve conflicts, it is likely a smell of unpredictable and brittle token organization. Ideally, modifiers handle conditional values so well they require few or no overrides (see orthogonality). In practical terms, this means that

When referring to another JSON document or a structure within the same document, a reference object *MUST* be used. This is described in JSON Schema 2020-12 as an object with a key of `$ref`

whose string is a valid JSON pointer as described in [RFC6901].

Tools *MUST* resolve all reference objects in a resolver document.

Reference objects *MUST NOT* be circular, neither referencing other pointers that reference itself, nor referencing any parent node of the reference object.

Tools *MUST* support same-document reference objects, as that is the minimum requirement to support this resolver module. Beyond that, tools may make individual decisions to not support some URI types such as importing files on a local file system, or remote URIs over TCP/IP.

A pointer *MAY* point anywhere within the same document, with the exception of the following:

`#/modifiers/…`

). Sets and modifiers `#/resolutionOrder/…`

). Resolution ordering, by its nature, references many other parts of the document. Duplicating any part of this will produce complex, hard-to-predict chains.Tools *MUST* throw an error if encountering any invalid pointers.

As JSON Schema 2020-12 allows, other keys *MAY* exist on a reference object alongside `$ref`

. In these scenarios, the local keys alongside `$ref`

*MUST* be treated as overrides.

If a key alongside `$ref`

declares an object or array, tools *MUST* flatten these shallowly, meaning objects and arrays are not merged.

An `$extensions`

object *MAY* be added to any set, modifier, or inline set/modifier, to declare arbitrary metadata that is up to individual tools to either use or ignore.

If provided, `$extensions`

*MUST* be an object with the keys being vendor-specific namespaces. This allows multiple tools to use this metadata without conflict.

A resolver document *MAY* include a URL to a JSON Schema document under `$schema`

. One such schema is provided at `https://www.designtokens.org/schemas/2025.10/resolver.json`

and is present in most examples. This does not affect resolution behavior, but provides user-friendly metadata and syntax checking for most code editors.

Tools *MAY* allow defining structures in JSON Schema $defs but is not a requirement. However, tools *MUST NOT* throw an error when encountering `$defs`

, and *MUST* ignore the key if it is not supported.

A resolver document only describes how conditional token values *MAY* be produced. But the conditions must still be provided somewhere. The term “input” refers to any selection of context values passed to the tool.

Tools *MUST* accept inputs as a JSON-serializable object, such as an object in JavaScript or a dictionary in Python.

Tools that load a resolver that declares modifiers *SHOULD* throw an error if an accompanying input is not provided.

Inputs *SHOULD* be case-insensitive. For example, `{ "theme": "dark" }`

, `{ "Theme": "Dark" }`

, and `{ "THEME": "DARK" }`

*SHOULD* be equivalent. However, tools *MAY* make individual decisions on case sensitivity.

Inputs *MUST* have strings as their values. Tools *MUST* throw an error if an input contains a non-string value, such as `{ "beta": true }`

or `{ "size": 100 }`

.

Tools *MUST* handle the resolution stages in order to produce the correct output.

`resolutionOrder`

array to produce the final tokens structure.Tools *MUST* require all inputs match the provided modifier contexts.

If a resolver does NOT declare any modifiers, skip this step and proceed to ordering.

Tools *MUST* iterate over the resolutionOrder array in order.

For every item in the array, determine whether it’s a set or modifier, flattening into a single tokens structure in array order.

`sources`

in array order to produce a single tokens structure.`context`

that matches the input, combining the array in order to produce a single tokens structure.Repeat until you’ve reached the end of the `resolutionOrder`

array.

The final result will be a tokens structure that behaves the same as if it were one source to begin with.

Aliases *MUST NOT* be resolved until this step.

After the ordering has been flattened into a single tokens structure, the only remaining step is resolving aliases. Aliases are resolved the exact same way as outlined in the format:

`$type`

.*This section is non-normative.*

A resolver document allows for the use of tokens to exist in multiple JSON files for organization. But for the purposes of portability, it may be advantageous to deal with only a single JSON document.

“Bundling” refers to the process by which a resolver document may be reduced down into a single file. There are multiple strategies to accomplish this, more than this document outlines. But for the purpose of illustration, this will outline 2 of the many possible approaches:

Inlining involves taking all reference objects to remote files, and replacing them with their contents. This is a simple strategy that accomplishes the end goal, but results in duplication whenever the same file is referenced multiple times. While a tool may not have any difficulty with duplicated tokens, a human reading this document may likely struggle reading the number of lines of code this would produce.

As described in $defs, `$defs`

don’t have defined behavior in a resolver document. They may only be used if a tool decides to support this feature of JSON Schema.

This strategy involves creating a top-level `$defs`

key, with each top-level key containing the contents for that file.

The only downside of using `$defs`

is some tools may choose to ignore it, as it is not a minimum requirement of a resolver document.

As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative. Everything else in this specification is normative.

The key words *MAY*, *MUST*, *MUST NOT*, *SHOULD*, and *SHOULD NOT* in this document
are to be interpreted as described in
BCP 14
[RFC2119] [RFC8174]
when, and only when, they appear in all
capitals, as shown here.

Tools implementing the Resolver Specification *MUST*:

*This section is non-normative.*

This resolver spec wouldn’t have happened without the Hyma Team, including but not limited to Mike Kamminga, Andrew L’Homme, and Lilith. Significant contributions were also made by Joren Broekema, Louis Chenais. We thank the members of the Design Tokens Community Group for their contributions and feedback.
