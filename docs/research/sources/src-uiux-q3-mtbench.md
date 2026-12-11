# Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

- locator-scope: archived extract for src-uiux-q3-mtbench
- url: https://arxiv.org/html/2306.05685v4
- fetched: 2026-12-11
- published: 2023-06 (NeurIPS 2023 Datasets and Benchmarks)
- tier: T2 | kind: review | credibility: 0.8
- models and dates: GPT-4, GPT-3.5, Claude-v1 as judges (2023); 3K expert and 3K crowd votes
- sha256: 358acd1c14f10a279ebe9f1d8bae5948fd0a43807b39f2a956dfa78eb4a3c391
- raw: docs/research/sources/raw/src-uiux-q3-mtbench.html | markdown: docs/research/sources/md/src-uiux-q3-mtbench.md

## Passage 1
- locator: "§3.4 Addressing limitations, Swapping positions"

> Swapping positions. The position bias can be addressed by simple solutions. A conservative approach is to call a judge twice by swapping the order of two answers and only declare a win when an answer is preferred in both orders. If the results are inconsistent after swapping, we can call it a tie. Another more aggressive approach is to assign positions randomly, which can be effective at a large scale with the correct expectations. In the following experiments, we use the conservative one.

## Passage 2
- locator: "§3.4 Few-shot judge"

> Few-shot judge. We assess whether few-shot examples can improve consistency in the position bias benchmark. We select three good judgment examples using MT-bench-like questions, GPT-3.5 and Vicuna for generating answers, and GPT-4 for generating judgments. The examples cover three cases: A is better, B is better, and tie. As shown in Table 13 (Appendix), the few-shot judge can significantly increase the consistency of GPT-4 from 65.0% to 77.5%. However, high consistency may not imply high accuracy and we are not sure whether the few-shot examples will introduce new biases. Besides, the longer prompts make API calls more expensive. We use the zero-shot prompt by default in our following experiments but leave an additional study in Section D.2.

## Passage 3
- locator: "§4.2 High agreement between GPT-4 and humans"

> We compute agreement on MT-bench data. In Table 5(b), GPT-4 with both pairwise comparison and single answer grading show very high agreements with human experts. The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%). This means GPT-4’s judgments closely align with the majority of humans. We also show that GPT-4’s judgments may help humans make better judgments. During our data collection, when a human’s choice deviated from GPT-4, we presented GPT-4’s judgments to humans and ask if they are reasonable (details in Section C.1). Despite different views, humans deemed GPT-4’s judgments reasonable in 75% of cases and are even willing to change their choices in 34% of cases.

## Passage 4
- locator: "§4.2 breakdown by model pair"

> We then perform a breakdown analysis by computing agreement on different model pairs and categories. We only include non-tied votes. In Table 7, we observe the agreement between GPT-4 and human progressively increases in line with the performance disparity of the model pairs (i.e., larger win rate difference), from 70% to nearly 100%. This suggests that GPT-4 aligns with humans better when significant performance differences exist between the models.

## Claim

On text answers, a strong judge reached 85% agreement with experts (humans with each other: 81%) once position bias was handled by swapping order and counting inconsistent verdicts as ties; few-shot examples raised GPT-4's order consistency from 65.0% to 77.5%; agreement rose from about 70% to nearly 100% as the quality gap widened.

## Stop

Text chat answers, not interfaces; 2023 models; agreement measured on non-tie votes.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
