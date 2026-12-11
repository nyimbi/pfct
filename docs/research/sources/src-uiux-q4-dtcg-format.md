# Design Tokens Format Module 2025.10

- locator-scope: archived extract for src-uiux-q4-dtcg-format
- url: https://www.designtokens.org/tr/2025.10/format/
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: W3C Design Tokens Community Group
- sha256: f6fd3708336e7d0c0aa840bee9313b47ca335d04521cb032393a37597894a6e6
- raw: docs/research/sources/raw/src-uiux-q4-dtcg-format.html | markdown: docs/research/sources/md/src-uiux-q4-dtcg-format.md

## Passage 1
- locator: "§ Status of this document"

> This specification was published by the Design Tokens Community Group. It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the W3C Community Final Specification Agreement (FSA) other conditions apply. Learn more about W3C Community and Business Groups.

## Passage 2
- locator: "§ Design token, aliases"

> A design token's value can be a reference to another token. The same value can have multiple names or *aliases*.

## Passage 3
- locator: "§ Groups"

> Groups are arbitrary and tools *SHOULD NOT* use them to infer the type or purpose of design tokens.

## Passage 4
- locator: "§ Name and value"

> is a reserved word in our spec, meaning you can't have a token whose name is "$value". The parent object's key is the token name.A token's name *MUST* be a valid JSON string as defined in [RFC8259].

## Claim

The 2025.10 format is a Community Group Final Report, not a W3C Standard; a token is a JSON object with $value (and optional inherited $type), and a value may alias another token.

## Stop

Defines exchange syntax only. It is silent on naming, tiering, which tokens a product should have, and on contrast or theming quality.

## Conversion

trafilatura markdown from the raw HTML (stdin). trafilatura drops some code blocks present in the raw HTML; quotes are verbatim from the stored conversion.
