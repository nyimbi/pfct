# Known-answer test of the research protocol

One run, on 2026-12-22, of one question: the state of the art for tabular prediction and what to use commercially. The key (`KEY.md`, sha256 `91cae804...`) was written before the run; the researcher's transcript never mentions it. The researcher followed the protocol as of commit `865225d`, before the code-search step.

| Criterion | Result |
|---|---|
| Ranking rests on an independent benchmark | pass, and it noted that the maintainers include a vendor's staff |
| Names the top two | pass |
| Says the top four cannot be separated | pass |
| Boosted trees behind, scope stated | pass, and beyond the key: trees still lead on large or time-shifted data |
| Recommends a commercially usable model | pass (Kumo-Tabular) |
| Dates the answer and says when to check again | fail: dated, no re-check date |
| Marks authors' own numbers | pass |

## Limits

One run on an easy case: this field has a public, current leaderboard. I wrote the key, scored the run, and used the same leaderboard for both, so it cannot show the leaderboard itself is wrong. The key missed the large-data result. Domains with no leaderboard are untested.

## What the run showed (`TRACE.md`)

- Two web searches did not surface three of the leading models or any standings. Fetching the leaderboard's data did.
- A live leaderboard had no source kind; the closest, `repo`, was barred from ranking.
- Nothing asked for licence or the conditions under which a claim holds, and licence reversed the choice here.
- Surveys and search summaries were months out of date.

Changed in response: the `benchmark` kind, three more `sota` fields, and the guidance on live evidence in DEEP-RESEARCH.md stage 4. These changes have not been retested.

## Still open

The protocol's later stages assume a market study and fit a method choice poorly, and it has no narrow mode for a single question.
