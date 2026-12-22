# The FACTS Grounding Leaderboard: Benchmarking LLMs’ Ability to Ground Responses to Long-Form Input

- locator-scope: archived extract for src-dr-facts-full
- url: https://arxiv.org/html/2501.03200
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: b379dcaeb5c7fe5ae464f23277583a59eb4456c54abfe6160180a58f96ace317
- raw: docs/research/sources/raw/src-dr-facts-full.html | markdown: docs/research/sources/md/src-dr-facts-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Alon Jacovi Affiliation: Equal Contribution Affiliation: Google Research Andrew Wang Affiliation: Equal Contribution Affiliation: Kaggle Chris Alberti Affiliation: Equal Contribution Affiliation: Google DeepMind Connie Tao Affiliation: Equal Contribution Affiliation: Google DeepMind Jon Lipovetz Affiliation: Equal Contribution Affiliation: Kaggle Kate Olszewska Affiliation: Equal Contribution Affiliation: Google DeepMind Lukas Haas Affiliation: Equal Contribution Affiliation: Google DeepMind Michelle Liu Affiliation: Equal Contribution Affiliation: Google Cloud Nate Keating Affiliation: Equal Contribution Affiliation: Kaggle Adam Bloniarz Affiliation: Google Research Carl Saroufim Affiliation: Google Cloud Corey Fry Affiliation: Google Research Dror Marcus Affiliation: Google Research Doron Kukliansky Affiliation: Google Research Gaurav Singh Tomar Affiliation: Google DeepMind James Swirhun Affiliation: Google Cloud Jinwei Xing Affiliation: Google Cloud Lily Wang Affiliation: Google Cloud Madhu Gurumurthy Affiliation: Google Cloud Michael Aaron Affiliation: Kaggle Moran Ambar Affiliation: Google Research Rachana Fellinger Affiliation: Google Research Rui Wang Affiliation: Google Cloud Zizhao Zhang Affiliation: Google Cloud Sasha Goldshtein Affiliation: Google Research Dipanjan Das Affiliation: Equal Contribution Affiliation: Google DeepMind

## Passage 2
- locator: "opening prose, paragraph 2"

> We introduce FACTS Grounding, an online leaderboard and associated benchmark that evaluates language models’ ability to generate text that is factually accurate with respect to given context in the user prompt. In our benchmark, each prompt includes a user request and a full document, with a maximum length of 32k tokens, requiring long-form responses. The long-form responses are required to be fully grounded in the provided context document while fulfilling the user request. Models are evaluated using automated judge models in two phases: (1) responses are disqualified if they do not fulfill the user request; (2) they are judged as accurate if the response is fully grounded in the provided document. The automated judge models were comprehensively evaluated against a held-out test-set to pick the best prompt template, and the final factuality score is an aggregate of multiple judge models to mitigate evaluation bias. The FACTS Grounding leaderboard will be actively maintained over time, and contains both public and private splits to allow for external participation while guarding the integrity of the leaderboard. It can be found at https://www.kaggle.com/facts-leaderboard.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
