# UIClip: A Data-driven Model for Assessing User Interface Design

- locator-scope: archived extract for src-uiux-q3-uiclip
- url: https://arxiv.org/html/2404.12500v1
- fetched: 2026-12-11
- published: 2024-04 (UIST 2024)
- tier: T2 | kind: review | credibility: 0.8
- models and dates: UIClip (CLIP fine-tuned), GPT-4V, Gemini-1.0-Pro, LLaVA; about 1,200 designer pairwise ratings (892 pairs) from 12 designers
- sha256: cc2ee8bbce3d6fc5a8425241b34608cab2c20818d6fbcb78cda766f33e5b4c46
- raw: docs/research/sources/raw/src-uiux-q3-uiclip.html | markdown: docs/research/sources/md/src-uiux-q3-uiclip.md

## Passage 1
- locator: "§3.2 BetterApp human ratings, reliability"

> In total, we collected around 1200 ratings from all participants. We ignored pairs that could not be described by a single caption, which led to 892 rating pairs. To measure inter-rater reliability (IRR), we initially had each participant evaluate the same set of 10 predetermined pairs. Afterward, the rating pairs were distributed randomly. We used this initial set to compute Krippendorff’s alpha score, with . We discuss the factors influencing these ratings in Section 7.2, attributing the variation to the task’s inherent subjectivity and variable individual preferences, such as familiarity with Android or iOS apps.

## Passage 2
- locator: "§5.1 Design quality results"

> In general, design quality assessment is a difficult task for all tested models, especially when evaluating human-rated pairs of real app screens. Our results are shown in Figure 5. For both BetterApp and JitterWeb, the UIClip variant trained with web pairs performed the best, with an average overall accuracy of 75.12%. In particular, we see large improvements in detecting design defects in web pages (87.1%), which is what the majority of the training process and data focused on.

## Passage 3
- locator: "§5.1 Design quality results, LVLM baselines"

> Despite their much larger size, all LVLMs performed very poorly on design quality assessment, often around the level of random guessing. Interestingly, GPT-4V (overall 51.58%) refused to provide a response for around 10% of examples, stating “I’m sorry, I can’t help you with that.” In this regard, open models such as LLaVA performed better than GPT-4V, even though LLaVA was trained by distilling GPT-4V output. However, since LLaVA was not trained to refuse requests (Liu et al., 2023), it ended up with a higher overall performance for design choice prediction (with 54.59% prediction accuracy).

## Claim

On designer-rated pairs of real app screens, 2023 to 2024 general vision-language models chose the better design at about chance (GPT-4V 51.58%), while a small model trained on paired good and degraded UIs reached 75.12%.

## Stop

Pre-2025 general models; a specialised model trained on synthetic defects; designer agreement on the pairs was itself limited.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
