# React: useOptimistic

- locator-scope: archived extract for src-uiux-q4-react-useoptimistic
- url: https://react.dev/reference/react/useOptimistic
- fetched: 2026-12-11
- tier: T1 | kind: oss | credibility: 0.7
- publisher: React (Meta), react.dev
- sha256: bf76ff2033a58c617ec0f810a1ddb8eb952a745d8f6dddb19c1195dad30fe936
- raw: docs/research/sources/raw/src-uiux-q4-react-useoptimistic.html | markdown: docs/research/sources/md/src-uiux-q4-react-useoptimistic.md

## Passage 1
- locator: "§ Reference, optimistic state"

> This state is called the “optimistic” because it is used to immediately present the user with the result of performing an Action, even though the Action actually takes time to complete.

## Passage 2
- locator: "§ How the update flows"

> There’s no extra render to “clear” the optimistic state. The optimistic and real state converge in the same render when the Transition completes.

## Passage 3
- locator: "§ Optimistic delete with error recovery"

> This example shows how to display an error message when a delete fails, and the UI automatically rolls back to show the item again.

## Claim

React's useOptimistic shows the expected result immediately during an Action and falls back to the real value if the Action fails, so the failure must be surfaced to the user.

## Stop

An API reference; it does not say when optimism is safe (irreversible or high-stakes writes).

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
