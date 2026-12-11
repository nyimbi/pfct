# src-dr-exa-deep

- locator-scope: archived extract for src-dr-exa-deep
- url: https://exa.ai/docs/search/deep-search.md
- fetched: 2026-12-12
- tier: T2 | kind: vendor | credibility: 0.55
- sha256: aeee842b3c9efe57f95537a49ad6cca38889a13bf6bdea0491fdfdad770b135d
- raw: docs/research/sources/raw/src-dr-exa-deep.md | markdown: docs/research/sources/md/src-dr-exa-deep.md

## Passage 1
- locator: "Deep Search"

> Each requested item may require a different search, and Deep can gather and check those results before producing the final structure. \## Choose a Deep mode \| Type \| Use it when \| \| - \| - \| \| \`deep-lite\` \| You need lightweight query expansion and synthesis \| \| \`deep\` \| The task needs iterative search, evidence gathering, or multiple structured items \| Start with \`deep\` for research workflows. Move to \`deep-lite\` when the task is simpler and latency matters. \`deep-reasoning\` is a \[legacy search type\](https://exa.ai/docs/search/quickstart.md#legacy-search-types). \> \[!TIP\] \> \> For long-running research, list building and multi-hop enrichment, use \> \[Exa Agent\](https://exa.ai/docs/agent/quickstart.md).

## Passage 2
- locator: "additionalQueries"

> \## How Deep Search works Deep Search adds a research loop before the final response: \*\*1. Plan the search\*\* Exa starts with your \`query\` and may expand it into searches that cover different parts of the request. You can supply starting variations with \`additionalQueries\`. \*\*2. Search and inspect\*\* Deep searches for evidence, compares the findings with the request, and determines what is supported or still missing. \*\*3. Refine\*\* When the evidence is incomplete or contradictory, Deep can issue a more targeted search instead of returning the first plausible pages. \*\*4. Select and synthesize\*\* Deep selects the useful results and then uses the same synthesis path as other search types.

## Claim

Each requested item may require a different search, and Deep can gather and check those results before producing the final structure. \## Choose a Deep mode \| Type \| Use it when \| \| - \| - \| \| \`deep-lite\` \| You need lightweight query expansion and synthesis \| \| \`deep\` \| The task needs 

## Stop

See the citing q-note in docs/research/deep-research-sota/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/pdftotext per fetch log 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
