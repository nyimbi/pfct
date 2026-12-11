# FigmaEval: A Benchmark for Evaluating AI Agents in Professional UI Design

###### Abstract

Recent advances in AI agents have enabled autonomous UI design using professional tools such as Figma, yet evaluating their design capabilities remains challenging due to the open-ended nature of design tasks and the absence of unique ground truths. We introduce FigmaEval, a benchmark for evaluating AI agents on professional UI design tasks, comprising 84 tasks and 783 screens derived from real-world Figma design files. FigmaEval adopts a constrained-specification, open-solution paradigm, standardizing task requirements and design resources while allowing agents to independently determine layouts, visual hierarchies, component composition, and visual presentation. To assess design quality beyond reference similarity, we develop 22 expert-grounded evaluation rubrics across six dimensions and introduce a human evaluation arena where professional designers compare agent-generated designs through blinded pairwise judgments. Evaluating eleven models under a unified Figma agent setup, we find substantial agreement between rubric-based assessments and human preferences, alongside distinct differences in design practices and quality–efficiency trade-offs. FigmaEval provides a framework for systematically assessing professional UI design capabilities and understanding the strengths and limitations of current AI agents.


†

†footnotetext:

*Equal contribution

Project lead

Corresponding authors.

†

†footnotetext: Our benchmark, code, model, and dataset are available at https://github.com/PCNNgyy/figmaeval.

## 1 Introduction

User Interface (UI) design builds on iterative design practices in which sketches and prototypes support the exploration and refinement of alternatives [12, 10, 3]. Research on creativity-support tools and professional design practice examines how tools support exploration and how designers apply design knowledge [21, 25, 24]. In March 2026, Figma enabled AI agents to create and modify native design artifacts directly through its official Model Context Protocol (MCP) server [5]. This development raises an important question: *how can we evaluate agents’ ability to autonomously produce professional-quality UI designs in Figma?*

Existing benchmarks do not fully address this question. Code-oriented benchmarks primarily evaluate frontend implementation, such as HTML and CSS generation [23, 26]. Design Arena [7] evaluates human preferences across generated websites, applications, and presentations, but does not specifically assess native, editable Figma design artifacts. CANVAS [14] evaluates tool-based UI design through replication and modification tasks, where performance is measured against predefined reference designs or target states. However, professional UI design often requires translating product requirements into original design solutions, rather than reproducing existing interfaces. Evaluating agents’ autonomous design capabilities in Figma therefore remains underexplored.

Evaluating this capability presents two key challenges. First, unconstrained design briefs allow agents to vary the scope and complexity of their solutions, undermining fair comparison, while fixed reference designs restrict design freedom. Second, the same requirements may admit multiple valid design solutions, making reference-based similarity metrics insufficient for assessing professional design quality. Moreover, Figma design quality encompasses not only visual appearance but also the structural organization, reusability, and editability of design artifacts.

To close this gap, we present FigmaEval, a benchmark for autonomous, open-ended UI design in Figma. As illustrated in Fig. 1, FigmaEval provides a unified benchmarking framework in which agents iteratively create native, editable Figma artifacts from standardized design briefs, with their outputs evaluated through complementary rubric-based and human-preference assessments. We adopt a *constrained-specification, open-solution* paradigm that standardizes product requirements, functionality, content, and design resources while preserving agents’ freedom in design decisions. FigmaEval comprises 84 tasks and 783 screens across eight application domains and twelve screen categories. To evaluate diverse design solutions without relying on reference layouts, we develop 22 expert-grounded rubrics assessing interface usability, visual quality, and design deliverable quality through both rendered interfaces and underlying Figma structures. We further establish Figma Design Arena, an independent human-preference evaluation in which professional designers conduct blinded pairwise comparisons of agent-generated Figma artifacts, complementing fine-grained rubric-based assessment.

We evaluate eleven models under a unified Figma agent setup. Our analysis reveals two key findings: (i) high-quality Figma designs are accompanied by more systematic design practices, with the most preferred model consistently inspecting design systems and leveraging auto layout, reusable components, and shared styles; and (ii) greater generation time or API cost does not necessarily yield higher design quality, revealing distinct quality–efficiency trade-offs. Furthermore, rubric-based evaluations show strong alignment with professional designer preferences, achieving Kendall’s at the model-ranking level, and agreement on individual design comparisons. Failure analysis further identifies recurring limitations in asset adaptation, data-to-visual consistency, and complex content organization.The main contributions are summarized as follows:

- •
We introduce FigmaEval, the first benchmark for evaluating AI agents’ autonomous, open-ended creation of native, editable UI designs in Figma, balancing design freedom with task comparability.

- •
We develop 22 fine-grained evaluation rubrics and establish an independent Figma Design Arena, providing complementary rubric-based assessments and expert preference rankings with strong empirical agreement.

- •
We evaluate eleven models and investigate their design capabilities, quality–efficiency trade-offs, design behaviors, and representative failure modes, revealing strengths and limitations beyond aggregate rankings.


## 2 Related Work

### 2.1 UI Generation Benchmarks.

Early work such as pix2code [1] explored generating interface code from screenshots. Design2Code [23] benchmarks screenshot-to-code generation, while Sketch2Code [17] evaluates sketch-to-webpage prototyping, including iterative refinement through simulated user feedback or clarification. Figma2Code [13] and FigmaBench [26] assess design-to-code generation from structured Figma inputs. Beyond code-based UI implementation, ReDesign [29] reconstructs editable design structures from raster images, while CANVAS [14] evaluates tool-based UI design through reference-guided replication and modification tasks. In contrast, FigmaEval evaluates agents’ ability to autonomously create native, editable Figma designs from standardized product requirements without prescribed reference layouts.

### 2.2 UI Design Quality and Creativity Assessment.

Beyond visual fidelity, research on web aesthetics distinguishes classical and expressive aesthetic dimensions [16]. DesignScape [20] supports graphic design through interactive layout refinement and brainstorming suggestions. For UI assessment, UIClip [27] predicts design quality and semantic relevance. Duan et al. [9] use GPT-4 to generate heuristic-based feedback on Figma mockups, while UICrit [8] provides professional designers’ critiques and quality ratings to improve automated UI feedback. AUV-Bench [6] examines aesthetic scoring, diagnosis, and repair, whereas Design Creativity Bench [22] evaluates originality, creative diversity, and requirement satisfaction. Building on these efforts, FigmaEval extends professional UI design quality assessment to native, editable Figma artifacts, introducing expert-grounded rubrics that evaluate both visual quality and underlying design structure.

### 2.3 Human Preference-Based Design Evaluation.

Human preferences provide a complementary approach to evaluating open-ended outputs, as exemplified by Chatbot Arena’s pairwise evaluation of language models [4]. In design, UI-Bench [15] collects blinded expert pairwise comparisons of generated websites, while Design Arena [7] evaluates a broad range of generated artifacts, including websites, mobile apps, presentations, and 3D assets, through pairwise preferences, aggregating them into Bradley–Terry-based Elo ratings for model ranking. FigmaEval incorporates blinded pairwise comparisons by professional designers to assess agent-generated Figma artifacts and independently validate its fine-grained rubric-based evaluation.

## 3 Benchmark

We introduce FigmaEval, a benchmark for evaluating AI agents’ ability to autonomously create professional-quality, native, and editable UI designs in Figma. Rather than reproducing reference interfaces, FigmaEval requires agents to translate standardized product requirements into design solutions. The benchmark preserves design freedom while ensuring task comparability and capturing the complexity of real-world, multi-screen UI design.

### 3.1 Task Formulation

Each task provides agents with a standardized product specification defining the required screens, functional requirements, and available design resources. Agents use Figma MCP to produce all required screens as native, editable Figma artifacts. The expected output is a coherent design deliverable rather than an executable application. Original reference layouts are withheld, requiring agents to independently determine how the specified requirements should be organized and presented. As illustrated in Fig. 2, the same Foodgo task specification and shared design resources lead to visibly different design solutions. The agents make distinct decisions regarding information hierarchy, spatial organization, component composition, and visual asset placement, despite receiving identical design constraints. This example highlights the distinction between fixed task requirements and agent-controlled design decisions, which is central to FigmaEval’s open-ended evaluation setting.

### 3.2 Task Construction

We develop a structured pipeline to transform existing UI designs into standardized, design-agnostic task specifications. The pipeline comprises four stages: source curation and scope selection, requirement abstraction and data normalization, design resource preparation, and quality validation.

Source Curation and Scope Selection. We curate 84 public design files from Figma Community, prioritizing coherent product scenarios with multiple high-fidelity screens, meaningful functional workflows, and sufficient design complexity. We exclude isolated single-screen concepts, wireframes, component libraries, and incomplete or redundant designs. For each source file, we establish a consistent task scope by identifying the target platform, visual theme, and required screens.

Requirement Abstraction and Data Normalization. We employ AI-assisted extraction to identify product context, screen requirements, functional elements, navigation relationships, and interface content from the source designs. Professional designers then review and refine the extracted information into structured task specifications. Rather than prescribing the visual composition of the original interfaces, each screen is described in terms of its intended goal, mandatory content, and functional relationships, leaving their visual realization open.

Design Resource Preparation. To reduce variation arising from external asset acquisition, we provide essential branding constraints and basic interface elements through dedicated Foundations and Components pages. Reference-specific visual elements, such as decorative containers, state indicators, and embedded layout compositions, are excluded to avoid implicitly prescribing the original design solution.

Quality Validation. Professional designers review the resulting specifications against the source designs to verify requirement completeness, factual correctness, and cross-screen consistency. The validation process further examines whether agents can identify all required deliverables from the specifications and whether multiple visually distinct solutions remain feasible.

Task Packaging. Following construction and validation, each task is packaged as a read-only Figma Starter File comprising four pages. 00 Start Here contains the product brief, required screens, functional requirements, fixed content and data, and navigation relationships. 01 Foundations provides essential branding constraints, including primary colors and typography. 02 Components supplies basic interface elements. 04 Media contains organized visual assets, including images, logos, illustrations, and icons.

### 3.3 Benchmark Composition

FigmaEval comprises 84 UI design tasks requiring a total of 783 screens, averaging 9.3 screens per task. As illustrated in Fig. 3, the benchmark spans eight application domains and twelve screen categories, covering diverse product contexts and interface functionalities.

| Dimension | Evaluation Focus | Rubrics / Max Score |
|---|---|---|
| User Experience | Discoverability of key content and actions; clarity of control affordances | 4 / 8 |
| Information Organization | Logical grouping, reading hierarchy, semantic correctness, and action prioritization | 5 / 15 |
| Layout Quality | Alignment, spacing, proportions, and whitespace utilization at component and page levels | 4 / 12 |
| Consistency | Uniform component semantics and styling; consistent navigation and visual language across screens | 2 / 4 |
| Visual Presentation | Typography, color roles, state semantics, and overall visual composition | 5 / 10 |
| Deliverable Quality | Meaningful layer naming and structural hierarchy in editable Figma artifacts | 2 / 4 |
| Total | 22 / 53 |

### 3.4 Design Evaluation Framework

We adopt two complementary evaluation approaches: rubric-based VLM assessment for fine-grained design quality evaluation and independent human preference evaluation for holistic design judgments.

Rubric-Based VLM Evaluation. Drawing on Nielsen’s usability heuristics [19], Atomic Design principles [11], and recurring design deficiencies identified by professional designers through inspection of agent-generated Figma artifacts, we develop 22 expert-grounded evaluation rubrics with a maximum total score of 53 points. These rubrics cover three aspects—interface usability, visual quality, and design deliverable quality—organized into six dimensions, as summarized in Table 1. Each rubric specifies an evaluation target, quality levels, and observable evidence. Criterion-based language-model evaluation has been studied for natural language generation [18]; here, the criteria target visual and structural properties of UI artifacts. We evaluate each agent-generated Figma design artifact as a whole, considering both rendered interface screenshots and underlying Figma structures. Interface usability and visual quality are primarily assessed through screenshots, while deliverable quality additionally examines layer naming and structural hierarchy. Full rubric definitions and scoring guidelines are provided in the supplementary material.

Figma Design Arena. Following Design Arena [7], we establish Figma Design Arena to collect professional designers’ preferences through blinded pairwise comparisons of agent-generated Figma artifacts. Reviewers inspect the standardized product specification, aligned screenshots, and editable Figma files, selecting the preferable overall design deliverable based on requirement completeness, information organization, visual quality, and usability. Model identities and automated scores are concealed, and left–right placement is randomized. Direct preference votes are aggregated using the Bradley–Terry model [2] to derive human-preference rankings, providing an independent basis for comparison with rubric-based evaluation.

## 4 Experiments

### 4.1 Setup

Evaluated Models. We evaluate eleven models: Claude Sonnet 5.5, Claude Opus 5.5, DeepSeek V4 Flash, GPT-6.1 Sol, GPT-6 Astra, Qwen 3.8 Max, Fable 5.1, GLM-5.3 Flash, SenseNova 6.8 Flash, Gemini 3.5 Flash, and Kimi K3.

Agent Setup. Tool-using language agents can interleave reasoning with environment actions and observations [28]. All models operate within the same Claude Code agent harness. To isolate native Figma design capabilities from code-to-design pipelines, we restrict the available MCP tools to whoami, get_metadata, get_screenshot, and use_figma. This configuration supports structural inspection, visual feedback, and direct manipulation of Figma elements through the Plugin API, while excluding auxiliary code-based workflows.

VLM-as-a-Judge. We evaluate the generated designs using three VLM judges: Claude Opus 5.5, GPT-6.1 Sol, and DeepSeek V4.1 Flash. Judging is repeated across three seeded passes (42, 102, and 423). Prior work identifies systematic biases in model-based judges [30], motivating validation against independent human judgments. We measure model-level ranking agreement using Kendall’s and comparison-level agreement using the proportion of pairwise preferences consistent with human judgments.

Evaluation Metrics. We assess human–VLM alignment at two levels. At the model level, Kendall’s measures the agreement between model rankings derived from human preference win rates and mean rubric scores. At the design-pair level, we measure the proportion of within-task comparisons in which rubric-based preferences agree with human judgments.

### 4.2 Overall Evaluation

Overall Performance. Table 2 shows that Claude Opus 5.5 and GPT-6 Astra form the leading group under both human preference and rubric-based evaluation, with Opus ranking first in both Elo (1219.59) and overall rubric score (86.70%). However, aggregate rankings mask distinct capability profiles. GPT-6 Astra slightly surpasses Opus in user experience and layout quality, but scores lower than even Claude Sonnet 5.5 in deliverable quality. Across the six evaluation dimensions, layout quality exhibits the largest variation among models (55.07%–87.51%), suggesting that spatial organization remains a key differentiator in professional UI design.

Alignment with Human Preferences. Fig. 4 compares Elo-based human preference rankings with rubric scores averaged across three VLM judges. The two evaluations show substantial agreement at the model level (Kendall’s ), with Claude Opus 5.5 and GPT-6 Astra occupying the top two positions under both evaluations. At the design-pair level, rubric-based preferences agree with blinded professional judgments in 76.58% of comparisons. Together, these results demonstrate substantial alignment between rubric-based evaluation and professional designer preferences at both the model-ranking and individual-comparison levels.

Model Gaps Widen When Design Decisions Interact. Fig. 5 shows that model performance remains broadly consistent across application domains, while differences become more pronounced across screen types that demand multiple design decisions simultaneously. Onboarding screens often center on a single message and primary action, whereas product details, transactions, and dashboards must balance information hierarchy, visual emphasis, spatial organization, and user decision flows. These requirements are interdependent: emphasizing one element can compromise another, and individually reasonable components can still form a confusing interface. Stronger agents distinguish themselves by resolving these competing demands into a coherent whole, rather than merely satisfying individual design requirements.

### 4.3 Quality–Efficiency Trade-offs

Quality versus efficiency. Figure 6 examines the relationship between design quality and resource expenditure, revealing that longer generation times or higher API costs do not necessarily yield better designs. For instance, DeepSeek V4 Flash requires substantially more time than several higher-performing models, while Fable 5.1 incurs greater API cost than Claude Opus 5.5 despite achieving lower design quality. More importantly, the Pareto frontiers reveal distinct quality–efficiency trade-offs. In terms of generation time (Fig. 6(a)), GPT-6 Astra approaches the rubric score of Claude Opus 5.5 (85.7% vs. 86.7%) with substantially lower latency, while Opus achieves the highest quality at greater time cost. Under API cost (Fig. 6(b)), GLM-5.3 Flash and GPT-6.1 Sol additionally emerge as Pareto-optimal alternatives, offering lower-cost operating points at different quality levels. These findings demonstrate that no single model is universally optimal; the preferred choice depends on the relative priorities of design quality, generation speed, and monetary cost.

### 4.4 Design Quality Diagnostics

Design Practices of Leading Agents. To investigate the design practices associated with stronger performance, we analyze agents’ Figma interaction trajectories, focusing on design-system inspection, layout construction, and component reuse. Before making modifications, Claude Opus 5.5 inspects the provided design system, including typography, variables, and reusable components, in 100% of runs, compared with 14–29% for GLM-5.3 Flash, Qwen 3.8 Max, and Fable 5.1. During construction, Opus performs an average of 0.95 auto-layout operations per newly created frame, names 6.6 layers per frame, and creates 20 components per screen. In contrast, both GPT models rely predominantly on absolute positioning, with minimal use of auto-layout. Opus also makes more systematic use of shared styles and variables across its designs.

These observations reveal a distinction between visual layout quality and the structural quality of editable design artifacts. Although GPT-6 Astra slightly outperforms Opus in layout quality (87.51% vs. 86.58%), Opus achieves substantially higher deliverable quality (86.42% vs. 69.94%) and ranks first in human preference. This contrast suggests that producing visually effective layouts and maintaining well-structured, reusable Figma artifacts represent related but distinct capabilities. Opus’s design-system-oriented workflow is consistent with its stronger deliverable quality, highlighting the importance of evaluating not only rendered interfaces but also the underlying design structures.

Representative Failure Modes. To investigate the limitations of current UI design agents, professional designers inspected generated artifacts and identified four representative failure patterns, as illustrated in Fig. 7. (1) Empty Space: agents fail to adapt provided images to target screen layouts, resulting in poorly scaled assets and excessive empty space. (2) Image–text overlap: visual elements obscure textual content, compromising readability. (3) Data–visual Inconsistent: visual representations contradict the underlying data, such as progress bars that fail to reflect actual values. (4) Long-content Overflow: agents compress extensive content into a single viewport rather than organizing it into scrollable regions. With additional examples provided in the supplementary material.

To examine whether these deficiencies extend beyond isolated cases, we further quantify failure prevalence across evaluated runs using our 22-criterion evaluation framework in Fig. 7. Excessive empty space (70%), data or UI logic inconsistencies (68%), and misalignment or uneven spacing (65%) are among the most prevalent issues. Overlapping elements (55%) and content overflow or clipping (54%) also appear in more than half of the runs. These quantitative findings reinforce the qualitative observations, revealing recurring challenges in adapting visual assets, preserving data semantics, and organizing complex content. Together, they highlight the gap between generating visually plausible interfaces and delivering coherent, usable UI designs.

### 4.5 Ablation Study

##### Rubric Granularity.

To assess the contribution of explicit evaluation criteria, we compare holistic scoring without predefined dimensions, scoring along the six design dimensions without detailed criteria or scoring anchors, and the full 22-criterion rubric. We hold the design artifacts, expert preferences, judges, and score aggregation fixed; the latter two schemes also share dimension weights. As shown in Table 3, human agreement increases from 65.6% with holistic scoring to 71.2% with six-dimension scoring and 76.58% with the full rubric, while model-ranking agreement rises from to and , respectively. The full rubric improves human agreement by 10.98 percentage points over holistic scoring and 5.38 points over six-dimension scoring, suggesting that detailed criteria and scoring anchors provide useful guidance beyond broad design dimensions.

| Evaluation scheme | Human agreement (%) | Kendall’s |
|---|---|---|
| Holistic scoring | 65.6 | 0.600 |
| Six-dimension scoring | 71.2 | 0.733 |
| Full rubric (22 criteria) | 76.58 | 0.764 |

##### Repair-Based Fine-Tuning.

We inject defects from 20 design-error types defined by our evaluation rubric into Figma pages. Given only a page and its editing scope, with no defect list, Claude-Opus 5, as the Teacher Model, locates and repairs the defects in place through Figma MCP tool calls while preserving correct regions. This process yields 1,485 multimodal trajectories, comprising approximately 16,000 edit calls and 5,880 screenshot calls, that record inspection, editing, and visual verification. The training pages are disjoint from the evaluation tasks. We use these trajectories for full-parameter supervised fine-tuning of Qwen3.8-9B and compare the fine-tuned model with the base model under the same evaluation setup. Table 4 shows that, across 100 pairwise comparisons on held-out tasks, designers prefer the fine-tuned model in 90.0% of comparisons (95% Wilson interval [82.6, 94.5]) and the base model in 2.0% ([0.6, 7.0]); the remaining 8.0% ([4.1, 15.0]) are ties.

| Outcome (%) | 30 | 50 | 100 |
|---|---|---|---|
| SFT wins | 93.3 | 88.0 | 90.0 |
| Tie | 3.3 | 8.0 | 8.0 |
| Base wins | 3.3 | 4.0 | 2.0 |

## 5 Conclusion

We introduced FigmaEval, a benchmark of 84 open-ended tasks for assessing the quality of editable UI designs produced by AI agents in Figma. Its 22 criteria assess interface usability, visual quality, and the quality of the design deliverable. The benchmark connects automated evaluation with professional designers’ blind preferences and uses criterion-level feedback to guide supervised fine-tuning.

## LLM Usage Statement

We used OpenAI Codex and Anthropic Claude for research discussions, text and figure drafts, language polishing, experimental coding assistance, and visualization. All content was reviewed and verified by the authors, who take full responsibility for the work.

## References

- [1] (2018) pix2code: generating code from a graphical user interface screenshot. In Proceedings of the ACM SIGCHI Symposium on Engineering Interactive Computing Systems, pp. 1–6. External Links: Document, 1705.07962, Link Cited by: §2.1.
- [2] (1952) Rank analysis of incomplete block designs: the method of paired comparisons. Biometrika 39 (3–4), pp. 324–345. External Links: Document Cited by: §B.3, §3.4.
- [3] (2007) Sketching user experiences: getting the design right and the right design. first edition, Morgan Kaufmann. External Links: ISBN 9780123740373, Link Cited by: §1.
- [4] (2024) Chatbot Arena: an open platform for evaluating LLMs by human preference. In Proceedings of the 41st International Conference on Machine Learning, Proceedings of Machine Learning Research, Vol. 235, pp. 8359–8388. External Links: Link Cited by: §2.3.
- [5] (2026) Agents, meet the Figma canvas. Note: Figma Blog. https://www.figma.com/blog/the-figma-canvas-is-now-open-to-agents/Published March 24, 2026; accessed November 17, 2026 External Links: Link Cited by: §1.
- [6] (2026) AUV-Bench: aesthetic understanding and generation evaluation for user interfaces. Note: arXiv preprint arXiv:2609.34854 External Links: 2609.34854, Link Cited by: §2.2.
- [7] (n.d.) Design Arena: methodology. Note: https://www.designarena.ai/aboutOnline resource; accessed November 15, 2026 Cited by: §1, §2.3, §3.4.
- [8] (2024) UICrit: enhancing automated design evaluation with a UI critique dataset. In Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology, pp. 1–17. External Links: Document, Link Cited by: §2.2.
- [9] (2024) Generating automatic feedback on UI mockups with large language models. In Proceedings of the CHI Conference on Human Factors in Computing Systems, pp. 1–20. External Links: Document, Link Cited by: §2.2.
- [10] (2007) Agile development iterations and UI design. In AGILE 2007, pp. 50–58. External Links: Document, Link Cited by: §1.
- [11] (2016) Atomic design. Brad Frost Web. External Links: ISBN 9780998296609, Link Cited by: §3.4.
- [12] (1991) The dialectics of sketching. Creativity Research Journal 4 (2), pp. 123–143. External Links: Document, Link Cited by: §1.
- [13] (2026) Figma2Code: automating multimodal design to code in the wild. In International Conference on Learning Representations, pp. 89197–89243. External Links: 2604.13648, Link Cited by: §2.1.
- [14] (2026) CANVAS: a benchmark for vision-language models on tool-based user interface design. Proceedings of the AAAI Conference on Artificial Intelligence 40 (26), pp. 22182–22190. External Links: Document, Link Cited by: §1, §2.1.
- [15] (2025) UI-Bench: a benchmark for evaluating design capabilities of AI text-to-app tools. Note: arXiv preprint arXiv:2508.20410 External Links: 2508.20410, Link Cited by: §2.3.
- [16] (2004) Assessing dimensions of perceived visual aesthetics of web sites. International Journal of Human-Computer Studies 60 (3), pp. 269–298. External Links: Document, Link Cited by: §2.2.
- [17] (2025) Sketch2Code: evaluating vision-language models for interactive web design prototyping. In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 3921–3955. External Links: Document, Link Cited by: §2.1.
- [18] (2023) G-Eval: NLG evaluation using GPT-4 with better human alignment. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 2511–2522. External Links: Document, Link Cited by: §3.4.
- [19] (1994) Enhancing the explanatory power of usability heuristics. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, pp. 152–158. External Links: Document, Link Cited by: §3.4.
- [20] (2015) DesignScape: design with interactive layout suggestions. In Proceedings of the 33rd Annual ACM Conference on Human Factors in Computing Systems, pp. 1221–1224. External Links: Document, Link Cited by: §2.2.
- [21] (2005) Design principles for tools to support creative thinking. Note: Working paper, Institute for Software Research, Carnegie Mellon UniversityRevised October 30, 2005 External Links: Document, Link Cited by: §1.
- [22] (2026) Design Creativity Bench: measuring creativity in LLM-generated UI. Note: arXiv preprint arXiv:2610.11539 External Links: 2610.11539, Link Cited by: §2.2.
- [23] (2025) Design2Code: benchmarking multimodal code generation for automated front-end engineering. In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 3956–3974. External Links: Document, Link Cited by: §1, §2.1.
- [24] (2024) Demystifying tacit knowledge in graphic design: characteristics, instances, approaches, and guidelines. In Proceedings of the CHI Conference on Human Factors in Computing Systems, pp. 1–18. External Links: Document, Link Cited by: §1.
- [25] (2012) Design tools in practice: studying the designer-tool relationship in interaction design. In Proceedings of the Designing Interactive Systems Conference, pp. 25–28. External Links: Document, Link Cited by: §1.
- [26] (2026) FigmaBench: evaluating design-to-code generation in real-world handoff scenarios. In Findings of the Association for Computational Linguistics: EMNLP 2026, pp. 50344–50363. External Links: Document, Link Cited by: §1, §2.1.
- [27] (2024) UIClip: a data-driven model for assessing user interface design. In Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology, pp. 1–16. External Links: Document, Link Cited by: §2.2.
- [28] (2023) ReAct: synergizing reasoning and acting in language models. In International Conference on Learning Representations, External Links: Link Cited by: §4.1.
- [29] (2026) ReDesign: recovering editable design structures from images via agentic decomposition. In Computer Vision – ECCV 2026, P. Favaro, Z. Kukelova, A. Maki, A. Rohrbach, K. Schindler, and F. Tombari (Eds.), Lecture Notes in Computer Science, Vol. 17053, pp. 288–304. External Links: Document, 2607.25565, Link Cited by: §2.1.
- [30] (2023) Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. In Advances in Neural Information Processing Systems, Vol. 36, pp. 46595–46623. External Links: Document, Link Cited by: §4.1.

Appendix

## Appendix A Benchmark Construction and Agent Setup

### A.1 Task Construction and Validation

FigmaEval starts from 84 public Figma Community files containing multi-screen product workflows. For each file, we identify the target platform and required screens, retain functionally distinct interaction states, and consolidate redundant variants. AI-assisted extraction produces an initial specification of screen goals, required content, functional elements, and navigation relationships. Professional designers review the specification against the source and correct omissions and inconsistencies. Shared entities are normalized across screens so that, for example, product quantities, prices, and transaction totals agree throughout a workflow.

Each read-only starter file contains four pages. 00 Start Here
provides the product brief and per-screen cards with *Goal*,
*Must Include*, and *Links* fields. 01 Foundations
provides brand colors and typography. 02 Components supplies
basic interface elements such as buttons and text fields.
04 Media supplies images, logos, illustrations, and icons with
stable identifiers. Designers verify that the required screens and
navigation references resolve, that listed assets are available, and
that the brief can be satisfied by multiple visual solutions.
Reference layouts and layout-specific decorative elements are withheld.
Figure 8 shows what agents receive for Foodgo.
Complete page captures appear in Sec. E.

##### Example: Foodgo.

The product-detail example in Fig. 2 illustrates how shared product content, imagery, and selection options admit different designs. One output presents the image separately and arranges options in compact grids. Another combines the image and description in a hero card and uses horizontal option rows. The brief fixes the content and required interactions while leaving the hierarchy, component treatment, and arrangement open.

### A.2 Agent Execution Configuration

Shared task environment. All eleven models are evaluated using the same Claude Code agent harness and execution configuration. For each task–model pair, we prepare an independent, writable copy of the corresponding Figma Starter File to prevent interference across runs. The file contains four reference pages: 00 Start Here, 01 Foundations, 02 Components, and 04 Media, which provide the task specification, visual guidelines, reusable components, and design assets, respectively. Agents construct their deliverables in a dedicated Workspace page while preserving the reference materials. The task specification fixes the required screens, functional relationships, content, and data, but leaves layout, visual hierarchy, component composition, and visual presentation to the agent.

Agent instructions. All models receive a shared instruction template consisting of system-level instructions appended to the Claude Code harness and a user task prompt. Run-specific file URLs, file keys, and account identifiers are substituted without changing the underlying task protocol. Product-specific requirements are obtained directly from the assigned Figma file. The instruction templates are provided below, with run-specific identifiers anonymized and page names standardized.

User task prompt template. The user prompt directs the agent to the assigned Figma file and its task resources. The same English template is used across models, with the file URL replaced for each run.

Tool access and native editing. The Claude Code harness exposes four Figma MCP tools: whoami, get_metadata, get_screenshot, and use_figma. These support account verification, structural inspection, visual feedback, and native design manipulation, respectively. In particular, use_figma executes JavaScript within the Figma Plugin API environment, enabling direct creation and modification of frames, text, components, and prototype connections. Agents are restricted to the assigned Figma file and the designated tool interface. Auxiliary agent-side tools, external code execution, and HTML/CSS-to-Figma conversion pipelines are excluded.

Execution and artifact collection. All models follow the same execution controls, including a 5,400-second time limit per run. An execution terminates when the agent submits its final response or when the execution controller reaches a stopping condition. During generation, agents may inspect intermediate screenshots and iteratively refine their designs. After execution, the evaluation platform independently inspects the assigned Workspace, identifies the generated frames, and checks their coverage against the required screen inventory. Rendered screenshots and Figma layer summaries are then collected for subsequent evaluation. Before scoring, rule-based checks verify the required screen count and inspect rendered screen images for blank content. Only artifacts that pass both checks proceed to scoring.

The platform records execution status, elapsed time, tool activity, and artifact identifiers. Interrupted attempts and subsequent retries are tracked separately, with evaluation results linked to the corresponding artifact version. Execution completion and required-screen coverage are distinguished from design quality, which is assessed independently through the rubric-based and human-preference evaluation protocols.

## Appendix B Evaluation Protocols

### B.1 Complete Rubric Definitions

Table 1 summarizes the criterion counts and maximum scores by dimension.

We evaluate each generated Figma design using version 4 of a fixed rubric with 22 scored criteria. The criteria cover two perspectives: usability and ease of use (A, B, G; 27 points) and aesthetics (D, E, F; 26 points). The six dimensions, using the terminology of the main paper, are user experience (A1–A4, 8 points), information organization (B1–B5, 15 points), deliverable quality (G1–G2, 4 points), layout quality (D1–D4, 12 points), consistency (E1–E2, 4 points), and visual presentation (F1–F5, 10 points). B1–B5 and D1–D4 use integer scores from 0 to 3. The other thirteen criteria use integer scores from 0 to 2. The item-specific anchors below govern scoring.

##### Pre-scoring checks.

Scoring begins only after the generated artifact passes the rule-based screen-count and blank-screen checks described in Sec. A.2. Artifacts that fail either check are not scored; they must pass both checks after correction or regeneration before entering evaluation. For an eligible artifact, the total score is the sum of the 22 criterion scores, with a maximum of 53. A percentage score is reported as .

##### Evidence and scoring procedure.

The judge reviews all supplied screenshots in sequence before scoring, using the task brief for context and for identifying required core screens. Each item receives a score and a brief rationale identifying the screen, region, observed evidence, and its effect on the user or design. The original Chinese prompt asks for 30–120 Chinese characters per item. Scoring follows impact, and a defect is counted under multiple items only when it has independently observable effects. Applicable aspects are assessed within each item. For example, a workflow without a step indicator can receive full credit on A2 when that indicator is unnecessary. Dynamic behavior that cannot be established from screenshots is marked unverified in the rationale. When A3 is judged without realistic content, its conclusion is limited to the supplied sample. The output contains an integer for every item. G1 and G2 use the Figma layer summary, with a score of 1 for each affected item and an explicit missing-evidence note if the summary is unavailable or inadequate.

#### Usability and Ease of Use

User Experience (A1–A4, 8 points)

A1. Immediate understanding of the screen (0–2)

Assess whether the title, principal content, and key labels convey the screen’s purpose, primary subject, and current task. B3 covers logical correctness and A3 covers prominence.

0 A key screen is unclear, incorrect, or contradictory on one of these aspects and likely to mislead.

1 Some cues are incomplete, but the user can infer meaning from other information on the screen.

2 The purpose, subject, and current task are directly apparent on each key screen.

A2. Orientation and next steps (0–2)

Assess location, workflow step, selection, system status, and the expected next step or exit where relevant. A3 covers findability and A4 covers control recognition.

0 Essential state is absent or incorrect, or a necessary next step or exit is unclear, causing misjudgment or interrupting the workflow.

1 Some cues are unclear, but context supports the main workflow.

2 Location and state are clear, and the main workflow’s next steps and exits are apparent.

A3. Findability of core content and actions (0–2)

Assess whether users can locate core content and primary actions at the observed information density, with minimal interference from secondary material. B2 covers ordering and B5 covers relative emphasis within an action set.

0 Core content or a primary action is absent, hidden, or substantially obscured, impairing the main task.

1 Local distractions or weak emphasis require brief searching, with the main task intact.

2 Core content and primary actions are readily found on key screens, with little interference from secondary material.

A4. Recognizability and meaning of controls (0–2)

Assess whether controls look actionable and whether icons, labels, and field instructions convey the intended action or input. A3 covers findability, B4 covers icon semantics in detail, and D1 and D2 cover layout. Hit-target size falls outside this item.

0 Key controls are unrecognizable or misleading, or key input requirements are unclear enough to cause errors.

1 A few controls or instructions require contextual inference, with core actions intact.

2 Primary controls are recognizable, their icons and labels communicate their purpose, and key input requirements are clear.

Information Organization (B1–B5, 15 points)

B1. Information grouping (0–3)

Assess whether grouping by task, entity, or category reflects meaningful relationships and uses suitable granularity. Alignment, spacing, and whitespace are layout criteria.

0 Core content is so mixed, misgrouped, or fragmented that its membership or relationships cannot be determined reliably.

1 Key groups or multiple groups require repeated searching and reconstruction.

2 A few groups mix or split related content, or use uneven granularity, but overall relationships remain clear.

3 Groups are coherent, related information stays together, and granularity suits the content.

B2. Information sequencing (0–3)

Assess whether ordering supports reading, decision-making, and workflow progression, with key information presented when needed. Visual prominence, alignment, and module spacing are scored separately.

0 Key premises, conclusions, or steps are ordered so poorly that users cannot understand or advance the main task.

1 Key information arrives conspicuously late, or disconnected content requires frequent skipping and backtracking.

2 Some ordering warrants brief backtracking, with the overall sequence still easy to follow.

3 Ordering supports reading and decisions, key content appears first where appropriate, and related information follows naturally.

B3. Logical consistency of information and workflow (0–3)

Assess correctness and consistency of information, data, states, available actions, and domain relationships within and across related screens. Limit judgments to facts that can be established from the brief or design.

0 A core contradiction prevents a reliable judgment or leads to a wrong conclusion or action.

1 A key stage or multiple parts are inconsistent enough that users must reconcile contradictions themselves.

2 Minor inconsistencies leave the main information and domain relationships understandable.

3 Information, states, actions, and relationships are coherent, with no identifiable contradictions or implausible semantics.

B4. Icon legibility and semantics (0–3)

Assess whether icons are visually distinguishable and quickly communicate their function or status in context. Clickability, stylistic consistency, and drawing quality are separate concerns.

0 A key icon misrepresents its meaning and is likely to prompt an incorrect interpretation or action.

1 One key icon or several icons remain ambiguous even in context.

2 A few icons are unintuitive but understandable with nearby labels or context.

3 Icons are legible and communicate the intended function or status quickly and accurately in context.

B5. Visual priority of actions (0–3)

Assess relative emphasis of primary, secondary, and destructive actions within the same action set, given task priority and risk. Page-wide findability, state-colour semantics, and safeguards such as confirmation dialogs fall outside this item.

0 The hierarchy presents a destructive or incorrect action as the apparent default, making accidental selection highly likely.

1 The primary action is too weak, actions compete for attention, or destructive actions are hard to distinguish.

2 Local emphasis is uneven, but primary and destructive actions remain identifiable.

3 The hierarchy clearly guides the intended action, and destructive actions are recognizable without inviting accidental selection.

Deliverable Quality (G1–G2, 4 points)

G1. Naming of key Figma layers (0–2)

Assess meaningful, accurate, and consistent naming of pages, frames, components, and key modules. Individual decorative layers and ordinary vectors need no custom names.

0 Most pages use default or meaningless names for key structures, preventing navigation by name.

1 Most key structures can be found, with occasional default, ambiguous, or inconsistent names.

2 Major pages, frames, components, and modules are clearly and consistently named and easy to locate.

G2. Figma layer hierarchy (0–2)

Assess whether parent–child relationships reflect functional regions and actual containment.

0 Hierarchy is ineffective, frames are empty, or many elements sit directly under the page or root frame.

1 Major functional modules are grouped, but their contents are largely flat.

2 Key layers belong to the correct functional regions, and modules have meaningful internal nesting.

#### Aesthetics

Layout Quality (D1–D4, 12 points)

D1. Layout within a single control (0–3)

Assess proportions, alignment, spacing, and padding among the text, icon, and container of an individual control. D2 covers arrangement across elements in a composite block. Semantics and hit-target size fall outside D1.

0 Severe overlap, clipping, or misalignment within a key control obscures content or prevents use.

1 Key controls or many controls show conspicuous imbalance, displacement, or crowding.

2 Local proportion, alignment, or spacing issues leave content clear and operation largely unaffected.

3 Internal proportions, alignment, spacing, and padding are balanced and keep content clear.

D2. Layout within a composite block (0–3)

Assess how elements are arranged, aligned, and spaced inside a functional or content block, such as a card, dialog, or complex form row. Consider padding and how spacing communicates grouping and priority.

0 Severe overlap, occlusion, or displacement makes a key block’s elements and relationships unusable or unintelligible.

1 Disorganized, crowded, or overly dispersed elements obscure grouping or priority in a key block or multiple groups.

2 Local alignment, spacing, or hierarchy issues leave grouping and relationships recognizable.

3 Elements align and read in order, spacing distinguishes groups, and grouping and priority are clear.

D3. Layout between major screen modules (0–3)

Assess proportions, placement, alignment, and spacing of independent components, cards, or modules across the screen.

0 Severe overlap, occlusion, or displacement breaks the page structure and prevents browsing core content.

1 Major regions or the overall page are visibly imbalanced, with crowding or separation that obscures sections and the reading path.

2 Local module layout issues leave sections and the reading path clear.

3 Modules have suitable placement and proportions, coordinated alignment and spacing, and a clear reading path.

D4. Excess unused space (0–3)

Assess large purposeless gaps that interrupt structure or increase browsing effort. Allow intentional whitespace, natural unused space on short screens, and reserved areas with a clear purpose. D3 covers ordinary spacing between modules.

0 Unused space dominates the screen and separates or displaces core content enough to prevent effective browsing.

1 Large gaps in key or multiple areas cause clear discontinuities or substantial extra scrolling.

2 A localized gap makes the screen feel sparse or adds some scrolling, but the main content remains continuous.

3 Whitespace suits the amount of content and the screen structure, with no large purposeless gaps.

Consistency (E1–E2, 4 points)

E1. Consistency of equivalent UI elements (0–2)

Assess whether equivalent controls, content units, and states share naming, structure, styling, and behavior where observable. Distinct functions may use distinct conventions.

0 Key conventions conflict or equivalent elements vary widely, causing misrecognition or relearning.

1 A few differences leave recognition and expectations intact.

2 Equivalent elements follow consistent conventions, and equivalent actions and states are predictable.

E2. Consistency across screens (0–2)

Assess stability of navigation, layout framework, text hierarchy, colour roles, and visual language across screens. Allow differences driven by the workflow. E1 covers local elements and F5 covers overall polish.

0 Conflicting conventions across key or multiple screens require users to relearn navigation, structure, or visual meaning.

1 A few screens deviate locally while the overall framework remains consistent.

2 Screens share overall conventions, so expectations transfer across screens.

Visual Presentation (F1–F5, 10 points)

F1. Typography and reading comfort (0–2)

Assess font size and weight, line spacing, line length, wrapping, and their combined effect on hierarchy and readability. Content correctness and cross-screen consistency are separate concerns.

0 Confused hierarchy, pervasive crowding, unsuitable line lengths, or broken wrapping materially impedes reading.

1 Local hierarchy, density, or wrapping issues leave overall reading largely unaffected.

2 Hierarchy is clear, density and line lengths are suitable, and text wraps naturally.

F2. Colour roles and emphasis (0–2)

Assess the roles of primary, secondary, and neutral colours and how emphasis and background choices guide attention. E2 covers cross-screen consistency, F3 state semantics, and F4 hierarchy among neutrals.

0 Confused colour roles or excessive emphasis obscure key content or persistently draw attention to secondary material.

1 Local overemphasis, weak emphasis, or distracting backgrounds leave the main focal points discernible.

2 Colour roles are clear, emphasis is restrained, and backgrounds support focal content.

F3. Semantic state colours (0–2)

Assess colours for success, warning, error, danger, and disabled states against common semantics or explicit product conventions. Redundant non-colour cues and aesthetic appeal fall outside this item.

0 Key colours conflict with their meanings, or multiple misleading choices are likely to cause misjudgment.

1 Some colours are imperfect, but text or icons allow correct interpretation.

2 State colours communicate their intended meanings clearly.

F4. Tonal hierarchy of neutral colours (0–2)

Assess how neutrals distinguish primary text, secondary text, supporting information, and separators while preserving readability. Brand and state colours and the size of the palette fall outside this item.

0 Neutral tones obscure the hierarchy or make needed supporting content difficult to read.

1 Some levels are too similar or too faint, but the hierarchy and content remain readable.

2 Neutral tones distinguish levels clearly, and supporting information remains readable with suitable emphasis.

F5. Overall visual polish (0–2)

Assess coherence, refinement, and visual appeal across composition, colour, graphics, and details. Decorative quantity carries no credit by itself, and local defects should not be accumulated again here.

0 Imbalanced composition, conflicting styles, or rough graphics and details prevent a coherent presentation.

1 The overall design is coherent, but ordinary or underdeveloped composition, graphics, or details limit its refinement and appeal.

2 Composition is balanced, colours and graphics work together, and the finished details contribute to a visually appealing whole.

### B.2 VLM-Based Evaluation Protocol

##### Judges and evaluation evidence.

We employ three VLM judges: Claude Opus 5.5, GPT-6.1 Sol, and DeepSeek V4.1 Flash. Each judge independently evaluates each submitted design artifact in three scoring passes, yielding nine judgments per artifact. All passes use the same frozen artifact version and evidence package, comprising the task brief, an ordered inventory of screen images, the corresponding screenshots, a Figma layer summary, and the complete 22-criterion rubric. Screenshots provide visual evidence, while the layer summary supplies structural information, including layer naming, hierarchy, and node statistics. Each judgment evaluates the complete multi-screen deliverable rather than individual screens. The original reference design is not used as a scoring target.

##### Prompt and structured output.

The judge is instructed to inspect all supplied screens and score all 22 criteria using their respective scoring anchors. Each criterion requires an integer score and an evidence-based rationale identifying the relevant screen or region. The complete criterion definitions and scoring anchors are provided in Sec. B.1.

The response contains a scores array containing key, score, and evidence for each criterion. The parser verifies complete and unique coverage of all 22 criteria, valid integer score ranges, and nonempty evidence. Malformed or incomplete responses are retried using the same evidence package. Responses that remain invalid are recorded as technical failures rather than quality judgments.

##### Artifact-level score aggregation.

Let denote the score assigned to criterion for model on task by judge in pass . The score for each judgment and the ensemble score are

| (1) | ||||

Each judgment has a maximum score of 53. The three judges and three passes receive equal weight, and artifact-level scores are normalized as . No calibration against human preferences is applied.

For dimension , let denote its criteria and its maximum score. The corresponding percentage is

| (2) |

The six dimension maxima are 8, 15, 12, 4, 10, and 4, following the order in Table 1 of the main paper. The overall percentage therefore represents a maximum-score-weighted combination of dimension scores, rather than their unweighted average. Model-level results aggregate task-level scores, so tasks with more screens do not receive greater weight solely due to screen count.

##### Validity and missing measurements.

Only artifacts that pass the screen-count and blank-screen checks are scored. Missing evaluation inputs, malformed responses, and API failures are handled separately. Input completeness and artifact-version consistency are checked before scoring. Each judgment slot is retried when recoverable errors occur; an official ensemble score is computed only when all nine slots contain valid responses. For human–VLM comparisons, both designs must have valid scores for the exact artifact versions presented to human reviewers. Technical failures and version mismatches are excluded from the corresponding comparison denominator.

### B.3 Human Preference Evaluation Protocol

##### Review unit and blinding.

Professional designers compare two submissions for the same task. The interface provides the standardized task specification, aligned screen views, and access to the editable Figma artifacts, as described in Sec. 3.4. Model identities and automated scores are concealed, and the left–right assignment is randomized. Reviewers assess the overall deliverable using requirement completeness, information organization, visual quality, and usability. An inability to judge is recorded separately rather than converted into a loss or a tie. Each overall observation is linked to its task, reviewer, review round, candidate identifiers, and artifact version.

##### Pair selection and within-task ordering.

The Arena supports incremental pairwise sorting to avoid repeatedly asking a reviewer to compare designs whose order is already known within that review session. Direct comparisons establish partial orders; subsequent comparisons merge ordered groups or insert a new submission. Transitive relations can advance the sorting procedure, but are stored separately from the submitted votes. Relations are not transferred between reviewers, tasks, rounds, or artifact versions. Cyclic or unresolved evidence requires review before a complete task ordering is published. Corrected votes remain in the history, while superseded observations are removed from the active evidence. A completed ordering summarizes that review session; it does not turn every inferred pair into a new independent human vote.

##### Win rates and preference ratings.

For a set of eligible within-task observations, a model’s win rate is

| (3) |

where , , and denote wins, losses, and ties. Missing or unjudgeable comparisons do not contribute to the denominator. The Bradley–Terry model [2] expresses preference between models and as

| (4) |

The strengths are estimated from within-task preference outcomes; ties can contribute half an outcome to each direction. Elo-style ratings are a display transformation, , after fixing the additive offset of the strength parameters. The constant selects a display baseline and does not affect ranking or predicted preference probabilities. Raw observed-vote win rates and win rates derived from completed task orders have different sampling units and are not interchangeable.

##### Agreement on actual design comparisons.

Let contain eligible, still-effective overall human votes for which both submitted artifact versions have valid rubric scores. For a vote comparing and on task , the machine preference is the sign of from Eq. 1. We compare unrounded scores, and equal scores produce a machine tie. Agreement is

| (5) |

A tie agrees only with a tie. Each eligible overall vote is counted once; inferred comparisons, screen-level choices, superseded votes, and comparisons without a matching artifact version are excluded. Separate reviewers or review rounds remain separate observations. The denominator therefore reflects observed eligible judgments, rather than all pairs that could theoretically be formed.

##### Agreement between model rankings.

At the model level, we compare human-preference rankings with mean rubric-score rankings on the aligned evaluation cohort. We use Kendall’s to account for ties:

| (6) |

where and count concordant and discordant model pairs, and and count pairs tied only in the human or rubric ranking, respectively. Pairs tied in both rankings are omitted from these counts. This statistic measures ordering across models, whereas Eq. 5 measures individual design comparisons; the two metrics answer different questions.

## Appendix C Fine-Tuning Details

### C.1 Synthetic Defect Construction

We construct 1,485 repair tasks from 846 source Figma screens by injecting rubric-guided defects. Given an original screen, rule-based miners identify eligible elements, and mechanism-specific mutators apply executable edits to produce a corrupted screen. We define 20 defect mechanisms spanning information organization, layout quality, consistency, visual presentation, and deliverable quality. Each task contains multiple defect instances, with weighted sampling prioritizing layout defects while limiting the frequency of individual mechanisms. Compatibility checks address node, subtree, and spatial conflicts, while geometric and layer-order heuristics identify existing occlusion. Where applicable, perturbation magnitudes are set to large or extra-large.

Table 5 lists the 20 mechanisms and their corresponding rubric criteria.

| Criterion | Defect mechanism |
|---|---|
| D3 | Misalignment |
| E1 | Inconsistent peer styling |
| D3 | Text occlusion |
| D2 | Text overflow |
| G1 | Generic layer names |
| F4 | Low text contrast |
| F1 | Undersized text |
| D2 | Internal spacing drift |
| F4 | Faint secondary text |
| F1 | Flattened text hierarchy |
| B5 | Weakened primary action |
| D3 | Uneven spacing |
| D2 | Inconsistent element sizes |
| D4 | Empty region after removal |
| B5 | Competing secondary action |
| F1 | Reduced caption size |
| D1 | Off-center control label |
| B1 | Missing section title |
| E1 | Missing component part |
| B3 | Incorrect active tab |

### C.2 Repair-Based Fine-Tuning

Given a corrupted Figma page and its editing scope, but no defect list, Claude-Opus 5 acts as a teacher model and locates and repairs defects in place through Figma MCP tool calls while preserving correct regions. The resulting 1,485 multimodal trajectories include approximately 16,000 edit calls and 5,880 screenshot calls and record inspection, editing, and visual verification. The training pages are disjoint from the evaluation tasks. We split these trajectories into 1,470 training samples and 15 validation samples and fine-tune all language-model parameters of Qwen3.5-9B while freezing the vision encoder and multimodal aligner, using the configuration in Table 6.

| Parameter | Setting |
|---|---|
| Base model | Qwen3.5-9B |
| Training / validation samples | 1,470 / 15 |
| Trainable parameters | All language-model parameters |
| Frozen modules | Vision encoder and multimodal aligner |
| Training epochs | 3 |
| Training GPUs | 4 NVIDIA H800 |
| Batch size per GPU | 1 |
| Gradient accumulation steps | 1 |
| Global batch size | 4 |
| Maximum sequence length | 262,144 tokens |
| Sequence packing | Disabled |
| Optimizer | AdamW |
| Learning rate | |
| Learning-rate schedule | Cosine decay, 5% warmup |
| Adam | |
| Weight decay | 0.1 |
| Gradient clipping norm | 1.0 |
| Precision | BF16 |
| Distributed training | DeepSpeed ZeRO-2, optimizer CPU offload |
| Random seed | 42 |

## Appendix D Additional Qualitative Analysis

### D.1 Native Figma Structure Beyond Screenshots

On the Oloha Local task, Claude Sonnet 5.5 and DeepSeek V4 Flash receive similar aesthetics scores (19.00 and 19.44 out of 26, D+E+F). Their layer hierarchy scores (G2) differ sharply, at 2.00 and 0.11 out of 2, respectively (Fig. 9).

Both guide detail screens visually group language names, proficiency labels, and progress bars into one section. Sonnet uses a named Languages frame with vertical Auto Layout to hold the heading and two instances of the same LanguageMeter component. DeepSeek places the heading, labels, and default-named bar rectangles directly under the screen frame. An editor can locate Sonnet’s section by name and move it as a unit. Moving the same section in DeepSeek’s file requires selecting its constituent layers.

### D.2 Additional Failure Cases

##### Failure Occurrence Statistics.

To characterize recurring design failures, we analyze the evaluation feedback obtained using our 22 rubrics and group commonly observed issues into representative failure categories. We then identify these failure patterns from the rubric judges’ textual feedback using rule-based matching. For each evaluation run, a failure category is counted once if the corresponding issue is identified, regardless of how many times it occurs. Multiple failure categories may co-occur within the same run. The occurrence rate of each category is calculated as the proportion of runs exhibiting that failure. As shown in Fig. 7, excessive empty space (70%), logic/data inconsistencies (68%), and misalignment or uneven spacing (65%) are among the most frequently observed issues.

##### Representative Failure Examples.

Figure 7 illustrates empty space, data–visual inconsistency, overlap, and overflow. For flat layers and layer naming, see the native-file analysis in Sec. D.1. Section F illustrates the remaining categories in the order shown in the frequency chart, followed by a separate example of a domain-specific visualization error.

## Appendix E Complete Foodgo Starter File

The following figures show all four pages of the Foodgo starter file. The task specification spans two panels, read from left to right.

## Appendix F Representative Failure Examples

The headings follow the failure categories in Fig. 7. Each excerpt retains the UI context needed to inspect the issue. Each image credits the model that generated the design. Red outlines are part of the original Figma exports.

### F.1 Misaligned / uneven spacing

The hero image starts to the right of the article’s text column. In the dialog, the icon and confirmation button are centered while the title is offset. The podcast list uses a common left edge, but its rows end at different positions.

Offset hero image

Qwen 3.8 Max

Offset dialog title

GPT-6.1 Sol

Uneven podcast row widths

Gemini 3.5 Flash

### F.2 Inconsistent across screens

The back button changes its circular fill and shadow treatment between the Nordic Cottage and New Plan screens, although it serves the same navigation role.

Back buttons on two screens of the same workflow

Claude Sonnet 5.5

### F.3 Icon meaning unclear

Both testimonial carousel controls use a right-pointing arrow, making it difficult to distinguish the previous and next actions.

Identical arrows for opposite actions

GPT-6 Astra

### F.4 Placeholder-looking icons

Solid squares appear beside the gender and location options and in the password field, where the icons would normally communicate selection, location, or password visibility.

Solid squares beside options

Qwen 3.8 Max

Solid square in the password field

Qwen 3.8 Max

### F.5 No current-state indicator

The rewards card reports progress of 4/8, but all eight cup icons look identical, so the icon sequence does not show which rewards have been earned. The Trending screen illustrates a weaker form of the problem: the current tab is indicated only by a brighter label.

Reward icons do not distinguish earned progress

GPT-6 Astra

Subtle active-tab label

GPT-6.1 Sol

### F.6 Low text contrast

The white onboarding subtitle sits on a light-gray background,
making the text difficult to read. The product grid shows a related
problem with visual differentiation: *Unavailable* and
*Bestseller* use the same muted tag treatment even though they
communicate different information.

White subtitle on a light-gray background

Gemini 3.5 Flash

Shared styling for availability and bestseller tags

GPT-6 Astra

### F.7 Domain knowledge unclear

The generated stock chart shows red and green candle bodies without visible wicks, so the high and low of each interval cannot be read separately from its open and close. The reference chart shows how candlestick charts encode those values: the body spans the open and close, and the wick endpoints mark the high and low.

Stock chart with candle bodies and no visible wicks

Gemini 3.5 Flash

Candlestick chart with visible high and low wicks

Claude Code (Opus 5.5)