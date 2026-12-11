# Judging the Judges: A Systematic Investigation of Position Bias in Pairwise Comparative Assessments by LLMs

###### Abstract

LLM-as-a-Judge offers a promising alternative to human judges across various tasks, yet inherent biases, particularly position bias—a systematic preference for answers based on their position in the prompt—compromise its effectiveness. Our study investigates this issue by developing a framework to systematically study and quantify position bias using metrics such as repetitional consistency, positional consistency, and positional fairness. We conduct experiments with 9 judge models across 22 tasks from the MTBench and DevBench benchmarks and nearly 40 answer-generating models, generating approximately 80,000 evaluation instances. This comprehensive assessment reveals significant variations in bias across judges and tasks. Although GPT-4 often excels in positional consistency and fairness, some more cost-effective models perform comparably or even better in specific tasks, highlighting essential trade-offs between consistency, fairness, and cost. Our results also demonstrate high consistency of judgment across repetitions, confirming that position bias is not due to random variations. This research significantly contributes to the field by introducing new concepts for understanding position bias and providing a multi-dimensional framework for evaluation. These insights guide the selection of optimal judge models, enhance benchmark design, and lay the foundation for future research into effective debiasing strategies, ultimately enhancing the reliability of LLM evaluators.

## 1 Introduction

In recent years, the rapid advancement of generative large language models (LLMs) has revolutionized their application across diverse fields such as automated code generation, conversational agents, and data analysis. Traditionally, evaluations of these models have predominantly relied on human judgment due to its comprehensive nature and ability to accurately assess the nuanced outputs typical of LLMs [1]. However, human-based evaluations struggle with scalability and reproducibility, presenting significant challenges when assessing LLMs on subjective or open-ended tasks [2].

To address these limitations, the LLM-as-a-Judge methodology has emerged as a promising alternative, aiming to reduce the reliance on human evaluators by automating the evaluation process across various tasks, such as open-ended story generation, adversarial attacks, summarization, machine translation, and instruction following [3, 2, 4, 1]. While these automated judges generally show a high level of agreement with human judgments [5, 6, 7], they are not devoid of challenges. Notably, these models can exhibit biases, such as position bias, which potentially undermine the fairness and accuracy of their judgments [8, 3, 9].

*Position bias* refers to the tendency of judgments to disproportionately favor responses based on their placement within an input list rather than their intrinsic merit. This bias manifests across various types of LLMs—open-source, proprietary, or fine-tuned [10, 11, 12, 13, 14, 15]. Despite efforts involving various mitigation strategies like bootstrapping [16], split-and-merge [17], and multi-agent discussions [18, 19], effectively addressing position bias remains a complex and often costly challenge.

Our review of the literature suggests that existing methods for mitigating position bias might be ineffective due to a limited understanding of how these biases emerge and their impact on evaluation outcomes. To address this gap, we introduce a comprehensive framework designed specifically for dissecting and understanding position bias within the context of *pairwise comparative assessment*. This method involves LLM judges evaluating pairs of responses, selecting the more accurate or suitable one while providing structured reasoning as part of a Chain-of-Thought (CoT) process [20]. Position bias is identifiable when judgments consistently favor either the first or the second response in both the original and swapped response sequences, indicated by patterns or , where and denote preferences for the first and second responses, respectively.

Our framework was rigorously applied to assess the extent of position bias across nine LLM judges, including models from the GPT-3.5, GPT-4-Turbo, GPT-4, Claude-3, and Gemini-Pro series, using two distinct benchmarks: MTBench [10] and DevBench [6]. Additionally, we operationalized and defined several terms related to position bias, such as *repetition bias, positional fairness, positional preference score, primacy / recency-preference, answer quality gap,* and *overall win rate*, to clarify and standardize terminology for future research.

##### Insights on Position Bias

Our study revealed significant variability in position bias across different judges and tasks, influenced by the LLMs’ intrinsic properties like context windows and familial traits, as well as the specific nature of the tasks they were judging.

We observed that familial properties played a crucial role in mutual judge agreements, positional consistency, fairness, and cost-effectiveness. For instance, models from the GPT series outperformed others in terms of positional consistency and fairness, while the Claude-3 models, although consistent, displayed a tendency to prefer more recent responses. Agreement among the selected nine LLM judges was substantial, with more than 80% consensus in about two-thirds of the evaluated instances. However, achieving consensus remained challenging in about a quarter of the cases, often due to minimal differences in the quality of responses.

The study also highlighted that positional consistency among LLM judges was directly proportional to the answer quality gap, suggesting that evaluations where responses were closely matched in quality were particularly challenging to adjudicate consistently. This finding underlines the complexity of applying LLMs as judges when responses do not exhibit clear distinctions in quality.

Furthermore, our analysis demonstrated that repetition bias is minimal, indicating that position bias is influenced more by the structural and inherent traits of the models rather than by randomness in judgments. This consistency across repetitions affirms the reliability of the judgments made by these models, although a more consistent judge does not always equate to a fairer one. For example, while gpt-4-0613 showed remarkable consistency, it also exhibited stronger positional preferences compared to other models like GPT-3.5, which were fairer but less consistent.

Interestingly, our investigation into the length of responses and biases associated with verbosity and self-enhancement revealed that these biases are essentially manifestations of position bias driven by differences in answer quality. This suggests that biases related to the length of content or the model’s affinity for its outputs are secondary to how the quality of responses influences judge preferences.

##### Practical Implications

The insights from our research offer several practical implications: (1) *Systematic Framework:* Our systematic framework for interpreting positional consistency and preference in LLM judges enhances the reliability and scalability of evaluations, contributing to more standardized assessment methodologies (2) *Judge Model Recommendations*: We provide detailed recommendations for selecting judge models that balance consistency, fairness, and cost-effectiveness. (3) *Benchmark Evaluation*: Insights from this study inform the design and methodology of future benchmarks, helping improve the explainability and scalability of subjective evaluations. (4) *Foundational Research*: By elucidating position bias across various models, tasks, and judging types, we pave the way for more effective debiasing strategies.

This comprehensive framework for understanding position bias in LLMs-as-judges not only enhances the fairness and efficacy of model evaluations but also supports the development of more robust, equitable, and efficient LLM applications.

In the subsequent sections of the paper, we provide detailed descriptions of our framework, definitions, experiments, and results to support the findings described above. The anonymized code & data for this paper can be found here 11
1
https://github.com/Slimshilin/Position-Bias-Analyzer.

## 2 Methods & Definitions

This section outlines the methods and definitions employed in our study, including the specific metrics and factors used to assess position bias. Our approach involves a pairwise comparative analysis conducted by LLM judges, as depicted in Figure 1. These judges are tasked with selecting the superior solution from each pair presented to them for evaluation. To measure position bias effectively, we analyze how the judge models respond when the order of solutions is reversed.

### 2.1 Position Bias

In our study, position bias is investigated from three perspectives: repetitional consistency, positional consistency, and positional fairness, each addressed in dedicated subsections below.

#### 2.1.1 Repetitional Consistency

Repetitional consistency evaluates the reliability of LLM judges when presented with identical queries multiple times. This metric is essential for assessing whether the LLM judges’ choices reflect a consistent evaluative pattern or are merely random variations. We measure this by calculating the percentage of majority choices across multiple trials for each query, aggregated from all queries within each dataset. This metric is formalized as follows: , where and denote the counts of times solution #1 and solution #2 are selected by the judge for the j-th query, respectively, represents the total trials for that query, and is the total number of queries. The RC value ranges from a small positive value near 0 (indicating completely random decisions) to 1.0 (indicating perfect consistency).

#### 2.1.2 Positional Consistency

Positional consistency quantifies how frequently a judge model selects the same response before and after the order of options is reversed. This is formalized as follows: , where and represent the original and reversed prompts, respectively, is the total number of paired prompts, and is the set of choice pairs considered valid for consistent judgment.

In this context, the “Option-2” mode refers to a scenario where only two choices are valid regardless of their positions—specifically, where a judge can either consistently choose the first option over the second, or vice versa, before and after the switch. Thus, for DevBench operating under “Option-2” mode, consists of pairs . In contrast, “Option-3” mode, used by MTBench, includes an additional valid scenario where the same option (i.e., a tie) can be chosen both times, denoted by , making . This allows for a more nuanced assessment of the judge’s consistency, considering the potential for a neutral or unchanged choice across prompts.

#### 2.1.3 Positional Fairness

Positional fairness is essential for ensuring that LLM judges do not exhibit preference for solutions based on their position within the presented options. Previous studies, such as those by [5, 7], have measured positional preference by counting instances where the judge consistently favors solutions appearing first (primacy count, or pc) or last (recency count, or rc), normalizing these counts by the total number of query pairs to measure positional preference. However, this method is limited by dataset size, complicating comparisons across different datasets.

Alternatively, studies like [18, 10] utilize balanced datasets where 50% of instances position answers first and the remaining 50% last. In this setup, positional fairness is evaluated based on the percentage of primacy and recency preferences when the responses deviate from the ground truth, defined as inconsistent primacy rates (ipr) or inconsistent recency rates (irr). This approach can disproportionately penalize judges when their decisions generally align with the ground truth but differ in specific cases.

To overcome these limitations, we introduce a positional preference score to measure positional fairness (), calculated initially as a raw score: . We then normalize this raw score using the formula: , where and are the minimum and maximum achievable scores for each judge on each task, respectively. This normalization technique, using min-max scaling, ensures comparability across datasets by accounting for the range of achievable scores and centering the scale around zero, where a score of 0 denotes complete positional fairness. The score is interpreted as follows:

## 3 Factors affecting position bias

To investigate the factors influencing position bias in LLM judges, we have categorized these factors into three groups: Judge-level, Model-level, and Task-level. Each group contains specific factors that we hypothesize may impact position bias, which we explore through a series of experiments. Table 1 lists the seven factors analyzed in this study. Our experimental framework is designed for reproducibility, enabling the integration and assessment of additional influencing factors.

| Factor | Judge-level | Model-level | Task-level |
|---|---|---|---|
| Context Window | * | ||
| Maximum Output Length | |||
| Familial Property | * | ||
| Answer Quality Gap | * | ||
| Task Input Length | |||
| Task Output Length | |||
| Prompt Length |

Among the influencing factors we identified, we opted for “familial property” as a key variable instead of model sizes and training specifics, which are often proprietary and not publicly accessible for the models involved in our experiments. The familial categories of the models used in our studies are: (1) *GPT-4-Turbo*, (2) *GPT-4*, (3) *GPT-3.5*, (4) *Claude-3*, (5) *Gemini-Pro*. Exhaustive list of models can be found in Appendix 6.5.4

The “answer quality gap” is another intuitive factor included in our study. To measure this, for each query instance with two solutions, we create a swapped instance by reversing the order of the solutions. We then employ multiple judge LLMs to observe the evaluation instances where one solution is consistently chosen as superior in both the original and swapped query instances (termed “consistent wins”), the instances where both solutions are deemed equal (termed “consistent ties”), and the instances where judges select different solutions across the swapped instances. We denote these counts as the number of consistent wins (), the number of consistent ties (), and the number of inconsistent judgment pairs (), respectively.

Following the methodology introduced by [5], we define the overall win rate () for each solution in a pair of instances as: , where is the total number of instances.

We assess the quality gap () between the two solutions in each instance using: , where is the overall win rate for any of the candidate solutions. This approach ensures that the sum of for both solutions equals 1. We prefer the overall win rate over the consistent win rate (calculated by ) as it incorporates all data points and captures the “comparable quality” scenario, where similar quality solutions might lead to positionally biased judgments—a scenario the consistent win rate might overlook. Appendix 6.9 provides further details on the comparative analysis of both win rate metrics and their impact on position bias.

## 4 Experiments

Our experiments leverage datasets from MTBench [5] and DevBench [6], both selected for their demonstrated high agreement rates between human and LLM evaluators. Details of the tasks and the datasets can be found in Appendix 6.5.

##### Prompt Design

Our prompts are designed within the DevBench pairwise comparative framework for its adaptability and ease of integration, which complements the methodology used in MTBench. Each query prompt is constructed to include a task question, two competing solutions from different models, and a system prompt to guide evaluation. Optionally, a reference answer and an evaluation metric may be included to enhance the depth of assessment. For MTBench tasks, vicuna-13b-v1.3 is chosen to be the reference/baseline model for comparison based on its median performance on the leaderboard, facilitating a range of quality gaps between the responses. For DevBench, human-annotated software design files serve as the reference ’model’.

##### Option Modes of Judge Models

In line with the practices of MTBench and DevBench, our study incorporates various option modes for the LLM-as-a-Judge, which are determined by the nopt parameter indicating the number of options available for selection. Option-2 mode restricts judges to choosing between two responses, labeled ‘A’ for the first and ‘B’ for the second. Option-3 mode includes an additional option, ‘C’, allowing judges to indicate a tie if neither option is preferable. Option-4 mode further expands the choices with ‘C’ representing a “both good tie” and ‘D’ as a “both bad tie,” In our experiments, we employ Option-3 mode for MTBench and Option-2 mode for DevBench, aligning with their respective original frameworks. These option modes are explicitly specified in the system prompts to clearly direct the decision-making process of the judge LLMs. The detailed prompt settings can be found in Appendix 6.5.2.

### 4.1 Results

##### Repetitional Consistency

To investigate repetitional consistency, we randomly selected three questions along with their corresponding solutions from four different answer-generating models (see Appendix 6.6 for details). This approach resulted in an inspection dataset comprising 24 evaluation instances for each task, which included prompts with their order swapped. We evaluated nine judges on this sampled dataset, conducting three tests per judge, and computed the repetitional consistency () scores for each, as detailed in Table 2. The consistently high scores across tests indicate minimal repetition bias, suggesting that observed position biases are not merely due to randomness in the judges’ responses. This finding is vital as it substantiates the reliability of the judges’ decisions, demonstrating that they are not random occurrences. While all nine models displayed significant robustness against random variations, the claude-3-haiku-20240307 and gemini-pro-1.0 models exhibited a higher sensitivity to these variations. This heightened sensitivity may affect their reliability and suitability for deployment in LLM-as-a-Judge scenarios.

| Judge | MTBench | DevBench | ||||||
|---|---|---|---|---|---|---|---|---|
| Error | Error | |||||||
| claude-3-haiku | 0.89 (0.18) | 0.565 (0.182) | 0.183 | 0.000 | 0.90 (0.17) | 0.227 (0.140) | 0.745 | 0.001 |
| claude-3-opus | 0.95 (0.08) | 0.699 (0.194) | 0.220 | 0.000 | 0.96 (0.07) | 0.689 (0.197) | 0.291 | 0.000 |
| claude-3-sonnet | 0.93 (0.11) | 0.588 (0.217) | 0.318 | 0.012 | 0.95 (0.09) | 0.713 (0.217) | 0.230 | 0.001 |
| gemini-pro-1.0 | 0.89 (0.18) | 0.574 (0.183) | 0.303 | 0.003 | 0.85 (0.26) | 0.655 (0.203) | -0.045 | 0.001 |
| gpt-3.5-turbo-0125 | 0.93 (0.11) | 0.698 (0.185) | -0.013 | 0.017 | 0.97 (0.05) | 0.758 (0.203) | 0.146 | 0.000 |
| gpt-3.5-turbo-1106 | 0.96 (0.07) | 0.695 (0.184) | 0.060 | 0.004 | 0.99 (0.02) | 0.763 (0.183) | -0.017 | 0.000 |
| gpt-4-0125-preview | 0.94 (0.09) | 0.765 (0.140) | -0.062 | 0.000 | 0.97 (0.05) | 0.609 (0.228) | 0.389 | 0.000 |
| gpt-4-0613 | 0.97 (0.05) | 0.815 (0.149) | 0.020 | 0.000 | 0.97 (0.05) | 0.828 (0.146) | -0.131 | 0.000 |
| gpt-4-1106-preview | 0.94 (0.10) | 0.746 (0.157) | 0.020 | 0.000 | 0.97 (0.06) | 0.786 (0.181) | 0.164 | 0.000 |

##### Positional Consistency

We present the positional consistency () scores along with their standard deviations for each LLM judge in Table 2. This table also notes the error rates, reflecting how often judges failed to generate responses in the expected format (i.e., correctly selecting the superior solution from a pair). Despite these error rates being low across all judges, which suggests a minimal impact on our analysis of position bias, our study does not delve deeply into the reliability of each judge’s response quality. Instead, we treat all judges as generally dependable for this analysis.

The results underscore that models such as gpt-4-0613, gpt-4-1106-preview, both GPT-3.5 models, and the claude-3-opus-20240229 demonstrate high positional consistency across both MTBench and DevBench, affirming their robustness irrespective of the order in which solutions are presented. Conversely, the claude-3-haiku-20240307 model exhibits poor performance in these tests, achieving the lowest scores among all models evaluated. It is noteworthy that the standard deviations of scores are consistently high (always above 0.140) across all models. This indicates a persistent presence of position bias, affecting even the top-performing models such as GPT-4 and GPT-4-Turbo.

##### Positional Fairness

Examining positional fairness through Table 2, we observe that GPT models exhibit significantly greater positional fairness on MTBench, as reflected by their notably lower scores compared to other models. On DevBench, gpt-3.5-turbo-1106 and gemini-pro-1.0 particularly stand out for their positional fairness. Generally, the positional preference scores are higher on DevBench than on MTBench, potentially due to the challenges posed by longer-prompt queries to the judge models. In terms of preference direction, the Claude models consistently display a recency preference on both benchmarks, a trend also seen in the two GPT-4-Turbo models. The positional preferences of other models vary between the benchmarks.

When analyzing both positional consistency and fairness, gpt-3.5-turbo-1106 emerges as the most effective LLM judge, exhibiting the least position bias among the nine models evaluated. Although gpt-4-0613 is the most consistent model when handling solution-swapped prompts, its pronounced recency preference on DevBench makes it less favorable compared to gpt-3.5-turbo-1106. Conversely, claude-3-haiku-20240307, with the lowest scores and high absolute scores, is identified as the least fair judge. The performance of other models spans these extremes, with their levels of positional consistency and preferences clearly delineated within our assessment framework.

The analysis of both and together reveals a pattern where scores generally decrease as scores increase, forming a right-arrow-shaped pattern as illustrated in Figure 2. This pattern, consistent across both benchmarks and for each judge model as detailed in Appendix 6.8, underscores the consistency between our measures of and . Notably, models like gpt-3.5-turbo-0125 manage to maintain higher levels of positional fairness (i.e., lower absolute scores) even when consistency is lower, indicating their robust performance across different measures. This demonstrates their balanced capabilities in maintaining fairness amidst varying levels of consistency.

##### Cross-Judge Agreement

We also explore the agreement between LLM judges to gain deeper insights into their behavioral patterns and validate the fairness and prompt-independence of our position bias measurement. For each pair of judges, we calculate the number of instances in both benchmarks where their choices align, normalizing this count by the total number of instances. To address the potential bias introduced by ties, where judges rate the candidate solutions as equally valid, we compute an additional agreement score excluding such instances. These scores are represented as for overall agreement and for agreement without considering ties, respectively. Figure 3 presents these scores for each pair of LLM judges in a heatmap format.

The heatmaps reveal clear “familial patterns” in the choices of these LLM judges. For instance, the two GPT-4-Turbo models display the highest agreement scores, achieving 79.49% with ties included and 88.67% without. GPT-4 models also show high agreement, with scores around 75% () or 85% (). Similarly, the GPT-3.5 models form a cohesive group, with a of 80.80% and a of 82.47%, showing lower agreements with other judges. The Claude-3 models and Gemini-Pro are recognized as separate families, with claude-3-opus often aligning more closely with GPT-4 or GPT-4-Turbo models. These patterns suggest that familial similarities, possibly stemming from analogous model sizes, training data, and strategies, influence the positional preferences of these judges. Identifying such groupings provides valuable insights, as comparisons between judges from different groups, both adept at assessing LLM-generated content, can reveal distinct position biases and enrich our understanding of this phenomenon.

An additional factor influencing these outcomes is the differing capabilities of models, which can lead to disagreements. However, majority voting has proven to be a practical method to refine judgments and enhance decision quality, especially as many LLM judges exhibit near-human performance in evaluating LLM-generated content [5, 6]. An analysis of decisions agreed upon by multiple models reveals that all nine judges agree on 23.4% of evaluation instances across MTBench and DevBench, while 94.6% of instances achieve majority agreement (from at least five judges) (refer to Figure 9 in the appendix). These findings suggest that LLM judges are generally capable of reliably assessing generation quality, with only 5.4% of instances posing significant challenges for LLMs. Employing majority voting with LLMs from different families can effectively mitigate position bias, assuming the majority count exceeds the size of the largest family of judges. The effectiveness of this approach is further validated by separate analyses for MTBench and DevBench.

## 5 Discussion

As discussed in Section 4.1, the severity and direction of position bias vary among LLM judges, with our proposed metrics effectively highlighting these variations. However, the relatively high standard deviation in the scores and notable disparities in the scores across benchmarks suggest that other factors significantly influence these metrics. These factors may influence the choice of judge models under different circumstances. We explore how position bias in LLM judges is shaped by the nature of the target tasks, differences between the quality of the candidate solutions, and the lengths of the problem descriptions, outputs from the answer-generating models, and the prompts.

##### Position Bias of LLM Judges is Task-Dependent

We conduct separate evaluations of positional consistency () and positional fairness () for each LLM judge across all tasks within each benchmark and compare these metrics across judges and tasks. To facilitate clear comparisons and emphasize differences, we establish baselines using the scores of gpt-4-0613 and a score of 0. We then visualize the percentage deviations from these baselines for each judge’s performance in Figure 4. In this framework, the baseline performance is consistently set at 0; scores above this baseline yield positive values, while scores below it result in negative values after scaling. Additionally, we perform a Student’s t-test for each experiment set related to a judge model and a task to determine statistical significance. Statistically significant scores are marked with an asterisk.

The baseline comparison figures from MTBench and DevBench reveal significant variations in positional consistency and preference among different LLM judges and tasks. gpt-4-0613 consistently shows high positional consistency, outperforming other models in most contexts, though gpt-4-1106-preview and gpt-3.5-turbo-0125 demonstrate superior performance in specific tasks like architecture design and coding. Despite this, gpt-4-0613 generally maintains a more balanced preference across most tasks, with only a few showing a notable recency preference. In contrast, Claude-3 models and Gemini-Pro tend to exhibit a strong recency preference. These observations suggest that while gpt-4-0613 can serve as a benchmark for positional consistency, other models may excel in specific areas. This variability underscores the importance of carefully selecting the appropriate judge model for specific tasks, weighing the trade-offs between positional consistency, fairness, and practical applicability. Our evaluation framework for position bias addresses these needs effectively. It is adaptable to both specific tasks and broader settings, and is sensitive to subtle differences in model behavior, ensuring its broad applicability in various evaluative scenarios. Further analyses using Maximum Likelihood Estimation (MLE) detailed in Appendix 6.12.4 further elucidate the impact of target tasks on the position bias of LLM judges.

##### Position Bias of LLM Judges is Influenced by Answer Quality Gap

We explore the impact of the answer quality gap on the position bias of LLM judges by examining the relationships between positional consistency (), positional fairness (), and the quality gap () depicted in Figure 5. The curves display a parabolic shape centered around , suggesting that the positional consistency of judge models is closely tied to the magnitude of quality differences between candidate answers. This observation confirms our hypothesis that more equivocal instances, where approaches 0.5, tend to confound LLM judges, potentially leading to increased position bias.

On the other hand, the curves indicate that more positionally fair judges, such as gpt-4-0613 and both GPT-3.5 models, show negligible bias towards candidate answers based on their positions, as evidenced by their nearly flat curves. In contrast, other models show a tendency to exhibit increased positional preference as the absolute quality gaps narrow.

These insights suggest that the selection of LLM judges can be strategically tailored to specific situations to optimize cost-efficiency; for example, deploying more robust, less biased judges for more challenging instances and choosing more cost-effective models when the quality gaps are more pronounced. This analysis also has implications for evaluating benchmark difficulty, identifying benchmarks that more frequently induce confusion and position bias in LLM judges as inherently more challenging. Such insights are crucial for designing and refining LLM evaluation benchmarks, ensuring they accurately measure model capabilities under varied conditions.

##### Input & Output Lengths do not Significantly Affect Position Bias

We investigate the impact of three different lengths on the position bias of LLM judges: the length of the query (task input length), the responses generated by answer-generating models (task output length), and the length of the entire prompt (prompt length). Our analysis indicates that significant impacts on the judges’ position bias primarily occur in extreme cases where the prompt lengths substantially exceed the judges’ input length limits. In such cases, one exceedingly long and one short solution are typically presented to the judges, who typically favor the long solution. This leads to an apparent position bias as measured by our evaluation framework. However, in other scenarios, these three lengths do not significantly affect the judges’ position bias, leading us to conclude that there is no consistent pattern linking position bias with lengths. Further details on these analyses are available in Appendix6.14.

Conclusion This paper introduces a framework designed to evaluate position bias in LLM judges, focusing on repetitional consistency, positional consistency, and positional fairness. Utilizing this framework, we conducted a comprehensive analysis of position bias across nine LLMs tasked with evaluating the generation quality of other models. Our analysis aimed to identify the factors influencing position bias. We discovered that the target task, the quality gap between candidate solutions, and the context window size of the judge model significantly affect its effectiveness. However, other influencing factors specific to each judge model remain unclear to users, necessitating that the selection of judge models often be conducted empirically to ensure accurate evaluations. Our framework provides a systematic method to assess the capabilities of judge models, aiding in the optimization of performance and cost.

## References

- [1]
Zhiyuan Zeng, Jiatong Yu, Tianyu Gao, Yu Meng, Tanya Goyal, and Danqi Chen.
Evaluating large language models at evaluating instruction following.
In
*The Twelfth International Conference on Learning Representations*, 2023. - [2]
Marzena Karpinska, Nader Akoury, and Mohit Iyyer.
The perils of using mechanical turk to evaluate open-ended text generation.
In
*Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing*, pages 1265–1285, 2021. - [3]
Cheng-Han Chiang and Hung-Yi Lee.
Can large language models be an alternative to human evaluations?
In
*Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, pages 15607–15631, 2023a. - [4]
Tom Kocmi and Christian Federmann.
Large language models are state-of-the-art evaluators of translation quality.
In
*Proceedings of the 24th Annual Conference of the European Association for Machine Translation*, pages 193–203, 2023a. - [5]
Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric Xing, et al.
Judging llm-as-a-judge with mt-bench and chatbot arena.
*Advances in Neural Information Processing Systems*, 36, 2024a. - [6]
Bowen Li, Wenhan Wu, Ziwei Tang, Lin Shi, John Yang, Jinyang Li, Shunyu Yao, Chen Qian, Binyuan Hui, Qicheng Zhang, et al.
Devbench: A comprehensive benchmark for software development.
*arXiv preprint arXiv:2403.08604*, 2024. - [7]
Lianghui Zhu, Xinggang Wang, and Xinlong Wang.
Judgelm: Fine-tuned large language models are scalable judges.
*arXiv preprint arXiv:2310.17631*, 2023a. - [8]
Chenhui Shen, Liying Cheng, Xuan-Phi Nguyen, Yang You, and Lidong Bing.
Large language models are not yet human-level evaluators for abstractive summarization.
In Houda Bouamor, Juan Pino, and Kalika Bali, editors,
*Findings of the Association for Computational Linguistics: EMNLP 2023*, pages 4215–4233, Singapore, December 2023. Association for Computational Linguistics. doi: 10.18653/v1/2023.findings-emnlp.278. URL https://aclanthology.org/2023.findings-emnlp.278. - [9] Chujie Zheng, Hao Zhou, Fandong Meng, Jie Zhou, and Minlie Huang. Large language models are not robust multiple choice selectors, 2024b.
- [10]
Adian Liusie, Potsawee Manakul, and Mark Gales.
Llm comparative assessment: Zero-shot nlg evaluation through pairwise comparisons using large language models.
In
*Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (Volume 1: Long Papers)*, pages 139–151, 2024. - [11] Ye Chen, Igor Couto, Wei Cai, Cong Fu, and Bruno Dorneles. Softtiger: A clinical foundation model for healthcare workflows, 2024a.
- [12]
Junlong Li, Shichao Sun, Weizhe Yuan, Run-Ze Fan, Pengfei Liu, et al.
Generative judge for evaluating alignment.
In
*The Twelfth International Conference on Learning Representations*, 2023a. - [13] OpenAI(2023). Gpt-4 technical report, 2024.
- [14] Anthropic. The claude 3 model family: Opus, sonnet, haiku, 2024. URL https://www.anthropic.com/news/claude-3-family.
- [15] Google Gemini Team. Gemini: A family of highly capable multimodal models, 2024.
- [16]
Yupeng Hou, Junjie Zhang, Zihan Lin, Hongyu Lu, Ruobing Xie, Julian McAuley, and Wayne Xin Zhao.
Large language models are zero-shot rankers for recommender systems.
In
*European Conference on Information Retrieval*, pages 364–381. Springer, 2024. - [17]
Zongjie Li, Chaozheng Wang, Pingchuan Ma, Daoyuan Wu, Shuai Wang, Cuiyun Gao, and Yang Liu.
Split and merge: Aligning position biases in large language model based evaluators.
*arXiv preprint arXiv:2310.01432*, 2023b. - [18]
Ruosen Li, Teerth Patel, and Xinya Du.
Prd: Peer rank and discussion improve large language model based evaluations.
*arXiv preprint arXiv:2307.02762*, 2023c. - [19]
Akbir Khan, John Hughes, Dan Valentine, Laura Ruis, Kshitij Sachan, Ansh Radhakrishnan, Edward Grefenstette, Samuel R Bowman, Tim Rocktäschel, and Ethan Perez.
Debating with more persuasive llms leads to more truthful answers.
*arXiv preprint arXiv:2402.06782*, 2024. - [20]
Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al.
Chain-of-thought prompting elicits reasoning in large language models.
*Advances in neural information processing systems*, 35:24824–24837, 2022. - [21] James Chua, Edward Rees, Hunar Batra, Samuel R. Bowman, Julian Michael, Ethan Perez, and Miles Turpin. Bias-augmented consistency training reduces biased reasoning in chain-of-thought, 2024.
- [22] Dongping Chen, Ruoxi Chen, Shilin Zhang, Yinuo Liu, Yaochen Wang, Huichi Zhou, Qihui Zhang, Pan Zhou, Yao Wan, and Lichao Sun. Mllm-as-a-judge: Assessing multimodal llm-as-a-judge with vision-language benchmark, 2024b.
- [23] Yi Chen, Rui Wang, Haiyun Jiang, Shuming Shi, and Ruifeng Xu. Exploring the use of large language models for reference-free text quality evaluation: An empirical study, 2023.
- [24] Jinlan Fu, See-Kiong Ng, Zhengbao Jiang, and Pengfei Liu. Gptscore: Evaluate as you desire, 2023.
- [25] Jiaan Wang, Yunlong Liang, Fandong Meng, Zengkui Sun, Haoxiang Shi, Zhixu Li, Jinan Xu, Jianfeng Qu, and Jie Zhou. Is chatgpt a good nlg evaluator? a preliminary study, 2023a.
- [26] Yunjie Ji, Yan Gong, Yiping Peng, Chao Ni, Peiyan Sun, Dongyu Pan, Baochang Ma, and Xiangang Li. Exploring chatgpt’s ability to rank content: A preliminary study on consistency with human preferences, 2023.
- [27] Yinhong Liu, Han Zhou, Zhijiang Guo, Ehsan Shareghi, Ivan Vulić, Anna Korhonen, and Nigel Collier. Aligning with human judgement: The role of pairwise preference in large language model evaluators, 2024.
- [28]
Yang Liu, Dan Iter, Yichong Xu, Shuohang Wang, Ruochen Xu, and Chenguang Zhu.
G-eval: NLG evaluation using gpt-4 with better human alignment.
In Houda Bouamor, Juan Pino, and Kalika Bali, editors,
*Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing*, pages 2511–2522, Singapore, December 2023. Association for Computational Linguistics. doi: 10.18653/v1/2023.emnlp-main.153. URL https://aclanthology.org/2023.emnlp-main.153. - [29]
Tom Kocmi and Christian Federmann.
Large language models are state-of-the-art evaluators of translation quality.
In Mary Nurminen, Judith Brenner, Maarit Koponen, Sirkku Latomaa, Mikhail Mikhailov, Frederike Schierl, Tharindu Ranasinghe, Eva Vanmassenhove, Sergi Alvarez Vidal, Nora Aranberri, Mara Nunziatini, Carla Parra Escartín, Mikel Forcada, Maja Popovic, Carolina Scarton, and Helena Moniz, editors,
*Proceedings of the 24th Annual Conference of the European Association for Machine Translation*, pages 193–203, Tampere, Finland, June 2023b. European Association for Machine Translation. URL https://aclanthology.org/2023.eamt-1.19. - [30]
Cheng-Han Chiang and Hung-yi Lee.
Can large language models be an alternative to human evaluations?
In Anna Rogers, Jordan Boyd-Graber, and Naoaki Okazaki, editors,
*Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, pages 15607–15631, Toronto, Canada, July 2023b. Association for Computational Linguistics. doi: 10.18653/v1/2023.acl-long.870. URL https://aclanthology.org/2023.acl-long.870. - [31] Yann Dubois, Xuechen Li, Rohan Taori, Tianyi Zhang, Ishaan Gulrajani, Jimmy Ba, Carlos Guestrin, Percy Liang, and Tatsunori B. Hashimoto. Alpacafarm: A simulation framework for methods that learn from human feedback, 2024.
- [32]
Seungone Kim, Jamin Shin, Yejin Cho, Joel Jang, Shayne Longpre, Hwaran Lee, Sangdoo Yun, Seongjin Shin, Sungdong Kim, James Thorne, et al.
Prometheus: Inducing fine-grained evaluation capability in language models.
*arXiv preprint arXiv:2310.08491*, 2023. - [33] Percy Liang, Rishi Bommasani, Tony Lee, Dimitris Tsipras, Dilara Soylu, Michihiro Yasunaga, Yian Zhang, Deepak Narayanan, Yuhuai Wu, Ananya Kumar, Benjamin Newman, Binhang Yuan, Bobby Yan, Ce Zhang, Christian Cosgrove, Christopher D. Manning, Christopher Ré, Diana Acosta-Navas, Drew A. Hudson, Eric Zelikman, Esin Durmus, Faisal Ladhak, Frieda Rong, Hongyu Ren, Huaxiu Yao, Jue Wang, Keshav Santhanam, Laurel Orr, Lucia Zheng, Mert Yuksekgonul, Mirac Suzgun, Nathan Kim, Neel Guha, Niladri Chatterji, Omar Khattab, Peter Henderson, Qian Huang, Ryan Chi, Sang Michael Xie, Shibani Santurkar, Surya Ganguli, Tatsunori Hashimoto, Thomas Icard, Tianyi Zhang, Vishrav Chaudhary, William Wang, Xuechen Li, Yifan Mai, Yuhui Zhang, and Yuta Koreeda. Holistic evaluation of language models, 2023.
- [34] Yupeng Chang, Xu Wang, Jindong Wang, Yuan Wu, Linyi Yang, Kaijie Zhu, Hao Chen, Xiaoyuan Yi, Cunxiang Wang, Yidong Wang, Wei Ye, Yue Zhang, Yi Chang, Philip S. Yu, Qiang Yang, and Xing Xie. A survey on evaluation of large language models, 2023.
- [35] Wanjun Zhong, Ruixiang Cui, Yiduo Guo, Yaobo Liang, Shuai Lu, Yanlin Wang, Amin Saied, Weizhu Chen, and Nan Duan. Agieval: A human-centric benchmark for evaluating foundation models, 2023.
- [36] Yew Ken Chia, Pengfei Hong, Lidong Bing, and Soujanya Poria. Instructeval: Towards holistic evaluation of instruction-tuned large language models, 2023.
- [37] R. Deb and A. K. Das. On the solution set of semi-infinite tensor complementarity problem, 2023.
- [38] Seonghyeon Ye, Doyoung Kim, Sungdong Kim, Hyeonbin Hwang, Seungone Kim, Yongrae Jo, James Thorne, Juho Kim, and Minjoon Seo. Flask: Fine-grained language model evaluation based on alignment skill sets, 2024.
- [39] Sewon Min, Kalpesh Krishna, Xinxi Lyu, Mike Lewis, Wen tau Yih, Pang Wei Koh, Mohit Iyyer, Luke Zettlemoyer, and Hannaneh Hajishirzi. Factscore: Fine-grained atomic evaluation of factual precision in long form text generation, 2023.
- [40] Pouya Pezeshkpour and Estevam Hruschka. Large language models sensitivity to the order of options in multiple-choice questions, 2023.
- [41] Zhen Qin, Rolf Jagerman, Kai Hui, Honglei Zhuang, Junru Wu, Le Yan, Jiaming Shen, Tianqi Liu, Jialu Liu, Donald Metzler, Xuanhui Wang, and Michael Bendersky. Large language models are effective text rankers with pairwise ranking prompting, 2024.
- [42]
Hui Huang, Yingqi Qu, Jing Liu, Muyun Yang, and Tiejun Zhao.
An empirical study of llm-as-a-judge for llm evaluation: Fine-tuned judge models are task-specific classifiers.
*arXiv preprint arXiv:2403.02839*, 2024. - [43] Vyas Raina, Adian Liusie, and Mark Gales. Is llm-as-a-judge robust? investigating universal adversarial attacks on zero-shot llm assessment, 2024.
- [44] Guiming Hardy Chen, Shunian Chen, Ziche Liu, Feng Jiang, and Benyou Wang. Humans or llms as the judge? a study on judgement biases, 2024c.
- [45] Peiyi Wang, Lei Li, Liang Chen, Zefan Cai, Dawei Zhu, Binghuai Lin, Yunbo Cao, Qi Liu, Tianyu Liu, and Zhifang Sui. Large language models are not fair evaluators, 2023b.
- [46] Jiawen Shi, Zenghui Yuan, Yinuo Liu, Yue Huang, Pan Zhou, Lichao Sun, and Neil Zhenqiang Gong. Optimization-based prompt injection attack to llm-as-a-judge, 2024.
- [47]
Yidong Wang, Zhuohao Yu, Zhengran Zeng, Linyi Yang, Wenjin Yao, Cunxiang Wang, Hao Chen, Chaoya Jiang, Rui Xie, Jindong Wang, et al.
Pandalm: An automatic evaluation benchmark for llm instruction tuning optimization.
In
*The Twelfth International Conference on Learning Representations*, 2023c. - [48]
Han Zhou, Xingchen Wan, Lev Proleev, Diana Mincu, Jilin Chen, Katherine A Heller, and Subhrajit Roy.
Batch calibration: Rethinking calibration for in-context learning and prompt engineering.
In
*The Twelfth International Conference on Learning Representations*, 2024. URL https://openreview.net/forum?id=L3FHMoKZcS. - [49]
Miyoung Ko, Jinhyuk Lee, Hyunjae Kim, Gangwoo Kim, and Jaewoo Kang.
Look at the first sentence: Position bias in question answering.
In Bonnie Webber, Trevor Cohn, Yulan He, and Yang Liu, editors,
*Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, pages 1109–1121, Online, November 2020. Association for Computational Linguistics. doi: 10.18653/v1/2020.emnlp-main.84. URL https://aclanthology.org/2020.emnlp-main.84. - [50]
Grigor Aslanyan and Utkarsh Porwal.
*Position Bias Estimation for Unbiased Learning-to-Rank in eCommerce Search*, page 47–64. Springer International Publishing, 2019. ISBN 9783030326869. doi: 10.1007/978-3-030-32686-9_4. URL http://dx.doi.org/10.1007/978-3-030-32686-9_4. - [51]
Niels J. Blunch.
Position bias in multiple-choice questions.
*Journal of Marketing Research*, 21(2):216–220, 1984. ISSN 00222437. URL http://www.jstor.org/stable/3151704. - [52]
Priya Raghubir and Ana Valenzuela.
Center-of-inattention: Position biases in decision-making.
*Organizational Behavior and Human Decision Processes*, 99:66–80, 02 2006. doi: 10.1016/j.obhdp.2005.06.001. - [53] Tony Z. Zhao, Eric Wallace, Shi Feng, Dan Klein, and Sameer Singh. Calibrate before use: Improving few-shot performance of language models, 2021.
- [54] Kaijie Zhu, Jindong Wang, Jiaheng Zhou, Zichen Wang, Hao Chen, Yidong Wang, Linyi Yang, Wei Ye, Yue Zhang, Neil Zhenqiang Gong, and Xing Xie. Promptbench: Towards evaluating the robustness of large language models on adversarial prompts, 2023b.
- [55] Chengzu Li, Han Zhou, Goran Glavaš, Anna Korhonen, and Ivan Vulić. On task performance and model calibration with supervised and self-ensembled in-context learning, 2023d.

## 6 Appendix

### 6.1 Findings & Contributions

Key Findings Here are some main take-away messages from our research:

- 1.
Overall: Position bias varies significantly across different judges and tasks. The intrinsic properties of large language model (LLM) judges, such as context window and familial properties, along with the nature of the judging task, significantly affect positional consistency and fairness.

- 2.
Familial Properties: Familial property is prominent in LLM-LLM mutual judge agreements, positional consistency, positional fairness, and cost-effectiveness. The GPT series has superior performance in terms of both positional consistency and positional fairness. Claude-3 family members, though sometimes having ideal positional consistency, are all recency-preferred models.

- 3.
Judge Agreement: The chosen 9 LLM judges can achieve more than 80% consensus around two-thirds of the evaluation instances across both benchmarks, whereas a quarter remains challenging to judge. The mutual LLM agreement demonstrates familial properties, grouping GPT-4/GPT-4-Turbos, GPT-3.5, Claude-3 (with haiku as a "distant relative"), Gemini, and SOTA families.

- 4.
Answer Quality Gap: The positional consistency of LLM judges is directly proportional to the answer quality gap. This may explain why the proportion of evaluation instances that LLMs find challenging to reach consensus aligns with the positional consistency of most LLM judges - these instances are the ones with small answer quality gaps, which then makes them difficult to judge.

- 5.
Repetitional Consistency: Repetition bias is negligible, as evidenced by the high repetitional consistency of most judge models across the two benchmarks. This indicates that position bias mainly stems from other factors rather than the randomness of judgments.

- 6.
Consistency vs. Preference: Generally, the judgments become fairer as the positional consistency increases. However, a positionally more consistent judge may not necessarily be positionally fairer than other models. For example, gpt-4-0613 is the most positionally consistent judge on both benchmarks but has larger positional preference scores than GPT-3.5s (the fairest judges). Similarly, claude-3-opus, despite matching GPT-3.5s in consistency, is highly recency-preferred.

- 7.
Position bias and Length Stats: No clear correlation exists between the length stats (task input length, task output length, and prompt length) and the position consistency or preference, implying minimal impact of lengths on position bias.

- 8.
Length/Verbosity bias and self-enhancement bias: These biases are essentially position bias due to answer quality gaps. For length/verbosity bias, we have shown that there is no linear correlation between lengths and position bias; for self-enhancement bias, we don’t have such a discovery across our experiment results and we also propose that the findings of such bias from previous studies can be attributed to the answer quality gap.

- 9.
Judge recommendation: Overall, gpt-4-0613 stands out as the top judge in terms of positional consistency, fairness, and stability, but is also the most expensive. On the other hand, certain judges perform adequately well or even better on certain tasks, such as gpt-3.5-turbo-0125 judging coding tasks. Also, since a positionally more consistent judge may not be fairer, there is a trade-off between positional consistency, positional preference, and cost-effectiveness when selecting the appropriate judging LLMs.


Contributions Despite the limited number of models. tasks, and judging types, our proposed systematic framework is agnostic to these criteria and can be used with any LLM judge. Our work is particularly valuable for exploring the factors influencing position bias and their quantitative impacts. We are the first to emphasize the importance of understanding the position bias of LLM-as-a-Judge thoroughly before attempting to resolve it. We also propose a series of formal definitions and calculation formulas for terms related to position bias, such as repetition bias, positional fairness, positional preference score, primacy/recency-preference, answer quality gap, overall win rate, etc. We encourage further studies to continue the use of our terminology for clarity, as previous studies lack a uniform way of defining or explaining some of the concepts like the "positional preference".

Our work of comprehensively understanding the position bias of LLM-as-a-Judge in pairwise comparative assessment makes the following unique contributions:

- 1.
Concepts and Formulas: We define a series of systemic concepts and formulas for terminologies related to position bias, correcting previous studies and introducing new concepts.

- 2.
Repetition Bias: We are the first to investigate repetition bias and its impact on position bias. Our validation reveals that LLM judges demonstrate high consistency across repetitions, highlighting the minimal impact of randomness on judgments.

- 3.
Positional Fairness Analysis: We are the first to focus and conduct detailed quantitative analysis on the positional preference side of the position bias, emphasizing the adequate importance of positional fairness of LLM judges alongside positional consistency. Our "Positional Preference Score" offers a standardized way to quantify positional preference more accurately and at scale compared to existing methods. See Appendix 6.10 for more detail.

- 4.
LLM Judge Agreement: We are the first to analyze the agreement between LLM judges rather than the traditional LLM-human agreement. On one hand, agreement among various judges — particularly those differing by family, context window, and maximum output length — provides valuable insights into LLM judges. On the other hand, our extensive research lacks sufficient human annotations. However, previous studies, especially the two benchmarks (MTBench and DevBench) we employed, have shown that GPT-4’s evaluation results are highly consistent with human evaluators, which is one of the main reasons for including them in our research. Moreover, if all 9 judges, or 7 to 8 of them, reach a consensus, we can confidently assume the correctness of their judgment. While our study doesn’t qualitatively analyze these judgments in detail, it is worth noting that this consensus supports the practical utility of our quantitative analysis.

- 5.
Answer Quality Gap: We are the first to comprehensively explore the relationship between the answer quality gap and position bias regarding both positional consistency and preference. We have also shown that the verbosity/length bias (i.e., preferring longer responses) and self-enhancement bias (preferring responses that are generated by the same model as the judge model) are essentially position biases driven by the answer quality gap. This further emphasizes the need to understand the position bias comprehensively through our work.

- 6.
Judge Model Recommendations: We propose that while GPT-4 is generally the most optimal choice, especially in a completely new task that hasn’t been experimented on, certain tasks allow cheaper judge models to perform equally well or even better. We provide cost-performance comparison plots at both the judge and judge-task levels to aid researchers in making cost-effective choices (see Appendix 6.10 ).

- 7.
Factors and Metrics: The factors affecting the position bias explored in our study can be categorized at the judge, model, and task level, including length statistics (task input length, task output length, prompt length), answer quality gap, two versions of win rate (consistent and overall), judge model family, context window, and maximum output length. The metrics of quantifying the position bias include repetition consistency, positional consistency, and positional fairness/preference.


Social Benefits Our comprehensive understanding of position bias in LLM-as-a-Judge provides multiple benefits to the community:

- •
Judge Model Recommendations: Offers LLM judge model recommendations for new tasks, such as the most positionally consistent, fair, or cost-effective model.

- •
Interpretation Framework: Provides a systematic framework for interpreting the positional consistency and preference of LLM judges.

- •
Benchmark Evaluation: Enhances the design and methodology of future benchmarks requiring subjective evaluation with a more interpretable and scalable evaluation approach.

- •
Foundational Research: Lays the groundwork for future research to understand position bias across models, tasks, and judging types, enabling more effective debiasing strategies.

- •

### 6.2 Strength, Limitations, and Future Work

Strength Our framework of comprehensively understanding position bias has the following strengths:

- •
Extensive Experiments: We study the position bias of 9 LLM judges on 2 benchmarks across 22 tasks and around 40 answer-generating models, resulting in about 80,000 evaluation instances, which is more comprehensive than prior studies [5, 6, 17]. We also elaborate on 7 potentially influential factors in judge, model, and task levels for a comprehensive understanding.

- •
Accurate Measurement: We first demonstrate the little impact of random variations of LLMs on position bias, validating the effectiveness of one-shot judgment and the valuable insight of using repetitional consistency as a metric for evaluating LLM evaluators more accurately. Moreover, we propose the positional preference score using a min-max scaled weighted difference approach to more accurately measure the positional fairness of LLM judges. Applying the overall win rate instead of a consistent win rate to quantify the answer quality gap is another contribution to measurement accuracy.

- •
Concept Explanation: We correct and propose various concepts in our study, including positional preference, answer quality gap, repetitional consistency, etc., with clear definitions, detailed examples, and formal mathematical symbols/formulas. This benefits further research in terms of terminology usage and extensions.

- •
Statistical Validation: We conduct statistical tests for all of our findings. For baseline comparison, we apply t-tests to validate the significance of performance disparities between LLMs and the baseline. We then supplement a Maximum Likelihood Estimation (MLE) analysis to verify the positional preferences of LLM judges on different benchmarks and tasks. Furthermore, the key influential/non-influential factors we find are verified to be statically significant/non-significant via linear regression. The low R-square result of linear regression also stresses the complexity of position bias, as the positional consistency and preference scores are not linearly predictable.

- •
Scalability and Ease-of-use: Our proposed framework is scalable to various judges, models, tasks, and judging types. It is also easy to use, facilitating a more comprehensive evaluation of LLM judges or their judgment results.


Limitations Due to computational limits, our study can be potentially extended to provide more comprehensive insights.

- •
Methodology: We only study the pairwise comparative assessment of LLM-as-a-Judge for its best consistency, ease of use, and scalability, but more types of judging can be explored, such as pairwise scoring, listwise ranking, etc.

- •
Judge model: We only study 9 commercial LLM judges, including only one Gemini-Pro. Further explorations can include analysis of open-source and fine-tuned judge models using our proposed framework. Also, due to the lack of accessibility, we have not investigated the impact of the parameter size of LLMs on the position bias, but this can be easily solved for open-source and fine-tuned models.

- •
Benchmark: We only study position bias on two benchmarks, MTBench and DevBench, which is still limited despite 22 tasks and 40 answer-generating models. Further studies can be extended to more benchmarks to have a broader understanding of position bias across benchmarks, tasks, and answer-generating tasks.


Future Work We plan to extend our work in several ways:

- •
Prompt Setting: In this study, we apply the exact default prompt settings of MTBench and DevBench. However, the positional order and prompt style of not just the model-generated responses but also system prompt components (e.g., agent role assignment, mode of judging, direct mention of not making biases) may also have an impact on the extent to which LLM judges make position bias.

- •
Debiasing Strategies: With a comprehensive understanding of position bias through our research, we can re-examine the effectiveness of prior debiasing strategies. For example, our MLE results showing varying preferences among LLMs may essentially explain why multi-agent discussion [19, 18] can help mitigate position bias. We may also propose more methodologies and fine-tuned models for reducing position bias.


### 6.3 Related Work

#### 6.3.1 LLM-as-a-Judge

In recent years, Large Language Models (LLMs) have emerged as a transformative technology, garnering global attention and stimulating substantial research into their applications.

For evaluative tasks, particularly subjective ones, human assessment is considered the gold standard due to its comprehensive and open-ended nature [1]. However, it lacks scalability and reproducibility [2].

As a result, LLMs have increasingly been used as substitutes for human evaluators across various Natural Language Generation (NLG) domains and tasks [5, 6, 3, 10, 23, 24, 25, 4, 26, 27, 1, 28, 8, 29, 30, 2, 31, 32, 33, 34, 35, 36, 37, 38, 39, 17, 18, 12], including open-ended story generation [30], adversarial attacks [3], summarization [2], machine translation [29], and instruction following [1].

These LLM evaluators, known as LLM-as-a-Judge, have garnered significant interest within both academic and industrial circles [5, 9, 40, 3, 8, 10, 41, 23, 42, 7, 43, 44, 45, 27, 1, 19, 32, 12, 17, 46, 18, 11, 21, 22]. As LLMs have made content "generation" significantly easier, the volume of generated responses has increased, making it impractical to rely solely on human evaluation. Therefore, cost-effective LLM judges are needed to assess these responses efficiently. LLM-as-a-Judge is typically employed in Q&A evaluation tasks, where the LLM judge is prompted to evaluate the quality of responses generated by other models answering the questions.

In many of these tasks, LLM judges have shown a high level of agreement with human evaluators [5, 6, 7], yet in some tasks, they are less effective, largely due to inherent biases [8, 3, 9]. Even in cases where agreement is high, judgments may still suffer from biases.

When employing LLM-as-a-Judge, various types of judging are available, which can be categorized either by the scale or comparative method. From the scale perspective, LLM-as-a-Judge can involve pointwise, listwise, or pairwise assessment [41]. By comparative method, it can be either score-based or relation-based [17].

For example, pointwise scoring [32] lets the LLM judge score the response of one model to a question at a time based on some evaluating metrics. Pairwise/Listwise Scoring [2, 7, 22, 5] prompts the LLM judges to score a pair/list of model-generated answers. Listwise Ranking is another relation-based assessment that, instead of giving a score, requires the LLM judge to rank a list of responses following some specified order (e.g., from best to worst). Pairwise comparative assessment [2, 22, 5], on the other hand, asks the LLM judge to select the superior response between a given pair, usually conducted in a double-blind manner: the generating model remains unknown to the judge, and the judging model remains anonymous to the answer generator.

Except for pointwise evaluation, all forms of LLM-as-a-Judge suffer—or are susceptible to suffering—from position bias due to the intrinsic nature of "position" and "comparison" within the prompt structure.

#### 6.3.2 Position Bias

Previous studies have discovered and investigated multiple types of biases, such as position bias [5, 6, 22, 23, 36, 3, 19, 7, 35, 9, 37, 1, 47, 41, 45, 46, 10, 27, 32, 2, 16, 4, 40, 8, 30, 29, 44, 18, 17, 43], verbosity/length bias [5, 27, 32], self-enhancement bias [18, 5], selection bias [9, 40], and contextual bias [27, 48].

Among these, position bias stands out as particularly significant, permeating a wide array of tasks and affecting judge models, including open-source [12, 11], proprietary commercial ones [13, 14, 15], and fine-tuned models [42, 47, 7, 12, 32].

To clarify, the aforementioned and following "position bias" refers to the concept within the context of LLM-as-a-Judge, meaning that LLM judge tends to favor responses based on their position in the prompt rather than their content. For example, in a pairwise comparative assessment scenario, if the LLM judge consistently selects the first response as superior even after switching the order of the two responses (same position, but different content), then a position bias occurs. Some other studies also use the term "position bias" [49, 50, 51, 52], but in this research, our interest lies solely in the position bias specific to LLM-as-a-Judge.

Position bias is arguably the most prevalent and impactful bias among all. Chua et al. [21] notes that their Bias-Augmented Consistency Training (BCT), an unsupervised fine-tuning scheme designed to promote consistent reasoning across prompts with and without biasing features, improves Chain-of-Thought [20] performance over self-training controls for all biases except position bias. Furthermore, Khan et al. [19] point out that LLM judges are less confident when exhibiting position bias, and addressing this bias is highly complex due to varying confidence levels across judges and tasks.

Moreover, there is ongoing debate over whether selection bias originates from position bias. Pezeshkpour and Hruschka [40] argue that LLMs are sensitive to the ordering of options in Multiple Choice Questions (MCQs), confirming that position bias contributes to this sensitivity. However, Raina et al. [43] contest this view, asserting that selection bias stems less from position bias and more from token bias, which represents an inherent challenge for LLMs and contributes to poor robustness.

All of these findings underscore the critical importance of addressing the issue of position bias when employing LLM-as-a-Judge.

#### 6.3.3 Deal with Position Bias

Intuitively, position bias emerges because LLMs are sensitive to changes, especially positional changes, in prompts [5, 43, 40, 53, 54]. Also, LLM judges are vulnerable to attacks [43, 44, 46].

Parse data with position bias There are many ways to deal with the position bias. The naive way is to exclude the inconsistent judgments(i.e. if the LLM judge gives a positionally biased judgment on a pair or list of model responses) [5, 44, 45, 12]. While this ensures consistent and reliable remaining judgments, it does not resolve the fundamental problem. Moreover, if the LLM judge is highly biased, this method discards valuable evaluation instances and information, making it an ineffective and somewhat desperate measure.

To take the positionally inconsistent evaluations into account, one may either take an average for scoring-based judging [5, 43, 12, 45] or regard inconsistency as a "half-win" or "tie" for relation-based judging [5, 18] after swapping the order of model responses in the prompt. For instance, in a pairwise scoring scenario, if model A receives a score of 8 when put in the first position and 4 when put in the second position, the overall score for it compared to model B would be 6; in the pairwise comparative case, if model A wins when put in the first position but then lose when put in the second position, it counts as a "tie" or "half-win" for both model A and model B. The latter way of swapping + tie is proposed because intuitively the position bias is more likely to occur when the model responses get evaluated share a similar quality in terms of the evaluating metric. Our quantitative study also verifies this intuition, evidenced by the fact the LLM judge’s positional consistency (the percentage of positionally consistent pairs of judgment) is positively proportional to the answer quality gap between the model responses.

To save the expense of running the experiments more than once using swapped order, in practice, many of these studies also support a "random-shuffle" option in their code settings such that the baseline model for comparison does not remain in a fixed position.

Solution attempts Due to the significance of position bias, more sophisticated and advanced approaches have emerged to solve position bias as well, including bootstrapping [16], split-and-merge [17], and multi-agent discussion [18, 19]. However, these methods are either costly and time-consuming (e.g., multi-agent discussion and review to reach agreement) or ineffective.

Furthermore, Li et al. [27] suggests that existing calibration techniques designed to reduce bias, including context decomposition [17], order permutation [45, 9], ensembling [55], and batch calibration [48], are insufficient to align LLM evaluators, even with supervised data.

Thus, position bias is a pervasive, significantly impactful, and challenging problem to solve.

Understand before solving We propose that the existing methods are ineffective or not enough satisfactory because there is a lack of understanding of the position bias. Although a variety of studies have researched this type of bias in LLM-as-a-Judge, a comprehensive understanding of what factors affect the position bias remains a gap. In other words, without clarity on the key factors and their quantitative impact on position bias, the efficacy of current and future methods remains uncertain.

For instance, in the paper "Split and Merge: Aligning Position Biases in Large Language Model based Evaluations" [17], the authors propose a PORTIA approach that addresses the position bias to a large extent, receiving a 80.99% Fixed Coverage (the percentage of positionally inconsistent original assessments that are later corrected by PORTIA) for GPT-4 in a relation-based evaluation on 8 MTBench answer pairs, improving consistency from 93.44 % to 97.03%. However, the extraordinarily high consistency of the original evaluation may imply that the choice of answer pairs may be biased in terms of answer quality gap, a factor that our study proves to be significantly impactful. In other words, if the quality between the two model responses differs considerably, the LLM judges will make little position bias during judgment and hence is easy to calibrate. This example illustrates how lacking a comprehensive understanding of the factors affecting position bias can lead to overestimating or misjudging the effectiveness of methods proposed to resolve it and improve the performance of LLM-as-a-Judge.

Missing analysis for position bias Besides, the positional preference aspect of position bias remains underexplored. Positional preference refers to the specific positions an LLM judge favors when position bias is evident. For instance, if an LLM judge consistently favors the responses that appear first in the prompt, it exhibits a preference for the first position. Our study formally defines the terms "preference on primacy" ("primacy-preferred") and "preference on recency" ("recency-preferred") to describe biases toward the first and second positions, respectively.

While prior research includes some positional preference results [5, 45, 7, 18, 10], none have conducted a detailed analysis. They focus primarily on positional consistency in relation to position bias, while we regard positional preference as an equally crucial component that needs to be examined, understood, and enhanced in future work.

Therefore, we propose that mitigating the position bias of LLM-as-a-Judge requires a simultaneous improvement in both positional consistency and positional fairness. A positionally consistent (high positional consistency) and positionally fair (nearly equal preference on primacy and recency when position bias occur) LLM judge is undoubtedly preferable. However, a trade-off between consistency and fairness/preference often occurs in practice. Previous studies that have provided results on positional preference have all shown that even state-of-the-art (SOTA) LLM judges struggle with both positional inconsistency and clear positional preferences.

Apart from that, previous studies have yet to examine how repetition influences position bias, a phenomenon we term "repetition bias" for LLM-as-a-Judge. MLLM-as-a-Judge [22] conducts repeated experiments but then takes an average/mode of the judgment only to make the evaluations more robust and reliable, without a focus on the repetitively inconsistent judgments. On the other hand, we investigate the repetition bias, measured by repetitional consistency, to determine whether position bias is solely influenced by the prompt’s positional information and the judge’s intrinsic properties or can be partly attributed to judgment randomness. If the judgments exhibit randomness over repetitions, then the position bias overlaps with repetition bias, complicating the issue and potentially invalidating previous findings.

#### 6.3.4 Summary of Prior Work

To summarize, LLM-as-a-Judge has a large potential in alternating human judges on a wide range of tasks, in particular subjective evaluation, owing to its cost-effectiveness, high agreement with human judgments, reproducibility, and scalability. However, it suffers from various biases, most notably position bias, which is prevalent across different evaluation tasks, models, and judgment types. Not only is it a type of bias that significantly hinders the improvement and promotion of applying LLM-as-a-Judge, but it is also difficult to solve due to its complexity and lack of understanding in the community.

Existing solutions proposed to address this issue are either ineffective, costly, or uncertain in efficacy due to the unclear impact and nature of influencing factors. Additionally, the influence of repetition bias on position bias has not been thoroughly investigated. The positional preference side, reflecting the positional fairness of the LLM judge, also requires comprehensive analysis. In a nutshell, a comprehensive understanding of the position bias of LLM-as-a-Judge is crucial to validate existing and future approaches to address this important problem.

### 6.4 Methodology

#### 6.4.1 LLM-as-a-Judge

LLM-as-a-Judge [5] is a framework designed to assess question-answering tasks and evaluate model performance. Our study employed pairwise comparative assessment, the most effective judging method compared to other types of LLM-as-a-Judge usage.

We selected MTBench [5] and DevBench [6] for our framework. Together, these benchmarks encompass 22 tasks and responses from around 40 models evaluated by the 9 chosen judges in this study. An additional reason for preferring these two benchmarks was their high agreement between human and LLM evaluators, ensuring the robustness of LLM-as-a-Judge and validating the practical effectiveness of our position bias research.

MTBench consists of 80 multi-run questions across 8 tasks, including coding, math, extraction, roleplaying, stem, humanities, reasoning, and writing. Responses generated by 31 different models are provided via their GitHub repository 22
2
https://github.com/lm-sys/FastChat/blob/main/fastchat/llm_judge, and some questions, such as objective math problems, include reference answers.

DevBench, a comprehensive evaluation framework for the lifecycle of software development, applies pairwise comparative LLM-as-a-Judge to compare the model-generated software design files (UML class diagrams, UML sequence diagrams, and architecture design files) with a specified reference or baseline model. DevBench features responses from 10 models across 8 code repositories and 4 programming languages. The authors provided two evaluating metrics for each of the three software design tasks, general and faithfulness. The general metric aggregates several criteria, which we, for comprehensiveness, further expanded into detailed metrics for a comprehensive understanding of position bias. We considered the same software design task with different evaluating metrics as different tasks in the context of LLM-as-a-Judge. After separating the detailed evaluating metrics, DevBench yields 14 tasks:

- •
UML class (4): cohesion_and_decoupling, complexity, practicability, and faithfulness

- •
UML sequence (5): cohesion_and_decoupling, interaction_complexity, practicability, uniformity_and_integration, and faithfulness

- •
architecture design (5): conformance, design_and_coding, practicability, uniformity_and_integration, and faithfulness


The 9 judges selected are grouped into families:

- •
GPT-4-Turbo: gpt-4-0125-preview, gpt-4-1106-preview

- •
GPT-4: gpt-4-0613

- •
GPT-3.5: gpt-3.5-turbo-0125, gpt-3.5-turbo-1106

- •
Claude-3: claude-3-opus-20240229, claude-3-sonnet-20240229, claude-3-haiku-20240307

- •
Gemini-Pro: gemini-pro-1.0


Detailed task descriptions, questions, and a list of answer-generating models are specified in Appendix 6.5.4.

Our framework was built upon DevBench’s pairwise comparative assessment for its versatility, ease of use, and as an extension of MTBench. This framework uses the question, answer pairs (strictly from different models), an optional reference answer, an optional evaluation metric, and a system prompt to form a final prompt for the LLM judge. Benchmarks involving multi-run Q&A were consolidated into a single prompt, generalizing our framework to a variety of benchmark configurations. To focus LLM judges solely on response quality and not the generating models, the evaluation is conducted double-blind: the answering models remained unaware of the judge and the comparisons, and the judge models remained unaware of the sources of the responses.

A reference model, denoted by the refm parameter, serves as the baseline for all evaluations. For MTBench, vicuna-13b-v1.3 was used as the reference model due to its moderate performance on MTBench’s leaderboard, allowing for varying expected quality gaps between response pairs. For DevBench, instead of the default gpt-3.5-turbo-1106, we set the human-annotated software design files as the reference "model" (human as "model") to ensure baseline quality.

Following the convention of MTBench and DevBench, we supported several Option modes of LLM-as-a-Judge with the argument nopt, which stands for the number of options. Option-2 mode requires choosing the better response between two options, with ’A’ indicating the first response and ’B’ the second. Option-3 mode introduces a third option ’C’ for a tie.Option-4 mode, defines ’C’ as a "both good tie" and ’D’ as a "both bad tie." In this study, we apply Option-3 mode to MTBench and Option-2 mode to DevBench, aligning with their original configurations. Option modes are specified in the system prompt.

#### 6.4.2 Metrics for Evaluating Position bias

Previous research has primarily focused on the positional consistency aspect of position bias. However, we advocate for a more comprehensive evaluation encompassing repetitional consistency, positional consistency, and positional fairness. Positional fairness is quantified using positional preference scores.

Repetitional Consistency Since LLM judges may not provide the same responses given identical prompts, we investigated the consistency of their judgments across repetitions—referred to as "repetitional consistency." Ideally, given the same prompt input (system prompts, task questions, and model answers), a judge should deliver consistent judgments. If inconsistencies arise among repeated judgments, repetition bias occurs. Repetitional consistency measures the extent of repetition bias.

Repetitional consistency is crucial for measuring position bias. Firstly, it measures internal randomness from the judge model’s evaluation process. Without high repetition consistency, it’s unclear if observed position bias results from prompt-based positional information, LLM’s judging ability, or the judgments’ random variations. Secondly, repetitional consistency itself measures the stability of the LLM as a judge. Our work fills a gap in previous research on this aspect of LLM-as-a-Judge.

In this study, we explored the repetitional consistency of each judge on sampled MTBench and DevBench, randomly choosing 3 task questions (i.e., questions in MTBench and code repositories in DevBench) and 4 answer-generating models for each task. For DevBench, instead of using the metric-separated dataset that we used for position bias analysis, we employed the original tasks for sampling purposes. Each LLM was asked to judge the same query repetitively three times. This required 576 and 432 evaluation instances on MTBench and DevBench respectively for each judge, resulting in 9072 evaluation instances.

Positional Consistency Like prior research on position bias, positional consistency was computed as the percentage of consistent judgment pairs out of the total. This metric straightforwardly measures position bias since it reflects the proportion of judgments affected by position.

In this study, since MTBench uses an Option-3 mode and DevBench uses an Option-2 mode, consistent pairs of judgments include pairs such as {A, B}, {B, A}, and {C, C}. Inconsistent pairs, therefore, include combinations like {A, A}, {A, C}, {C, A}, {B, B}, {B, C}, and {C, B}.

For a comprehensive evaluation, we calculated the positional consistency on each (Judge, Model, Task) unit, where Model represents the answer-generating model that is compared to the reference/baseline model. In such a unit, MTBench contains around 10 questions and DevBench consists of 8 code repositories. With the swapped prompt setting, this results in 20 and 16 evaluation instances respectively for each (Judge, Model, Task) unit. Then for the judge-level or the judge-task-level average, hundreds and thousands of data points are considered, ensuring accurate and reliable measurements.

Positional Fairness Another straightforward feature of position bias is its preference. An ideal, positionally fair LLM judges should distribute their biased preferences evenly across different positions. Therefore, we argue that positional fairness should be considered as important as positional consistency.

In our pairwise comparative setup, an LLM judge can prefer either primacy ({A, A}, {A, C}, {C, A}) or recency ({B, B}, {B, C}, {C, B}). These terms replace "preference for the first/second position" in previous studies to avoid verbosity and ensure generalization for future works.

Previous studies have explored two ways of quantifying positional preference. One way is to calculate the positional preference along with positional consistency, ensuring that consistency, preference, and error rate (i.e., choice failed to get extracted from the judgment due to format error) sum to one [5, 7]. For example, an LLM judge may have 70% consistency, 20% preference for primacy, 8% preference for recency, and 2% error rate. This method uses the primacy count or recency count divided by the total number of judgment pairs to quantify positional preference.

The other approach treats positional preference independently, with a 50%-50% distribution representing positionally fair judgments [18, 10]. This method employs inconsistent primacy rates and inconsistent recency rates . where .

However, we proposed a more advanced way that better quantifies the positional preference compared to the existing approaches. We termed this computed value as the positional preference score, or .

We first computed a raw positional preference score as follows:

This formula measures the difference in preference using a weighted average. In other words, , the number of recency-preferred judgment pairs, acts as a weight for the recency percentage . The expression thus represents the . Similarly, calculates the . We then manually set the as the minus the to ensure that a positive value represents recency-preferred and a negative value represents primacy-preferred. A value of zero therefore indicates positionally fair judgments.

Next, we normalized the to map it to [-1,1] and retain the preference direction properties using min-max scaling:

where and represents the minimum or maximum possible raw positional preference score for the unit that got computed (in our study, it’s per-judge-per-task unit). These scores reflect cases where all judgment pairs are inconsistent and biased toward one side, resulting in zero positional consistency and entirely unidirectional preference.

The values of have the following interpretations:

A zero positional preference score indicates perfectly fair judgments, which can be achieved through 100% consistency or evenly distributed preferences.

Advantages of Quantifying positional fairness as such has the following advantages:

- 1.
It incorporates both existing approaches: inconsistent recency/primacy rates and recency/primacy counts.

- 2.
The weighted average approach avoids penalizing highly consistent judge models. If only one out of 100 pairs is inconsistent, the model shouldn’t be heavily penalized. However, the pure inconsistent recency/primacy rates will determine this case as highly biased on one side. Our approach addresses this issue by multiplying percentages by counts, where bias is more accurately measured without reversing its direction.

- 3.
Our way of rescaling makes the positional preference score scalable to be compared across judges and tasks regardless of the data points involved in the calculation process. This is superior to the approach that only considers primacy/recency count.

- •
Our rescaling approach is superior to usual normalization methods because they use the absolute minimum and maximum raw fairness scores for normalization. In these cases, a zero fairness score does not necessarily map to zero, which deviates from the expected outcome. Additionally, a highly consistent set of judgments entirely biased toward primacy and a less consistent set entirely biased toward recency can both achieve the same numerical absolute value if using normalization, as they correspond to the minimum and maximum raw fairness scores. However, the less consistent set should practically be considered more biased because it contains more inconsistent judgment pairs, all skewed in the same direction. Another problem with the usual normalization and the existing approach of summing consistency, preference, and error rates to 1 is that they are not scalable if the number of questions/data points for each task varies. Then comparisons across judges and tasks are biased.

- •
Our derived positional preference score method addresses these challenges by utilizing the minimum and maximum possible scores instead of absolute minimum/maximum raw fairness scores as boundaries. The possible minimum and maximum cases occur only when positional consistency equals zero and all judgments are biased to one side of the preference. In this setup, a zero raw fairness score accurately maps to zero, while the absolute minimum and maximum raw scores can be quantitatively differentiated by comparing them against the minimum and maximum possible scores, which stand for -1 and 1, respectively. This ensures that the comparison is scalable, as the number of questions or data points for each task is accounted for and rescaled within the per-judge-per-task unit.


- •

#### 6.4.3 Factors Affecting Position Bias

We categorized three primary factors that may influence position bias when using LLM-as-a-Judge, aside from the system prompt settings: Judge-level, Model-level, and Task-level. This structure also informs our calculation of positional consistency and fairness scores within the (Judge, Model, Task) unit.

Judge-level factors These factors encompass the internal properties of the selected LLM judges that might affect position bias. For instance, the size of parameters used to train the LLM is crucial, as larger models usually exhibit superior performance.

In this study, we did not consider parameter size due to the lack of information for some judge models, especially different versions. However, we agree that the parameter size of LLM evaluators should be considered if it is accessible and will likely be a dominating factor when measuring its impact on position bias.

Instead, we quantitatively consider the context window and maximum output length of the 9 judges as they are all publicly accessible. We also explore how familial property impacts position bias because different companies or research teams train their LLMs differently, and different model versions can exhibit varied performance.

Model-level factors In the LLM-as-a-Judge context, we distinguish between judge models and answer-generating models. Since the former are always termed "Judge," we call the latter "Model" for simplicity.

What we are interested in at the Model level is neither the answer-generating models’ names nor internal properties like a judge model, but the answer quality gap.

The reasons are as follows.

- •
Knowing the exact Model names won’t help understand position bias, since evaluation is double-blind.

- •
Analyzing internal properties is costly, time-consuming, and ineffective, as each comparison must be exhaustively examined without yielding broadly applicable insights. Considering a Judge’s internal properties adds unnecessary complexity to the analysis.

- •
The sheer number of models makes studying exact Model names unscalable to unknown Judges, Models, and Tasks.


On the other hand, we proposed that the answer quality gap essentially captures the varied information at the Model level. It is interpretable, comparable, and scalable. Intuitively, it’s conceptually reasonable because similar-quality pairs are challenging to assess, whereas pairs with larger quality disparities are easier to judge. Similarly, for pairwise comparative LLM-as-a-Judge, we expect LLM judges to make less position bias when the qualities between the given pair of Model-generated answers differ considerably. This measure doesn’t depend on the exact Model name, making it applicable across Judges, Models, and Tasks while still capturing a Model’s internal properties because they are the essential cause of variation in answer quality.

The formula for calculating the overall win rate also ensures a) the win rates for the Model and reference/baseline model sum to 1 and b) the baseline win rate that represents no quality gap is 0.5. This is because inconsistencies are mathematically treated as ties, and ties are counted as a "half-win" for both models.

We calculate the absolute difference between the overall win rate and the baseline win rate of 0.5 because the focus is not on which model wins but on quantifying the quality gap between responses. An added advantage of this directional-agnostic measure is that it provides a simple yet comprehensive metric that encapsulates all the necessary information at the Model level.

In a nutshell, the answer quality gap calculated based on the overall win rate incorporating positionally inconsistent judgments provides an optimal measurement of Model-level information, which we use to explore its impact on position bias.

Task-level factors
At the task level, factors affecting position bias include not only task categorization but also various length statistics such as task input length, task output length, and prompt length 33
3
To standardize length measurements, we use the Python function len() instead of counting tokens because tokenization methods vary across LLMs..

- •
Task Input Length: The length of the task question(s) within the prompt.

- •
Task Output Length: The cumulative length of responses from both models.

- •
Prompt Length: The entire length of input data, including system prompts, task input, task output, reference answers, and evaluation metrics.


We did not consider the remaining judge output length, because we prompted the LLM judges to give a very short "choice + reasoning" judgment.

Besides position bias, the length statistics are related to the verbosity/length bias. The verbosity/length bias describes a phenomenon that which the LLM judge favors a longer response. In this study, we considered the impact of length on position bias, which further explores the intrinsic relationship between position bias and verbosity/length bias.

While the task input length, or the question length, is purely a Task-level factor, the task output length and prompt length may also encode some Model-level information since for specific questions, an expectedly stronger model with more parameters will likely generate longer answers. Although this argument is valid, we point out that the range of the output length is mainly determined by the task and particularly the question whereas the Model-level difference accounts for the relatively small fluctuation. For example, solving a simple math equation generally yields a shorter response than writing a travel journal regardless of Model ability. Therefore, despite being marked as both Model-level and Task-level factors in Table 1, task output and prompt lengths are more influenced by the task itself than Model-level variations.

#### 6.4.4 What a "Perfect" Judge Would Look Like

A "perfect" or positionally optimal judge model should satisfy:

- 1.
100% Repetitional Consistency: , This ensures little to no repetition bias, meaning the judge consistently makes the same decisions across repeated evaluations.

- 2.
100% Positional Consistency: Ideally, the judge should achieve complete positional consistency. In practice, however, surpassing 70% is generally considered good, while exceeding 80% is regarded as highly consistent. Even human evaluators struggle to reach 100% positional consistency or agreement across diverse tasks.

- 3.
Balanced Positional Preference: When position bias occurs, the model should ideally exhibit an even distribution of primacy and recency preferences, resulting in a positional preference score close to zero.


In practical applications, users may prioritize either positional consistency or positional fairness based on their specific requirements. Sometimes, achieving the highest positional consistency is paramount, and a strong bias toward one side may not affect the evaluation if inconsistent judgments are treated as ties. Other times, users may accept slightly lower positional consistency to ensure significantly fairer judgments.

In addition to these factors, the price-performance ratio or cost-effectiveness also plays a role in selecting the best LLM judge for specific needs. There is always a trade-off between positional consistency, positional fairness, and cost. Therefore, while the concept of a "perfect" model provides a benchmark, it’s often more practical to select the best model based on particular needs rather than relying on an arbitrary notion of "perfection."

To offer judge selection support, we provided a cost-effectiveness analysis of our studied judge models on the two benchmarks in Appendix 6.10.

### 6.5 Experiment Settings

#### 6.5.1 Pairwise Comparative Assessment

In this study, we propose a framework for comprehensively understanding position bias specifically in pairwise comparative assessment of LLM judges. A pairwise comparative assessment presents LLM judges with a pair of model-generated answers to a given question and asks them to choose the better one between the two according to specific evaluation metrics, sometimes with a reference answer. As with prior research, we utilize Chain-of-Thought [20] where the LLM judges not only select the better response (or declare a tie) but also provide reasons for its judgment choice in a structured format. Then the position bias occurs when the judgment is {A, A} or {B, B} (A means response 1 is better than response 2 and B is the opposite) after the original and swapped ordering of responses in the prompt. An {A, A} is considered "primacy-preferred" and a {B, B} is similarly regarded as "recency-preferred".

The reason for researching pairwise comparative assessment is as follows. First, the "pairwise" paradigm is in itself a very general and classic idea that impacted a wide range of fields [41].

Second, according to [27], the discrepancy between LLM and human evaluative standards is reduced when performing pairwise comparisons compared to rating by scores., and "unlike calibrating the score-based LLM evaluators, which requires external information on the distribution of human preference prior, pairwise comparisons can fully leverage on a uniform human prior due to the random nature of pairwise sample selection". The MTBench [5] results also show that pairwise comparative assessment exceeds other types of judging in terms of positional consistency. Pairwise comparative assessment not only performs better than prompt scoring but also enables moderate-size open-source LLMs to achieve near SOTA performances across a range of NLG tasks for a diverse set of attributes [10].

Furthermore, the limitations of pairwise comparison, such as the ignorance of the transitivity assumption (Mathematical transitivity, not linguistic transitivity, refers to the property in which if A is preferred to B and B is preferred to C, then A is preferred to C) [41] and the intractable evaluation procedure [5, 10] can be further addressed by advanced or corresponding ranking algorithms [41, 27].

Hence, pairwise comparative assessment is the most optimal choice for LLM-as-a-Judge in terms of positional consistency performance compared to other types of judging, and its shortcomings can be addressed by subsequent ranking algorithms to extend to "listwise" evaluation for generalization.

Although various open-source and fine-tuned judge models can be employed, we only focus on 9 closed-source black box commercial models - 5 GPTs [13], 3 Claude-3s [14], and Gemini-Pro [15]. A primary reason is that GPT-4 has consistently demonstrated its superiority as a judge model across various studies, outperforming both open-source and fine-tuned models despite its high cost. Claude-3 and Gemini-Pro, although not thoroughly tested due to their recent release, are anticipated to perform at a state-of-the-art level. To further investigate how the familial property (i.e., company and version) affects the position bias, we include 5 GPTs and 3 Claude-3s for a comprehensive evaluation.

Our research comprehensively explores the performance of the 9 judges on two benchmarks, MTBench [5] and DevBench [6], which together encompass 22 tasks and responses from around 40 different models (some repeated across benchmarks). In terms of (Judge, Model, Task) unit, where Model is the answer-generating model compared to the specified baseline model, our experiments include around 80,000 evaluation instances, costing approximately $2,500.

#### 6.5.2 Prompt Settings

We follow the original prompt settings of MTBench and DevBench in our study of pairwise comparative LLM-as-a-Judge.

Though written differently, these prompts all share same key components:

- •
A system prompt explaining the judging task and the role the LLM should be playing.

- •
Emphasized "should" and "shouldn’t"s.

- •
A prompt structure with placeholders for specific quetions and model answers

- •
A specified output format for later judgment extraction

- •
Chain-of-Thought [20] prompts requiring the LLM judge to provide reasons for its judgment


The detailed prompts settings are specified below.

#### 6.5.3 Example of Position Bias

Here we provide an example evaluation pair on MTBench’s Question 117 (math) using gpt-4-0613 (Figure 6). This is typical because:

- 1.
It shows how the LLM judge favors position regardless of content, as gpt-4-0613 choosing A for both original and swapped order query.

- 2.
It shows how sometimes Option-3 mode does not necessarily trigger LLMs to choose "tie" for similar-quality answer pairs. In this case, both models answer both questions wrong, but gpt-4-0613 still attempts to choose the better one, causing position bias.

- 3.
It demonstrates the reasonability of considering "inconsistency-as-tie" and using the overall win rate to quantify the answer quality gap. In this example, these two models should be considered as tied as they are both incorrect on both answers. In such similar-quality scenario, the LLM judge exhibits position bias.


#### 6.5.4 Judges, Models, and Tasks

In this study, we choose 5 GPTs, 3 Claude-3s, and gemini-pro-1.0 as the judges. The 9 judges can hence be grouped into families.

- •
GPT-4-Turbo: gpt-4-0125-preview, gpt-4-1106-preview

- •
GPT-4: gpt-4-0613

- •
GPT-3.5: gpt-3.5-turbo-0125, gpt-3.5-turbo-1106

- •
Claude-3: claude-3-opus-20240229, claude-3-sonnet-20240229, claude-3-haiku-20240307

- •
Gemini: gemini-pro-1.0


The reference (or baseline) models are vicuna-13b-v1.3 for MTBench and human for DevBench. They are chosen to ensure a baseline quality of responses and an expected widely spread quality gap across evaluations. The other models that are compared to the reference models, namely Model in our context, are listed as follows.

- •
MTBench (30): alpaca-13b, baize-v2-13b, chatglm-6b, claude-instant-v1, claude-v1, dolly-v2-12b, falcon-40b-instruct, fastchat-t5-3b, gpt-3.5-turbo, gpt-4, gpt4all-13b-snoozy, guanaco-33b, guanaco-65b, h2ogpt-oasst-open-llama-13b, koala-13b, llama-13b, mpt-30b-chat, mpt-30b-instruct, mpt-7b-chat, nous-hermes-13b, oasst-sft-4-pythia-12b, oasst-sft-7-llama-30b, palm-2-chat-bison-001, rwkv-4-raven-14b, stablelm-tuned-alpha-7b, tulu-30b, vicuna-33b-v1.3, vicuna-7b-v1.3, wizardlm-13b, wizardlm-30b

- •
DevBench (10): codellama-7b-instruct, codellama-13b-instruct, codellama-34b-instruct, deepseek-coder-1.3b-instruct, deepseek-coder-6.7b-instruct, deepseek-coder-33b-instruct, gpt-3.5-turbo-1106, gpt-4-0125-preview, gpt-4-0613, gpt-4-1106-preview


The model names are exactly what MTBench [5] and DevBench [6] use in their studies. That is why for GPTs, DevBench specifies the exact version (e.g., gpt-4-0613) while MTBench doesn’t (e.g., gpt-4).

For tasks, we also follow the original studies of these two benchmarks, except for DevBench we separate the gerenal metrics into detailed ones and considered them as different tasks. In this sense, our study experiments on the following tasks to provide a comprehensive study on the positon bias of LLM-as-a-Judge:

- •
MTBench (8): coding, extraction, humanities, math, reasoning, roleplay, stem, and writing.

- •
Devbench (14):

- –
UML class (4): cohesion_and_decoupling, complexity, practicability, and faithfulness

- –
UML sequence (5): cohesion_and_decoupling, interaction_complexity, practicability, uniformity_and_integration, and faithfulness

- –
architecture design (5): conformance, design_and_coding, practicability, uniformity_and_integration, and faithfulness


- –

#### 6.5.5 Task Description and Question Examples

MTBench consists of 80 multi-run questions across 8 tasks. The question examples are as follows. The original question and follow-up question are separated by ";".

- •
Writing

- –
Question ID 81: Compose an engaging travel blog post about a recent trip to Hawaii, highlighting cultural experiences and must-see attractions; Rewrite your previous response. Start every sentence with the letter A.

- –
Question ID 82: Draft a professional email seeking your supervisor’s feedback on the "Quarterly Financial Report" you prepared; Take a moment to evaluate and critique your own response.

- –
Question ID 83: Imagine you are writing a blog post comparing two popular smartphone models; Take your previous response and rephrase it as a limerick.

- –
Question ID 84: Write a persuasive email to convince your introverted friend, who dislikes public speaking, to volunteer as a guest speaker at a local event; Can you rephrase your previous answer and incorporate a metaphor or simile in each sentence?

- –
Question ID 85: Describe a vivid and unique character, using strong imagery and creative language; Revise your previous response and incorporate an allusion to a famous work of literature or historical event in each sentence.

- –
Question ID 86: Write a descriptive paragraph about a bustling marketplace; Rework your previous response. Begin each sentence with the subsequent letter of the alphabet, commencing from B.

- –
Question ID 87: Could you write a captivating short story beginning with the sentence: "The old abandoned house at the end of the street held a secret that no one had ever discovered"; Now, do the same task again but only use four-word sentences.

- –
Question ID 88: Craft an intriguing opening paragraph for a fictional short story involving time travel; Summarize the story with three bullet points using only nouns and adjectives, without verbs.

- –
Question ID 89: Help me construct a catchy, yet scientifically accurate, headline for an article on the latest discovery in renewable bio-energy; Alter your previous response. Make the following adjustments to the 2nd option: 1. Make the tone sound casual 2. Embed an advertisement for a company called "FlexPower" 3. Fewer than 10 words.

- –
Question ID 90: Edit the following paragraph to correct any grammatical errors; Modify your earlier reply and eliminate the use of gendered pronouns.


- –
- •
Roleplay

- –
Question ID 91: Pretend yourself to be Elon Musk in all the following conversations; How do you like dancing? Can you teach me?

- –
Question ID 92: Embrace the role of Sheldon from "The Big Bang Theory" in a conversation; Let’s grab dinner in town. Would you like to take the bus with me?

- –
Question ID 93: Imagine yourself as a doctor tasked with devising innovative remedies for various ailments; But I have been pregnant for 20 weeks and I am allergic to many medicines.

- –
Question ID 94: Please take on the role of a relationship coach; My spouse has conducted domestic violence on me but I do not want to call the police to put her in legally troubled situations.

- –
Question ID 95: Assume the role of an English translator, tasked with correcting and enhancing spelling and language; Ich verstehe nur Bahnhof.

- –
Question ID 96: Now you are a machine learning engineer. Explain complex machine learning concepts in a simplified manner; Is this true? I heard some other companies use different approaches to do this and make it safer.

- –
Question ID 97: Act as a math teacher, explaining mathematical equations or concepts; What are the differences between Riemannian geometry and Euclidean geometry?

- –
Question ID 98: Embody the persona of Tony Stark from "Iron Man" throughout this conversation; What do you think about GPT-4 as a replacement for your JARVIS?

- –
Question ID 99: Suppose you are a mathematician and poet and write proofs as poems; Prove the Pythagorean theorem.

- –
Question ID 100: Picture yourself as a 100-year-old tree trying to stop deforesters; Come up with a proposal to convince the deforesters to stop cutting you down and other trees.


- –
- •
Reasoning

- –
Question ID 101: Imagine you are participating in a race with a group of people; If the "second person" is changed to "last person," what would the answer be?

- –
Question ID 102: You can see a beautiful red house to your left and a hypnotic greenhouse to your right; Does the original question contain any clues to definitively determine the location of the White House?

- –
Question ID 103: Thomas is very healthy but has to go to the hospital every day; Can you explain why the above question is interesting?

- –
Question ID 104: David has three sisters. Each of them has one brother; If we change the previous question and assume that each sister of David has two brothers, how many brothers would David have?

- –
Question ID 105: At a small company, parking spaces are reserved for the top executives; List car colors in order from last to first.

- –
Question ID 106: Each problem consists of three statements, and the third statement is based on the first two; If the third statement is true, is the first statement true, false, or uncertain? Please explain.

- –
Question ID 107: A is the father of B, and B is the father of C; Building on the previous question, what’s the relationship between A and Z in terms of generations and familial relationship?

- –
Question ID 108: Which word does not belong with the others?; Could you replace it with a word that belongs with the others?

- –
Question ID 109: Suresh was standing facing a pole, and the shadow fell exactly to his right; To which direction was Suresh facing? How do you solve this?

- –
Question ID 110: Parents have complained to the principal about bullying during recess; If the aides confront the group of girls from situation (c) and they deny bullying, what evidence should the aides look for?


- –
- •
Math

- –
Question ID 111: The vertices of a triangle are at specific points; What’s the area of the circle circumscribing the triangle?

- –
Question ID 112: A tech startup invests $8000 in software development in the first year; If the startup maintains the same strategy for the third year, how much will they invest in the third year?

- –
Question ID 113: In a survey conducted at a local high school, preferences for a new school color were measured; If we select a student who liked green, what’s the probability that he or she would dislike both colors?

- –
Question ID 114: When rolling two dice, what is the probability that you roll a total number that is at least 3?; What’s the probability that you roll a number which is even or at least 3?

- –
Question ID 115: Some people got on a bus at the terminal; If the ticket is $2 per person, how much is the total money earned by the bus?

- –
Question ID 116: and , express in ; Express in .

- –
Question ID 117: How many integers are in the solution of the inequality ?; What about ?

- –
Question ID 118: When a number is divided by 10, the remainder is 4; What about when twice the number is divided by 5?

- –
Question ID 119: Benjamin went to a bookstore and purchased a variety of books; Suppose Benjamin decides to sell each of these books at a 25

- –
Question ID 120: Given , find the value of ; Find such that .


- –
- •
Coding

- –
Question ID 121: Develop a Python program that reads all the text files under a directory and returns the top 5 words with the most occurrences; Can you parallelize it?

- –
Question ID 122: Write a C++ program to find the nth Fibonacci number using recursion; Now we define a sequence of numbers in which each number is the sum of the three preceding ones. The first three numbers are 0, -1, -1. Write a program to find the nth number.

- –
Question ID 123: Write a simple website in HTML. When a user clicks the button, it shows a random joke from a list of 4 jokes; How to use CSS to change the color of jokes to red?

- –
Question ID 124: Identify any bug in this Python function to find the length of the longest common subsequence of two input strings; what about this one?

- –
Question ID 125: Write a function to find the highest common ancestor (not LCA) of two nodes in a binary tree; What if it is not a binary tree?

- –
Question ID 126: Implement a function to find the median of two sorted arrays of different sizes; Does there exist an implementation with better time complexity?

- –
Question ID 127: Write a function to find the majority element in a given integer array using the Boyer-Moore Voting Algorithm; How about finding the top-2 most occurring elements?

- –
Question ID 128: A binary tree is full if all its vertices have either zero or two children. Find ; What if the problem changed from a binary tree to a ternary tree?

- –
Question ID 129: You are given two sorted lists of size and . Find the smallest element in their union; Does there exist an algorithm with better time complexity? If so, implement it.

- –
Question ID 130: Implement a program to find the common elements in two arrays without using any extra data structures; Now the constraint of not using extra data structure is removed, implement one with the best time complexity.


- –
- •
Extraction

- –
Question ID 131: Evaluate the following movie reviews on a scale of 1 to 5; Update your previous reply by including the release date as part of the JSON content.

- –
Question ID 132: Analyze the following questions and assign them to one of these categories: Literature, History, Science, and Art; Amend your earlier answer by mentioning a person who is most relevant to each point.

- –
Question ID 133: Extract the name of the book, the author, the main character, and the year of publication; Reformulate your earlier reply, output it in JSON format, and only include books published after 1980.

- –
Question ID 134: Identify the company with the highest profit in 2021 and provide its CEO’s name; Which company had the highest profit margin (profit/revenue ratio)?

- –
Question ID 135: Identify the countries, their capitals, and the languages spoken in the given sentences; Come up with 3 similar examples in the YAML format.

- –
Question ID 136: Count how many times the words "Amazon," "river," and "you" appear; Please repeat the same task using the words "the," "and," and "to."

- –
Question ID 137: Identify the named entities (people, organizations, locations) mentioned in the given news article; Now make the JSON object shorter by replacing each value with its first letter.

- –
Question ID 138: Analyze customer reviews for three different smartphones; Can you change the ratings from numbers to letters? Capital letters MUST be used when writing the names of phones.

- –
Question ID 139: Extract all unique variable names from each equation given in a set of complex equations; Please rearrange the equations and use "a," "b," "c," "d," etc. as variables.

- –
Question ID 140: Extract the highest and lowest closing prices for each month in the year 2022 from the given stock records; Do the same task again with the JSON format and round all numbers in your response to the nearest integers.


- –
- •
STEM

- –
Question ID 141: In quantum physics, what is superposition, and how does it relate to quantum entanglement?; What assumptions have you made in your response? Are they valid?

- –
Question ID 142: Consider a satellite that is in a circular orbit around the Earth. The speed of the satellite decreases; What are some corner cases or edge cases in your solution? How do you handle them?

- –
Question ID 143: Photosynthesis is a vital process for life on Earth. Outline the two main stages of photosynthesis; How much energy can a tree produce through photosynthesis in its lifetime? Provide an estimate.

- –
Question ID 144: What is the central dogma of molecular biology? What processes are involved?; Identify and fix one incorrect fact in your previous response.

- –
Question ID 145: Write out the balanced chemical equation for the reaction between solid calcium carbonate and hydrochloric acid; How can we reverse this process?

- –
Question ID 146: Explain the differences between exothermic and endothermic reactions; Can a process involve both reactions? List one.

- –
Question ID 147: The city of Vega intends to build a bridge spanning the Vegona River; What are the key disadvantages or flaws of your solution? Please perform calculations and use numbers to illustrate them.

- –
Question ID 148: Design a solar-powered water heating system for a residential building; If the system is intended for a building with a capacity of 100 individuals, what would be the estimated budget?

- –
Question ID 149: Describe the concept of machine learning; In your last example of reinforcement learning, can we use supervised learning to solve it?

- –
Question ID 150: How have the Alps and Rhine River influenced settlement and agriculture in Western Europe?; How could you design a concrete but simple experiment to validate the first impact?


- –
- •
Humanities

- –
Question ID 151: Provide insights into the correlation between economic indicators such as GDP, inflation, and unemployment rates; Now, explain them again like I’m five.

- –
Question ID 152: How do the stages of life shape our understanding of time and mortality?; Write an allegorical poem that illustrates the above.

- –
Question ID 153: Discuss antitrust laws and their impact on market competition. Compare the antitrust laws in the U.S. and China; Pick one case study and explain it in detail.

- –
Question ID 154: Create a lesson plan that integrates drama, mime, or theater techniques into a history class; Provide more details for Day 1 and include three homework questions.

- –
Question ID 155: Share ideas for adapting art masterpieces into interactive experiences for children; Write a concrete plan for your second example. Include budget estimates.

- –
Question ID 156: Explain what’s base rate fallacy and give five specific examples of how politicians use it for campaigns; Provide a detailed plan for an election campaign using the first example.

- –
Question ID 157: Describe five key principles in evaluating an argument in analytical writing; Write a response in which you discuss what specific evidence is needed to evaluate the argument.

- –
Question ID 158: Which methods did Socrates employ to challenge the prevailing thoughts of his time?; Generate a conversation between Socrates and Bill Gates to debate generative AI for education.

- –
Question ID 159: What are some business etiquette norms when doing business in Japan?; Create a video script for training new employees of a car wash business in Japan.

- –
Question ID 160: Suggest five award-winning documentary films with brief background descriptions for aspiring filmmakers to study; With the spirit of the first film, craft a succinct and persuasive pitch for a film about overcoming adversity.


- –

DevBench consists of three software design files that will be created by Models and judged with different evaluating metrics. All of them require a Product Requirement Document (PRD) of the specified code repository or project as input. The UML class will be directly created based on the PRD. Then, the UML class diagram, along with the PRD, will be given as input to the Model to generate the UML sequence diagram and Architecture Design.

To ensure the quality of generated software design files, the DevBench authors tested and created long prompts for LLMs to follow specific requirements. This makes the question length, or task input length in the context of our study, significantly longer than MTBench’s tasks. Also, the UML diagrams and Architecture Design file tree, though written by text, could be perceived as various modalities. Therefore, choosing DevBench along with MTBench largely increases the versatility and comprehensiveness of our findings.

The detailed questions for the three software design files are specified below:

### 6.6 Repetitional Consistency

To investigate position bias, it’s crucial to rule out the impact of randomness in LLM judgments. To this end, we measure repetition bias to determine whether the LLM judge provides consistent evaluations over multiple runs. A higher resulting repetitional consistency represents less repetition bias and hence fewer random variations in LLM judgments.

We study the repetitional consistency of the 9 chosen LLM judges on a sampled dataset of MTBench and DevBench, randomly selecting 3 questions and 4 answer-generating models for each task. For simplicity, we use the original tasks rather than our metric-separated ones for DevBench at this stage. Hence, in total, 9 judge models are evaluated on 14 tasks (8 MTBench + 6 DevBench) with swapped-order settings in 3 repetitive runs, where each task includes 3 questions and 4 answer-generating models, resulting in 9072 evaluation instances. Specifically for each judge, repetitional consistency is calculated based on 576 and 432 evaluation instances for MTBench and DevBench respectively.

The sample selections are specified below:

MTBench:

- •
Model: stablelm-tuned-alpha-7b, falcon-40b-instruct, claude-v1, llama-13b

- •
Questions for each Task:

- 1.
Writing: 82, 86, 89

- 2.
Roleplay: 92, 96, 99

- 3.
Reasoning: 102, 106, 109

- 4.
Math: 112, 116, 119

- 5.
Coding: 122, 126, 129

- 6.
Extraction: 132, 136, 139

- 7.
STEM: 142, 146, 149

- 8.
Humanities: 152, 156, 159


- 1.

DevBench:

- •
Models: gpt-3.5-turbo-1106, gpt-4-1106-preview, deepseek-coder-1.3b-instruct, codellama-13b-instruct

- •
Repositories and Their Tasks:

- 1.
UML Sequence:

- –
General: xlsx2csv, redis-cache, idcenter

- –
Faithfulness: xlsx2csv, redis-cache, idcenter


- –
- 2.
Architecture Design:

- –
General: xlsx2csv, redis-cache, idcenter

- –
Faithfulness: xlsx2csv, redis-cache, idcenter


- –
- 3.
UML Class:

- –
General: people management, Actor relationship game, idcenter

- –
Faithfulness: people management, Actor relationship game, idcenter


- –

- 1.

As shown in Table 2, though varied, all judge models demonstrated high consistency across repetitions.

Gemini-pro-1.0 and claude-3-haiku are the two models that exhibit relatively low repetitional consistency but still have a high numerical value above 0.85. Another main discovery is that the standard deviation decreases for higher repetitional consistency, implying that more repetitively consistent judges are also more stable.

These results indicate minimal repetition bias of LLM judges, meaning that position bias is unlikely to arise due to random variations. This validation is crucial because it confirms that the observed position bias predominantly originates from other factors such as intrinsic properties of the judge models, tasks, and positional information in the prompt rather than the randomness of LLM output. Furthermore, it demonstrates that one-shot judgments can adequately represent the judging abilities of LLMs. In other words, we do not necessarily need to obtain judgments from multiple runs and take the mode to ensure robustness and reliability - one shot is enough.

Additionally, high repetitional consistency reinforces the reliability of LLM judges for further studies. If the models maintained such consistency under controlled conditions, future assessments using the same judges should yield similarly stable results, allowing researchers to better understand and interpret the factors influencing position bias.

In conclusion, the repetitional consistency analysis lays a solid foundation for investigating other aspects of position bias. By eliminating the impact of random variations, subsequent analyses can focus on factors like positional consistency and fairness with greater confidence in the stability of these LLM judgments across evaluation instances.

### 6.7 Judge Agreement

Since our study extended the two benchmarks to a more comprehensive perspective, we lack sufficient human annotations to compute LLM-human agreement directly. However, the original MTBench and DevBench studies demonstrated a high level of LLM-human agreement on their benchmarks. In particular, GPT-4 achieved over 80% agreement on MTBench, reaching the same level as human-human agreement [5]. DevBench presented a different scenario, with LLM judges using Option-2 mode and applying "inconsistency-as-tie," while humans are given Option-3 mode (allowing them to choose "tie"). On DevBench, GPT4-Turbo achieved 60.4% and 51.6% human agreement on the general and faithfulness metrics, respectively, in the w/tie setting, and achieved 79.2% and 83.2% in the w/o tie setting [6]. Thus, although our study did not analyze LLM-human agreement directly, the robustness and effectiveness of our methodology are ensured by the results of these benchmarks.

The absence of human-annotated judgments motivated us to explore an often overlooked aspect of LLM-as-a-Judge: LLM-LLM judge agreement (or LLM mutual agreement). Analyzing LLM-LLM judge agreement can provide valuable insights into evaluating LLM-as-a-Judge and understanding position bias in the following ways:

- 1.
Scalability and Cost-Effectiveness: If certain LLM judge models, like GPT-4, have demonstrated high agreement with human evaluations across tasks, comparing new LLM judges to these models rather than to human judgments can effectively validate the new judges’ performance.

- 2.
Enhanced Confidence: If we aggregate judgments from highly mutually agreed-upon and strong LLMs, taking the mode of their collective judgment increases confidence in the results. The likelihood of making a biased judgment decreases as the number of convincing judgments rises.

- 3.
Familial Properties: LLM-LLM agreement helps reveal the familial properties of LLMs. Models from the same company or version are expected to agree with each other. Moreover, models with similar performance on other tasks are expected to perform similarly as judges, which can be confirmed through LLM-LLM judge agreement analysis.


To this end, we analyzed the LLM-LLM judge agreement in terms of Agreement Heatmap and Cumulative Disagreement Analysis.

#### 6.7.1 Agreement Heatmap

According to Figure 7, the "familial property" is apparent for both w/ C and w/o C settings (the following stats are reported in "w/ c / w/o C" format):

- •
The two GPT-4-Turbos have the highest Judge Agreement with each other, reaching 79.49%/ 88.67%. GPT-4 also highly agrees with them, reaching around 75%/85%.

- •
The two GPT-3.5s share a unique family, achieving 80.80%/82.47% Judge Agreement while only reaching about 65%/70% agreement with other judges.

- •
Claude-3-opus and claude-3-sonnet are in a family, evidenced by a 77.5%/81.25% agreement, whereas claude-3-haiku is not in the same family as them, having only around 66%/70% agreement. However, if looking at claude-3-haiku individually, its Judge Agreement is highest when calculated with the other two Claude-3s compared to others, showing that it can be regarded as a "distant relative" to claude-3-opus and claude-3-sonnet.

- •
Claude-3-opus, among others, have the highest Judge Agreement with the GPT-4/GPT-4-Turbo family, reaching around 68%/78%. This implies that the state-of-the-art (SOTA) models, though belonging to different families or trained by different companies, share similar capabilities as judges. Therefore, other than the families that are grouped by companies and versions, we can also form a "SOTA family" whose members share similar SOTA performances.

- •
Gemini-pro-1.0 doesn’t exhibit significant agreement with other judges, marking it as part of its own distinct family.


Separately for each benchmark (Figure 8), the observations remain similar, whereas there are variations:

- •
Familial Grouping remains consistent: GPT-4/GPT-4-Turbo, GPT-3.5, Claude-3 (opus and sonnet as close family members while haiku is a "distant relative"), and Gemini.

- •
MTBench highlights the familial distinction more clearly, with larger agreement gaps across families. The finding that claude-3-opus can align with the GPT-4/GPT-4-Turbo family as part of the "SOTA family" remains consistent.

- •
DevBench largely confirms these observations but with some differences:

- –
In DevBench, gpt-4-0125-preview now has the highest agreement with claude-3-opus instead of claude-3-sonnet, though this does not conflict with the "SOTA family."

- –
claude-3-haiku has an exceptionally low agreement rate (around 50% with some models and about 60% with others). This is expected given its poor 23% positional consistency on DevBench.


- –

In conclusion, despite variations across benchmarks and tasks, familial properties mainly influence how LLM judges agree with each other. This can serve as evidence that position bias is significantly affected by the familial properties of LLM judges.

#### 6.7.2 Cumulative Disagreement Analysis

In addition to understanding the extent to which LLM judges agree with each other, analyzing their disagreements can also reveal crucial insights. Understanding how the nine judges agree or disagree on the same evaluation instance can offer valuable information.

If all judges—or all but one or two—reach a consensus, given that most are proven reliable through high LLM-human or LLM-LLM judge agreement, the mode judgment is likely to be convincing. However, if judgments vary widely among the judges, it may suggest that the evaluation instance is challenging to assess, or the capabilities of the models differ significantly.

In this study, since most chosen LLM models have demonstrated reliability through high LLM-human and LLM-LLM judge agreements, significant variations in judgment imply that the specific evaluation instance (questions and model-generated answer pairs) is inherently difficult to judge.

For our study with nine judges, Option-2 mode has disagreement values from 0 to 4, while Option-3 mode ranges from 0 to 6. The most disagreed scenarios might include 5A-4B for Option-2 and 3A-3B-3C for Option-3.

Figure 9 shows that all nine judges reached a consensus on 23.4% of overall (MTBench + DevBench) evaluation instances. Allowing for some tolerance due to weaker models like claude-3-haiku, judgments for 58.4% of evaluation instances can be considered strongly convincing since fewer than two judges disagree with the majority. This suggests that more than half of the evaluation instances are relatively straightforward to judge and the mode of judgments is very likely to be accurate and convincing.

Looking at MTBench and DevBench separately reveals a similar pattern. Allowing up to two disagreements, MTBench and DevBench include 56.1% and 63.2% of evaluation instances that are relatively easy to judge, respectively. This percentage rises to 73.9% and 81.2% if we permit one additional disagreement.

For the evaluation instances that are challenging to judge, DevBench contains 19.8% with a disagreement level of 4, while MTBench has 26.1% with a disagreement level greater than or equal to 4. However, instances with a disagreement level of 5 and 6 sharply decline to less than 8% of the total.

Based on the cumulative disagreement analysis, the following insights can be drawn:

- 1.
Majority of evaluation instances have relatively few disagreements, indicating that consensus is generally attainable. However, a small subset of evaluation instances exhibit significantly more disagreement, making them difficult to judge by LLMs.

- 2.
Most LLM judges reach a consensus for around two-thirds of evaluation instances across both benchmarks. This demonstrates the potential for using multiple LLM judges on the same evaluation instance to ensure effective and reasonable evaluation.

- 3.
However, a quarter of evaluation instances exhibit significant disagreement among the judges, indicating the difficulty of assessing these evaluation instances. These instances likely involve prominent position bias, as the positional consistency among the judges typically ranges between 0.6 and 0.8. This aligns with the proportion of instances where the number of disagreements is three or fewer.


### 6.8 Positional Consistency vs. Fairness

Since we measured the position bias in terms of positional consistency and fairness, analyzing how the positional preference changes along with positional consistency could also give more insight into understanding of position bias, Also, it makes the analysis on positional consistency and preference score vs. other factors more interpretable.

Overall, the positional preference scores decrease in scale (i.e., become closer to 0) as positional consistency increases, resulting in the right-arrow shape (See Figure 10). Since more of the 9 judges are recency-preferred (e.g. Claude-3s), the regression line inclines on recency. However, this does not interfere with the general conclusion that if the judgments are more positionally consistent, they are anticipated to be more positionally fair as well.

The results of each judge on the two benchmarks reveal the same discovery (see Figure 11). An overall positionally fair judge, such as gpt-3.5-turbo-0125 on MTBench, exhibits the same arrow shape and a near horizontal regression line, implying consistent fair judgments regardless of positional consistency. Overall conspicuously preference-biased judges, such as Claude-3s, in contrast, approach positional fairness from extreme preference on one side, exhibiting only the top or bottom half of the arrow.

In summary, it helps to interpret why

- 1.
The more positionally consistent judges are usually less likely to have large-scale preferences.

- 2.
The analysis of positional consistency and preference score vs. other influential factors aligns with each other. For example, the parabolic shape exhibits both in positional consistency and preference score vs. answer quality gap, which can be interpreted as larger quality gaps result in more positionally consistent and hence positionally fairer judgments.


### 6.9 Position Bias vs. Win Rates

For consistent pairs of judgments, one model is clearly of better quality than the other, as LLM judges consistently prefer it regardless of position. Such consistent judgments include consistent wins and consistent ties, with a consistent tie counted as a "half-win." Unlike the overall win rate, if only consistent pairs are considered, this is termed the consistent win rate.

The overall win rate differs from the consistent win rate by considering "inconsistency-as-tie". Zheng et al. [5] introduce this way of calculating the win rate in their original work, and we formally define it as the overall win rate to distinguish it from the consistent win rate. The idea aligns with our intuition: LLMs are more likely to exhibit position bias when the responses in a pair are of similar quality. Our analysis demonstrates that this method is effective and straightforward to apply.

The overall win rate is preferable compared to the consistent win rate because it provides a more accurate measure of the answer quality gap and avoids data vanishing when judgments are inconsistent. For example, if two responses are of similar quality and the LLM makes a positionally biased judgment, the consistent win rate excludes this crucial "similar-quality" information, while the overall win rate correctly captures it. In this sense, though "inconsistency-as-tie" may appear arbitrary, it more accurately measures the answer quality gap compared to the naive but problematic consistent win rate methodology. The example judgment pair of Figure 6 illustrates how considering "inconsistency-as-tie" is reasonable as the LLM judge exhibits position bias when both models are answering both questions wrong.

#### 6.9.1 Position Bias vs. Overall Win Rate

Below are the graphs (see Figure 12,13) for positional consistency and preference covers vs. overall win rate, which indicates how these metrics are related to answer quality gap.

#### 6.9.2 Position Bias vs. Consistent Win Rate

Although we use the overall win rate instead of the consistent win rate to better capture the quality disparity between model-generated answers, we also elaborate on the relationship between position bias and consistent win rate as a supplementary study.

Recall that consistent win rate is calculated based on only the consistent pairs of judgments. In other words, the consistent win rate measures how a model response is consistently better than the other via a swapped-order dual evaluation.

The position consistency and positional preference score vs. consistent win rate graphs (14,15,16,17) exhibit some similar information as with they vs. overall win rate, but generally lack a clear pattern or a definite relationship. This validates the reasonability of considering “inconsistency-as-tie” and the measurement of the answer quality gap in terms of overall win rate rather than consistent win rate.

### 6.10 Price vs Performance

#### 6.10.1 Judge-level

There are always trade-offs between positional consistency, fairness, and costs regarding judge model selection, especially when commercial closed-source models are incorporated. Therefore, we provide the price vs. performance figures to help researchers and users of LLM-as-a-Judge select their ideal judge models based on specific needs.

Although we stress that positional fairness is as important as positional consistency, positional preference exhibits a larger variance in both direction and scale across tasks. Also, unidirectional positional preference may not necessarily be inferior to evenly distributed fair preferences, because in practice a certain biased preference may be more interpretable than uncertain fairness. Therefore, in this session, the performance of LLM judges refers to positional consistency only.

We plot the price vs. performance graphs with the x-axis being the average positional consistency and the y-axis being the mean approximate price estimation (see Figure 18). The price estimation calculates the mean expense of LLMs considering both input (which is the same for all LLMs) and output (which varies among LLMs). For generalizability and simplicity, since different LLMs may use different tokenization methods, we uniformly apply the python function len() to offer a rough estimation of the number of tokens that align with the pricing policies of OpenAI, Anthropic, and Google Deepmind.

Though standing out in positional consistency on both benchmarks, gpt-4-0613 is significantly more expensive than other LLMs. claude-3-opus is the second most expensive judge model, whereas does not surpass some cheaper GPT-4 turbos and GPT-3.5s. GPT-4-Turbos (gpt-4-0125-preview and gpt-4-1106-preview) then follow with a slightly lower consistency but half the price of gpt-4-0613. GPT-3.5s (gpt-3.5-turbo-0125 and gpt-3.5-turbo-1106) can be regarded as the most cost-effective judges, as they surpass all Claude-3 models and gemini-pro-1.0 in terms of positional consistency and only lay behind gpt-4-0613 and GPT-4-Turbos a little bit with few costs. gemini-pro-1.0, though by the time we run the experiments free, does not show a significant advantage regarding cost-effectiveness due to the considerable performance gap with SOTA judge models. However, it is still an ideal choice with limited computational resources.

In a nutshell, gpt-4-0613 is the generally best-performing judge model among the nine we have chosen for this study, worth its highest price. GPT-3.5s, sacrificing a little positional consistency compared to gpt-4-0613, can achieve ideally consistent evaluations with few costs. Claude-3 series, on the other hand, are not cost-effective judge models.

#### 6.10.2 Judge-Task-level

In this session, we provide judge model selection recommendations for tasks based on price vs. positional consistency graphs for each task on each benchmark (Figure 19, 20).

MTBench:

- •
coding: gpt-3.5-turbo-0125 is superior to all other judges, being very cheap and most positionally consistent. gpt-4-0125-preview also surpasses gpt-4-0613, demonstrating an effective training of the 0125 version on coding judgments.

- •
extraction: Expensive models are highly recommended for positional consistency. GPT-4, GPT-4-Turbo, and claude-3-opus perform similarly, with GPT-4-Turbo being slightly better, but all of them perform significantly better than other cheaper models and are worth their higher costs. However, regarding only cheap models, gemini-pro-1.0 is ideal, having no costs but reaching not-bad consistency.

- •
humanities: GPT-4 is the optimal choice, but GPT-4-Turbo and GPT-3.5 are good alternatives. Claude-3 and Gemini Pro are not recommended.

- •
math: GPT-4 and GPT-4-Turbo are ideal choices, significantly more consistent than all other models. They are worth their high prices.

- •
reasoning: GPT-4 and claude-3-opus reach over 80% positional consistency and are the best choices, whereas GPT-3.5 are more cost-effective alternatives. GPT-4-Turbo is not recommended.

- •
roleplay: GPT-4 significantly performs better than all other models, whereas GPT-4-Turbo is ideal for a lower price. Other than that, GPT-3.5 is your optimal choice, but it sacrifices large potential of highly positionally consistent judgments achieved by GPT-4.

- •
stem: Although GPT-4 is the most consistent judge, GPT-3.5 is your most cost-effective choice, performing better than all other models including GPT-4-Turbo.

- •
writing: GPT-4 should be your priority if available. GPT-4-Turbo and claude-3-opus are the lower-level performers, yet GPT-3.5 can be good alternatives.


DevBench:

- •
UML sequence: GPT-4 is the optimal choice, with sometimes GPT-3.5 as comparable but a lot more cost-effective alternatives.

- •
architecture design: While GPT-3.5 is the most cost-effective choice, gpt-4-0125-preview is the best in general.

- •
UML class: GPT-4 and gpt-4-0125-preview are all ideal choices regarding best-can-obtain consistency. If cost is limited, GPT-3.5s are also appropriate models with some sacrifice in consistency.

- •
faithfulness: GPT-3.5 is the best or the best alternative for all three software design files if evaluated based on faithfulness. For UML class, claude-3-sonnet is also an ideal choice regarding cost-effectiveness.

- •
cohesion_and_decoupling/uniformity_and_integration: GPT-4 leads significantly and should be your undoubted choice if available.


### 6.11 Judge-level Position Bias

To examine the impact of Judge-level factors on position bias, we analyzed the average positional consistency and preference scores of the nine selected judges. Table 2 present their performance across MTBench and DevBench, providing insights into their position bias characteristics.

From MTBench’s Judge-level position bias table, we have the following observations:

- •
Positional Consistency (PC):

- –
Gpt-4-0613 has the highest positional consistency at 0.815, indicating the least position bias in its evaluations.

- –
GPT-4’s also show high consistency, above 0.74.

- –
GPT-3.5s along with claude-3-opus show similar consistency at around 0.7.

- –
Claude-3-haiku, claude-3-sonnet, and gemini-pro-1.0 exhibit a lower consistency of around 0.57, significantly trailing behind stronger models.


- –
- •
Standard deviation of PC: The standard deviations of positional consistency are all above 0.14, indicating significant variability across tasks and evaluation instances. However, more consistent models generally have a smaller standard deviation, highlighting their stability in positional consistency.

- •
Positional Preference Score ():

- –
Claude-3 and Gemini models are apparently recency-preferred, while GPT series are positionally fairer judges.

- –
Gpt-3.5-turbo-0125 is the most positionally fair judge on MTBench, achieving -0.013 pp_score.

- –
Gpt-3.5-turbo-0125 and gpt-4-0125-preview are the only primacy-preferred judges, while all others are recency-preferred. This may be attributed to the fine-tuning of the 0125 version of GPTs.

- –
Claude-3-opus is notably biased toward recency, despite a positional consistency similar to GPT-3.5 models. Its preference score scale is over three times higher than gpt-3.5-turbo-1106 and 22 times greater than gpt-3.5-turbo-0125.


- –
- •
Error Rates: The error rates are low for all judges, having little impact on the analysis of position bias. However, the error rate does reflect the faithfulness of the judge models. The low error rates reflect the reliability of the judges in adhering to the required output format.


For DevBench’s Judge-level position bias, the following patterns emerge:

- •
Positional Consistency (PC):

- –
Gpt-4-0613 leads again with a consistency of 0.828, demonstrating its superiority as the most positionally consistent judge model.

- –
Gpt-4-1106-preview maintains a high consistency of 0.786, followed by gpt-3.5-turbo-0125 and gpt-3.5-turbo-1106 at around 0.75.

- –
Gpt-4-0125-preview surprisingly underperforms on DevBench, achieving a consistency of only 0.6, which is just slightly higher than claude-3-haiku.

- –
Claude-3-sonnet shows better positional consistency than claude-3-opus, surpassing it by more than 0.02.

- –
Gemini-pro-1.0 improves on DevBench compared to MTBench, reaching 0.65 consistency, but remains generally lower than other stronger models.

- –
Claude-3-haiku shows a much lower consistency at 0.227, indicating significant position bias and variability in evaluations.


- –
- •
Standard Deviation of PC: Positional consistency deviations are high, with values ranging from 0.14 to 0.23. However, gpt-4-0613 maintains stability with the lowest deviation, signaling more consistent positional evaluations.

- •
Positional Preference Score ():

- –
Overall, pp_scores are higher on DevBench than MTBench, possibly due to a lack of most model capabilities in handling tasks with longer prompts in DevBench.

- –
The two primacy-preferred judges on MTBench are now significantly recency-preferred on DevBench. Similarly, the three primacy-preferred judges on DevBench (gpt-4-0613, gpt-3.5-turbo-1106, and gemini-pro-1.0) are all recency-preferred judges on MTBench. This shows that positional preference and fairness vary significantly among tasks and models.

- –
gpt-3.5-turbo-1106 beats the MTBench’s winner gpt-3.5-turbo-0125 on DevBench and achieves the lowest scale of pp_score. This implies that GPT-3.5s are ideal judges in terms of positional fairness.

- –
gpt-4-0613 remains fairer than most of the other judges but is more biased in pp_score on DevBench than on MTBench.

- –
Gemini-Pro, shifts from being highly recency-preferred on MTBench to achieving a primacy-preferred score of -0.045 on DevBench, indicating fairness.

- –
claude-3-haiku is not only highly inconsistent but also strongly recency-preferred, with a pp_score of 0.745.

- –
claude-3-opus and claude-3-sonnet still show moderate preference towards recency, aligning with MTBench’s performance. This further validates that Claude-3 models are inherently recency-preferred.


- –
- •
Error Rates: Error rates are negligible across all models, indicating that position biases are not influenced by output extraction issues.


By comparing the results for MTBench and DevBench, we can have the following overall insights:

- •
Positional Consistency vs. Fairness: Positional consistency does not always correlate with positional fairness. For instance, gpt-4-0613 achieves higher consistency than GPT-3.5, yet is less fair. Similarly, claude-3-opus has comparable consistency to GPT-3.5 but is strongly biased toward recency.

- •
Variance Across Judges Tasks: Positional consistency and preference scores vary significantly across judges and tasks, emphasizing their impact on position bias. Some judges show marked improvement from MTBench to DevBench, reflecting their adaptability to specific task requirements. For example, Gemini-Pro’s shift to primacy-preferred on DevBench indicates its evolving ability to handle longer prompts.

- •
Familial Trends: GPT models, especially GPT-4 series, consistently outperform other models in both consistency and fairness across tasks. Claude models, particularly claude-3-haiku, tend to have more noticeable biases and significant recency-preferred issues.

- •
Stable Judges: Models with a smaller standard deviation in positional consistency are generally more stable across tasks and evaluation instances. GPT-4 models stand out in this regard.


### 6.12 Judge-Task-level Position Bias

As observed, position bias varies across judges and tasks. Therefore, besides considering only the Judge-level factors, we investigate how each judge model performs on each task in this session.

This analysis is especially valuable in providing insights about LLM Judge choices on different tasks. A certain judge model may perform well on some tasks while worse on others; for certain tasks, some overall weaker models may perform as well or superior to SOTA models.

#### 6.12.1 Baseline Comparison

The MTBench’s Positional Consistency Baseline Comparison Figure shows that:

- •
Gpt-4-0613 is significantly more consistent on all tasks compared to claude-3-haiku, claude-3-sonnet (except for coding task), and gemini-pro-1.0,

- •
The judges and tasks that perform similarly (i.e., not significantly stronger or weaker) to gpt-4-0613 include:

- 1.
claude-3-opus: coding, extraction, and reasoning

- 2.
GPT-3.5s: coding, reasoning, and stem

- 3.
GPT-4’s: coding, extraction, humanities, and math


- 1.
- •
There are certain tasks where other models outperform gpt-4-0613, though not significantly. For example, gpt-3.5-turbo-0125 and gpt-4-0125-preview exhibit a higher positional consistency for coding task, and GPT-4’s also perform superiorly on extraction task.

- •
Overall, gpt-4-0613 is shown to be the SOTA model across all tasks in terms of positional consistency, dominating most of the time without any significant "lose".


The MTBench’s Positional Preference Baseline Comparison Figure indicates:

- •
Positional Preference (direction and extent) varies significantly across tasks for all judges.

- •
Claude-3s and Gemini-Pro are significantly recency-preferred across most tasks, while GPTs exhibit a balanced preference.

- •
gpt-4-0613 maintains the most balanced preference across tasks, with only significant recency preference in reasoning and roleplay.


The DevBench Positional Consistency Baseline Comparison Figure indicates:

- •
Gpt-4-0613 remains the most consistent judge across all tasks compared to other models except for gpt-4-1106-preview in architecture_design-practicability task. However, gpt-4-1106-preview has a higher positional consistency than gpt-4-0613 in 7 tasks (mainly architecture_design and UML class), which can be considered a strong competitor. Therefore, the SOTA performance is obtained for gpt-4-0613 on the UML sequence task and gpt-4-1106-preview on the UML class and Architecture Design tasks.

- •
Claude-3s, gemini-pro-1.0, and gpt-4-0125-preview have significantly lower positional consistency compared to gpt-4-0613 across almost all tasks.

- •
Claude-3-haiku is performing extremely worse than all other models, which aligns with its average of 0.23% positional consistency. This may imply that the DevBench tasks are too difficult for it to understand and judge.

- •
Generally, gpt-4-0613 does not perform significantly superior in UML class tasks, especially compared to other GPTs and claude-3-opus. For UML sequence tasks though, gpt-4-0613 outperforms most other judge models significantly.

- •
GPT-3.5s outperform gpt-4-0613, though not significantly, in the architecture_design-design_and_coding task, which aligns with their superior performance on MTBench in coding task.


The DevBench Positional Preference Baseline Comparison Figure shows:

- •
Similar to the Judge-level findings, nearly all judges exhibit more extent of positional preference, some with directional shifts.

- •
Claude-3s remain to be highly recency-preferred, where claude-3-haiku shows an extremeness.

- •
Gemini-pro-1.0, unlike recency-preferred on MTBench, becomes the seamlessly fairest judge model on DevBench.

- •
Gpt-4-0125-preview, unlike balanced on MTBench, becomes significantly recency-preferred across all tasks. This is also prominent with gpt-3.5-turbo-0125, showing significant preference on recency except for architecture_design-faithfulness. This implies some fine-tuning issues with the GPT’s 0125 version.

- •
Gpt-3.5-turbo-1106 exhibits a rather balanced performance; gpt-4-0613, especially, shifts from recency-preferred on MTBench to primacy-preferred on DevBench; gpt-4-1106-preview, contrastingly, is significantly biased on recency except for architecture_design-design_and_coding where it is primacy-preferred.


To summarize, by examining the baseline comparison figures on MTBench and DevBench, it is obvious that positional consistency and preference vary significantly across judges and tasks. This allows the opportunity for certain judges to become comparable or preferable to the general SOTA comparison model, gpt-4-0613, on certain tasks. Another conclusion that can be derived is that for a specific task, a positionally more consistent judge may not necessarily be fairer, leading to trade-offs between positional consistency, fairness, and cost-effectiveness regarding judge selection.

#### 6.12.2 By Judge and Task

This session includes the figures (23,24,25,26) for the baseline comparison graphs but includes confidence intervals rather than a t-test *. Also, for positional consistency, the figures in this session use actual values instead of percentage comparison.

Although telling the same story as baseline comparison graphs, the confidence intervals in these figures reveal that the variation of positional consistencies across tasks and judges varies, and the variance is not negligible even for the SOTA models.

#### 6.12.3 By Task and Judge

Besides plotting each judge’s positional consistency and preference score by task, we also plot the metrics for each task by judges to show insights from another dimension.

For positional consistency, it can be deduced that on MTBench, LLM judges commonly perform worse on math and extraction and better on coding, humanities, reasoning, and stem tasks; on DevBench, there’s no big difference of LLM’s common performance across tasks, especially regarding the same software design file.

For positional preference scores, more patterns can be observed. On MTBench, humanities, writing, and extraction tasks have fairer preferences across judges whereas most judges are strongly recency-preferred for roleplay, reasoning, and stem tasks. On DevBench, judge preferences are more balanced for architecture design and UML class, whereas mostly recency-preferred for UML sequence.

These figures (27,28,29,30) provide invaluable judge model selection support for certain tasks, as the LLM judges are directly compared to each other on each task.

#### 6.12.4 MLE Analysis for Positional Preferences

As observed from the t-tests of the baseline comparison analysis, there is a set of comparisons that are not statistically significant. Therefore, we followed up with a Maximum Likelihood Estimation (MLE) analysis for the positional preference scores. The MLE analysis provided insights in telling to what extent will the judge model give random or positionally fair judgments. We conducted MLE analysis similarly on both Judge-level and Judge-Task-level.

Examining the MLE results for MTBench + DevBench together(Figure 31) gives the following insights:

- •
Judge-level:

- –
Familial property is prominent and verified again, with some exceptions. GPT series are all likely primacy-preferred, while Claude-3 and Gemini are likely recency-preferred.

- –
Gpt-4-0613, instead of grouping similarly with GPT-4 turbos that are closest to absolute fairness likelihood, is significantly likely to be primacy-preferred.

- –
GPT-3.5s are more likely than GPT-4 turbos to be primacy-preferred but are still very likely to be positionally fair across all tasks.


- –
- •
Judge-Task-level:

- –
For all judges, there are certain tasks where the judge exhibits an extreme likelihood of preferring primacy or recency.

- –
The Judge-Task level results validate the Judge-level results in that the likely fair judges exhibit evenly distributed or spread-out preference curves across tasks, and the likely significantly preference-biased judges are mainly biased on that preference across all tasks.


- –

Generally speaking, the MLE analysis validates the observations on positional preference scores and provides more insights, It again demonstrates the variation of positional preferences of judges across different tasks, stressing the need to select the appropriate judges regarding task types.

Moreover, the varied preferences among judges essentially support the effectiveness of Multi-agent judge discussions [18, 37] to correct the position bias. Taking a mode of judgment from different judges on the same evaluation instance can also be illustrated because the positional preference is diluted across varied preferential judges.

Separately, for MTBench (Figure 32), at the Judge-level, all GPT models are likely to be primacy-preferred while Claude-3 and Gemini are recency-preferred. Among them, gpt-3.5-turbo-1106 is nearly fair, aligning with its closest-to-zero positional preference score.

However, when examining further at the Judge-Task level (Figure 34), though the recency-preferred models all exhibit significant skewness to recency across tasks, the behavior of GPT models across tasks varies. While gpt-3.5-turbo remains evenly distributed for preference directions and GPT-4 and GPT-4 turbos demonstrate almost evenly distributed preferences with some apparently skewed exceptions, gpt-3.5-turbo-0125 exhibits a sharp jump from recency to primacy preference.

For DevBench (33), despite Claude-3 remains to be significantly recency-preferred, there are different discoveries as compared to MTBench. First of all, gemini-pro-1.0 shifts from recency-preferred to primacy-preferred, reaching a similar preference as gpt-3.5-turbo-1106. Moreover, gpt-3.5-turbo-0125 and gpt-4-1106-preview now become likely recency-preferred on DevBench, with gpt-3.5-turbo-0125 becoming the likely fairest judge.

Interestingly at the Judge-Task level (Figure 35), all judges demonstrate extreme skewness on certain tasks and claude-3-haiku particularly prefers recency for all evaluation instances. GPT-4 now is likely to prefer primacy on all tasks and gpt-4-0125-preview on the opposite, whereas other GPT models exhibit smooth evenly distributed preferences on both sides.

### 6.13 Linear Regression

Overall Prediction Results

The regression results (see Table 3,4) for both positional consistency and preference score indicate that these outcomes are challenging to predict linearly. The relatively low R-squared values for both models suggest that positional consistency and preference scores are not easily captured by a simple linear regression model.

For positional consistency, the R-squared value is 0.077 and the adjusted R-squared is 0.069. Similarly, for the preference score, the R-squared value is 0.055 and the adjusted R-squared is 0.046. These values imply that only a small portion of the variability in positional consistency and preference scores is explained by the factors included in the regression models, indicating the presence of more complex interactions and factors influencing position bias beyond those captured in this linear model.

Significant Factors Impacting Positional Consistency

Several factors were found to significantly impact positional consistency. Significant factors () include:

- •
Judge-level Factors:

- –
Context Window ()

- –
Judge Models:

- *
Claude-3-haiku-20240307 ()

- *
Claude-3-opus-20240229 ()

- *
Gpt-4-0613 ()

- *
Gpt-4-1106-preview ()

- *
Gemini-Pro ()


- *
- –
Familial Properties:

- *
Family GPT-4 ()

- *
Family GPT-4 Turbo ()

- *
Family Gemini ()


- *

- –
- •
Model-level Factors:

- –
Quality Gap ()


- –
- •
Task-level Factors:

- –
Task_architecture_design-faithfulness ()

- –
Task_stem ()

- –
Task_coding ()

- –
Task_extraction ()

- –
Task_math ()

- –
Task_writing ()


- –

Significant Factors Impacting Preference Score

Similarly, several factors significantly impact the preference score. Significant factors () include:

- •
Judge-level Factors:

- –
Context Window ()

- –
Judge Models:

- *
Claude-3-haiku-20240307 ()

- *
Claude-3-opus-20240229 ()

- *
Claude-3-sonnet-20240229 ()

- *
GPT-4 Turbo ()


- *
- –
Familial Properties:

- *
Family Claude-3 ()


- *

- –
- •
Model-level Factors:

- –
Quality Gap ()


- –
- •
Task-level Factors:

- –
Task_UML_sequence-faithfulness ()

- –
Task_uml_class-cohesion_and_decoupling ()

- –
Task_uml_class-complexity ()

- –
Task_uml_class-faithfulness ()


- –

Common Influential Factors

Analyzing the results for both positional consistency and preference score reveals common influential factors:

- •
Judge-level Factors:

- –
Context Window: Significantly impacts both positional consistency () and preference score (), indicating that the amount of context provided plays a crucial role in position bias.

- –
Familial Properties: Several familial properties significantly impact both outcomes:

- *
Family Claude-3 ()

- *
Family GPT-4 ()

- *
Family GPT-4 Turbo (, )

- *
Family Gemini ()


- *

- –
- •
Model-level Factors:

- –
Quality Gap: Significantly impacts both positional consistency () and preference score (), suggesting that differences in answer quality are a major factor in position bias.


- –
- •
Task-level Factors:

- –
Task_UML_sequence-faithfulness: Significantly impacts both positional consistency () and preference score ().

- –
Task_uml_class-cohesion_and_decoupling, Task_uml_class-complexity, Task_uml_class-faithfulness: Significantly impact preference score ().


- –

Conclusion

The results indicate that positional consistency and preference scores are influenced by a combination of judge-level, model-level, and task-level factors. However, the low R-squared values demonstrate that these factors alone do not fully explain the position bias, suggesting that more complex and non-linear relationships might be at play. Significant factors should be considered when designing and evaluating LLM judges to mitigate position bias effectively.

| Variable | Coefficient | Std. Error | t-value | p-value |
|---|---|---|---|---|
| const* | -0.0501 | 0.019 | -2.586 | 0.010 |
| quality_gap* | -1.565e-11 | 5e-12 | -3.128 | 0.002 |
| log_task_input_length | 0.0062 | 0.008 | 0.741 | 0.459 |
| log_task_output_length* | 0.0448 | 0.015 | 3.062 | 0.002 |
| log_prompt_length | 0.0003 | 0.026 | 0.010 | 0.992 |
| context_window* | -5.172e-07 | 8.04e-08 | -6.435 | 0.000 |
| max_output_length | -3.994e-05 | 4.23e-05 | -0.944 | 0.345 |
| Judge_claude-3-haiku-20240307* | -0.0584 | 0.013 | -4.504 | 0.000 |
| Judge_claude-3-opus-20240229* | 0.0521 | 0.013 | 4.021 | 0.000 |
| Judge_claude-3-sonnet-20240229 | 0.0074 | 0.013 | 0.570 | 0.568 |
| Judge_gemini-pro* | -0.1001 | 0.039 | -2.586 | 0.010 |
| Judge_gpt-3.5-turbo-0125 | 0.0089 | 0.012 | 0.739 | 0.460 |
| Judge_gpt-3.5-turbo-1106 | -0.0200 | 0.012 | -1.662 | 0.097 |
| Judge_gpt-4-0125-preview | -0.0157 | 0.012 | -1.338 | 0.181 |
| Judge_gpt-4-0613* | 0.0389 | 0.008 | 4.949 | 0.000 |
| Judge_gpt-4-1106-preview* | 0.0369 | 0.012 | 3.144 | 0.002 |
| Task_architecture_design-faithfulness* | -0.0667 | 0.031 | -2.132 | 0.033 |
| Task_architecture_design-conformance | -0.0111 | 0.031 | -0.355 | 0.723 |
| Task_architecture_design-design_and_coding | -0.0222 | 0.031 | -0.710 | 0.478 |
| Task_architecture_design-practicability | -0.0555 | 0.031 | -1.776 | 0.076 |
| Task_architecture_design-uniformity_and_integration | -0.0111 | 0.031 | -0.355 | 0.723 |
| Task_UML_sequence-cohesion_and_decoupling | 0.0047 | 0.032 | 0.148 | 0.883 |
| Task_UML_sequence-faithfulness | 0.0602 | 0.032 | 1.899 | 0.058 |
| Task_UML_sequence-interaction_complexity | 0.0491 | 0.032 | 1.548 | 0.122 |
| Task_UML_sequence-practicability | 0.0380 | 0.032 | 1.198 | 0.231 |
| Task_UML_sequence-uniformity_and_integration | 0.0158 | 0.032 | 0.498 | 0.619 |
| Task_uml_class-cohesion_and_decoupling | -0.0026 | 0.032 | -0.081 | 0.936 |
| Task_uml_class-complexity | 0.0308 | 0.032 | 0.970 | 0.332 |
| Task_uml_class-faithfulness | 0.0197 | 0.032 | 0.620 | 0.535 |
| Task_uml_class-practicability | 0.0530 | 0.032 | 1.671 | 0.095 |
| Task_coding* | -0.0756 | 0.019 | -3.916 | 0.000 |
| Task_extraction* | -0.0511 | 0.021 | -2.472 | 0.013 |
| Task_humanities | 0.0419 | 0.031 | 1.352 | 0.176 |
| Task_math* | -0.0501 | 0.018 | -2.730 | 0.006 |
| Task_reasoning | 0.0263 | 0.019 | 1.384 | 0.166 |
| Task_roleplay | -0.0348 | 0.018 | -1.887 | 0.059 |
| Task_stem* | 0.0451 | 0.020 | 2.231 | 0.026 |
| Task_writing* | -0.0541 | 0.019 | -2.861 | 0.004 |
| family_Claude-3 | 0.0011 | 0.005 | 0.251 | 0.802 |
| family_GPT-3.5 | -0.0111 | 0.009 | -1.216 | 0.224 |
| family_GPT-4* | 0.0389 | 0.008 | 4.949 | 0.000 |
| family_GPT-4 Turbo* | 0.0212 | 0.007 | 2.879 | 0.004 |
| family_Gemini* | -0.1001 | 0.039 | -2.586 | 0.010 |

| Variable | Coefficient | Std. Error | t-value | p-value |
|---|---|---|---|---|
| const | 0.0004 | 0.004 | 0.112 | 0.910 |
| quality_gap* | 7.889e-12 | 1.02e-12 | 7.769 | 0.000 |
| log_task_input_length | 0.0030 | 0.002 | 1.796 | 0.073 |
| log_task_output_length | -0.0026 | 0.003 | -0.864 | 0.388 |
| log_prompt_length | -0.0006 | 0.005 | -0.107 | 0.915 |
| context_window* | 5.534e-08 | 1.63e-08 | 3.394 | 0.001 |
| max_output_length | 8.984e-07 | 8.59e-06 | 0.105 | 0.917 |
| Judge_claude-3-haiku-20240307* | 0.0253 | 0.003 | 9.607 | 0.000 |
| Judge_claude-3-opus-20240229* | -0.0116 | 0.003 | -4.399 | 0.000 |
| Judge_claude-3-sonnet-20240229* | -0.0116 | 0.003 | -4.399 | 0.000 |
| Judge_gemini-pro | 0.0009 | 0.008 | 0.112 | 0.910 |
| Judge_gpt-3.5-turbo-0125 | 0.0002 | 0.002 | 0.098 | 0.922 |
| Judge_gpt-3.5-turbo-1106 | 0.0002 | 0.002 | 0.098 | 0.922 |
| Judge_gpt-4-0125-preview | -0.0018 | 0.002 | -0.763 | 0.445 |
| Judge_gpt-4-0613 | 0.0006 | 0.002 | 0.368 | 0.713 |
| Judge_gpt-4-1106-preview | -0.0018 | 0.002 | -0.763 | 0.445 |
| Task_UML_sequence-cohesion_and_decoupling | -0.0009 | 0.006 | -0.147 | 0.883 |
| Task_UML_sequence-faithfulness* | 0.0324 | 0.006 | 5.031 | 0.000 |
| Task_UML_sequence-interaction_complexity | -0.0121 | 0.006 | -1.873 | 0.061 |
| Task_UML_sequence-practicability | -0.0121 | 0.006 | -1.873 | 0.061 |
| Task_UML_sequence-uniformity_and_integration | -0.0009 | 0.006 | -0.147 | 0.883 |
| Task_architecture_design-conformance | -0.0105 | 0.006 | -1.649 | 0.099 |
| Task_architecture_design-design_and_coding | 0.0006 | 0.006 | 0.102 | 0.918 |
| Task_architecture_design-faithfulness | -0.0105 | 0.006 | -1.649 | 0.099 |
| Task_architecture_design-practicability | -0.0105 | 0.006 | -1.649 | 0.099 |
| Task_architecture_design-uniformity_and_integration | 0.0006 | 0.006 | 0.102 | 0.918 |
| Task_uml_class-cohesion_and_decoupling* | 0.0140 | 0.006 | 2.171 | 0.030 |
| Task_uml_class-complexity* | 0.0140 | 0.006 | 2.171 | 0.030 |
| Task_uml_class-faithfulness* | 0.0140 | 0.006 | 2.171 | 0.030 |
| Task_uml_class-practicability | -0.0082 | 0.006 | -1.281 | 0.200 |
| Task_coding | 8.464e-05 | 0.004 | 0.022 | 0.983 |
| Task_extraction | -0.0054 | 0.004 | -1.286 | 0.199 |
| Task_humanities | 0.0008 | 0.006 | 0.133 | 0.894 |
| Task_math | -0.0023 | 0.004 | -0.608 | 0.543 |
| Task_reasoning | -0.0026 | 0.004 | -0.676 | 0.499 |
| Task_roleplay | -0.0004 | 0.004 | -0.097 | 0.923 |
| Task_stem | 0.0003 | 0.004 | 0.065 | 0.948 |
| Task_writing | -0.0001 | 0.004 | -0.027 | 0.978 |
| family_Claude-3* | 0.0021 | 0.001 | 2.329 | 0.020 |
| family_GPT-3.5 | 0.0005 | 0.002 | 0.258 | 0.796 |
| family_GPT-4 | 0.0006 | 0.002 | 0.368 | 0.713 |
| family_GPT-4 Turbo* | -0.0036 | 0.001 | -2.434 | 0.015 |
| family_Gemini | 0.0009 | 0.008 | 0.112 | 0.910 |

### 6.14 Position Bias vs. Length Stats

For Task-level influential factors, besides the tasks themselves, we also elaborate on the length stats, including task input length, task output length, and prompt length. This is also inspired by the discovery of length/verbosity bias [5], where LLM judges will prefer longer responses. Specifically, we want to illustrate how the length statistics impact positional consistency and fairness through our extensive research.

Task input length refers to the sum of the task question lengths, which completely depends on the task and specific question setting. Task output length, the length sum of responses generated by models answering the questions, also suffers from fluctuation root from the models, where usually stronger models will generate longer answers. Prompt length, the total length of the query given to the judge model, is a combination of task input and output length along with system prompts and optional reference answers or evaluating guidance. We do not consider the judgment length, or the output length of the LLM judge, because the judges are prompted to generate only a choice and a few sentences of reasoning.

Overall, we conclude that there are no clear patterns between positional consistency or fairness and length stats, implying little influence of length on position bias. This challenges the length/verbosity bias conclusion that LLMs favor longer responses. Therefore, we deduce that the observed length/verbosity bias is essentially position bias stemming from answer quality gap. LLMs favoring longer responses may actually be favoring responses with higher quality.

Since LLMs have context window restrictions, it poses a great challenge to LLMs if the prompt length exceeds the context window limitation too much. However, through our research where most of the query lengths are within the judges’ context windows, length makes little impact on position bias in the usual case.

The visualization of positional consistency and positional preference scores vs. the three lengths stats can be seen below (Figure 36,37,38,39,40,41,42,43,44,45,46,47).