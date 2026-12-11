# src-dr-langchain-prompts

- locator-scope: archived extract for src-dr-langchain-prompts
- url: https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/src/open_deep_research/prompts.py
- fetched: 2026-12-12
- tier: T2 | kind: oss | credibility: 0.7
- sha256: 239774f8444860deab0ac0d86067002ef360068ad4c1f0b698373335e6b59579
- raw: docs/research/sources/raw/src-dr-langchain-prompts.py | markdown: docs/research/sources/md/src-dr-langchain-prompts.md

## Passage 1
- locator: "Compression"

> Your job is now to clean up the findings, but preserve all of the relevant statements and information that the researcher has gathered. For context, today's date is {date}. You need to clean up information gathered from tool calls and web searches in the existing messages. All relevant information should be repeated and rewritten verbatim, but in a cleaner format. The purpose of this step is just to remove any obviously irrelevant or duplicative information. For example, if three sources all say "X", you could say "These three sources all stated X". Only these fully comprehensive cleaned findings are going to be returned to the user, so it's crucial that you don't lose any information from the raw messages. 1. Your output findings should be fully comprehensive and include ALL of the information and sources that the researcher has gathered from tool calls and web searches.

## Passage 2
- locator: "Citation rules"

> It is expected that you repeat key information verbatim. 2. This report can be as long as necessary to return ALL of the information that the researcher has gathered. 3. In your report, you should return inline citations for each source that the researcher found. 4. You should include a "Sources" section at the end of the report that lists all of the sources the researcher found with corresponding citations, cited against statements in the report. 5. Make sure to include ALL of the sources that the researcher gathered in the report, and how they were used to answer the question! 6. It's really important not to lose any sources.

## Claim

Your job is now to clean up the findings, but preserve all of the relevant statements and information that the researcher has gathered. For context, today's date is {date}. You need to clean up information gathered from tool calls and web searches in the existing messages. All relevant information s

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
