# Design Theater: Evaluating the Gap Between User-Facing Design Reasoning and Implementation in Generative UI Tools

- locator-scope: archived extract for src-uiux-q3-design-theater
- url: https://arxiv.org/html/2607.22928
- fetched: 2026-12-11
- published: 2026-07 (arXiv); AIES 2026 proceedings 2026-10-11, doi 10.1609/aies.v9i2.43227
- tier: T2 | kind: review | credibility: 0.8
- models and dates: ChatGPT, Claude, Firebase Studio, Vercel v0, Bolt as of 2026; 24 tasks, 120 interfaces
- sha256: f6cbb8ea42ecbe790ea72d7551492cb447ca4e76e2fb4cb7719b321131af2398
- raw: docs/research/sources/raw/src-uiux-q3-design-theater.html | markdown: docs/research/sources/md/src-uiux-q3-design-theater.md

## Passage 1
- locator: "Abstract"

> Generative UI tools promise to democratize UI design by turning natural language descriptions into complete interfaces. Alongside the interface, these tools generate user-facing design rationales that explain their layout, accessibility, and design choices. However, it remains unclear whether these stated rationales are actually reflected in the interfaces they produce. We call this disconnect “Design Theater”: plausible and confident design rationales that have little relationship to the actual implementation. To study this phenomenon, we introduce a benchmark and three metrics for measuring Design Theater. The benchmark includes 24 UI generation tasks spanning structural, styling, and functional design requirements. Using this benchmark, we evaluate 120 interfaces created by five generative UI tools. On average, roughly 25% of user-facing design rationales are not implemented in the generated interface, and the implementation failure increases to 34% for functional requirements. Tools recognize roughly half of the UX principles embedded in prompts (mean = 0.54), with four of five tools implementing 6% or fewer functional principles. We also measure interface similarity across tools and find convergence in visual appearance and layout organization, with greater variation in color choices. Overall, we contribute: 1) the concept of Design Theater; 2) a benchmark with metrics for assessing whether the stated reasoning of generative UI tools is reflected in their implementations; 3) and findings from a systematic evaluation of these tools. We discuss what these findings mean for the design and evaluation of generative UI tools.

## Passage 2
- locator: "§1 Introduction, findings"

> Our findings suggest that, on average, roughly 25% of user-facing design reasoning is not implemented in the generated interface, with implementation failures increasing to 34% for functional requirements. Tools recognize roughly half of the UX principles implicitly embedded in prompts (mean PAS = 0.54), with four of the five tools implementing 6% or fewer functional principles. We also find convergence across tools: when given the same prompt, generated interfaces showed narrow pairwise differences in visual appearance and layout organization, while color choices varied more widely. Based on these findings, we discuss the implications for how generative UI tools are evaluated and for the stakeholders who increasingly review their output.

## Passage 3
- locator: "§5 Results, Metric 1 TFS"

> Figure 1 shows the average TFS scores for each tool across its generated interfaces, while Table 1 in its second column reports the overall TFS results. No tool consistently delivered on its design reasoning, and the cross-tool mean TFS score was 0.75, indicating that roughly one in four stated design rationales did not fully appear in the generated interface. Four tools (Claude, Bolt, ChatGPT, and Vercel v0) clustered between 0.74 and 0.87, suggesting descriptively similar overall performance, with Claude achieving the highest alignment at 0.87. Firebase scored lowest, with a mean TFS of 0.53, below the range observed for the other four tools.

## Claim

Generative UI tools' own design rationales overstate what they built: about 25% of stated rationales, and 34% of functional ones, are not implemented, and tools converge on similar visual appearance and layout.

## Stop

About generators' self-reports, not about judges scoring others' work; five tools; the AIES landing page sits behind a bot check, so the arXiv HTML is the archived copy.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
