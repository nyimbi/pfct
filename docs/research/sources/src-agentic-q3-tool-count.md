# :::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content}

- locator-scope: archived extract for src-agentic-q3-tool-count
- url: https://arxiv.org/abs/2605.24660
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: 1d3af16eadbdffdb29d3a73ad9d52bd05876e73cd4d2ea4723380f510dfcb427
- raw: docs/research/sources/raw/src-agentic-q3-tool-count.html | markdown: docs/research/sources/md/src-agentic-q3-tool-count.md

## Passage 1
- locator: "Abstract"

> The RL agent is deliberately simple, > serving as a probe of the metric rather than a proposed system. As the > shortlist grows, random chance of including the correct tool rises, so > the reward naturally decreases, reducing the need for an engineered > depth penalty. On BFCL (370 tools), the learned policy nearly matches > the coverage of showing 50 tools (\$90.3\\%\$ vs \$90.8\\%\$) while > presenting only 7 on average. On ToolBench (3,251 tools), a fixed > shortlist of 5 tools achieves higher aggregate coverage (\$64.7\\%\$ > vs \$61.9\\%\$) but finds nothing on hard queries (correct tool ranked > 6th-20th). The BoR agent finds \$16.7\\%\$ on those same queries by > searching deeper. Downstream validation with Claude Sonnet 4.6 > indicates that shorter adaptive lists also improve the LLM\'s ability > to select the right tool: \$93.1\\%\$ versus \$87.1\\%\$ when always > shown 5 tools, widening to \$76.8\\%\$ vs \$60.9\\%\$ on > medium-difficulty queries where the correct tool is present but not > ranked first.

## Passage 2
- locator: "Detail passage"

> ::: metatable +-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+ | Comments: | 13 pages, 2 figures | +-----------------------------------+---------------------

## Claim

The RL agent is deliberately simple, > serving as a probe of the metric rather than a proposed system. As the > shortlist grows, random chance of including the correct tool rises, so > the reward naturally decreases, reducing the need for an engineered > depth penalty. On BFCL (370 tools), the learned policy nearly mat

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
