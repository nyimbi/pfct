# :::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#content}

- locator-scope: archived extract for src-agentic-q6-error-messages
- url: https://arxiv.org/abs/2609.35381
- fetched: 2026-12-13
- tier: T1 | kind: review | credibility: 0.75
- sha256: b9b53ebdb67341dbcc018455e76848503fd468c1ccd5017fa342b93db7a48f54
- raw: docs/research/sources/raw/src-agentic-q6-error-messages.html | markdown: docs/research/sources/md/src-agentic-q6-error-messages.md

## Passage 1
- locator: "Abstract"

> error messages tell the > reader to run a command, edit a configuration, open a web page or > wait. Many agents that read them can only call the server\'s tools. In > 150 widely used MCP servers, 949 of 3,001 error messages tell the > caller what to do next, and half of these steps depend on something > the server cannot see about the caller. On credential errors, 62 of 67 > steps ask for a terminal command, a configuration change or a web > page; on rate limits, 20 of 30 say to wait and retry without naming > the call to repeat. We tested five OpenAI models that act only through > the tools of Berkeley Function Calling Leaderboard tasks, and the > agents did what the step said.

## Passage 2
- locator: "Detail passage"

> ::: metatable +-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+ | Comments: | 15 pages, 6 tables. Submitted to the Journal of Systems and Software. Data and c

## Passage 3
- locator: "Abstract (naming a server tool: 84%/88% recovery)"

> On expired credentials, a terminal > command in the step left 45% of tasks recovered, and the loss it > caused grew from 18 points for GPT-5.5 to 69 for GPT-6 Astra. On a > rate limit, GitHub\'s \"Wait before retrying.\" left 6%. We tested two > remedies. For MCP developers, naming a server tool in the step raised > recovery on expired credentials to 84%, with the login tool in place > of the command, and on a rate limit to 88%, with the call to repeat in > place of the bare wait. For agent developers, deleting the step with a > one-sentence prompt before the model reads it raised recovery on > expired credentials to 82%. ::: metatable +-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+ | Comments: | 15 pages, 6 tables.

## Claim

error messages tell the > reader to run a command, edit a configuration, open a web page or > wait. Many agents that read them can only call the server\'s tools. In > 150 widely used MCP servers, 949 of 3,001 error messages tell the > caller what to do next, and half of these steps depend on something > the server cann

## Stop

See the citing q-note in docs/research/agentic-interface/ for the claim this extract supports and its limits; this extract records the passages only.

## Conversion

Stored markdown converted from the raw bytes (trafilatura/pandoc/direct text per fetch log 2026-12-13); quotes verbatim from that conversion, whitespace collapsed.
