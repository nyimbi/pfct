# MLLM as a UI Judge: Benchmarking Multimodal LLMs for Predicting Human Perception of User Interfaces

- locator-scope: archived extract for src-uiux-q3-mllm-ui-judge
- url: https://arxiv.org/html/2510.08783v1
- fetched: 2026-12-11
- published: 2025-10-09 (arXiv v1)
- tier: T2 | kind: review | credibility: 0.8
- models and dates: Claude 3.5 Sonnet, GPT-4o, Llama-3.2-11B-Vision (2024 models); humans: 500 MTurk workers, 15,000 responses, 30 static UIs
- sha256: 27da4a515f646963b5f1e814d8a459f74c251a96e079722eb2bc830452d3d51c
- raw: docs/research/sources/raw/src-uiux-q3-mllm-ui-judge.html | markdown: docs/research/sources/md/src-uiux-q3-mllm-ui-judge.md

## Passage 1
- locator: "§4.2 Table 4, pairwise accuracy by factor, row Claude-3.5"

> | Claude-3.5 | 47.01 | 54.98 | 61.35 | 61.75 | 61.75 | 58.17 | 68.53 | 78.49 | 47.81 | 59.98 |

## Passage 2
- locator: "§4.2.1 Preference Prediction"

> All accuracies are reported in Table 4. They can vary drastically among the factors. GPT-4o and Claude both perform best when asked which UI is more Interesting, with accuracies around and , respectively. This is similar to Table 3, where factor Interesting has the highest correlation coefficients and thus is highly predictable. All models perform poorly when judging Ease of Use, with the accuracies around and effectively indicating unpredictability. This is similar to Table 3, where factor Ease of Use has near-zero correlation coefficients. Both Claude and GPT-4o stand out in some areas while falling short in others. Llama is close to random across all factors. The overall accuracy reflects this, with both Claude and GPT-4o being close to and Llama being close to a random .

## Passage 3
- locator: "§5.1 MLLMs as Approximators"

> Across all three models, the benchmark data illustrate that models can achieve reasonably high accuracy within for absolute score tasks (Table 4) and GPT and Claude perform reasonably well in pairwise tasks where the two UIs have a significant degree of difference (Figure 3). However, the same models perform less effectively in terms of exact accuracy (Claude 48% and GPT 40%) and when there is a small degree of difference in pairwise tasks. In fact, the models performed near random on pairwise tasks with small degrees of difference. Further, MAE scores ranged from 0.53 to 0.64, and MSE scores ranged from 0.44 to 0.66. While these scores are moderate, they are also significant enough to reflect that state of the art models cannot fully replace human evaluation.

## Passage 4
- locator: "§5.5 Future Work & Limitations, second paragraph"

> While our findings reveal MLLM’s capability to emulate human UI perceptions to a moderate degree, several limitations of this study still persist. Firstly, the entirety of both the human and Firstly, the entirety of both the human and MLLMs tasks was performed on static user interfaces. Secondly, the screens used in the study were primarily professionally made within the context of Western design standards. We leave it to future extending our line of work to the diverse, dynamic interactions that usually occur in user research.

## Claim

On static screenshots, 2024 frontier MLLMs pick the human-preferred UI about 60% of the time overall, about 69 to 78% for aesthetics and interest, at chance (about 47 to 51%) for perceived ease of use, and near chance whenever humans rate the two designs similarly.

## Stop

Ground truth is crowd perception of static screens ("the UI looks easy to use"), not measured task performance; 30 professionally made, mostly Western UIs; 2024 models only; one prompt per task, no order swapping or rubric ablation reported.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
