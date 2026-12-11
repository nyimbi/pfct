# Do MLLMs Capture How Interfaces Guide User Behavior?

A Benchmark for Multimodal UI/UX Design Understanding

###### Abstract

User interface (UI) design goes beyond visuals to shape user experience (UX), underscoring the shift toward UI/UX as a unified concept.
While recent studies have explored UI evaluation using Multimodal Large Language Models (MLLMs), they largely focus on surface-level features, overlooking how design choices influence user behavior at scale.
To fill this gap, we introduce WiserUI-Bench 11
1
https://github.com/jeochris/wiserui-bench
, a novel benchmark for multimodal understanding of how UI/UX design affects user behavior, built on 300 real-world UI image pairs from industry A/B tests, with empirically validated winners that induced more user actions. For future design progress in practice, post-hoc understanding of why such winners succeed with mass users is also required; we support this via expert-curated key interpretations for each instance.
Experiments across multiple MLLMs on WiserUI-Bench for two main tasks, (1) predicting the more effective UI image between an A/B-tested pair, and (2) explaining it post-hoc in alignment with expert interpretations, show that models exhibit limited understanding of the behavioral impact of UI/UX design.
We believe our work will foster research on leveraging MLLMs for visual design in user behavior contexts.


## 1 Introduction

User interface (UI) design is central to application development. While visual aesthetics lay its foundation, the fundamental goal is to steer user behavior during interaction, such as encouraging sign-ups or purchases, and thereby boost service revenue (Fogg, 2002). This behavioral focus expands to UI/UX design, uniting visual form with user experience (UX) considerations (Norman, 1988).

Practitioners validate such decisions through large-scale A/B tests that randomly assign users to alternative UI variants and measure which design more effectively drives the desired action (Kohavi et al., 2009). For example, as shown in Figure 1, version B achieves higher sign-ups overall, interpreted as reduced user friction from fewer options. Such interpretation reflects an abductive reasoning process (Hobbs et al., 1993; Bhagavatula et al., 2020), inferring the most plausible explanations for aggregate outcomes that are used to guide subsequent design decisions (Quin et al., 2024). Given that predicting and explaining these results is nontrivial even for humans, hinging on complex cognitive processes underlying user experience, assessing multimodal understanding of UI/UX design becomes a crucial challenge, requiring not only identifying visual elements but also reasoning about how they influence user behavior.

Recent efforts have explored how to evaluate UI design quality with Multimodal Large Language Models (MLLMs); however, they all fall short in capturing the behavioral impact of UI/UX design, as summarized in Table 1. While some focus solely on basic visual, heuristic-based attributes (Yang and Li, 2024; Wu et al., 2024), others rely on handwritten critiques of individual UIs, lacking validation against real user data and offering limited coverage of cognitive aspects (Duan et al., 2024).

To address these limitations, we introduce WiserUI-Bench (Pairwise UI/UX Design Understanding Benchmark), a novel benchmark for evaluating a model’s multimodal understanding of how UI/UX design affects user behavior. WiserUI-Bench comprises 300 real-world UI image pairs with winning variants verified by A/B tests from actual companies, spanning varied contexts and sourced from reliable platforms. Each pair includes expert-curated key interpretations, 684 in total, written post-hoc with knowledge of the winner to explain its effectiveness, covering core behavioral drivers. An example instance is illustrated in the upper part of Figure 2. Grounded in large-scale real user behavior data, our benchmark captures authentic usage and preference patterns, providing a reliable basis for evaluation. Each interpretation is tagged with one of the three cognitive UX dimensions articulated by Norman (2007): perception (what users notice), memory (what users remember), and action (how users act).

Our benchmark supports two core tasks, illustrated in the lower part of Figure 2: (1) selecting the more effective UI/UX design from a given pair by predicting the A/B test-verified winner, and (2) interpreting the UI/UX effectiveness of the given winner by assessing alignment between model-generated and expert-curated interpretations. This task setup captures the essential capabilities for UI/UX assessment, not only to identify which design better guides user behavior, but also to reliably explain why in a post-hoc manner.

Experiments on a broad range of proprietary and open-source MLLMs on WiserUI-Bench show that existing models struggle with visual reasoning in user behavior contexts. Models perform near-random on selection, and their post-hoc interpretations remain insufficient to reach expert level. We expect that WiserUI-Bench and our novel UI/UX-focused tasks will spur further research on this critical and underexplored, user-centered area, advancing behavior-aware reasoning about visual design in MLLMs.

| Benchmark | # Samples | Unit | Source Quality | Source Type | Large-Scale User Validation | Expert Interpretation | Evaluation Objective |
| Yang and Li (2024) | 382 | Single | Legacy UI | Mobile | ✗ | ✗ | Guideline Violation Detection |
| BetterWeb (Wu et al., 2024) | 892 | Pair | Synthetic | Mobile | ✗ | ✗ | Basic Visual Quality |
| UICrit (Duan et al., 2024) | 983 | Single | Legacy UI | Mobile | ✗ | ✓ | UI Design Critique |
| WiserUI-Bench (Ours) | 300 | Pair | Actual Production | Mobile + Web | ✓ (Real A/B Test) | ✓ | UI/UX Design Understanding (User Behavior-Focused) |

In summary, our main contributions are:

- •
We introduce a novel and challenging task of multimodal UI/UX understanding that centers on the behavioral impact of design.

- •
We release WiserUI-Bench, a benchmark of 300 real-world UI pairs uniquely constructed from verified results of large-scale industry A/B tests, along with 684 carefully curated expert key interpretations.

- •
Through comprehensive experiments and analyses across diverse MLLMs, we uncover their limited ability to understand the behavioral impact of UI/UX design, highlighting a critical gap in current visual reasoning.


## 2 Related Work

### 2.1 Visual Reasoning

Visual reasoning benchmarks for Multimodal Large Language Models (MLLMs) evaluate models’ ability to process visual information and reason at a cognitive level. While some target general tasks (Yue et al., 2024; Liu et al., 2024b; Fu et al., 2024; Li et al., 2024b), others focus on specific domains like mathematics or science (Hao et al., 2025; Lu et al., 2024; Xu et al., 2025). However, few benchmarks address reasoning about human behavior or preference patterns in visual contexts. Moreover, although some studies explore visual reasoning across multiple images (Cheng et al., 2025; Zhao et al., 2024), such cases remain rare. Our task incorporates both aspects, reasoning over paired UI images and aligning with behavior patterns, as captured by actual A/B test outcomes.

### 2.2 UI Evaluation

Recent advances have driven progress in evaluating UI quality with MLLMs. Yang and Li (2024) propose a benchmark for detecting guideline violations in individual screens, while Wu et al. (2024) generates synthetic UI pairs via perturbations such as color noise or spacing changes. However, both are limited to heuristic analysis of surface-level appearance. Duan et al. (2024) evaluates single screens using expert-critique annotations, but it lacks validation with real-world user behavior and relies on RICO (Deka et al., 2017), an outdated, mobile-only dataset that limits its relevance to today’s production-level designs. Prior work also suggests that pairwise evaluation yields more reliable signals, particularly for subjective tasks like ours that target behavior patterns captured by real-world A/B tests (Abel et al., 2020; Bawabe et al., 2021). In this context, WiserUI-Bench offers a stronger foundation by grounding design effectiveness in large-scale user behavior data and requiring models to engage in deeper, nuanced reasoning over both visuals and UX in a pairwise format.

### 2.3 Simulation of Human Behavior

Efforts to simulate human behavior with AI are ongoing. Park et al. (2023) places LLM-driven characters in a sandbox town, producing socially plausible interactions. Lu et al. (2025a) moves closer to real behavior by using actual platform logs to predict next user actions from prior context, yet remains text-only. In the UI domain, Lu et al. (2025b) and Wang et al. (2025a) deploy persona-based agents to browse interfaces and examine how designs may steer user behavior; the former checks realism only via qualitative interviews, while the latter compares against an actual A/B test but only under a single scenario. By contrast, our work grounds evaluation in numerous real-user A/B test results and introduces diverse multimodal tasks that reason over UI variant image pairs to predict and explain user behavior.

## 3 WiserUI-Bench

We propose WiserUI-Bench, a new benchmark for evaluating multimodal understanding of UI/UX design, a key factor in crafting interfaces that influence user behavior.

### 3.1 Benchmark Construction

##### Data Sources

To construct a benchmark that faithfully reflects real-world UI/UX design decisions, we collect UI images from industry-validated A/B testing data. Specifically, we aggregate data from widely recognized A/B testing and analysis platforms22
2
https://vwo.com/success-stories/, https://goodui.org/leaks/, https://abtest.design/, which showcase large-scale A/B tests conducted by companies across various industries and regions. These sources provide both UI variants and verified outcomes based on actual user behavior data. By grounding our benchmark in such real, rigorously tested cases, we ensure a credible basis for evaluating UI/UX design understanding in practical scenarios.

##### Data Curation Pipeline

As illustrated in Figure 4, our curation process involves multiple stages to ensure high-quality annotations. First, we extract raw UI images and accompanying textual descriptions from our selected platform sources. Next, we refine these images by eliminating any visual markers that were externally added, such as arrows or circles, to preserve a clean, unbiased evaluation of visual reasoning.

Finally, we construct key interpretations explaining the winning variant’s superior performance observed in A/B test results, curated by three experienced UI/UX experts aware of the outcomes. Such expert involvement is essential, as interpreting user behavior often requires deep domain expertise. To identify core behavioral drivers, only interpretations independently identified by at least two experts were retained. This resulted in final 684 (562 with full, 122 with two-way agreement) out of 845 initial candidates. The process was guided by textual descriptions from data sources and well-established principles, the Nielsen Norman 10 Usability Heuristics (Nielsen, 1994). Each was then tagged with the most relevant law from a curated set of 12 UX laws. Since user behavior is often shaped by multiple factors, a single instance may include multiple interpretations. See Appendix A.1 for details.

### 3.2 Benchmark Analysis

Our pipeline produces a benchmark of 300 real-world UI image pairs, each with a definitive winner identified through A/B test results and annotated with expert-curated key interpretations of the core design factors driving user behavior, totaling 684 entries. We include detailed statistics in Appx. A.2.

Ensuring contextual diversity is essential, as effective UI/UX strategies vary widely across use cases (Oinas-Kukkonen and Harjumaa, 2018). For example, page types correspond to different stages of the user journey, requiring distinct strategies. To capture this, WiserUI-Bench spans 11 page types, 13 industry domains, and two device types.

| Overall | IC | CSD | CLS | Mixed | ||||||||
| # Cases | (300) | (100) | (79) | (49) | (72) | |||||||
| FA | SA | AA | CA | AA | CA | AA | CA | AA | CA | AA | CA | |
| Random | 50.00 | 50.00 | 50.00 | 25.00 | 50.00 | 25.00 | 50.00 | 25.00 | 50.00 | 25.00 | 50.00 | 25.00 |
| o1 | 16.56 | 97.78 | 57.17 | 15.56 | 55.67 | 16.00 | 55.70 | 11.81 | 56.46 | 11.56 | 61.34 | 21.76 |
| GPT-4o | 31.89 | 88.33 | 60.11 | 30.11 | 59.67 | 31.00 | 61.60 | 29.96 | 51.70 | 17.69 | 64.81 | 37.50 |
| Claude 3.5 Sonnet | 26.11 | 86.67 | 56.39 | 24.22 | 56.67 | 22.67 | 57.59 | 29.96 | 51.70 | 12.24 | 57.87 | 28.24 |
| Qwen2.5-VL-32B | 33.67 | 81.44 | 57.56 | 31.00 | 58.67 | 31.67 | 56.54 | 28.69 | 58.84 | 28.57 | 56.25 | 34.26 |
| Qwen2.5-VL-7B | 23.00 | 77.89 | 50.44 | 12.89 | 48.17 | 8.67 | 56.12 | 19.41 | 43.88 | 9.52 | 51.85 | 13.89 |
| InternVL-2.5-38B | 55.67 | 60.00 | 57.83 | 34.56 | 56.17 | 34.33 | 59.70 | 36.29 | 55.10 | 28.57 | 59.95 | 37.04 |
| InternVL-2.5-8B | 58.33 | 45.67 | 52.00 | 21.33 | 52.17 | 23.00 | 48.73 | 15.61 | 57.14 | 25.85 | 51.85 | 22.22 |
| LLaVA-NeXT-7B | 54.44 | 40.56 | 47.50 | 10.78 | 48.50 | 12.67 | 43.67 | 8.44 | 46.60 | 8.16 | 50.93 | 12.50 |
| LLaVA-OneVision-7B | 19.78 | 81.56 | 50.67 | 10.44 | 50.00 | 11.00 | 54.43 | 13.50 | 47.28 | 3.40 | 49.77 | 11.11 |

Moreover, we annotate UI differences using element–attribute associations, specifying the UI element being modified and the corresponding attribute change (e.g., a button with a position change), to capture real-world UI variants with concurrent modifications. On average, each instance contains 1.53 element-level and 1.99 attribute-level annotations, spanning 19 element types and 14 attribute types. We further group the element types by their primary functional roles (Figure 3(a)): Interactive Control, which directly elicits intentional user actions; Content & State Display, which primarily conveys information, semantics, or system state; and Container & Layout Structure, which organizes spatial layout and guides attention at a structural level.

WiserUI-Bench also exhibits diversity in the interpretations used to explain user behavior, as shown in Figure 3(b), with an average of 2.28 interpretations per instance. The tagged UX laws are grouped into three cognitive dimensions of UX, perception, memory, and action, following Norman (2007), with four laws assigned to each.

## 4 Task Description

Proper evaluation of a model’s multimodal understanding of UI/UX design requires assessing not only its ability to predict which design more effectively guides user behavior, but also whether it can explain why in a post-hoc manner, grounding its reasoning in visual and behavioral cues. To this end, we define two main tasks, selection and interpretation, as illustrated in Figure 2, both essential for demonstrating genuine understanding. Success requires identifying key visual differences between two UI variants, as well as inferring the underlying behavioral goal from context (e.g., promoting sign-ups) and how the interface supports that goal.

##### Task 1: UI/UX Design Selection

The first task assesses whether the model can identify which of two UI images is more effective at influencing user behavior, with the correct answer determined by large-scale A/B testing run by real companies. Although the task is framed as a binary choice, solving it effectively requires nuanced visual reasoning beyond surface-level comparison.

##### Task 2: UI/UX Design Interpretation

The second task evaluates a model’s post-hoc interpretation ability on the observed results. Unlike the first task, it presents the winning UI/UX design upfront and asks the model to explain the factors contributing to its effectiveness in guiding user behavior. The model’s explanation is then compared to expert-curated key interpretations, with the degree of alignment serving as a measure of the quality of its expert-level interpretive understanding.

## 5 Experiments

##### Models

We evaluate a diverse set of MLLMs, spanning both proprietary and open-source models. On the proprietary side, we include o1 (OpenAI et al., 2024b), GPT-4o (OpenAI et al., 2024a), Claude 3.5 Sonnet (Anthropic, 2024), all noted for their strong visual reasoning. For open-source models, we evaluate widely adopted models such as Qwen2.5-VL (7B, 32B) (Bai et al., 2025), InternVL-2.5 (8B, 38B) (Chen et al., 2025), LLaVA-NeXT-7B (Liu et al., 2024a) and LLaVA-OneVision-7B (Li et al., 2024a). Refer to Appendix B.1 for details.

### 5.1 UI/UX Design Selection

#### 5.1.1 Evaluation Metrics

We report model accuracies across input-order variations of each UI image pair, reflecting the multi-image input setting. Specifically, we report: (1) First Accuracy (FA), when the more effective UI/UX design is presented first in the input; (2) Second Accuracy (SA), when it is presented second; and (3) Average Accuracy (AA), the mean of FA and SA, reflecting overall correctness. Finally, we compute (4) Consistent Accuracy (CA), which checks whether the model selects the same, correct UI across both input orders of each pair. This metric isolates the model’s core visual reasoning ability by ensuring that its choices are based on content rather than position bias, a well-known issue in pairwise comparison settings (Wang et al., 2025b; Zhang et al., 2023). (Random guessing yields a CA of 25%: since there’s a 50% chance of being correct in each order.) All evaluations are conducted over three independent runs, and we report the averaged results. Experiment details, including the prompts, are provided in Appendix B.2.

| Model | Method | FA | SA | AA | CA |
| GPT-4o | Zero-Shot | 31.89 | 88.33 | 60.11 | 30.11 |
| CoCoT | 33.00 | 83.33 | 58.17 | 29.67 | |
| Self-Refine | 32.44 | 82.67 | 57.56 | 29.89 | |
| DDCoT | 36.56 | 86.89 | 61.72 | 34.78 | |
| MAD (R1) | 51.22 | 67.44 | 59.33 | 39.00 | |
| MAD (R3) | 34.44 | 80.89 | 57.67 | 29.89 | |
| Claude 3.5 Sonnet | Zero-Shot | 26.11 | 86.67 | 56.39 | 24.22 |
| CoCoT | 29.78 | 81.78 | 55.78 | 27.22 | |
| Self-Refine | 25.67 | 76.44 | 51.06 | 20.44 | |
| DDCoT | 26.22 | 86.67 | 56.44 | 23.56 | |
| MAD (R1) | 39.00 | 72.89 | 55.94 | 30.00 | |
| MAD (R3) | 23.33 | 85.44 | 54.39 | 21.44 |

#### 5.1.2 Results

##### Overall Performance

Table 2 summarizes model performance on the UI/UX design selection task. Most AA scores hover only slightly above the 50% random baseline for a binary choice. Moreover, they are inflated by strong position bias, especially in proprietary models and the Qwen2.5-VL family, which tend to pick the second image. When we examine CA, the order-invariant metric, performance drops back to near-random levels. Interestingly, Qwen2.5-VL-32B and InternVL-2.5-38B score slightly higher than proprietary models on CA, but still fall short of being adequate. Contrary to expectations, o1 shows the strongest bias and a lower CA than GPT-4o, suggesting that self-reasoning of o1 does not transfer well to this task. Smaller (7B/8B) models perform significantly worse than larger ones, confirming the scaling trend. Overall, existing MLLMs struggle to consistently predict the more effective UI/UX design in real-world UI pairs.

| Model | Interpretation | Instance-level |
| Recall | Recall | |
| o1 | 64.18 | 78.33 |
| GPT-4o | 50.15 | 66.67 |
| Claude 3.5 Sonnet | 63.16 | 78.67 |
| Qwen2.5-VL-32B | 60.23 | 73.00 |
| Qwen2.5-VL-7B | 43.71 | 61.67 |
| InternVL-2.5-38B | 45.32 | 59.33 |
| InternVL-2.5-8B | 35.09 | 51.67 |
| LLaVA-NeXT-7B | 11.99 | 21.67 |
| LLaVA-OneVision-7B | 21.78 | 33.33 |

##### Performance Across UI Element Types

The UI element-wise results in Table 2 show performance variations across change type categories, while preserving overall trends: GPT-4o and InternVL-2.5-38B generally achieve the highest AA and CA, respectively. Focusing on CA, Mixed cases, where changes span multiple functional UI element groups, perform best across most models, suggesting that aggregated multi-functional changes provide stronger behavioral cues than single-group modifications. Interactive Control (IC) and Content & State Display (CSD) exhibit comparable CA and rank below Mixed, indicating relatively moderate sensitivity to action-oriented (e.g., buttons) and content-level changes (e.g., images or text). By contrast, Container & Layout Structure (CLS) is the most challenging category, with sharply reduced CA across most models, reflecting limited sensitivity to structural layout changes, such as card or tile-level differences. Notably, Qwen2.5-VL-32B and InternVL-2.5-8B perform relatively better on CLS than other models, including GPT-4o.

##### Effect of Reasoning Strategies

We additionally evaluate various reasoning strategies on GPT-4o and Claude 3.5 Sonnet to assess their effectiveness, including Contrastive Chain-of-Thought (CoCoT) (Zhang et al., 2024), Self-Refine (Madaan et al., 2023), Duty-Distinct Chain-of-Thought (DDCoT) (Zheng et al., 2023), and Multi-Agent Debate (MAD) (Liang et al., 2024; Du et al., 2023). For MAD, we stop and moderate the debate after the first (R1) and third (R3) rounds. As shown in Table 3, AA scores remain similar to or below the zero-shot setting, while CA scores often surpass it, especially for MAD (R1) across models, DDCoT on GPT-4o, and CoCoT on Claude 3.5 Sonnet. This gain is mainly due to reduced position bias, enabling more consistent decisions regardless of input order. MAD (R1) performs well by generating and moderating conflicting perspectives, which suits this human behavior pattern-driven task, benefiting from multi-perspective reasoning. However, excessive internal debate may hurt performance, as seen in the drop with MAD (R3).

### 5.2 UI/UX Design Interpretation

#### 5.2.1 Evaluation Metrics

To judge how well a model’s generated interpretation explains the observed outcome, we compare it against expert-curated key interpretations for each instance. Specifically, we instruct the model to produce an unconstrained free-form explanation enumerating all relevant factors, and each expert interpretation is independently evaluated in a binary manner, whether it is fully captured by the explanation or not. We report two metrics: Interpretation Recall, measuring the proportion of expert interpretations captured, and Instance-level Recall, which counts an instance as correct if at least one expert interpretation is captured. Binary inclusion judgments are made using a GPT-4o-based evaluator (Liu et al., 2023), validated against human judgments on 1,000 random samples (83.0% accuracy, Cohen’s kappa 0.66). The prompts used, along with the results of BLEU, ROUGE, METEOR, and BERTScore (Papineni et al., 2002; Lin, 2004; Banerjee and Lavie, 2005; Zhang et al., 2020) are reported in the Appendix B.3.

#### 5.2.2 Results

##### Overall Performance

Table 4 reports performance on the UI/UX design interpretation task. o1 and Claude 3.5 Sonnet exhibit relatively strong post-hoc interpretation capability when the more effective variant is provided, despite having noticeably underperformed on selection in Task 1. By contrast, GPT-4o and InternVL-2.5-38B perform poorly under this setting, while Qwen2.5-VL-32B performs reasonably well. Among smaller models, Qwen2.5-VL-7B shows relatively strong alignment, whereas other 7B/8B models underperform. The consistent gap between Interpretation and Instance-level Recall scores indicates that while models can often recover parts of the expert interpretations, they rarely capture them in full.

##### Performance Across UX Aspects

We analyze Interpretation Recall scores by UX dimension, examining which types of UX interpretations are correctly recovered, as a true understanding of UI/UX requires capturing the full range of cognitive aspects—perception, memory, and action. As shown in Figure 5, o1 leads on Perception, indicating stronger ability to explain which visual cues are likely noticed by users. Claude 3.5 Sonnet performs best on Action, suggesting greater sensitivity to interaction-oriented factors. Notably, model performance converges more on Memory than on the others. The persistent sub-70% ceiling across all dimensions underscores the need for deeper, more holistic modeling of user cognition in UI/UX understanding and interpretation.

## 6 Discussion

##### Case Study

For the UI/UX design selection task, we analyze the success and failure modes of the strong-performing model, InternVL-2.5-38B, as shown in Figure 6, focusing on cases where the model makes consistent decisions under both input image orders. In Case 1, the model correctly perceives the UI change as the presence of a CTA button and selects the more effective UI/UX, providing a reason that behaviorally aligns with the user behavior pattern implied by the A/B test outcome, hypothesizing that fewer CTAs better focus user attention. In Case 2, although the model correctly identifies differences such as pricing badges and CTA text, it fails to select the winning variant identified by the A/B test, instead offering misaligned reasoning that higher visual saliency negatively impacts user behavior by inducing commitment pressure. In Case 3, the model fails at perception level, hallucinating non-existent changes instead of recognizing the actual button color difference, which ultimately leads to an incorrect final decision.

Figure 7 shows a case from the UI/UX design interpretation task. The UI on the right was verified by A/B test results as the more effective design, with experts attributing its effectiveness to a simplified background and an enlarged demo button, along with their associated effects, factors that models must explicitly capture for an accurate interpretation. o1 succeeds by directly highlighting these key points. GPT-4o correctly identifies the relevant UI elements, but provides an incorrect or vague explanation for their impact. Qwen2.5-VL-32B correctly notes the minimalist design, but stops at identifying the button, missing the key detail of its enlargement and resulting in an incomplete explanation.

## 7 Conclusion

We introduce a new task that evaluates multimodal understanding of how design drives user actions in the critical field of UI/UX. To support this, we present WiserUI-Bench, a behavior-focused benchmark uniquely built from diverse, real-world A/B-tested UI variants and expert-curated key interpretations, providing a reliable basis for assessment. Our two tasks, selection and interpretation, go beyond surface-level recognition, requiring models to reason about the behavioral implications of visual design, a cognitively challenging problem. Extensive experiments across both proprietary and open-source MLLMs reveal they exhibit only shallow levels of behavior-aware visual reasoning. Achieving stronger performance on this significant task, particularly across the analyzed UI elements or UX dimensions, may require further training on large-scale, behaviorally grounded UI/UX data that reflects real-world user dynamics. We envision WiserUI-Bench and our work as a step toward multimodal systems capable of not only understanding but also generating visual interfaces grounded in user behavior contexts, aligning with human cognition to optimize user experience. More broadly, we hope to catalyze future research toward deeper UI/UX and human behavior literacy in AI.

## 8 Limitations

Given that user experience patterns vary across cultural contexts and societal norms, cultural biases inevitably exist in our benchmark (Karreman et al., 2016). Also, interactive UIs were not extensively explored in our work. Although the number of 300 UI image pairs may seem limited, publicly available real-world A/B test results are extremely rare, as companies rarely disclose them. Moreover, independently conducting production-level UI experiments at a comparable level and scale was practically infeasible. However, as the first benchmark in this area, we focused on reliability, diversity, and annotation quality, covering a wide range of real-world UI changes and providing expert-curated key interpretations.

## 9 Ethical Considerations

To ensure expert-level annotation quality, we recruited three annotators with professional UI/UX backgrounds who are currently employed at global IT companies specializing in UX and AI. We clearly informed them of the academic nature of the task, and they voluntarily participated in the study. We provided each annotator with monetary compensation equivalent to approximately $225 USD, reflecting fair market rates for domain-specific labor, and issued payments within 48 hours of annotation completion. We instructed annotators to focus solely on task-relevant elements and ensured that they were not exposed to or asked to label any sensitive, offensive, or triggering content.

Our benchmark does not include any private, user-identifiable, or confidential information. All materials were collected from publicly released sources originally disclosed by the originating platforms or companies. Nevertheless, to avoid downstream commercial use beyond the original disclosure scope, we plan to release the benchmark under a non-commercial research license.

## References

- Pairwise comparisons or constrained optimization? a usability evaluation of techniques for eliciting decision priorities. International Transactions in Operational Research 29, pp. . External Links: Document Cited by: §2.2.
- The claude 3 model family: opus, sonnet, haiku. Note: https://www-cdn.anthropic.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627/Model_Card_Claude_3.pdf Cited by: 3rd item, §5.
- Qwen2.5-vl technical report. External Links: 2502.13923, Link Cited by: 1st item, 2nd item, §5.
- METEOR: an automatic metric for MT evaluation with improved correlation with human judgments. In Proceedings of the ACL Workshop on Intrinsic and Extrinsic Evaluation Measures for Machine Translation and/or Summarization, J. Goldstein, A. Lavie, C. Lin, and C. Voss (Eds.), Ann Arbor, Michigan, pp. 65–72. External Links: Link Cited by: §B.3.2, §5.2.1.
- The ux factor: using comparative peer review to evaluate designs through user preferences. Proc. ACM Hum.-Comput. Interact. 5 (CSCW2). External Links: Link, Document Cited by: §2.2.
- Abductive commonsense reasoning. External Links: 1908.05739, Link Cited by: §1.
- Expanding performance boundaries of open-source multimodal models with model, data, and test-time scaling. External Links: 2412.05271, Link Cited by: 3rd item, 4th item, §5.
- Evaluating mllms with multimodal multi-image reasoning benchmark. External Links: 2506.04280, Link Cited by: §2.1.
- Rico: a mobile app dataset for building data-driven design applications. In Proceedings of the 30th annual ACM symposium on user interface software and technology, pp. 845–854. Cited by: §2.2.
- Improving factuality and reasoning in language models through multiagent debate. In Forty-first International Conference on Machine Learning, Cited by: §5.1.2.
- UICrit: enhancing automated design evaluation with a ui critique dataset. In Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology, pp. 1–17. Cited by: Table 1, §1, §2.2.
- Memory: a contribution to experimental psychology.. Cited by: Table 5.
- Information capacity of discrete motor responses.. Journal of experimental psychology 67 (2), pp. 103. Cited by: Table 5.
- Persuasive technology: using computers to change what we think and do. Ubiquity 2002 (December), pp. 2. Cited by: §1.
- MME: a comprehensive evaluation benchmark for multimodal large language models. External Links: 2306.13394, Link Cited by: §2.1.
- Can mllms reason in multimodality? emma: an enhanced multimodal reasoning benchmark. External Links: 2501.05444, Link Cited by: §2.1.
- On the rate of gain of information. Quarterly Journal of experimental psychology 4 (1), pp. 11–26. Cited by: Table 5.
- Interpretation as abduction. Artificial intelligence 63 (1-2), pp. 69–142. Cited by: §1.
- The goal-gradient hypothesis and maze learning.. Psychological review 39 (1), pp. 25. Cited by: Table 5.
- Cross-cultural hci and ux design: a comparison of chinese and western user interfaces. Unpublished work. Cited by: §8.
- Perception: an introduction to the gestalt-theorie.. Psychological bulletin 19 (10), pp. 531. Cited by: Table 5, Table 5, Table 5, Table 5.
- Controlled experiments on the web: survey and practical guide. Data mining and knowledge discovery 18, pp. 140–181. Cited by: §1.
- LLaVA-onevision: easy visual task transfer. External Links: 2408.03326, Link Cited by: 6th item, §5.
- Seed-bench: benchmarking multimodal large language models. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pp. 13299–13308. Cited by: §2.1.
- Encouraging divergent thinking in large language models through multi-agent debate. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, Y. Al-Onaizan, M. Bansal, and Y. Chen (Eds.), Miami, Florida, USA, pp. 17889–17904. External Links: Link, Document Cited by: §5.1.2.
- ROUGE: a package for automatic evaluation of summaries. In Text Summarization Branches Out, Barcelona, Spain, pp. 74–81. External Links: Link Cited by: §B.3.2, §5.2.1.
- Improved baselines with visual instruction tuning. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pp. 26296–26306. Cited by: 5th item, §5.
- G-eval: NLG evaluation using gpt-4 with better human alignment. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, H. Bouamor, J. Pino, and K. Bali (Eds.), Singapore, pp. 2511–2522. External Links: Link, Document Cited by: §5.2.1.
- Mmbench: is your multi-modal model an all-around player?. In European conference on computer vision, pp. 216–233. Cited by: §2.1.
- MathVista: evaluating mathematical reasoning of foundation models in visual contexts. In International Conference on Learning Representations (ICLR), Cited by: §2.1.
- Prompting is not all you need! evaluating llm agent simulation methodologies with real-world online customer behavior data. External Links: 2503.20749, Link Cited by: §2.3.
- UXAgent: a system for simulating usability testing of web design with llm agents. External Links: 2504.09407, Link Cited by: §2.3.
- Self-refine: iterative refinement with self-feedback. Advances in Neural Information Processing Systems 36, pp. 46534–46594. Cited by: §5.1.2.
- The magical number seven, plus or minus two: some limits on our capacity for processing information.. Psychological review 63 (2), pp. 81. Cited by: Table 5.
- Enhancing the explanatory power of usability heuristics. In Proceedings of the SIGCHI conference on Human Factors in Computing Systems, pp. 152–158. Cited by: §A.1, §3.1.
- End of web design. Alertbox [en línea] Disponible en: www. useit. com/alertbox/20000723. html 23 (06), pp. 2000. Cited by: Table 5.
- Emotional design: why we love (or hate) everyday things. Basic books. Cited by: §A.1, §1, §3.2.
- The psychology of everyday things.. Basic books. Cited by: §1.
- Persuasive systems design: key issues, process model and system features 1. In Routledge handbook of policy design, pp. 87–105. Cited by: §3.2.
- GPT-4o system card. External Links: 2410.21276, Link Cited by: 2nd item, §5.
- OpenAI o1 system card. External Links: 2412.16720, Link Cited by: 1st item, §5.
- Bleu: a method for automatic evaluation of machine translation. In Proceedings of the 40th Annual Meeting of the Association for Computational Linguistics, P. Isabelle, E. Charniak, and D. Lin (Eds.), Philadelphia, Pennsylvania, USA, pp. 311–318. External Links: Link, Document Cited by: §B.3.2, §5.2.1.
- Manuale di economia politica con una introduzione alla scienza sociale. Vol. 13, Società editrice libraria. Cited by: Table 5.
- Generative agents: interactive simulacra of human behavior. In Proceedings of the 36th annual acm symposium on user interface software and technology, pp. 1–22. Cited by: §2.3.
- A/b testing: a systematic literature review. Journal of Systems and Software 211, pp. 112011. Cited by: §1.
- Über die wirkung von bereichsbildungen im spurenfeld. Psychologische Forschung 18, pp. 299–342. Cited by: Table 5.
- AgentA/b: automated and scalable web a/btesting with interactive llm agents. External Links: 2504.09723, Link Cited by: §2.3.
- Eliminating position bias of language models: a mechanistic approach. External Links: 2407.01100, Link Cited by: §5.1.1.
- UICLIP: a data-driven model for assessing user interface design. In Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology, pp. 1–16. Cited by: Table 1, §1, §2.2.
- VisuLogic: a benchmark for evaluating visual reasoning in multi-modal large language models. External Links: 2504.15279, Link Cited by: §2.1.
- Uisgpt: automated mobile ui design smell detection with large language models. Electronics 13 (16), pp. 3127. Cited by: Table 1, §1, §2.2.
- MMMU: a massive multi-discipline multimodal understanding and reasoning benchmark for expert agi. In Proceedings of CVPR, Cited by: §2.1.
- CoCoT: contrastive chain-of-thought prompting for large multimodal models with multiple image inputs. External Links: 2401.02582, Link Cited by: §5.1.2.
- BERTScore: evaluating text generation with bert. External Links: 1904.09675, Link Cited by: §B.3.2, §5.2.1.
- GPT-4v(ision) as a generalist evaluator for vision-language tasks. External Links: 2311.01361, Link Cited by: §5.1.1.
- Benchmarking multi-image understanding in vision and language models: perception, knowledge, reasoning, and multi-hop reasoning. External Links: 2406.12742, Link Cited by: §2.1.
- Ddcot: duty-distinct chain-of-thought prompting for multimodal reasoning in language models. Advances in Neural Information Processing Systems 36, pp. 5168–5191. Cited by: §5.1.2.

## Appendix A WiserUI-Bench Details

### A.1 Curation Details

##### Image Preprocess

During benchmark construction process, we observed that some UI images from our data sources included manual indicators, such as circled regions, numbered markers, and arrows, highlighting specific UI elements related to reasoning points from A/B test results (see Figure 17). While helpful for human interpretation, these indicators introduced artificial attention cues that could potentially bias model evaluation.

To mitigate this, we cleaned the dataset using inpainting techniques. We first identified common indicator patterns via edge detection and color-based segmentation, including circular highlights drawn in semi-transparent colors, numbered markers, and arrows. We then applied automated inpainting followed by manual refinement to remove these elements while preserving UI fidelity. This process ensured a cleaner, more naturalistic dataset for fair visual reasoning evaluation.

##### Interpretation Annotation

As shown in Figure 20, three UI/UX experts are presented with a pair of UI images, one designated as the winner based on A/B test results, along with a corresponding source website link. Experts were instructed to provide key interpretations explaining why the winning version supported user actions more effectively than the alternative. We engaged experts for annotation, as user behavior is often subconscious and shaped by implicit context, making evaluation by non-experts inherently unreliable. To distill salient behavioral drivers, we retained only interpretations independently identified by at least two experts, resulting in 684 final interpretations (562 with unanimous agreement and 122 with two-expert agreement) from an initial pool of 845 candidates.

Expert annotators were initially guided by the original sources’ textual description which often highlights key design intentions, as well as by a robust theoretical heuristic widely used in usability research, the Nielsen Norman 10 Usability Heuristics (Nielsen, 1994), which served as broad conceptual criteria. The resulting interpretations were then consolidated and mapped to 12 curated UX laws that remain widely applied in practice. These UX laws provide concrete, actionable guidance across diverse aspects of user experience, which can be categorized into three cognitive dimensions: Perception, Memory, and Action. This classification is inspired by the framework proposed by Norman (2007), which introduced the concept of Emotional Design. Emotional design focuses on creating products that evoke emotions and foster positive user experience by engaging users at three cognitive levels: visceral, behavioral, and reflective. The full list of UX laws and their corresponding classifications is presented in Table 5.

### A.2 Statistics Details

Figure 18 presents the distribution of WiserUI-Bench across page types, industry domains, device types. For clarification on the page type classification, the homepage refers to the main entry point of a website, typically offering broad navigation and general content. In contrast, a landing page is usually a standalone page optimized for a specific user action, such as signing up or making a purchase.

Full distribution of UI change attribute types is shown in Figure 19. For clarification, element-level counts reflect the number of distinct UI components affected, while attribute-level counts capture the total number of modified attributes across all components. For example, an instance annotated as <Input Field: Padding, Color / Button: Color> is counted as 2 element changes and 3 attribute changes.

## Appendix B Experiment Details

### B.1 Setup

#### B.1.1 Model Configuration

For proprietary MLLMs, we accessed the models via their official API endpoints as follows:

- •
o1 OpenAI et al. (2024b):


o1-2024-12-17 - •
GPT-4o OpenAI et al. (2024a):


gpt-4o-2024-08-06 - •
Claude 3.5 Sonnet Anthropic (2024):


claude-3-5-sonnet-20240620

For open-source models, we used publicly available weights from the Huggingface Hub33
3
https://huggingface.co/models. Specific model versions are as follows:

- •
Qwen2.5-VL-32B Bai et al. (2025):


Qwen/Qwen2.5-VL-32B-Instruct - •
Qwen2.5-VL-7B Bai et al. (2025):


Qwen/Qwen2.5-VL-7B-Instruct - •
InternVL-2.5-38B Chen et al. (2025):


OpenGVLab/InternVL2_5-38B - •
InternVL-2.5-8B Chen et al. (2025):


OpenGVLab/InternVL2_5-8B - •
LLaVA-NeXT-7B Liu et al. (2024a):


llava-hf/llava-v1.6-mistral-7b-hf - •
LLaVA-OneVision-7B Li et al. (2024a):


llava-hf/llava-onevision-qwen2-7b-ov-hf

The temperature for all models was set to 0.2.

#### B.1.2 Resources

All experiments using open-source models were conducted on a Linux machine (Ubuntu 20.04.6 LTS) equipped with 4 NVIDIA RTX A6000 GPUs, each with 48GB VRAM. We used the following software libraries and frameworks: transformers version 4.53.2 and vllm version 0.9.2.

### B.2 UI/UX Design Selection

#### B.2.1 Prompts

#### B.2.2 Token Counts

Token counts across reasoning strategies on proprietary models are presented in Table 6.

#### B.2.3 Standard Deviation

Table 7 presents the standard deviation across three experiment runs for each model and reasoning method. For metric abbreviation, FS and SS denote the standard deviation when the first or second UI image input was the more effective one, while AS and CS refer to the standard deviation of total correct and both correct cases, respectively.

#### B.2.4 Additional Case Study

### B.3 UI/UX Design Interpretation

#### B.3.1 Prompts

#### B.3.2 Results on Text Similarity Metrics

Alongside Interpretation Recall and Instance-level Recall from GPT-4o-based evaluation, we report BLEU, ROUGE, METEOR, and BERTScore as well. Papineni et al. (2002); Lin (2004); Banerjee and Lavie (2005); Zhang et al. (2020) in Table 8.

#### B.3.3 Additional Case Study

Figure 24 presents an additional case study across different models.

## Appendix C Icon Attribution

Icons used in this paper are from Flaticon (https://www.flaticon.com), and they are attributed to the respective authors as required by Flaticon’s license.

| UX Dimension | UX Law | Description |
| Perception | Law of Common Region Koffka (1922) | Elements sharing a boundary or background are perceived as a unified group. This can be a visible border, a colored box, or a distinct region in the layout. |
| Law of Proximity (Koffka, 1922) | Items positioned close together are seen as belonging to the same group. This mental shortcut helps users quickly identify relationships between adjacent elements. | |
| Law of Prägnanz (Koffka, 1922) | Humans naturally perceive and interpret complex images in their simplest forms. It reduces cognitive effort by helping us group and understand elements more quickly. | |
| Law of Similarity (Koffka, 1922) | People group together elements that look alike, assuming they serve a similar purpose. Consistency in color, shape, or size leads the user to see these items as related. | |
| Memory | Von Restorff Effect (Von Restorff, 1933) | People remember a distinct element more easily than others that blend in. This is also known as the Isolation Effect, emphasizing our attention on anything unusual. |
| Serial Position Effect (Ebbinghaus et al., 1913) | Users tend to remember the first and last items in a series more than those in the middle. This influences how they recall sequential information or actions. | |
| Miller’s Law (Miller, 1956) | On average, people can hold only about seven items in their working memory at once. Going beyond this limit causes cognitive overload. | |
| Jakob’s Law (Nielsen, 2000) | Users expect new interfaces to operate similarly to those they’ve used before. Leveraging established patterns lowers cognitive load and accelerates adoption. | |
| Action | Hick’s Law (Hick, 1952) | Decision time rises with the number and complexity of choices. Too many options can overwhelm users and slow their actions. |
| Pareto Principle (Pareto, 1919) | Roughly 80% of outcomes stem from 20% of causes. Focusing on the most impactful features or tasks delivers the greatest improvement. | |
| Fitts’s Law (Fitts and Peterson, 1964) | The time required to reach a target depends on its size and distance. Larger, closer elements are easier to access quickly and accurately. | |
| Goal-Gradient Effect (Hull, 1932) | Motivation increases as people get closer to finishing a task. Providing clear progress markers encourages users to continue and complete it faster. |

| Models | Methods | Input Tokens | Output Tokens |
| o1 | Zero-Shot | 1292.5 ( 559.77) | 1347.7 ( 489.76) |
| GPT-4o | Zero-Shot | 1453.4 ( 634.41) | 248.8 ( 57.98) |
| CoCoT | 1458.4 ( 634.41) | 329.7 ( 63.29) | |
| Self-Refine | 5240.4 ( 1935.80) | 820.9 ( 142.43) | |
| DDCoT | 1521.4 ( 634.41) | 415.3 ( 73.42) | |
| MAD (R1) | 4942.4 ( 1903.15) | 483.1 ( 58.5) | |
| MAD (R3) | 11501.5 ( 4435.48) | 1158.1 ( 82.60) | |
| Claude 3.5 Sonnet | Zero-Shot | 1686.6 ( 1062.43) | 401.4 ( 72.94) |
| CoCoT | 1692.5 ( 1062.58) | 487.0 ( 82.28) | |
| Self-Refine | 6230.7 ( 3245.69) | 1201.4 ( 207.32) | |
| DDCoT | 1754.5 ( 1064.29) | 582.2 ( 97.13) | |
| MAD (R1) | 5895.5 ( 3224.31) | 834.1 ( 125.13) | |
| MAD (R3) | 13853.4 ( 7512.63) | 1936.5 ( 276.14) |

| Model | Method | FS | SS | AS | CS |
| o1 | Zero-Shot | 1.528 | 2.082 | 3.606 | 0.577 |
| GPT-4o | Zero-Shot | 1.528 | 1.000 | 2.082 | 1.528 |
| CoCoT | 4.000 | 2.646 | 1.732 | 1.732 | |
| Self-Refine | 2.517 | 1.000 | 3.215 | 0.577 | |
| DDCoT | 2.082 | 2.309 | 0.577 | 2.517 | |
| MAD (R1) | 3.215 | 3.055 | 6.245 | 2.646 | |
| MAD (R3) | 0.577 | 2.082 | 1.732 | 3.215 | |
| Claude 3.5 Sonnet | Zero-Shot | 1.528 | 2.000 | 3.512 | 2.887 |
| CoCoT | 3.055 | 3.512 | 0.577 | 0.577 | |
| Self-Refine | 2.646 | 3.512 | 4.619 | 1.528 | |
| DDCoT | 2.082 | 1.732 | 0.577 | 2.517 | |
| MAD (R1) | 1.000 | 1.528 | 2.309 | 4.359 | |
| MAD (R3) | 1.000 | 2.887 | 3.786 | 3.786 | |
| Qwen2.5-VL-32B | Zero-Shot | 1.732 | 2.309 | 2.082 | 2.000 |
| Qwen2.5-VL-7B | Zero-Shot | 2.646 | 0.577 | 2.517 | 3.215 |
| InternVL-2.5-38B | Zero-Shot | 2.646 | 1.000 | 3.000 | 3.055 |
| InternVL-2.5-8B | Zero-Shot | 1.000 | 2.646 | 2.646 | 2.000 |
| LLaVA-NeXT-7B | Zero-Shot | 3.512 | 1.155 | 4.583 | 6.028 |
| LLaVA-OneVision-7B | Zero-Shot | 4.041 | 2.309 | 4.359 | 3.512 |

| Model | BLEU-2 | BLEU-4 | ROUGE-L | METEOR | BERTScore |
| o1 | 0.0181 | 0.0041 | 0.0972 | 0.1630 | 0.8414 |
| GPT-4o | 0.0162 | 0.0040 | 0.0875 | 0.1557 | 0.8233 |
| Claude 3.5 Sonnet | 0.0141 | 0.0037 | 0.0654 | 0.1418 | 0.8076 |
| Qwen2.5-VL-32B | 0.0098 | 0.0025 | 0.0442 | 0.1016 | 0.8085 |
| Qwen2.5-VL-7B | 0.0180 | 0.0048 | 0.0789 | 0.1481 | 0.8331 |
| InternVL-2.5-38B | 0.0128 | 0.0034 | 0.0574 | 0.1225 | 0.8080 |
| InternVL-2.5-8B | 0.0111 | 0.0032 | 0.0510 | 0.1124 | 0.8082 |
| LLaVA-NeXT-7B | 0.0077 | 0.0018 | 0.0386 | 0.0908 | 0.8127 |
| LLaVA-OneVision-7B | 0.0157 | 0.0043 | 0.0718 | 0.1416 | 0.8255 |