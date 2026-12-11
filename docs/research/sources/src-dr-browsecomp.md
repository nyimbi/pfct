# BrowseComp: A Simple Yet Challenging

- locator-scope: archived extract for src-dr-browsecomp
- url: https://arxiv.org/abs/2504.12516
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 48b353bfedc1fb03504b22f1e3cb929671f9627d5fee7d3eb28d0477bd32a141
- raw: docs/research/sources/raw/src-dr-browsecomp.html | markdown: docs/research/sources/md/src-dr-browsecomp.md

## Passage 1
- locator: "Table 3 accuracy results"

> | Model | Accuracy (%) | Calibration Error (%) | |---|---|---| | GPT-4o | 0.6 | 69 | | GPT-4o w/ browsing | 1.9 | 82 | | GPT-4.5 | 0.9 | 68 | | OpenAI o1 | 9.9 | 65 | Deep Research11 1 Note that the Deep Research model is trained on data that specifically teach the model to be good at BrowsingComp tasks. | 51.5 | 91 | Enabling browsing for GPT-4o led to a modest improvement in accuracy (from 0.6% to 1.9%), but performance remained low. This indicates that browsing alone is not sufficient—models must also be capable of reasoning strategically, identifying relevant search paths, and interpreting retrieved content. Meanwhile, OpenAI o1, which has no browsing capability but stronger reasoning ability, achieves noticeably higher accuracy, suggesting that some BrowseComp answers can be surfaced through inference over internal knowledge.

## Passage 2
- locator: "Calibration discussion"

> As shown in Table 3, GPT-4o and GPT-4.5 achieved near-zero accuracy, highlighting the difficulty of the benchmark: without strong reasoning or tool use, models fail to retrieve the kinds of obscure, multi-hop facts BrowseComp targets. | Model | Accuracy (%) | Calibration Error (%) | |---|---|---| | GPT-4o | 0.6 | 69 | | GPT-4o w/ browsing | 1.9 | 82 | | GPT-4.5 | 0.9 | 68 | | OpenAI o1 | 9.9 | 65 | Deep Research11 1 Note that the Deep Research model is trained on data that specifically teach the model to be good at BrowsingComp tasks. | 51.5 | 91 | Enabling browsing for GPT-4o led to a modest improvement in accuracy (from 0.6% to 1.9%), but performance remained low. This indicates that browsing alone is not sufficient—models must also be capable of reasoning strategically, identifying relevant search paths, and interpreting retrieved content.

## Claim

BrowseComp: Deep Research 51.5% exact-answer accuracy with the worst calibration error (91) of tested models; GPT-4o 0.6%, GPT-4o+browsing 1.9%, o1 9.9%.

## Stop

Short-answer verifiable questions screened against baselines; results do not transfer to long-report quality or calibration in deployment.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
