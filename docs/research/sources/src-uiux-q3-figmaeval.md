# FigmaEval: A Benchmark for Evaluating AI Agents in Professional UI Design

- locator-scope: archived extract for src-uiux-q3-figmaeval
- url: https://arxiv.org/html/2611.32321
- fetched: 2026-12-11
- published: 2026-11
- tier: T2 | kind: review | credibility: 0.8
- models and dates: VLM judges Claude Opus 5.5, GPT-6.1 Sol, DeepSeek V4.1 Flash, three seeded passes; eleven generator models; professional designers in a blinded pairwise arena
- sha256: d49edaad8f03fc941bbd97988def9f27a77e9375b1e9ae42db6e7dc98de420d3
- raw: docs/research/sources/raw/src-uiux-q3-figmaeval.html | markdown: docs/research/sources/md/src-uiux-q3-figmaeval.md

## Passage 1
- locator: "Abstract"

> Recent advances in AI agents have enabled autonomous UI design using professional tools such as Figma, yet evaluating their design capabilities remains challenging due to the open-ended nature of design tasks and the absence of unique ground truths. We introduce FigmaEval, a benchmark for evaluating AI agents on professional UI design tasks, comprising 84 tasks and 783 screens derived from real-world Figma design files. FigmaEval adopts a constrained-specification, open-solution paradigm, standardizing task requirements and design resources while allowing agents to independently determine layouts, visual hierarchies, component composition, and visual presentation. To assess design quality beyond reference similarity, we develop 22 expert-grounded evaluation rubrics across six dimensions and introduce a human evaluation arena where professional designers compare agent-generated designs through blinded pairwise judgments. Evaluating eleven models under a unified Figma agent setup, we find substantial agreement between rubric-based assessments and human preferences, alongside distinct differences in design practices and quality–efficiency trade-offs. FigmaEval provides a framework for systematically assessing professional UI design capabilities and understanding the strengths and limitations of current AI agents.

## Passage 2
- locator: "§4.1 VLM-as-a-Judge"

> VLM-as-a-Judge. We evaluate the generated designs using three VLM judges: Claude Opus 5.5, GPT-6.1 Sol, and DeepSeek V4.1 Flash. Judging is repeated across three seeded passes (42, 102, and 423). Prior work identifies systematic biases in model-based judges [30], motivating validation against independent human judgments. We measure model-level ranking agreement using Kendall’s and comparison-level agreement using the proportion of pairwise preferences consistent with human judgments.

## Passage 3
- locator: "§5.1 Alignment with Human Preferences"

> Alignment with Human Preferences. Fig. 4 compares Elo-based human preference rankings with rubric scores averaged across three VLM judges. The two evaluations show substantial agreement at the model level (Kendall’s ), with Claude Opus 5.5 and GPT-6 Astra occupying the top two positions under both evaluations. At the design-pair level, rubric-based preferences agree with blinded professional judgments in 76.58% of comparisons. Together, these results demonstrate substantial alignment between rubric-based evaluation and professional designer preferences at both the model-ranking and individual-comparison levels.

## Passage 4
- locator: "§5.3 Rubric Granularity"

> To assess the contribution of explicit evaluation criteria, we compare holistic scoring without predefined dimensions, scoring along the six design dimensions without detailed criteria or scoring anchors, and the full 22-criterion rubric. We hold the design artifacts, expert preferences, judges, and score aggregation fixed; the latter two schemes also share dimension weights. As shown in Table 3, human agreement increases from 65.6% with holistic scoring to 71.2% with six-dimension scoring and 76.58% with the full rubric, while model-ranking agreement rises from to and , respectively. The full rubric improves human agreement by 10.98 percentage points over holistic scoring and 5.38 points over six-dimension scoring, suggesting that detailed criteria and scoring anchors provide useful guidance beyond broad design dimensions.

## Claim

With late-2026 judges, agreement between model scores and blinded professional designer preference rose from 65.6% with holistic scoring to 71.2% with six dimensions and 76.58% with a 22-criterion anchored rubric averaged over three judges and three passes.

## Stop

Pairs come from different generator models, so quality gaps are often large; rubric scores are absolute per design, compared afterwards; Figma artifacts rather than running products; no task-based usability measure.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
