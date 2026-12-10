<!-- docs-qa: ignore-file SLOP001 -->
<!-- 'landscape' is the domain term. -->
# Verification by judgement

The gates prove form: files exist, headings match, counts add up, a quote is in the document. They cannot tell whether a lane's finding is true, whether a control matrix reflects the code, or whether a plan item is implementable. That is the agent's job at every phase, and it must be recorded, because an unrecorded judgement is indistinguishable from no judgement.

One rule governs all of it: **a review ends in a change, not a note.** Finding a weakness and recording it is not verification, it is reporting. The phase is reviewed when the weakness is fixed and the phase re-checked, or when the agent can say why fixing it is out of scope and files it as work.

One rule governs the finding side: **a review that finds nothing is unfinished.** Every phase produces at least one thing that was wrong, thin, or uncertain. If it genuinely produced none, say what was checked closely enough to justify that, and say what remains unverifiable.

## The review record

`docs/pfct/reviews.yaml`, one entry per phase and per lane batch:

```yaml
schema_version: 1
reviews:
  - phase: 5
    verdict: pass_with_notes
    checked:
      - "re-read the top three findings of lane 20 at file:line and one hop into each callee"
      - "recounted the mutating handlers in three random domains against 01-controls.yaml"
    found:
      - "F20-1 cited a route that had moved; the finding now points at the new file"
      - "the domain 'members' has 41 mutating units, not 12; the lane prose was corrected"
    fixed:
      - "F20-1 rewritten at line level; coverage-debt unchanged"
    deferred:
      - item: "re-run the two production counts"
        reason: "the read-only session closed; the counts are cited from the earlier session"
        finding: F12-3
    residual: "two lanes cite production counts I could not re-run because the session had closed"
    reviewer: self
```

`verdict` is `pass`, `pass_with_notes`, or `fail`. A `fail` means the phase's output is not trustworthy and the phase marker must not exist.

Every entry in `found` has a matching entry in `fixed`, or an entry in `deferred` naming the reason and the finding that carries the work. The gate counts them: `fixed` plus `deferred` must cover `found`, and a `pass` verdict permits no deferred items at all. A defect that is neither fixed nor filed is a defect the run chose to forget. `deferred` in a review record always means filed as a planned finding; it never means postponed without an item.

`reviewer` is `self`, `self:<model-id>` (the same model, named honestly), or `second-opinion:<id>` for a second model or agent that read the output. A second opinion is worth more than any check in this kit; where the harness can spawn one, use it, and prefer a different model from the one that wrote the artifact. A `second-opinion:` entry must also carry `second_opinion_basis`: what the second pass re-derived from the evidence before reading the conclusion (the counts it recomputed, the files it re-read). A name alone is not a second opinion, and the gate rejects the entry without the basis. Where the two passes disagreed, record the disagreement in `found` and its resolution in `fixed`; agreement rate over a run is itself diagnostic (perfect agreement everywhere usually means the second pass anchored).

## Known judge failure modes

A model reviewing its own output fails in predictable directions. Name them in the review record when they apply, rather than discovering them in the next run:

- **Self-preference.** The same model that wrote a lane rates its own prose more leniently than a stranger would. Mitigation: the blind second pass in `AGENTS.md` (re-derive from evidence before reading the conclusion), or a different model as second opinion. A `self` review of a P0 or a ranking is a known-weak verdict and the residual must say so.
- **Verbosity.** Length reads as thoroughness. The floors in this kit are minimums, not targets, and a lane that doubles its length in the deepening pass without adding a measurement has padded, not deepened. The substance rule (no pointers, no placeholders) is the counterweight, not more words.
- **Anchoring.** A reviewer who reads the author's conclusion first tends to confirm it. Re-derive the number, the severity, or the ranking from the cited evidence first, write the re-derived answer down, then compare.
- **Agreement.** A second pass that echoes the first pass's framing adds confidence without adding information. The strongest-objection test under "When to stop" is the counterweight: if the review cannot state an objection, it has not started, however many passes ran.

## Remediate, then re-check

The loop is: produce, judge, fix, re-run the phase's gate, record. Not: produce, judge, write a paragraph.

| If the review finds | Then |
|---|---|
| a wrong count, a stale line reference, a mislabelled control | fix the artifact and re-run the gate before the marker is written |
| a lane whose findings are thin or unverified | deepen it: read the code, rewrite at line level, add or withdraw the finding |
| research that scores 1 or less on an axis | collect the missing evidence and rebuild the artifact; do not annotate a weak landscape |
| work that cannot be completed in this run | file it as a finding or a plan item, record it in `deferred` with the reason, and do not claim `pass` |
| nothing | state what was checked closely enough to justify that, and what remains unverifiable |

A phase that ends with a known defect and no filed work is a failed phase, whatever its verdict says.

## What each phase asks itself

| Phase | The question that only judgement can answer |
|---|---|
| 0 | Do these counts match the repository, or did the enumeration miss a convention? Sample three domains and recount. Do the domain boundaries match the code: read three files and confirm each belongs in the domain the dissection put it in, and that shared tables and shared libraries were named shared rather than force-assigned to make the arithmetic pretty. Is the unit taxonomy exhaustive: every enumerated file in exactly one subcomponent or in `unassigned` with a reason? |
| 1 | Does the control matrix describe the code, or the filenames? Read three files per control and check the idiom is really the control. |
| 2 | Are these numbers plausible? A table with 146,608 rows and one `source` value is a fixture, not traffic. Read the distributions, not just the counts. |
| 3 | Does the risk score match what the domain actually does? A payment domain scored below a settings page is a scoring error, not a finding. Walk the reconciliation by hand: every inventory domain assigned or deferred, `risk_score` equal to its four components, and the escalation sample actually read before lane numbers froze. |
| 4 | For each cross-cutting lane, does the technique's output survive one adversarial example? Find a route that passes the ladder and check it really does. |
| 5 | The deepening pass, below. Also: does the AI-native table embed intelligence only where a named pain pays for it, with token budgets and guardrails per component, or does it sprinkle models over working deterministic code? |
| 6 | Does the dedup merge preserve meaning, or did it collapse two different capabilities into one name? Read each merge. Does the platform diagram match the Phase 0 dependency edges, and does the maintainability scorecard name the worst hotspot honestly? |
| 7 | Does every P0 and P1 trace to evidence, and does every finding trace to a lane? Walk the ledger by hand for the top ten. |
| 8 | Can you implement each item without deciding anything? Read your own item files as a junior engineer would, and list what you would still have to guess. |
| 9 | The six rationalization passes. Then read the plan against the code one more time. |
| 10 | Before each commit: does the diff do what the item says, and nothing else? Read the diff, not the test result. |

## The substance rule

No section may defer to another. "See the Scope counts above", "as noted earlier", "measured in this run" without the measurement, and a bare heading with a paragraph under it are all the same defect: the artifact claims a section and supplies a pointer.

The gate applies one rule to every artifact family.

| Artifact | Floor per required section |
|---|---|
| lane, domain | 150 chars on the main sections, 100 on the deep-research subsections |
| lane, cross-cutting | 150 on Method, 100 on Deepening pass, plus a table or command output in each technique section |
| research note | 100 per section |
| plan item | 100 per section, and two closed decisions minimum |
| 90-architecture | 150 on each of the three sections |

A section that contains `TBD`, `FIXME`, an unfilled `<placeholder>`, or a pointer to another section fails regardless of length.

## Artifact self-review

Phase reviews judge a phase. The artifact also has to be read, because a phase can pass while one lane inside it is a heading with a paragraph under it.

Every lane ends with `## Self-review`: what you re-read, what you changed, what remains weak. Three lines, and a change. If nothing changed, say why, and say what you read closely enough to justify it. `pfct_check.py lanes` requires the section, two hundred characters, all three lines, and no unfilled placeholders.

Apply the same to a plan item before scheduling it, and to a diff before committing it.

## The deepening pass

For every lane, after the first draft:

1. Take the three highest-severity findings, every P0 not already among them, and one finding drawn at random from the rest. Rank-ordered review alone misses systematic misreads, because a wrong severity demotes exactly the findings that most need a second look.
2. Read the code at each cited `file:line`, and one hop into each direct callee.
3. Do one of three things:
   - **Confirm:** rewrite the finding with line-level evidence and set `evidence_strength: measured`.
   - **Correct:** if the code does not do what the finding claims, mark it `disputed` with what the code actually does, and write a more specific finding if the read revealed one.
   - **Deepen:** if the read reveals a sharper defect, write a new finding and link it from the original.
4. Record what was read, what changed, and what remains uncertain, in the lane's `## Deepening pass` section and in `reviews.yaml`.

The lane check requires the `## Deepening pass` heading in both lane kinds; the review record is what makes it mean something.

## When to stop

A phase is reviewed enough when the agent can state, in one sentence, the strongest objection to its own output and why it survives. If the objection survives, the phase fails and the output is corrected. If it cannot be stated, the review has not started.

## Verification budget: what rigidity earns its keep

Verification in PFCT comes in two currencies, and confusing them is how harnesses become hobbles (see `docs/research/unhobbling-harnesses/` in the kit).

**Mechanical gates are nearly free and stay.** `pfct_check.py` carries roughly 400 assertions across its 19 commands plus 39 length floors, and a full gate suite over this kit's own tree completes in well under a second. They verify bucket-4 facts (existence, sums, scope, hashes, closed sets) that no model can supply from memory, so they are never ablation candidates. Every mechanical check must name the fact it supplies or the failure it prevents; a check that can state neither is deleted, because unproven rigidity in the kernel teaches agents to route around gates.

**Judgment rituals are expensive and must earn their place.** Self-reviews, deepening passes, six-pass rationalization, blind re-derivations, and code reviews consume the scarcest resource in the run (agent tokens and turns), and Anthropic's benchmark puts ritual overhead at +23% cost per task with no accuracy gain when the ritual duplicates what a check already proves. The rules that keep PFCT's rituals honest:

1. **No double-cover.** Where a gate mechanically proves a claim (counts reconciled, sections present, scope held), the ritual does not re-prove it; it judges what the gate cannot (truth, emphasis, missing meaning). A ritual found double-covering a gate is a bucket-1 removal candidate at the next unhobbling audit.
2. **Provenance or removal.** Every ritual requirement (a section, a pass, a read) must name the failure it was added for. "We have always re-read everything" is not provenance. The read-every-file rule survives because its failure class (drift between a file's claim and its content) has no mechanical check; the moment a gate covers a class, the ritual narrows to the uncovered remainder.
3. **Cost is measured before it is spent.** New rigid rituals require a stated token/turn budget and an ablation fixture (kit tests or DSPy fixtures) that can show cost per completed task before and after. Unmeasured rituals are the ones that compound silently.
4. **Sensitivity scales the ritual.** Sensitive-path items and P0/leading claims get second readers; mechanical items get a gate and a skim. Uniform rigor everywhere is the +89% pattern with better branding.

The budget is reviewed at every kit release and on every model change (see `AGENTS.md`, Unhobbling audit): buckets are reclassified, double-cover is deleted first, and the keep list is re-argued from provenance, not from habit.

**Regex precision policy.** Lexical patterns are the weakest form of verification and are policed accordingly. Hard-fail regex is reserved for high-precision classes: structure and formats (headings, tables, key shapes), safety patterns in executed or committed content (destructive commands, credential shapes, slop markers), and unambiguous open-decision phrases (`TBD`, `to be decided`, `as appropriate`). Everything semantic is advisory or judgement-assessed: superlative vocabulary warns (the quality gate), mathematical-elucidation markers warn (the deepening and review passes assess the elucidation itself), and banned-phrase lists must pass a false-positive test on legitimate prose before landing (the `either ... or` ban failed one and was removed; the placeholder pattern requires a letter after `<` so inequalities do not read as placeholders). A regex proposed without a false-positive example it survives is not merged.

## Enforcement

`pfct_check.py reviews` requires an entry for every phase marker, a closed verdict, at least two checked items, a non-empty residual, and no `fail` verdict alongside a phase marker. It also warns when a run records no defect at all across every phase, because that is the signature of a review written after the fact.

The gate cannot judge whether the review is honest. It can make the absence of one visible, which is the most a machine can do here.
