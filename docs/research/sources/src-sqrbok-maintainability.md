# Measuring maintainability (SQRBOK)

- locator-scope: archived extract for src-sqrbok-maintainability
- url: https://sqrbok.github.io/content/attributes/maintainability/measurement.html
- fetched: 2026-12-10
- tier: T2 | kind: oss | credibility: 0.6
- sha256: c4300fbd309bc49bac1abe94cdf80ebb5f42cf700d588c01878a2bdc25b8c51e
- raw: docs/research/sources/raw/src-sqrbok-maintainability.html | markdown: docs/research/sources/md/src-sqrbok-maintainability.md

## Passage 1
- locator: "Measuring Maintainability"

> **Measuring maintainability** means rating properties of the source code that make changes cheap or expensive; the SIG model rates eight such properties against a benchmark of real systems, and SQALE prices the work needed to fix what falls short [1], [2].

## Passage 2
- locator: "1. The SIG model: eight properties"

> The Software Improvement Group (SIG) rates eight source code properties, chosen to be largely independent of each other [1]: volume, duplication, unit size, unit complexity (a **unit** is the smallest piece of code that can be executed and tested on its own, such as a method or function), unit interfacing (parameters per unit), module coupling (incoming dependencies per module, where a SIG module is a grouping of related units in the code, such as a class or file, not a design-level module; pydeps’s module is a file), component balance (number and size spread of top-level components, a component being a top-level grouping of modules) and component independence (share of code with no incoming calls from other components). Each property feeds the ISO/IEC 25010 sub-characteristics it affects:

## Claim

The SIG model rates eight largely independent source properties against real-system benchmarks, and SQALE prices the remediation work.

## Stop

Independent handbook summary of SIG; benchmark distributions themselves are not reproduced.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
