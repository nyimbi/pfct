# Can GPT-4o Evaluate Usability Like Human Experts? A Comparative Study on Issue Identification in Heuristic Evaluation

- locator-scope: archived extract for src-uiux-q3-gpt4o-heuristic
- url: https://arxiv.org/html/2506.16345v1
- fetched: 2026-12-11
- published: 2025-06
- tier: T2 | kind: review | credibility: 0.8
- models and dates: GPT-4o (2024 to 2025); screenshots of one web system; HCI expert evaluators
- sha256: 3605555678d504cc8a0c5612e4e478c3e6ab01a7bd50c274ed5e2ad8dd550db4
- raw: docs/research/sources/raw/src-uiux-q3-gpt4o-heuristic.html | markdown: docs/research/sources/md/src-uiux-q3-gpt4o-heuristic.md

## Passage 1
- locator: "Abstract"

> Heuristic evaluation is a widely used method in Human-Computer Interaction (HCI) to inspect interfaces and identify issues based on heuristics. Recently, Large Language Models (LLMs), such as GPT-4o, have been applied in HCI to assist in persona creation, the ideation process, and the analysis of semi-structured interviews. However, considering the need to understand heuristics and the high degree of abstraction required to evaluate them, LLMs may have difficulty conducting heuristic evaluation. However, prior research has not investigated GPT-4o’s performance in heuristic evaluation compared to HCI experts in web-based systems. In this context, this study aims to compare the results of a heuristic evaluation performed by GPT-4o and human experts. To this end, we selected a set of screenshots from a web system and asked GPT-4o to perform a heuristic evaluation based on Nielsen’s Heuristics from a literature-grounded prompt. Our results indicate that only 21.2% of the issues identified by human experts were also identified by GPT-4o, despite it found 27 new issues. We also found that GPT-4o performed better for heuristics related to aesthetic and minimalist design and match between system and real world, whereas it has difficulty identifying issues in heuristics related to flexibility, control, and user efficiency. Additionally, we noticed that GPT-4o generated several false positives due to hallucinations and attempts to predict issues. Finally, we highlight five takeaways for the conscious use of GPT-4o in heuristic evaluations.

## Passage 2
- locator: "§1 Introduction, first paragraph"

> Assessment of User Interfaces (UI) is crucial in developing software. Usually, this assessment focuses on evaluating UI and user interaction using various criteria, such as usability [46], which is defined as "the degree to which a system, product, or service allows specified users to achieve specific goals with efficiency, effectiveness, and satisfaction in a specified context of use" [16]. Usability plays an important role in the acceptance of software by users, and therefore it becomes essential to carry out usability evaluations [46, 30]. Although usability testing is a valuable method for collecting feedback from real users, it can require more time and costs to perform [46, 42]. In this sense, usability inspections can be employed as an alternative. They involve HCI experts reviewing the UI to identify issues in the interface and its available interaction with the software [42].

## Claim

Given screenshots and Nielsen's heuristics, GPT-4o recovered only 21.2% of the issues human experts found, did better on aesthetic and minimalist design and real-world match, worse on flexibility, control and efficiency, and produced false positives from hallucination.

## Stop

One web system, one model, one prompt; experts are the ground truth, not users.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
