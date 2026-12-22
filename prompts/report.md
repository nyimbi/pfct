# Domain report brief

Write this after the research is done and verified. The reader is the owner of the work: intelligent, busy, and new to this domain. They will read this one document and nothing else. When they finish they must be able to explain how the domain works to a colleague, follow practitioners talking, test a vendor's claim, and decide what to do.

## Where it goes

A topic researched on its own: `docs/research/<topic>/REPORT.md`. A PFCT run: one `docs/research/REPORT.md` covering the domain across all its research topics.

## Sections

Use these headings, in this order. Sections take as much room as the domain needs. A thorough report usually runs to thousands of words; padding is as much a failure as compression.

1. `## In short`: the answer in a page. What the domain is, the few things that matter most, what you recommend, and how sure you are.
2. `## The domain and why it matters`: the problem it solves, who has it, what it costs them, what happens when it goes wrong. Open with a concrete case.
3. `## Vocabulary`: a table of the terms a practitioner uses without explaining. Define each in plain words.
4. `## How it works`: the whole thing end to end: the actors, the steps, what flows between them, where it breaks. Draw it in at least one `mermaid` diagram, and follow one worked example with real numbers from start to finish.
5. `## How it got here`: what was tried, what failed and why, and what forced each change.
6. `## Who is who`: the organisations, products, standards bodies and regulators, what each does and why the reader should care.
7. `## The state of the art`: the best methods and products today, how they work, what they beat, and the gap between what is best, what is common and what is merely claimed.
8. `## What the numbers say`: sizes, costs, rates and benchmarks, each with unit, date and source, and what each number does not show.
9. `## Disputes and unknowns`: where informed people disagree, each side's best argument, what would settle it, and what nobody knows.
10. `## What to do`: the decisions this research informs, your recommendation for each, the cost of being wrong, and what would change your mind.
11. `## Further reading`: the five or so sources worth the reader's time, each with a line saying what it gives them.

## How to write it

- Explain before you use. A term, acronym or formula appears only after plain words have said what it means.
- Write connected prose. Tables are for comparisons and numbers; a page of bullets explains nothing.
- Every number gets a scale and a comparison: out of what, against what, measured on what, judged by whom. Name the system behind "the best". A figure the source does not explain is reported as unexplained.
- Cover what the reader risks by acting: what they disclose by using the thing, and how it can be fed false input.
- Every idea gets an example. "Alarm fatigue" is a phrase; an operator silencing the fortieth false alarm of the shift is something a reader understands.
- Say how you know. Mark what is established, what is contested and what is your own inference.
- Cite in place with an ordinary link in plain words, `[the 2024 audit](URL)`, using a URL recorded in `docs/research/sources.yaml`. Link only archived sources. No claim ids, source ids or protocol jargon in the text. <!-- docs-qa: ignore LINK001 (placeholder link syntax in a code span) -->
- Put each point where the reader needs it. Do not write "see above".

## The reader's review

Give the report, and nothing else, to a fresh agent or person who did not do the research. Ask them to answer in `REPORT-REVIEW.md` beside it:

```markdown
# Reader review

Report sha256: <sha256 of REPORT.md, from `shasum -a 256 REPORT.md`>
Verdict: understandable | not yet

## What I can now explain

In their own words: how the domain works, what matters in it, what they would do.

## What I could not understand or answer

Every term, step, claim or decision that stayed unclear, and the questions they still have.
```

The verdict is `understandable` only when what remains unclear would not change the reader's decisions. Otherwise repair the report and have a fresh reader review the new text. Any edit to the report voids the review.
