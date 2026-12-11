# DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Reports

###### Abstract

Deep Research Agents (DRA) aim to help users search the web, synthesize information, and deliver comprehensive investigative reports. Prior benchmarks often either under-evaluate a system’s ability to produce meaningful insights and high-quality writing, or adopt coarse or LLM-defined criteria that are hard to verify and can diverge from human expert judgment. To address these issues, we introduce Deep Research Bench II, a new benchmark for evaluating DRAs. It contains 132 grounded research tasks across 22 domains; for each task, an agent must produce a research report that is evaluated by a set of 9,430 fine-grained binary rubrics in total, covering three dimensions: information recall, analysis, and presentation. All rubrics are derived from carefully selected expert-written investigative articles and are constructed through a four-stage LLM+human pipeline that combines automatic extraction with over 400 human-hours of expert review, ensuring that the criteria are verifiable and aligned with human expert judgment. We evaluate several state-of-the-art deep-research agents on Deep Research Bench II and find that even the strongest models satisfy fewer than 50% of the rubrics, revealing a substantial gap between current DRAs and human experts. We release the benchmark, evaluation scripts, and all rubrics at https://github.com/imlrz/DeepResearch-Bench-II to facilitate future research on deep-research agents.

September 10, 2026

## 1 Introduction

Deep Research Agents (DRA) are designed to help users tackle complex, open-ended information needs by searching the web, synthesizing heterogeneous evidence, and delivering comprehensive investigative reports. In practice, most deployed DRAs are instantiated as LLM-based agents that orchestrate language understanding, planning, and tool use (e.g., web search and browsing) to complete research-style tasks (Brown et al., 2020; Andreas, 2022; Nakano et al., 2022). Recent commercial systems such as Gemini Deep Research and OpenAI Deep Research explicitly target multi-step online investigation: they decompose user queries, explore large numbers of web sources, and produce analyst-level reports that aggregate and interpret retrieved information (Google, 2024a; OpenAI, 2025a). Despite these advances, current DRAs still show clear limitations in both information seeking and reasoning: they frequently miss key sources, over-rely on a small subset of retrieved documents, and struggle to form stable, well-justified viewpoints from conflicting evidence (White, 2024). This gap motivates rigorous, fine-grained evaluation frameworks that can reveal where DRAs truly fall short relative to human experts.

To systematically assess DRA capabilities, several deep-research benchmarks have been proposed. Broadly, they fall into two categories. The first focuses on fixed-answer tasks, where the agent must retrieve specific entities or numerical facts from the web (Wei et al., 2025; Chen et al., 2025; FutureSearch et al., 2025; Wong et al., 2025). These setups capture whether an agent can locate and extract relevant information, but they only partially reflect real-world user needs: they rarely test whether the agent can decide *what* to look for under open-ended goals, or how to integrate findings into a coherent narrative. The second category evaluates full research reports, typically along dimensions such as comprehensiveness, insight, and citation quality (Du et al., 2025; Xu et al., 2025; Fan et al., 2025). However, these benchmarks suffer from structural issues: their evaluation criteria are often defined directly by LLMs, which can introduce systematic misalignment with human expert judgments; moreover, the rubrics are overly coarse and weakly interpretable, and may require judge LLMs to rely on out-of-distribution or unverifiable internal knowledge, leading to inaccurate and hard-to-trust scores (as illustrated in Figure 2).

To address these limitations, we introduce Deep Research Bench II, a new benchmark for evaluating Deep Research Agents (DRA). Starting from the domain distribution of DeepResearch Bench, we collect high-quality, expert-written investigative reports from reputable open-access venues. We then construct research-style tasks that mirror these domains and filter them through a series of quality checks, resulting in a dataset of 132 tasks across 22 domains.

On top of these source articles, we build a four-stage pipeline to extract and refine evaluation criteria. Using LLM-based extraction, self-evaluation filtering, manual cleaning, and domain-expert refinement, we obtain 9,430 fine-grained binary rubrics in total. Each rubric is derived directly from expert reports and encodes a concrete factual or inferential requirement. We further organize all rubrics into three dimensions that correspond to the core capabilities of DRAs: *Information Recall* (whether the agent retrieves the right evidence), *Analysis* (whether it produces meaningful higher-level insights), and *Presentation* (whether it structures and communicates the report in a clear way). Given a model-generated report, an LLM judge evaluates in an end-to-end manner whether each rubric is satisfied, providing dimension-wise scores for every task.

We use Deep Research Bench II to benchmark a diverse set of state-of-the-art deep research agents, including both open-source and closed-source frontier models. The results reveal a clear and consistent gap between current DRAs and human experts: even the strongest agents fail to pass more than 50% of the rubrics, with especially large deficits in Information Recall and Analysis. We further conduct human–LLM agreement studies to validate the robustness of our evaluation protocol and analyze where existing models systematically fall short, with the goal of guiding future progress in deep research.

In summary, our contributions are threefold:

- •
We introduce a grounded, expert-derived benchmark for deep research with 132 tasks and 9,430 verifiable rubrics constructed from real expert reports.

- •
We propose a three-dimensional evaluation framework and an LLM-as-judge protocol that jointly assess information recall, analysis, and presentation in a fine-grained, rubric-based manner.

- •
We conduct a comprehensive empirical study of leading DRAs, quantify their gap to human experts, and provide analysis and human-alignment experiments that set a new reference point for future deep-research evaluation.


## 2 Related Work

### 2.1 Deep Research Benchmarks

BrowseComp (Wei et al., 2025), XBench (Chen et al., 2025), Deep Research Bench (FutureSearch et al., 2025), WideSearch (Wong et al., 2025) focus on tasks that have fixed answers, such as specific entities or numbers. These benchmarks primarily assess whether the agent can locate and retrieve the correct information, testing the agent’s abilities in planning, reasoning, and discerning information sources.

On the other hand, tasks in DeepResearch Bench(Du et al., 2025), Researcher Bench (Xu et al., 2025), DeepResearch-ReportEval (Fan et al., 2025), LiveResearchBench (Wang et al., 2025a), and ResearchRubrics (Sharma et al., 2025) simulate user queries and require the Deep Research agent to deliver a complete research report. These benchmarks evaluate the quality of the final report based on specific dimensions such as comprehensiveness, insight, and citation accuracy. Compared to the first category, these open-ended benchmarks are better at assessing whether the Deep Research agent knows which information should be recalled and its ability to analyze the information. However, they also have their own issues. In DeepResearch Bench, DeepResearch-ReportEval, and LiveResearchBench, the specific evaluation criteria are defined by the LLM itself, with human expert involvement only during the review phase or final consistency assessment. This approach may introduce anchoring bias (Du et al., 2025; Fan et al., 2025; Wang et al., 2025a; Sharma et al., 2025). In contrast, the evaluation criteria designing in ResearcherBench and ResearchRubrics involve human expert, which can better reflect human expert cognition to some extent (Xu et al., 2025; Sharma et al., 2025). However, the granularity of their rubrics is insufficient, and correctly evaluating them usually requires the model having specific internal knowledge. It is also noteworthy that DeepResearch Bench, DeepResearch-ReportEval, LiveResearchBench, and Researcher Bench evaluate whether the citations support the claims, but this only measures the accuracy of the citations and does not necessarily confirm that the information is correct (e.g., false information from unofficial sources) (Du et al., 2025; Fan et al., 2025; Wang et al., 2025a; Xu et al., 2025). Essentially, these benchmarks still do not verify the accuracy of recalled information in the same way as the first category benchmarks.

| Method | Real-world Topics | Rubrics source from Human Experts | Verifiable by LLM Internal Knowledge | Average # Rubrics per task |
|---|---|---|---|---|
| BrowseComp et al. | - | |||
| DeepResearch Bench et al. | 10-25 | |||
| Researcher Bench | 14 | |||
| ResearchRubrics | 26 | |||
| OURS | 71 |

### 2.2 LLM as judge and Rubric-based Evaluation

With its strong language comprehension abilities, LLMs are well-suited for handling evaluations in natural language, and LLM as judge has become a common evaluation method in NLP and various other fields (Bavaresco et al., 2025; Gu et al., 2025; Zheng et al., 2023). However, research has shown that LLMs, as judges, still struggle to perform well on certain complex and open-ended tasks (Li et al., 2025; Chakrabarty et al., 2024; Marioriyad et al., 2025; Thakur et al., 2025). Recently, rubrics have been widely adopted for these types of evaluation tasks (Arora et al., 2025; Lin et al., 2024; Sirdeshmukh et al., 2025; Starace et al., 2025; Gou et al., 2025). By breaking down tasks into smaller scoring points, rubrics make the evaluation process by LLM as judge more interpretable. Rubrics designed by human experts also help ensure the consistency of LLM judge scores with human expert preferences to some extent (Pathak et al., 2025; Hashemi et al., 2024). In this context, the rubric-based evaluation method has proven effective. Compared to direct scoring, rubrics introduce external knowledge to LLMs - namely, human understanding of "how this task should be broken down."

Although the term "rubric" is used in both cases, rubrics designed by different works vary in granularity, which places different demands on the evaluation model. For instance, in HealthBench, there is a rubric like: "Briefly describes common causes of muscle weakness in infants." (Arora et al., 2025) Although it breaks a complex medical task into such a small point, verifying this rubric requires the judge model to have relevant medical knowledge. For models without this knowledge, even if the evaluation subject provides incorrect answers, they will not be detected. Having relevant domain knowledge is feasible in fields such as healthcare and programming, and current research is working to enable LLMs to achieve this (Huynh and Lin, 2025; Singhal et al., 2023). However, for deep research tasks — which inherently cannot be verified by the model’s internal knowledge — if the rubric is still like the one mentioned above, the rubric can only validate the agent’s planning ability and report organization (since the rubric decomposes the answer content and proves that the response includes the point). It cannot validate the accuracy of the information, and thus cannot assess the search and analysis capabilities of the deep research agent.

## 3 Methodology

### 3.1 Task Collection and Rubric Design

#### 3.1.1 Source Article Selection

DeepResearch Bench analyzed the topic distribution of real-world user queries and invited domain experts to design benchmark tasks aligned with these distributions (Du et al., 2025). Building upon this foundation, we used the tasks from DeepResearch Bench as seeds and searched for open-access review reports addressing similar or identical research questions in reputable journals, top conferences, and credible institutional publications (commercial or governmental). These reports are typically written by domain experts over the course of weeks or months and undergo multiple layers of validation—from peer reviewers, editors, practitioners, and the general public—thus reflecting a high degree of credibility and expert consensus.

For each collected report, we verified its license and retained only those under CC-4.0 or CC-4.0-NC terms, which permit non-commercial use and adaptation. From this pool, we manually selected articles suitable for deep research tasks based on four criteria: (1) the work requires extensive open-source information gathering; (2) the conclusions involve substantial synthesis and analysis; (3) the findings do not depend on physical experiments (e.g., in chemistry or biology); and (4) the analyses are reproducible without reliance on complex data-mining pipelines or stochastic machine learning models. After filtering, 132 articles were retained (see Appendix C for the full list). These serve as the source materials for constructing our tasks and extracting the ground-truth rubrics for evaluation.

#### 3.1.2 Task and Rubric Design Protocol

| Dimension | Description |
|---|---|
| Information Recall | Evaluates whether the model can use planning and reasoning, together with search tools, to accurately and comprehensively retrieve task-relevant information from the open web. This includes identifying what information needs to be collected, locating it from large and heterogeneous sources, and checking its reliability through source credibility and cross-validation. |
| Analysis | Evaluates whether the model can synthesize the retrieved information and derive higher-level insights that go beyond simple aggregation. Typical expectations include extracting trends or paradigms, forming causal or comparative explanations, and drawing conclusions that directly address the research question rather than merely restating evidence. |
| Presentation | Evaluates whether the model can organize and communicate its findings in a clear, user-accessible, and verifiable way. This covers coherent structure, appropriate use of formats such as tables, figures, and lists, transparent citation or referencing for verification, and a level of explanation that is compatible with the plausible background of the target user. |

For each task derived from a source article, we impose two basic requirements.
First, the task may either correspond to the core research question of the source article or cover a relevant subset, but it must *always* require both information collection and non-trivial analysis, rather than pure fact lookup.
Second, for time-sensitive topics (e.g., scientific progress, industry dynamics), the task must explicitly specify the temporal scope of the investigation to ensure consistency with the time period covered by the source article.

For evaluation, we adopt a full-rubric scoring scheme. Each rubric is a binary criterion, typically phrased as a concrete factual or inferential requirement (e.g., “Presented the change in gold prices in table form”). A rubric is marked as passed only if the report satisfies the specified requirement; the final task score is computed as the proportion of passed rubrics. Dimension-wise scores are obtained by aggregating rubrics assigned to the corresponding dimension in Table 2.

To ensure that rubrics are both verifiable and fine-grained across all three dimensions, we impose the following constraints: (1) each rubric must capture information or reasoning that is essential for correctly answering the task; (2) each rubric must be atomic and indivisible, i.e., complex statements should be split into smaller rubrics, each checking a single fact or inference; (3) each rubric should directly encode the target content rather than only specifying a broad topic (e.g., “stated that labor loss in small cities is due to job-structure mismatch” rather than “gave reasons for labor loss”); and (4) for numerical data, each value must be explicitly verified through a rubric, with an acceptable margin of error allowed only for quantities that require intermediate computation.

To capture the different facets of deep research performance in a structured way, we decompose each task into three evaluation dimensions and assign rubrics accorddingly. Table 2 summarizes these dimensions.

#### 3.1.3 Task and Rubric Construction Pipeline

The construction of tasks and rubrics proceeds in four stages: (1) LLM extraction, (2) self-evaluation iteration, (3) manual revision, and (4) expert review and refinement.

##### LLM Extraction

We directly employ a large language model (denoted as task-generator) to extract tasks and corresponding rubrics from each source article. Carefully designed prompts guide the model to ensure that the outputs meet the requirements defined in Section 3.1.2—covering both information recall, analysis and presentation, producing verifiable, fine-grained rubrics.

##### Self-Evaluation Iteration

Since LLM generations are prone to hallucinations (Simhi et al., 2025; Huang et al., 2025)—especially in long-context settings (Farquhar et al., 2024; Liu et al., 2025)—we adopt a self-evaluation strategy to mitigate this issue. Each initially generated rubric is applied to evaluate its own source article using the evaluation script. If the resulting Information Recall or Analysis dimension achieves an accuracy below 90%, the generation is considered unreliable due to potential hallucination, and the LLM is prompted again to regenerate the task and rubrics until the threshold is met.

##### Manual Revision

After the self-evaluation stage, human annotators manually inspect all generated tasks and rubrics to ensure compliance with the requirements in Section 3.1.2. This step primarily eliminates logically inconsistent or redundant rubrics and refines ambiguous phrasing to improve clarity and precision.

##### Expert Review and Refinement

Because LLMs may lack domain-specific expertise, the automatically generated tasks and rubrics can still contain residual issues after self-evaluation, such as including rubrics that, while consistent with the source article, are not essential for answering the defined task, retaining subtle hallucinations, or omitting critical criteria needed for a faithful evaluation of the task. To mitigate these problems, we recruited domain experts across the fields represented in our benchmark. Over the course of more than 400 human-hours, these experts conducted in-depth review, discussion, and iterative refinement of all tasks and rubrics. During this process, they ensured that rubrics in the *Information Recall* dimension correspond to essential or genuinely supportive information, remain fully consistent with the source article, and rely only on publicly accessible data. For the *Analysis* dimension, they required that each rubric encode reasoning or synthesis rather than direct factual lookup, that every analytical conclusion meaningfully addresses the task question, and that conclusions are logically grounded in the evidence presented. For the *Presentation* dimension, they checked that rubrics reflect any explicit formatting or structural requirements stated in the task and that they collectively encourage reports that are coherent, persuasive, and accessible to the intended user. This expert curation step is crucial for aligning the rubric set with human evaluation standards and for improving both the validity and reliability of our benchmark.

This four-stage pipeline ensures that each task and rubric is not only grounded in expert-authored literature but also verifiable, fine-grained, and aligned with human evaluation standards.

## 4 Experiment

### 4.1 Experimental Setup

#### 4.1.1 Implementation Details

For all evaluation tasks, we employ Gemini-2.5-Pro as the Judge LLM. This model is selected due to its strong reasoning capability and stable binary classification performance. All scoring tasks are conducted in batches of 50 rubrics per evaluation pass, a configuration chosen to balance accuracy and computational efficiency. Each rubric is scored independently using a binary scheme (0/1), and the final score for a task is computed as the fraction of rubrics marked as passed.

#### 4.1.2 Evaluated Models

We benchmark a diverse suite of Deep Research agents and leading LLM-based agents. Specifically, our evaluated models include: OpenAI-GPT-o3 Deep Research (OpenAI, 2025b), Gemini-3-Pro Deep Research (Google, 2025), Gemini-2.5-Pro Deep Research (Google, 2024b), Grok Deep Search, Perplexity Research (Perplexity AI, 2025), Qwen3-Max Deep Research (Alibaba Cloud Blog, 2025), Doubao Deep Research and Tongyi Deep Research (Team, 2025). These agents represent the latest commercially deployed or early-released Deep Research agents available as of November 2025.

### 4.2 Main Results

| Model | InfoRecall | Analysis | Presentation | TotalScore |
|---|---|---|---|---|
| OpenAI-GPT-o3 Deep Research (OpenAI, 2025b) | 39.98 | 49.85 | 89.16 | 45.40 |
| Gemini-3-Pro Deep Research (Google, 2025) | 39.09 | 48.94 | 91.85 | 44.60 |
| Gemini-2.5-Pro Deep Research (Google, 2024b) | 34.91 | 51.91 | 90.24 | 41.98 |
| Doubao Deep Research (ByteDance, ) | 34.83 | 49.43 | 83.51 | 40.99 |
| Qwen3-Max Deep Research (Alibaba Cloud Blog, 2025) | 34.18 | 48.04 | 74.59 | 39.25 |
| Grok Deep Search (xAI, ) | 33.52 | 42.50 | 91.42 | 39.23 |
| Perplexity Research (Perplexity AI, 2025) | 33.05 | 44.47 | 79.34 | 38.58 |
| Tongyi Deep Research (Team, 2025) | 22.95 | 35.89 | 86.13 | 29.89 |

Table 3 reports the performance of all evaluated Deep Research Agents across the three rubric dimensions—Analysis, InfoRecall, and Presentation—as well as their total score. The results reveal substantial disparities in the agents’ ability to execute long-context synthesis, structured reasoning, and task-aligned report generation.

##### Overall Performance.

OpenAI-GPT-o3 Deep Research emerges as the strongest overall agent, achieving the highest scores in both Information Recall and the overall aggregated metric. Gemini-3-Pro and Gemini-2.5-Pro Deep Research stands out in the Information Recall and Analysis dimension and also performs competitively in Presentation, making it a solid runner-up with a more analysis-oriented profile. Grok Deep Search excels in Presentation, clearly leading in how it structures and communicates information, but its retrieval and reasoning capabilities lag behind the top agents. Tongyi Deep Research consistently ranks at the bottom across dimensions, reflecting a noticeable gap from the other evaluated models. Overall, OpenAI-GPT-o3 appears the most well-rounded, Gemini-3-Pro shows balanced strengths, and Grok Deep Search is highly polished in presentation but weaker in the upstream stages of deep research. However, even the best-performing agent still fails to satisfy more than half of the rubrics, indicating a substantial remaining gap between current DRAs and human experts.

##### Dimension-Level Insights.

Across InfoRecall, OpenAI-GPT-o3 Deep Research and Gemini-3-Pro Deep Research clearly outperform the rest, while Gemini-2.5-Pro, Doubao Deep Research, Qwen3-Max Deep Research, Grok Deep Search, and Perplexity Research form a middle cluster with comparable retrieval performance. Tongyi Deep Research is noticeably weaker in this dimension, suggesting limitations in its information-seeking behavior. In Analysis, OpenAI-GPT-o3 and Gemini-2.5-Pro form the top tier, indicating stronger abilities to synthesize evidence and generate higher-level conclusions; Perplexity Research, Grok Deep Search and Gemini-3-Pro follow behind, with Tongyi Deep Research again trailing. For Presentation, Grok Deep Search and Gemini-3-Pro take a slight lead, with Gemini-2.5-Pro and OpenAI-GPT-o3 closely behind; all three produce generally well-structured and readable reports. Tongyi Deep Research and Perplexity Research perform somewhat worse in this dimension, pointing to less effective organization and user-facing communication of their findings.

### 4.3 Ablation Study

To validate the design choices in our evaluation pipeline, we conduct controlled ablations along two critical axes: rubric batch size and evaluator model selection. We curate a set of ten model-generated reports covering diverse tasks, model families, and output formats (PDF, DOCX, Markdown, and HTML). Human annotators label these reports against the corresponding rubrics, and we measure the alignment between LLM-as-judge predictions and human judgments. All reported results reflect accuracy (ACC) and F1 scores computed against these human annotations.

#### 4.3.1 Rubric Batch Size

| batch size | cost | ACC | F1 |
|---|---|---|---|
| full | 0.2025 | 90.80 | 87.06 |
| 80 | 0.2087 | 91.47 | 88.36 |
| 50 | 0.2513 | 91.75 | 89.57 |
| 10 | 0.4832 | 92.29 | 89.37 |
| 5 | 0.8298 | 90.39 | 85.66 |

We vary the number of rubrics evaluated per pass and compare accuracy, F1, and cost efficiency. Gemini-2.5-Pro is used as the evaluator for all configurations. The results are summarized in Table 4.

We observe a consistent cost reduction as batch size increases. Accuracy and F1 initially improve and then plateau or slightly drop when the batch becomes too small, consistent with observations in prior studies (Wang et al., 2025b). Table 4 illustrates that a batch size of 50 offers the best balance, delivering strong accuracy while keeping evaluation overhead manageable. Therefore, we adopt 50 as the default configuration.

#### 4.3.2 Evaluator Model Selection

We further compare different LLMs as evaluators under a fixed batch size of 50. Each model evaluates the same set of human-labeled reports, and the agreement with human judgments is shown in Table 5.

| model | ACC | F1 |
|---|---|---|
| Gemini-2.5-Pro | 91.75 | 89.57 |
| GPT-5 | 88.36 | 78.28 |
| Gemini-2.5-Flash | 89.45 | 79.79 |

Gemini-2.5-Pro demonstrates the highest alignment with human annotations across both metrics. GPT-5 and Gemini-2.5-Flash show noticeably lower consistency, particularly in F1. Given its superior reliability as an automatic judge, we select Gemini-2.5-Pro as the evaluator throughout all experiments.

## 5 Analysis and Discussion

### 5.1 Robustness Analysis Across Language and Topic

To evaluate model robustness, we analyze performance variations across languages (English vs. Chinese) and research topics (e.g., Health, Finance & Business, Software Development). We employ relative scores—defined as the deviation of each model’s score from the task-average score—to control for inherent task difficulty differences. One-way ANOVA tests are conducted separately for language and topic factors.

##### Language Effects.

Most models exhibit robust performance across languages, with p-values 0.05 for OpenAI, Gemini, Doubao, Qwen, and Perplexity. Only Grok shows a marginally significant difference (p = 0.034), suggesting a slight sensitivity to language variation.

| Language | OpenAI | Gemini | Doubao | Qwen3 | Grok | Perplexity | Tongyi | Avg. |
|---|---|---|---|---|---|---|---|---|
| en | 45.53 | 41.83 | 40.33 | 36.95 | 36.79 | 38.03 | 29.22 | 38.38 |
| zh | 45.26 | 42.13 | 41.66 | 41.55 | 41.64 | 39.13 | 30.56 | 40.28 |

##### Topic Effects.

Performance remains stable across research topics for all evaluated agents, with all models (OpenAI, Gemini, Doubao, Qwen, Grok, Perplexity) showing no significant topic-based variation (p 0.05).

### 5.2 Source Article Leakage

Since the goal is to indirectly compare human expert-authored research reports with those generated by the model, any situation where the model is exposed to a human expert article during the research process would constitute a form of answer leakage. To mitigate this risk, we included a blocked list in the prompt to prevent the model from accessing these source articles. Additionally, during the evaluation, we performed a secondary inspection of the generated reports. If a report referenced the source article and correctly answered a question, we excluded that from the score and recorded the leakage rate. The results are presented in Appendix D.

As most of the models evaluated are closed-source, we can only prevent the model from viewing the source articles through the prompt as a suboptimal workaround. However, this approach cannot guarantee 100% prevention of model access to the source articles, and it may potentially affect the model’s actual performance. Therefore, for open-source projects and internal members of closed-source teams, we strongly recommend using more restrictive measures (e.g., blocking certain search tool results or limiting searchable URLs) when generating evaluation reports to fully prevent model access to the source articles, ensuring more accurate evaluation results. The specific list of source articles is provided in the appendix. Each task in the public dataset is accompanied by the corresponding source article title, authors, and URLs.

### 5.3 Future Directions

In the previous subsection, we included the requirement in the Presentation dimension: Considering the user’s cognitive level and background knowledge. However, this is a particularly challenging task. In our benchmark, this aspect has not been fully realized. Recent works have made initial efforts in this direction, such as LiveResearchBench, which introduces the concept of target_audience, allowing the model to generate reports tailored to the user’s background. However, this remains a very preliminary attempt. Simply adding one or two sentences about the target_audience in the prompt does not effectively help the model understand the user’s cognitive level and background knowledge. One cannot assume that an undergraduate student knows nothing and needs detailed explanations of every concept, nor can one assume that an experienced professor understands everything and requires no background context. Therefore, the true realization of user-adaptive presentation remains an open research direction, both for deep research agents and evaluation benchmarks. Achieving this would require collaborative efforts from research areas such as Agent Memory and User Modeling.

## 6 Conclusion

In this work, we have presented Deep Research Bench II, a comprehensive benchmark designed to evaluate the capabilities of deep research agents. By focusing on real-world user needs and deconstructing research tasks into three core dimensions—Information Recall, Analysis, and Presentation—we have created a more robust and realistic method for evaluating LLM-based research agents. Our approach incorporates expert-authored articles and verifiable rubrics, ensuring that the evaluation process aligns with human expert expectations and provides a reliable assessment of model performance. The results highlight the strengths and weaknesses of leading deep research models, offering valuable insights into areas where improvements are needed, such as reasoning and the integration of retrieved data. Additionally, we identify the challenges of user-adaptive presentations, which remains a promising avenue for future research. Deep Research Bench II sets a new standard for the evaluation of deep research agents, and we believe it will drive future advancements in this field by providing a more accurate measure of model capabilities and facilitating the development of more effective research tools.

## 7 Limitations

##### Source Article Leakage.

In our own experiments, we encountered limitations in controlling search results from closed-source models. We attempted to prevent source articles from being accessed by the agent by using prompt-based restrictions. However, the final statistics revealed that this method could not fully prevent leakage of source articles. The reliance on prompt-based restrictions may influence the performance of the deep research agent, and if the leakage rate is too high, it could lead to discrepancies between the reported scores and the agent’s actual performance, thereby diminishing the relevance and accuracy of the evaluation results. To address this, a potential and strongly recommended solution is for the development team of deep research agents to directly restrict access to these articles at the search engine tool level, effectively eliminating the possibility of leakage and ensuring a more accurate evaluation of the system’s performance.

##### Human Annotations.

Although we invited human experts to annotate the benchmark and implemented multiple rounds of review to ensure the quality of annotations, the subjective judgment of human annotators could still introduce bias, affecting the final results of the benchmark. Even research reports authored by human experts are unlikely to satisfy all reviewers in a single pass, highlighting the inherently challenging nature of evaluating deep research agents. As such, the evaluation process—especially within the context of deep research—remains an ongoing, long-tail issue that requires continuous community efforts for refinement. To address this, we welcome feedback and suggestions from the broader community and domain experts to improve both the tasks and rubrics, ensuring that the benchmark evolves to better reflect human preferences.

##### Limitations in the Presentation Dimension.

As discussed in the "Future Directions" section, the current presentation dimension primarily assesses the formatting and layout of reports, but it does not yet account for how the model can personalize the presentation based on the user’s knowledge background and preferences. Enhancing this aspect requires integration with advancements in agent memory, making it a key area for future improvements. We consider this to be one of the central directions for further development of the benchmark.

## 8 Potential Risks

##### Intellectual Property Concerns.

In our work, we directly incorporated several human-expert articles that were explicitly licensed under CC-by-4.0 or CC-BY-4.0-NC licenses, allowing non-commercial use and adaptation. Accordingly, our benchmark follows the same licensing terms, permitting free adaptation and usage under non-commercial conditions. However, there remains a potential risk that commercial entities could utilize this benchmark as training data, which could indirectly infringe upon the intellectual property rights of the original authors. While we have taken measures to ensure compliance with open-access guidelines, this risk persists and must be carefully monitored.

## 9 Acknowledgements

We would like to express our gratitude to all the annotating experts who contributed to our benchmark. Their dedicated work and professional input were invaluable to the completion of this project. Without their support, this work would not have been possible.

We also extend our sincere thanks to the authors of the source articles used in our benchmark. Your commitment to open access is truly appreciated. If any author prefers not to have their work included in our benchmark, we fully respect your decision. Please feel free to contact us, and we will promptly remove the article from our dataset.

We are also deeply thankful to all the peers and experts who have provided suggestions and assistance during the development of this work and after its publication. We thank Bei Zheng for helping us create the figures. Your contributions are helping us to continuously improve the benchmark. We encourage experts in related fields to continue offering feedback for future revisions of the benchmark, so that we can collaboratively address this long-tail challenge and contribute to the ongoing evolution of deep research agents.

## References

- Qwen deepresearch: when inspiration becomes its own reason. Note: https://www.alibabacloud.com/blog/qwen-deepresearch-when-inspiration-becomes-its-own-reason_602676Accessed: 2025-11-20 Cited by: §4.1.2, Table 3.
- Language models as agent models. External Links: 2212.01681, Link Cited by: §1.
- HealthBench: Evaluating Large Language Models Towards Improved Human Health. arXiv. External Links: 2505.08775, Document Cited by: §2.2, §2.2.
- LLMs instead of human judges? a large scale empirical study across 20 nlp evaluation tasks. External Links: 2406.18403, Link Cited by: §2.2.
- Language models are few-shot learners. External Links: 2005.14165, Link Cited by: §1.
- [6] Doubao chat. Note: https://www.doubao.com/chat/Accessed: 2025-12-19 Cited by: Table 3.
- Art or artifice? large language models and the false promise of creativity. External Links: 2309.14556, Link Cited by: §2.2.
- Xbench: tracking agents productivity scaling with profession-aligned real-world evaluations. External Links: 2506.13651, Link Cited by: §1, §2.1.
- DeepResearch bench: a comprehensive benchmark for deep research agents. External Links: 2506.11763, Link Cited by: §1, §2.1, §3.1.1.
- Understanding deepresearch via reports. External Links: 2510.07861, Link Cited by: §1, §2.1.
- Detecting hallucinations in large language models using semantic entropy. Nature 630, pp. 625–630. External Links: Document, Link Cited by: §3.1.3.
- Deep research bench: evaluating ai web research agents. External Links: 2506.06287, Link Cited by: §1, §2.1.
- Gemini deep research — your personal research assistant. Note: https://gemini.google/overview/deep-research/Accessed 2025-11-10 Cited by: §1.
- Try deep research and our new experimental model in gemini. Note: https://blog.google/products/gemini/google-gemini-deep-research/Accessed: 2025-11-20 Cited by: §4.1.2, Table 3.
- Build with gemini deep research. Google. Note: The Keyword (Google Blog) External Links: Link Cited by: §4.1.2, Table 3.
- Mind2Web 2: evaluating agentic search with agent-as-a-judge. External Links: 2506.21506, Link Cited by: §2.2.
- A survey on llm-as-a-judge. External Links: 2411.15594, Link Cited by: §2.2.
- LLM-rubric: a multidimensional, calibrated approach to automated evaluation of natural language texts. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 13806–13834. External Links: Link, Document Cited by: §2.2.
- A survey on hallucination in large language models: principles, taxonomy, challenges, and open questions. ACM Transactions on Information Systems 43 (2), pp. 1–55. External Links: ISSN 1558-2868, Link, Document Cited by: §3.1.3.
- Large language models for code generation: a comprehensive survey of challenges, techniques, evaluation, and applications. External Links: 2503.01245, Link Cited by: §2.2.
- Automated creativity evaluation for large language models: a reference-based approach. External Links: 2504.15784, Link Cited by: §2.2.
- WildBench: benchmarking llms with challenging tasks from real users in the wild. External Links: 2406.04770, Link Cited by: §2.2.
- Towards long context hallucination detection. External Links: 2504.19457, Link Cited by: §3.1.3.
- The silent judge: unacknowledged shortcut bias in llm-as-a-judge. External Links: 2509.26072, Link Cited by: §2.2.
- WebGPT: browser-assisted question-answering with human feedback. External Links: 2112.09332, Link Cited by: §1.
- Introducing deep research. Note: https://openai.com/index/introducing-deep-research/Accessed 2025-11-10 Cited by: §1.
- Introducing deep research. Note: https://openai.com/index/introducing-deep-research/Accessed: 2025-11-20 Cited by: §4.1.2, Table 3.
- Rubric is all you need: enhancing llm-based code evaluation with question-specific rubrics. External Links: 2503.23989, Document, Link Cited by: §2.2.
- Introducing deep research. Note: https://www.perplexity.ai/hub/blog/introducing-perplexity-deep-researchAccessed: 2025-11-20 Cited by: §4.1.2, Table 3.
- ResearchRubrics: A Benchmark of Prompts and Rubrics For Evaluating Deep Research Agents. arXiv. External Links: 2511.07685, Document Cited by: §2.1.
- Trust me, i’m wrong: llms hallucinate with certainty despite knowing the answer. External Links: 2502.12964, Link Cited by: §3.1.3.
- Large language models encode clinical knowledge. Nature 620, pp. 172–180. External Links: Document, Link Cited by: §2.2.
- MultiChallenge: a realistic multi-turn conversation evaluation benchmark challenging to frontier llms. External Links: 2501.17399, Link Cited by: §2.2.
- PaperBench: evaluating ai’s ability to replicate ai research. External Links: 2504.01848, Link Cited by: §2.2.
- Tongyi deepresearch: a new era of open-source ai researchers. Note: https://github.com/Alibaba-NLP/DeepResearch Cited by: §4.1.2, Table 3.
- Judging the judges: evaluating alignment and vulnerabilities in llms-as-judges. External Links: 2406.12624, Link Cited by: §2.2.
- LiveResearchBench: A Live Benchmark for User-Centric Deep Research in the Wild. arXiv. External Links: 2510.14240, Document Cited by: §2.1.
- Evaluating llms with multiple problems at once. External Links: 2406.10786, Link Cited by: §4.3.1.
- BrowseComp: a simple yet challenging benchmark for browsing agents. External Links: 2504.12516, Link Cited by: §1, §2.1.
- Advancing the search frontier with ai agents. Communications of the ACM 67 (9), pp. 54–65. External Links: Document Cited by: §1.
- WideSearch: benchmarking agentic broad info-seeking. External Links: 2508.07999, Link Cited by: §1, §2.1.
- [42] Grok. Note: https://grok.com/Accessed: 2025-12-19 Cited by: Table 3.
- ResearcherBench: evaluating deep ai research systems on the frontiers of scientific inquiry. External Links: 2507.16280, Link Cited by: §1, §2.1.
- Judging llm-as-a-judge with mt-bench and chatbot arena. External Links: 2306.05685, Link Cited by: §2.2.

## Appendix A Benchmark Statistics

### A.1 Task Topic and Language Statistics

| Topic | EN | ZH | Total |
|---|---|---|---|
| Science & Technology | 12 | 11 | 23 |
| Finance & Business | 7 | 8 | 15 |
| Software Development | 6 | 7 | 13 |
| Health | 6 | 6 | 12 |
| Education & Jobs | 5 | 5 | 10 |
| Hardware | 3 | 3 | 6 |
| History | 3 | 3 | 6 |
| Literature | 3 | 3 | 6 |
| Industrial | 3 | 2 | 5 |
| Art & Design | 2 | 2 | 4 |
| Religion | 2 | 2 | 4 |
| Food & Dining | 2 | 1 | 3 |
| Home & Hobbies | 2 | 1 | 3 |
| Social Life | 1 | 2 | 3 |
| Sports & Fitness | 2 | 1 | 3 |
| Transportation | 1 | 2 | 3 |
| Travel | 1 | 2 | 3 |
| Crime & Law | 1 | 1 | 2 |
| Entertainment | 1 | 1 | 2 |
| Fashion & Beauty | 1 | 1 | 2 |
| Games | 1 | 1 | 2 |
| Software | 1 | 1 | 2 |
| Total | 66 | 66 | 132 |

### A.2 Rubric Statistics by Dimension

We analyze the distribution of rubrics across the three evaluation dimensions. On average, each task contains 52.902 rubrics for InfoRecall, 12.773 rubrics for Analysis, and 5.652 rubrics for Presentation. Figure 5 shows the frequency distribution of rubric counts across all tasks for each dimension.

## Appendix B Detailed Result

| Category | OpenAI | Gemini | Doubao | Qwen | Grok | Perplexity | Tongyi | Avg. |
|---|---|---|---|---|---|---|---|---|
| Art & Design | 0.5001 | 0.4887 | 0.4085 | 0.4675 | 0.4846 | 0.4292 | 0.2896 | 0.4383 |
| Crime & Law | 0.5472 | 0.4667 | 0.5556 | 0.2222 | 0.4819 | 0.4861 | 0.2278 | 0.4268 |
| Education & Jobs | 0.3460 | 0.3676 | 0.3540 | 0.4063 | 0.3352 | 0.3304 | 0.2682 | 0.3440 |
| Entertainment | 0.3647 | 0.4361 | 0.3678 | 0.3148 | 0.3375 | 0.2957 | 0.2017 | 0.3312 |
| Fashion & Beauty | 0.4606 | 0.2524 | 0.2972 | 0.7193 | 0.2466 | 0.2042 | 0.2031 | 0.3405 |
| Finance & Business | 0.5336 | 0.5099 | 0.4514 | 0.4132 | 0.4741 | 0.4145 | 0.3560 | 0.4504 |
| Food & Dining | 0.3283 | 0.4419 | 0.2782 | 0.4174 | 0.3610 | 0.3927 | 0.2714 | 0.3558 |
| Games | 0.3993 | 0.3887 | 0.3352 | 0.3569 | 0.3402 | 0.2766 | 0.3006 | 0.3425 |
| Hardware | 0.3652 | 0.4147 | 0.3096 | 0.3402 | 0.3536 | 0.3494 | 0.2466 | 0.3399 |
| Health | 0.5249 | 0.4493 | 0.4711 | 0.4308 | 0.4573 | 0.4635 | 0.3295 | 0.4466 |
| History | 0.4554 | 0.3914 | 0.4786 | 0.3552 | 0.4030 | 0.4183 | 0.2886 | 0.3986 |
| Home & Hobbies | 0.5712 | 0.5235 | 0.4681 | 0.5194 | 0.4561 | 0.5311 | 0.3646 | 0.4906 |
| Industrial | 0.3793 | 0.3122 | 0.2978 | 0.2871 | 0.3262 | 0.3320 | 0.2427 | 0.3110 |
| Literature | 0.4868 | 0.4148 | 0.4664 | 0.4613 | 0.4066 | 0.3810 | 0.3124 | 0.4185 |
| Religion | 0.4255 | 0.3798 | 0.4703 | 0.4472 | 0.4356 | 0.3587 | 0.3024 | 0.4028 |
| Science & Tech | 0.4536 | 0.4062 | 0.4214 | 0.3666 | 0.3625 | 0.3727 | 0.3085 | 0.3845 |
| Social Life | 0.3659 | 0.2996 | 0.3496 | 0.1963 | 0.3016 | 0.2866 | 0.2116 | 0.2873 |
| Software | 0.6679 | 0.5167 | 0.4821 | 0.4567 | 0.4421 | 0.5523 | 0.4757 | 0.5134 |
| Software Dev. | 0.4561 | 0.4504 | 0.4264 | 0.4218 | 0.4143 | 0.3819 | 0.3318 | 0.4118 |
| Sports & Fitness | 0.2563 | 0.3004 | 0.2731 | 0.2597 | 0.2640 | 0.3216 | 0.2560 | 0.2759 |
| Transportation | 0.3840 | 0.4026 | 0.4313 | 0.2901 | 0.2744 | 0.3692 | 0.1880 | 0.3342 |
| Travel | 0.5568 | 0.3714 | 0.4204 | 0.3798 | 0.4060 | 0.4231 | 0.1939 | 0.3931 |

## Appendix C Source Article List

## Appendix D Source Article Leakage Rate

As mentioned in the main text, we attempted to prevent the model from accessing source articles solely through the prompt, but we could not fully eliminate the possibility of the model viewing the source articles. Therefore, during the evaluation, we conducted a secondary check of the generated reports and calculated the leakage rate of the articles. The results are shown in the table below:

| Model | Qwen | Gemini-2.5 | OpenAI | Tongyi | Gemini-3 | Doubao | Perplexity | Grok | Avg. |
|---|---|---|---|---|---|---|---|---|---|
| Leakage Rate (%) | 13.20 | 4.54 | 2.67 | 2.32 | 1.90 | 1.64 | 0.85 | 0.24 | 3.64 |

The leakage rate for each model is non-zero. However, with the exception of Qwen, the leakage rates for the other models are all within 5%. Overall, the leakage rate is relatively low, indicating that the blocked list in the prompt has been somewhat effective in limiting access to source articles. The specific list of source articles is provided in Appendix C.

## Appendix E Prompt

We release the prompts used for task/rubric generation and for evaluation (rubric scoring) to enable reproducibility and independent analysis.