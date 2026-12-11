# Synthetic Heuristic Evaluation: A Comparison between AI- and Human-Powered Usability Evaluation

- locator-scope: archived extract for src-uiux-q3-synthetic-heuristic
- url: https://arxiv.org/html/2507.02306v1
- fetched: 2026-12-11
- published: 2025-07
- tier: T2 | kind: review | credibility: 0.8
- models and dates: GPT-4 (primary), Gemini-1.5-pro, Claude 3.5 Sonnet; two mobile apps; 5 experienced UX evaluators
- sha256: 79170977f92928591a4077f96e504c9f99630386724ebf577cd6362a2a5e7b0b
- raw: docs/research/sources/raw/src-uiux-q3-synthetic-heuristic.html | markdown: docs/research/sources/md/src-uiux-q3-synthetic-heuristic.md

## Passage 1
- locator: "Abstract"

> Usability evaluation is crucial in human-centered design but can be costly, requiring expert time and user compensation. In this work, we developed a method for synthetic heuristic evaluation using multimodal LLMs’ ability to analyze images and provide design feedback. Comparing our synthetic evaluations to those by experienced UX practitioners across two apps, we found our evaluation identified 73% and 77% of usability issues, which exceeded the performance of 5 experienced human evaluators (57% and 63%). Compared to human evaluators, the synthetic evaluation’s performance maintained consistent performance across tasks and excelled in detecting layout issues, highlighting potential attentional and perceptual strengths of synthetic evaluation. However, synthetic evaluation struggled with recognizing some UI components and design conventions, as well as identifying across screen violations. Additionally, testing synthetic evaluations over time and accounts revealed stable performance. Overall, our work highlights the performance differences between human and LLM-driven evaluations, informing the design of synthetic heuristic evaluations.

## Passage 2
- locator: "§4.3.4 Synthetic evaluation had some trouble identifying across screen violations"

> We also found that the synthetic evaluation had difficulty identifying violations that involved multiple screens. We noticed that synthetic evaluation only found 43% (3/7) of the across screen violations for the rental app, whereas the expert evaluators uncovered 86% (6/7). In the language learning app, the synthetic evaluation discovered 50% (3/6) of the across screen violations, whereas the expert evaluators uncovered 83% (5/6). For instance, in the rental app, E4 noticed that the layout of one of the screens is completely different from the other ones in a continuous setup process, and thus called out that “a full screen and blurred background is not expected, which is inconsistent with the other screens.” Similarly, in the language learning app, E7 pointed out that “the use of terms such as courses, collections, lessons, and sessions is inconsistent” on multiple screens, where each screen was using one of these terms. The synthetic evaluation may have missed this violation because it did not understand that the screenshots given all belong to the same setup process. This finding also corresponded with our earlier observation that synthetic evaluation performed worse than the expert evaluators regarding the heuristic Consistency and standard, because all the across screen violations that synthetic evaluation missed in these two apps are violations of this heuristic.

## Passage 3
- locator: "§4.5 Comparison across platforms"

> We also contrasted GPT-4’s performance against that of Gemini-1.5-pro and Claude 3.5 Sonnet. We found that for the rental app, Gemini identified 59% (79/133), and Claude identified 57% (76/133), which is lower than GPT-4’s performance of 73% (97/133). For the language learning app, Gemini found 59% (67/113) and Claude identified 58% (65/113), which is lower than GPT-4’s performance of 78% (88/113). This shows that GPT-4 achieved the best coverage among all models tested, and Claude had the lowest. In addition, the performance of the Gemini and Claude model was about the same as the aggregated 5 human evaluators for the rental app at 57% (76/133) and slightly lower for the language learning app at 63% (71/113), as shown in Figure 4 and Figure 4.

## Claim

An iterated, scenario-framed GPT-4 heuristic evaluation covered 73% and 77% of a master issue set versus 57% and 63% for five pooled experts, was strongest on layout consistency, but found only 43% and 50% of cross-screen violations against experts' 86% and 83%; Gemini 1.5 and Claude 3.5 Sonnet covered 57 to 59%.

## Stop

Coverage of a master set built partly from the model's own findings, which favours the model; two apps; severity and false-positive rates matter and are reported only partly; the prompt was tuned on the same apps.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
