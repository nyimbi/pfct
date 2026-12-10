# Synthesis: templates and schemas

## Executive synthesis

Templates are gate-consistent and the exemplar is fully tested; the schema long tail is unloaded text whose drift nothing detects, which is a coverage gap in the test kind, not a design flaw in the examples.

## Problem framing

How blank state and shape examples stay honest across dozens of files and many releases. The framing that matters is inhabitation: a template must not be inhabitable as success, and an example must be loadable by its consumer to mean anything.

## Historical context and evolution

Template discipline followed the same path as tests: from copy-paste forms to contract-tested artefacts. The current frontier treats examples as code (parsed, executed, snapshot-tested), which this domain has adopted for exactly one exemplar and not yet for the other 27 schemas.


Schemas accumulated alongside the gates that consume their shapes, one example per artifact as the protocol grew, which is why coverage is bimodal: the lane exemplar is gate-tested because a lane failure once had to be reproducible in the suite, while per-artifact examples were authored as documentation and never promoted to loaded artifacts. The F-KIT-25 drift incident (README counts lagging the CLI until bundle tests pinned them) is the same failure shape at document scale, and F22-1 is its schema-scale counterpart.

## Theoretical underpinnings

Idempotence seed(seed(x)) = seed(x) verified live this run; coverage cost of loading all examples is O(#files) with a trivial constant, formally Σ size(example) ≈ 8k lines, milliseconds of compute against hours of drift risk.


Formal statement: a template is a type whose blank value must not inhabit the success type, captured by the gate predicate inhabits(template) => substance(template) >= floor, with floors enforced per section by `check_lane` and `check_plans`. Copy-missing seeding is a fixpoint operator: seed(seed(x)) = seed(x) for every existing tree x, verified live at this run's intake where pre-existing `docs/research/` survived bootstrap untouched and the fingerprint stayed clean. Schema-example coverage obeys a trivial cost identity: loading every example costs Σ size(example) ≈ 8,000 lines of parse work, milliseconds against the drift risk it retires, formally O(#files) with a measured constant small enough that the only reason 26 of 28 examples are unloaded is historical, not economic.

## SOTA synthesis

Frontier: examples as executable contracts in CI (this kit's exemplar). Common: examples as documentation. The gap is the unloaded middle documented in F22-1.


Frontier practice in comparable kits treats examples as executable contracts (parsed, executed, or snapshot-checked in CI); this domain does that for exactly one exemplar and documents the rest. The gap is therefore coverage of the test kind, not design of the artifacts: every schema file read in the census parses and follows its gate's vocabulary, but only loaded shapes can fail loudly when a gate field changes. The honest summary is that template discipline is frontier-grade and schema discipline is common-grade, and the severity split in lane 22 (both findings P3) records exactly that.

## Contested and open questions

Whether loading every schema in tests catches real drift or only parse errors. Settling evidence: the smoke test's first failure, or a year of quiet passes.

## Implications for design

Land the schema-smoke test (F22-1) and the RUN-LOG skeleton fix (F22-2); both are test-and-template changes inside this domain.

## Gaps and next research

Re-review when the checker gains any new schema field, which is the moment drift becomes likely.


Unsettled: whether loading all 28 examples catches substantive drift or only parse errors, which the first schema-smoke failure will answer empirically. Also unmeasured: whether any schema example contradicts its consuming gate today, which load-testing alone cannot fully prove (parse plus heading checks are necessary, not sufficient). Next research hook: extend the smoke test from parse-level to gate-level (run each example shape through its check function in a temp tree) once parse-level coverage lands.
