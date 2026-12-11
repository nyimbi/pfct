# UICrit: Enhancing Automated Design Evaluation with a UI Critique Dataset

- locator-scope: archived extract for src-uiux-q3-uicrit
- url: https://arxiv.org/html/2407.08850v3
- fetched: 2026-12-11
- published: 2024-07 (UIST 2024)
- tier: T2 | kind: review | credibility: 0.8
- models and dates: Gemini Pro Vision / Gemini 1.5 (2024); 7 professional designers, 3,059 critiques on 983 mobile screens
- sha256: 5a4c7bbd43befb99804f1404e5d3c826b4741e432d3fd11a4d5e6c7ca67acc7c
- raw: docs/research/sources/raw/src-uiux-q3-uicrit.html | markdown: docs/research/sources/md/src-uiux-q3-uicrit.md

## Passage 1
- locator: "§1 Introduction, contributions paragraph"

> We demonstrate this dataset’s utility by applying it to automate two feedback generation tasks that are useful to designers: obtaining feedback for a region of interest in a UI screen and attaining feedback, corresponding bounding boxes, and numerical design quality ratings for the entire UI screen. We leverage the latest advancements in LLMs to automate these tasks with only the UI screenshot as input and utilizing few shot prompting, with samples taken from the dataset. We experimented with various few-shot and visual prompting techniques to improve the quality of the generated comments, scores, and corresponding bounding boxes. We found that our best prompt design involves 1) using few-shot examples with similar task and visual embedding to the input UI screen, and 2) enhancing the screenshot by displaying coordinate references along its edge to help with bounding box estimation. This prompt setup resulted in a 55 percent improvement in performance over zero shot prompting, which was confirmed by design experts via a user study, demonstrating the value of this dataset in improving automated design comments generation.

## Passage 2
- locator: "§4.4.1 Correlation Between UI Screen Ratings and App Ratings"

> We obtained the following correlation coefficients: 0.007 (Aesthetics), 0.022 (Usability), and 0.023 (Overall Design Quality). Each type of rating had a weak positive correlation with the app rating. While this result deviates from expectation, it could be due to fact that the UICrit evaluation ratings were based on one or a few screens from the app, which may not represent the entire app’s design. Additionally, app ratings are influenced by many other factors such as app latency, spam/ads, cost, and customer service (Nakamura et al., 2022).

## Claim

Few-shot examples chosen by task and visual similarity from an expert critique set, plus coordinate markers on the screenshot, improved LLM UI critique quality by 55% over zero-shot; and expert screen ratings themselves showed essentially zero correlation (0.007 to 0.023) with the apps' store ratings.

## Stop

Critique quality, not pairwise judgement; one model family from 2024; app store ratings are a crude outcome measure that the authors note depends on many non-design factors.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
