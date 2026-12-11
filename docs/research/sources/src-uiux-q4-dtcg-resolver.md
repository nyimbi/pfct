# Design Tokens Resolver Module 2025.10

- locator-scope: archived extract for src-uiux-q4-dtcg-resolver
- url: https://www.designtokens.org/tr/2025.10/resolver/
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: W3C Design Tokens Community Group
- sha256: add0f88ccbf5d7f972aa5ed111b17c5038783487bd99a34f34e4bc1ccdf29328
- raw: docs/research/sources/raw/src-uiux-q4-dtcg-resolver.html | markdown: docs/research/sources/md/src-uiux-q4-dtcg-resolver.md

## Passage 1
- locator: "§ Abstract"

> This specification extends the format and describes a method to work with design tokens in multiple contexts (such as “light mode” and “dark mode” color themes).

## Passage 2
- locator: "§ Introduction"

> However, these alternate contexts are susceptible to combinatorial explosion, making storage and management unwieldy.

## Passage 3
- locator: "§ Introduction, second paragraph"

> This format describes a mechanism for deduplicating all repeat values of tokens across all contexts as well as enumerating all permutations of contexts.

## Passage 4
- locator: "§ resolutionOrder"

> key is an array of sets and modifiers ordered to produce the final result of tokens. The order is significant, with tokens later in the array overriding any tokens that came before them, in case of conflict.

## Claim

Theming (light and dark, brands, contrast variants) is standardised as resolver modifiers whose contexts multiply; resolution order is significant, later sets override earlier ones.

## Stop

Says how to store and resolve themes, not how to design them; nothing on whether a dark palette is derived or designed.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
