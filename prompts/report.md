# Domain report brief

Write this after the research is done and verified. Write at post-doctoral level for review by a near expert: someone trained in an adjacent field, fluent in mathematics and in reading papers, who does not yet know this domain's terms or results. They read this one document and nothing else. When they finish they must be able to state the core ideas precisely, argue with a practitioner, judge whether a claimed result follows from its evidence, and decide what to do. Do not simplify; be exact.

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

- Explain every term of art, acronym and symbol at least once, at or before first use. After that, use it without apology.
- State core ideas mathematically wherever a formal statement exists: the objective, the estimator, the scoring rule, the stopping rule, the metric. Use `$...$` and `$$...$$`. Define every symbol, say what the equation assumes, and say in a sentence what follows from it.
- Take definitions and equations from the full text of the paper, never from an abstract or from memory. Keep a source's definition separate from your own formalisation, and label yours as yours.
- Give the experimental design behind a result that matters: data, baseline, sample size, judge, and the size of effect against the noise. Where the paper reports no uncertainty, say so.
- Write connected prose. Tables are for comparisons and numbers; a page of bullets explains nothing.
- Every number gets a scale and a comparison: out of what, against what, measured on what, judged by whom. Name the system behind "the best". A figure the source does not explain is reported as unexplained.
- Cover what the reader risks by acting: what they disclose by using the thing, and how it can be fed false input.
- Make each abstract idea concrete once, with a worked case or numbers put through the equation.
- Say how you know. Mark what is established, what is contested and what is your own inference.
- Cite in place with an ordinary link in plain words, `[the 2024 audit](URL)`, using a URL recorded in `docs/research/sources.yaml`. Link only archived sources. No claim ids, source ids or protocol jargon in the text. <!-- docs-qa: ignore LINK001 (placeholder link syntax in a code span) -->
- Put each point where the reader needs it. Do not write "see above".

## The source check

The reader below sees only the report, so they can catch bad logic but not a misquoted paper. Before that review, give the report and the archived full texts to a fresh agent or person who did not write it. For every number, definition, equation and claim attributed to a source, they open that source's full text and mark it supported, wrong, or not found, quoting the passage. Repair or remove everything not supported. Record in `REVIEW.md` in the topic folder who checked, how many claims, what failed and what was not checked. If only a sample was checked, say so in the report.

## The reader's review

Give the report, and nothing else, to a fresh agent or person who did not do the research. Ask them to read as a sceptical near expert: check the mathematics and whether each conclusion follows. Ask them to answer in `REPORT-REVIEW.md` beside it:

```markdown
# Reader review

Report sha256: <sha256 of REPORT.md, from `shasum -a 256 REPORT.md`>
Verdict: understandable | not yet

## What I can now explain

In their own words: the core ideas and their formal statements, what the evidence does and does not establish, what they would do.

## What I could not understand or answer

Every undefined term or symbol, gap or error in a derivation, claim the evidence shown does not support, missing method or result an expert would expect, and open question.
```

The verdict is `understandable` only when what remains unclear would not change the reader's decisions. Otherwise repair the report and have a fresh reader review the new text. Any edit to the report voids the review.
