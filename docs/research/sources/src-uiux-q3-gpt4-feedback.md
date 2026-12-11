# Generating Automatic Feedback on UI Mockups with Large Language Models

- locator-scope: archived extract for src-uiux-q3-gpt4-feedback
- url: https://arxiv.org/html/2403.13139v1
- fetched: 2026-12-11
- published: 2024-03 (CHI 2024)
- tier: T2 | kind: review | credibility: 0.8
- models and dates: GPT-4 (2023 to early 2024); 51 UIs rated by 3 designers, 12 expert designers in a comparison study
- sha256: 479b0e94b5a96249e4ba7c49aec59b7391d943690010be6013532ce6fb8914b6
- raw: docs/research/sources/raw/src-uiux-q3-gpt4-feedback.html | markdown: docs/research/sources/md/src-uiux-q3-gpt4-feedback.md

## Passage 1
- locator: "§1 Introduction, findings paragraph"

> We found that GPT-4 was generally accurate and helpful in identifying issues in poor UI designs, but its performance became worse after iterations of edits that improved the design, making it unsuitable as an iterative tool. Furthermore, its performance varied, depending on the guideline. GPT-4 generally performed well on straightforward checks with the data available in the UI JSON and worse when the JSON differed from what was visually or semantically depicted in the UI. Finally, although GPT-4’s feedback is sometimes inaccurate, most study participants still found this tool useful for their own design practices, as it was able to catch subtle errors, improve the UI’s text, and reason with the UI’s semantics. They stated that the errors made by GPT-4 are not dangerous, as there is a human in the loop to catch them, and suggested various use cases for the tool. Finally, we also distilled a set of concrete limitations of GPT-4 for this task.

## Passage 2
- locator: "§5.2 Performance study results, inter-rater reliability"

> The subjective nature of heuristic evaluation was already highlighted by Nielsen (Nielsen and Molich, 1990). To characterize subjectivity in our study, we computed inter-rater reliability using Fleiss’ Kappa (Fleiss et al., 1971). Accuracy ratings had an agreement score of 0.112 and helpfulness ratings had a score of 0.100, which suggests only slight agreement. In addition to the subjective nature of this task, particular choices in the phrasing of the suggestions could have also lowered agreement scores. For example, the suggestion “The icons in this group … could be more user-friendly with the addition of text labels” calls for a subjective opinion on whether or not text labels are needed, and raters might reasonably disagree.

## Passage 3
- locator: "§5.6 Heuristic evaluation study, weaknesses"

> Participants brought up weaknesses of GPT-4’s feedback, which mostly aligned with the findings in Sections 5.4 and 5.5.3. These limitations include missing the majority of the “global” violations (H1, H5, H9), limited visual understanding of the UI (H2, H8, H11), and poor knowledge of popular design conventions (H2, H7, H8, H10, H11). Finally, like the participants in the Usage study, those in this study also did not consider the LLM’s mistakes to be a significant issue. H10 said “if the feedback is correct, then is it very helpful, and if not, it is not a big deal as you can just dismiss it”, and H6 said “the 60 percent success rate is not a problem, as it saves a lot of time in the end”.

## Claim

GPT-4 heuristic evaluation was rated accurate for about half its suggestions, found 29% of violations that experts also found while experts alone found 62%, missed most global violations, and got worse after designs were improved; expert raters agreed with each other only slightly (Fleiss kappa about 0.1).

## Stop

Input was a Figma JSON plus text, not pixels; one 2023 model; experts were judging GPT-4's suggestions, not user outcomes.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
