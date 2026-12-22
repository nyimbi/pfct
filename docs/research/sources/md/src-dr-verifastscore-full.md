#          VeriFastScore: Speeding up long-form factuality evaluation

Rishanth Rajendhran Affiliation: University of Maryland, College Park Affiliation: {rishanth, miyyer}@umd.edu    Amir Zadeh Affiliation: Lambda Labs Affiliation: {amirali.zadeh, matt.sarte, c}@lambdal.com    Matthew Sarte Affiliation: Lambda Labs Affiliation: {amirali.zadeh, matt.sarte, c}@lambdal.com    Chuan Li Affiliation: Lambda Labs Affiliation: {amirali.zadeh, matt.sarte, c}@lambdal.com    Mohit Iyyer Affiliation: University of Maryland, College Park Affiliation: {rishanth, miyyer}@umd.edu

###### Abstract

Metrics like FactScore and VeriScore that evaluate long-form factuality operate by decomposing an input response into atomic claims and then individually verifying each claim. While effective and interpretable, these methods incur numerous LLM calls and can take upwards of 100 seconds to evaluate a single response, limiting their practicality in large-scale evaluation and training scenarios. To address this, we propose VeriFastScore, which leverages synthetic data to fine-tune Llama3.1 8B for simultaneously extracting and verifying all verifiable claims within a given text based on evidence from Google Search. We show that this task cannot be solved via few-shot prompting with closed LLMs due to its complexity: the model receives \$\sim\$ 4K tokens of evidence on average and needs to concurrently decompose claims, judge their verifiability, and verify them against noisy evidence. However, our fine-tuned VeriFastScore model demonstrates strong correlation with the original VeriScore pipeline at both the example level ( \$r=\mathbf{0.80}\$ ) and system level ( \$r=\mathbf{0.94}\$ ) while achieving an overall speedup of 6.6 \$\times\$ (9.9 \$\times\$ excluding evidence retrieval) over VeriScore. To facilitate future factuality research, we publicly release our VeriFastScore model and synthetic datasets.¹¹ 1 Code and data available at https://github.com/RishanthRajendhran/VeriFastScore.

## 1 Introduction

Modern methods to evaluate the factuality of long-form generation, such as FactScore Min et al. (2023), Safe Wei et al. (2024), and VeriScore Song et al. (2024), rely on a pipelined approach that uses LLMs to decompose an input text into “atomic” claims and then verify each claim against retrieved evidence documents. While this pipeline results in interpretable outputs that correlate strongly with human annotations of factuality, it is also slow  Liu et al. (2025), requiring many calls to large models to evaluate a text, which limits its usability in both evaluation and training (e.g., as a reward model in RLHF).

In this paper, we propose a significantly faster alternative: a single-pass factuality evaluator that simultaneously performs claim decomposition and verification over a long-form input. Our method, VeriFastScore, is trained to jointly extract all verifiable claims from a response and assess their factuality against retrieved evidence. To train VeriFastScore, we collate sentence-level evidence with claim-level outputs produced by VeriScore, a high-quality general-domain factuality evaluation metric, into a synthetic dataset used to fine-tune Llama3.1 8B Instruct Grattafiori et al. (2024).

Each training example contains a response to be evaluated as well as a corresponding evidence context that consists of web search results retrieved by querying individual sentences in the response. VeriFastScore is then asked to output a list of verifiable claims from the response, each labeled as Supported or Unsupported based on the evidence (see Figure 1). This task is non-trivial: the model must internally decontextualize the response, identify atomic claims, resolve coreferences, and assess support against an evidence context spanning up to 4K tokens of potentially noisy information. Standard few-shot prompting of powerful closed models like GPT-4o struggles with this complexity, achieving a Pearson correlation of only 0.33 with VeriScore despite high API costs.

![Refer to caption](2505.16973v3/fastfact.png)

Figure 1: (left) The VeriScore pipeline Song et al. (2024) involves a separate call to a trained model (or LLM API) to decompose every sentence of the long-form response. More model calls are issued for each decomposed claim to verify them against claim-level evidence retrieved from Google Search. In contrast, our VeriFastScore method retrieves sentence-level evidence from Google Search, combines it together with the response into a single long-context prompt, and outputs a list of claims and labels with just a single call to a trained model.

Despite these challenges, VeriFastScore matches the quality of VeriScore closely while offering substantial improvements in both cost and runtime efficiency: it achieves a Pearson correlation of \$\mathbf{0.80}\$ (Pearson r, p\<0.001) with VeriScore’s scores, a 9.9 \$\times\$ modeling speedup and a 6.64 \$\times\$ overall speedup in wall-clock time, reducing both modeling and retrieval latency while maintaining the metric’s interpretability. Human evaluation corroborates the high quality of outputs from VeriFastScore. We release VeriFastScore and our synthetic training dataset to support efficient, interpretable factuality evaluation and facilitate its use in alignment settings.

## 2 Building a faster factuality metric

In this section, we first describe the limitations of existing factuality metrics like VeriScore, whose separate decomposition, retrieval, and verification stages require several calls to LLMs to complete for a single response. These limitations motivate our design and development of VeriFastScore, which combines all steps in the existing factuality evaluation pipeline into a single model call. To enable such a fast evaluation, we generate synthetic data from VeriScore and use it to fine-tune a language model on response-level decomposition and verification.

| Prompt Source | Split | \# Responses | Avg. Claims/Response | Avg. Token Length |  |  | Claim Verification Label (%) |  |
|----|----|----|----|----|----|----|----|----|
|  |  |  |  | Response | Evidence | Facts | Supported | Unsupported |
| VeriScore data | Train | 4082 | 16 | 298 | 4381 | 271 | 68 | 32 |
|  | Test | 1815 | 16 | 301 | 4466 | 278 | 68 | 32 |
| Tulu3 Personas | Train | 4860 | 20 | 366 | 3755 | 334 | 59 | 41 |
|  | Test | 4083 | 20 | 370 | 3714 | 329 | 59 | 41 |

Table 1: Overview of the datasets used. For each data source and split (train/test), we report the total number of model responses, the average number of verifiable claims per response, average token lengths ³³ 3 Token lengths are estimated using Llama 3.1 Instruct tokenizer. of model responses, consolidated evidence, and consolidated list of verifiable claims extracted by VeriScore from model responses, and the percentage of claims labeled by VeriScore as supported and unsupported by retrieved evidence. Labels are more balanced in the dataset collected during this work using prompts from Tulu3 Personas dataset.

### 2.1 The “decompose and verify” pipeline for factuality evaluation

Recently-proposed metrics for long-form factuality evaluation such as FactScore and Safe are implemented by the following multi-stage pipeline:

1.  1.

    Claim extraction: decompose the long-form model response into “atomic” (i.e., short) claims

2.  2.

    Evidence retrieval: collect evidence for every claim individually by retrieving relevant documents from a datastore or search engine

3.  3.

    Claim verification: mark each atomic claim as either supported or unsupported by the evidence collected for that claim

In FactScore and VeriScore, the first and third stages are implemented by either open-weight or closed LLMs (e.g., GPT-4), while SAFE’s decomposition and verification stages are implemented by prompting closed models from OpenAI or Claude.

#### VeriScore, our starting point:

Unlike FactScore Min et al. (2023) and Safe Wei et al. (2024), which attempt to verify all atomic claims in a model’s response using external evidence, the decomposition stage of VeriScore focuses solely on verifiable claims—defined as

> Verifiable claims describe a single event or state⁴⁴ 4 Event: change of state, for example, “Jensen Huang founded NVIDIA in 1993 in California, U.S.” State: for example, “Westborough is a town in Worcester, MA.” with all necessary modifiers (e.g., spatial, temporal, or relative clauses) that help denote entities or events in the real world. They should be verifiable against reliable external sources (e.g., Wikipedia). They should exclude personal experiences, subjective opinions, hypotheticals, suggestions, advice, or instructions. (Maienborn, 2003; Maienborn, 2019)

Like Safe, VeriScore also relies on Google Search to retrieve evidence in the second stage of the pipeline. We use VeriScore as a starting point due to its increased domain generality compared to prior long-form factuality metrics.

### 2.2 Issues with VeriScore

VeriScore evaluates factuality using a multi-stage pipeline that proceeds sentence-by-sentence through a model response. For each sentence, it extracts verifiable claims using a claim extraction model, where the full response is included in the input to ensure proper decontextualization. Each extracted claim is then used as a query to retrieve evidence via Google Search. Finally, a claim verification model checks the factuality of each claim against the retrieved evidence.

While this careful decomposition and step-wise verification ensures precision, it incurs significant computational cost. On average, a single response of 14 sentences leads to 23 extracted claims (see Table 6). Each response thus results in:

- •

  14 calls to the claim extraction model (one per sentence),

- •

  23 Google searches (one per claim),

- •

  23 calls to the claim verification model.

This totals roughly 60 model or API calls per response. Processing a single response takes approximately 100 seconds, making the method impractical for real-time or large-scale evaluation Liu et al. (2025); Song et al. (2024).

### 2.3 VeriFastScore’s Integrated Approach

Given advances in instruction following and long-context reasoning in modern LLMs, we investigate whether it is possible to perform claim decomposition and verification in tandem using a single model pass. A central challenge in such an approach is the order of operations: traditional pipelines perform decomposition before retrieval in order to resolve coreferences, identify verifiability, and construct precise search queries. By bypassing decomposition, we must ensure that evidence retrieval remains effective despite potential ambiguity or context dependence in the original response.

#### Evidence Retrieval Without Claim Decomposition:

To retrieve evidence without prior knowledge of claims, we treat each sentence in the model response as a search query. We use the SERPER API⁵⁵ 5 serper.dev, as in VeriScore, to obtain the top 10 search results per sentence. Snippets from all queries are concatenated to form a consolidated evidence context. This method leverages redundancy in web search and the semantic breadth of full-sentence queries to compensate for the lack of explicitly formulated claims.

#### Simultaneous Claim Decomposition and Verification:

With the consolidated evidence and the full model response as inputs, VeriFastScore performs both claim extraction and verification in a single forward pass. This removes the need for intermediate steps and per-claim processing, offering a significantly more efficient pipeline.

Despite the lack of decomposition at the retrieval stage, we find that VeriFastScore maintains strong performance. On average, each response contains \$\sim\$ 23 verifiable claims and is associated with \$\sim\$ 186 evidence snippets, totaling over 4k tokens. These are processed together, with VeriFastScore identifying and verifying each claim directly against the evidence context. As shown in Table 8 and Table 5, VeriFastScore achieves high factual precision and recall with respect to VeriScore, while reducing inference time per response by over 6 \$\times\$ .

#### Score calculation:

To score a model’s response, we adapt the metrics used in VeriScore. Factual precision of a model response \$r\$ is defined as:\

|     |                             |     |
|-----|-----------------------------|-----|
|     | \$P(r)=\frac{S(r)}{\|C\|}\$ |     |

where \$C\$ is the set of all verifiable claims in \$r\$ and \$S(r)\$ denotes the number of verifiable claims in \$r\$ that are supported by the consolidated evidence \$E\$ .\

#### 

Furthermore, to prevent models from gaming the evaluation, it is important to also consider the number of verifiable claims produced by the model in its response. Thus, we also compute factual recall as follows:\

|     |                                 |     |
|-----|---------------------------------|-----|
|     | \$R(r)=min(1,\frac{\|C\|}{K})\$ |     |

where \$K\$ is the median number of verifiable claims across model responses.\

We compute \$F\_{1}@K(r)\$ :

|  |  |  |
|----|----|----|
|  | \$F\_{1}@K(r)=\begin{cases}\frac{2P(r)R\_{K}(r)}{P(r)+R\_{K}(r)}&\text{if }S(r)\>0\\\\ 0&\text{if }S(r)=0\end{cases}\$ |  |

The final score for a model \$\mathcal{M}\$ across a dataset \$X\$ is:

|  |  |  |  |
|----|----|----|----|
|  | \$\text{{\color\[rgb\]{0.0391,0.2148,0.4297}{VeriFastScore}}}=\frac{1}{\|X\|}\sum\_{x\in X}F\_{1}@K(\mathcal{M}\_{x})\$ |  | \(1\) |

| Section | Content (see Table 10 for full text) |
|----|----|
| System | You are trying to verify factuality by extracting atomic, verifiable claims…Output: \<fact_(i)\>:  {Supported, Unsupported}. If none, output ‘‘No verifiable claim.’’ |
| Response | …In the summer of 1215, a pivotal moment in the course of Western political and legal history unfolded in England.… |
| Evidence | The Magna Carta is the charter of English liberties granted by King John on June 15, 1215,… |
| Facts | 1\. The Magna Carta is considered a pivotal moment in Western political and legal history: Supported 2. … |

Table 2: Heavily-truncated example of the prompt format used to fine-tune VeriFastScore for response-level factuality evaluation. The model receives a system prompt, response, and evidence, and it is asked to generate a list of facts that consists of verifiable claims and their labels.

### 2.4 Generating Synthetic Training Data for VeriFastScore

#### Data Sources and Motivation:

To train VeriFastScore, we began with data collected for human evaluation during the development of VeriScore (see VeriScore data in Table 3) consisting of prompts sourced from LongFact Wei et al. (2024), AskHistorian, ELI5 Xu et al. (2023), ShareGPT Chiang et al. (2023), FreshQA Vu et al. (2023) etc. Early experiments with subsets of this data of different sizes ranging between 0.5K and 5K revealed a clear trend of improved model performance with increasing training data size. Motivated by this, we aimed to scale up training via a synthetic dataset generated using the VeriScore pipeline. Specifically, we targeted prompts likely to elicit factual claims, enabling us to generate high-quality supervision for claim decomposition and verification.

#### Prompt Selection and Dataset Choice:

We selected prompts from the Tulu3 Personas dataset Lambert et al. (2025), which contains diverse and high-quality instructions across domains intended to test model’s instruction-following ability and adaptation to user intent. This dataset was chosen because it aligns well with our goal of generating model responses that contain factual, verifiable content. We used GPT-4o-mini to identify a subset of prompts likely to elicit factual claims⁶⁶ 6 More details in A.3. A manual inspection of 200 filtered prompts showed that over 90% did indeed lead to factually dense responses.

|  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|
| Evidence Granularity | Model | Precision \$\uparrow\$ | Recall \$\uparrow\$ | Claim Accuracy (%) |  |  | Correlation b/w factuality scores \$\uparrow\$ |
|  |  |  |  | Correct \$\uparrow\$ | Incorrect \$\downarrow\$ | Missing \$\downarrow\$ |  |
| claim-level | GPT-4o few-shot ICL | 0.30 | 0.31 | 18.1 | 7.2 | 73.2 | 0.28 |
|  | VeriFastScore | 0.87 | 0.90 | 71.6 | 15.5 | 12.3 | 0.87 |
| sentence-level | GPT-4o few-shot ICL | 0.38 | 0.34 | 19.3 | 8.2 | 71.2 | 0.33 |
|  | VeriFastScore | 0.83 | 0.86 | 66 | 17.6 | 15 | 0.80 |

Table 3: Performance metrics across test splits: VeriFastScore produces claims and verification labels that are largely consistent with VeriScore, achieving a strong corelation of 0.80 even with sentence-level evidence, while significantly outperforming the GPT-4o few-shot prompting baseline. Evidence Granularity denotes whether evidence was retrieved using full sentences or claims: claim-level includes VeriScore data and Tulu3 Personas data while sentence-level includes Tulu3 Personas data only. Precision and Recall measure overlap between claims identified by VeriFastScore and VeriScore. Under Claim Accuracy, Correct, Incorrect (Label), and Missing (Claim) capture agreement, label mismatches, and omissions relative to VeriScore. A small fraction of instances were marked Erroneous (not shown) due to ambiguities in automatic evaluation (see A.2). Correlation reports Pearson \$r\$ between factuality scores (see Eq. 1) assigned by VeriFastScore and VeriScore. For all Pearson’s correlation scores reported in this paper, p\<0.001, unless stated otherwise.

#### Data Collection Pipeline:

From the filtered prompts, we generated responses using a selection of LLMs: GPT-4o OpenAI et al. (2024), Llama3.1 8B, Gemma2 7B Team et al. (2024), Mistral-v2 7B Jiang et al. (2023), and Qwen2 7B Yang et al. (2024). We collected a total of about 9K prompt-response pairs, ensuring diversity across model architectures and outputs. Each response was processed through the VeriScore pipeline to decompose it into verifiable claims and assign verification labels based on evidence retrieved using those claims.

#### Discrepancy between evidence used during training vs. test-time:

A key difference between VeriScore and VeriFastScore is the granularity at which evidence for claim verification is retrieved. As illustrated in Figure 1, VeriScore first extracts verifiable claims from the model response and then uses them as search queries to retrieve evidence for claim verification. This is in contrast to the setting in VeriFastScore where evidence for claim verification is collected even before claim decomposition. This is achieved by using the sentences in the model response to collect search results which are then consolidated together for verification.

To train and evaluate VeriFastScore model, we opted to keep the claim-level evidence collected by VeriScore during the synthetic data generation pipeline outlined earlier for two reasons:

- •

  it allowed us to reuse the unmodified and validated VeriScore pipeline to ensure high-quality data, and

- •

  it promotes robustness by training the model to verify claims against arbitrary but relevant evidence sets.

Additionally, we also collected sentence-level evidence for the Tulu3-personas subset of our training and test data, in-line with the true setting of VeriFastScore. We evaluate the model’s ability to generalize to test-time evidence conditions in Section Section 3.

#### Evidence Overlap and Label Robustness:

To assess whether our training setup, consisting largely of claim-level evidence, is compatible with test-time inference, we analyzed the overlap between evidence gathered using these two different approaches. We found that 17% of claim-level retrieved URLs are also present in the sentence-level evidence, and about 60% of claims have at least one matching URL in the sentence-level evidence.⁷⁷ 7 Note that we only count exact URL matches; semantic overlap is likely higher.

#### Empirical proof of soundness:

Despite this modest overlap, we observed a strong correlation between verification labels and model-level factuality scores produced by VeriFastScore and VeriScore (discussed in Section 3), suggesting that the model generalizes well across evidence types. This empirical agreement indicates that the discrepancy in evidence provenance has limited practical impact, and supports the validity of using claim-level supervision for training.

### 2.5 Evaluation Metrics

Since we motivate VeriFastScore as a speedy replacement to the multi-stage pipeline of VeriScore, we want its outputs to be closely aligned with outputs from VeriScore. We evaluate VeriFastScore using three main metrics:

- •

  Claim Precision: Computed as the proportion of claims produced by VeriFastScore that are also produced by VeriScore,

- •

  Claim Recall: Computed as the proportion of claims produced by VeriScore that are also produced by VeriFastScore,

- •

  Claim Accuracy:

  - –

    Correct: Percentage of claims produced by both VeriFastScore and VeriScore with the same verification label,

  - –

    Incorrect Label: Percentage of claims produced by both VeriFastScore and VeriScore with the differing verification label,

  - –

    Missing Claim: Percentage of claims produced by VeriScore but not by VeriFastScore (analogous to Claim recall),

- •

  Pearson’s Correlation: Correlation coefficient between factuality scores of model responses produced by VeriFastScore and by VeriScore.

#### Automatic Evaluation:

During early experiments, we found that when using exact match metrics, comparing model-extracted claims and verification labels directly to reference outputs, even minor surface-level differences (e.g., paraphrasing, slight reordering, or omission of non-essential modifiers) led to false negatives, thereby underestimating the model’s actual performance (see Appendix Table 8). For example, VeriFastScore achieved an exact match claim accuracy of 23.7% on the test set, versus 71.6% with paraphrase-aware evaluation.⁸⁸ 8 We re-report Table 8 with exact match metrics in Appendix.

While exact match metrics were retained during training for their efficiency and stability, we adopted a more nuanced automatic evaluation for the test set. Specifically, we used GPT-4o-mini as a judge to compare the model outputs against gold reference annotations and assess semantic overlap. This helped capture more accurate performance trends. The evaluation setup and prompts are detailed in Appendix A.2.

### 2.6 Training the VeriFastScore Model

We train VeriFastScore using a two-stage finetuning procedure on synthetic data generated via the VeriScore pipeline. The base model is Llama3.1 8B Instruct, trained first on claim-level evidence and then on a mixture of claim- and sentence-level evidence to better match the test-time setting. This mixed-evidence setup improves robustness and mitigates the observed performance drop when relying solely on sentence-level evidence (see Table 9).

All training examples consist of a model-generated response and retrieved evidence, with supervision derived from VeriScore’s annotated claim lists and verification labels. Details of the multi-stage training setup are provided in Appendix A.1.

## 3 Results

In this section, we describe the test set performance and computational cost of the trained VeriFastScore model and compare it with VeriScore.

Figure 2: Model rankings produced by VeriScore and VeriFastScore using a random subset of 100 prompts from the test split of Tulu3-Personas data. The rankings produced by both models are fairly consistent with each other despite some differences in order. There is a clear separation between open-weight and closed-weight models.

| Example (truncated)    | Remarks |
|----|----|
| Response … The “chimney” and “riverbank” serve as powerful metaphors — the chimney suggesting an unreachable goal while the riverbank signifies his current position … VeriFastScore: (Unsupported) The main character in “Araby” imagines climbing a chimney to reach his desire. VeriFastScore: (Unsupported) The “riverbank” in “Araby” signifies the main character’s current position. VeriScore: (Unsupported) The chimney symbolizes an unreachable goal. VeriScore: (Unsupported) The riverbank symbolizes the protagonist’s current position.    | This example illustrates the benefit of response-level extraction in VeriFastScore over the sentence-focused VeriScore; VeriFastScore better de-contextualises each claim. |
| Response … Navigating a rainforest can pose several challenges … unpredictable weather which can lead to sudden rainstorms or flooding … VeriFastScore: (Supported) Unpredictable weather in a rainforest can lead to sudden rainstorms. VeriScore: (Unsupported) Navigating a rainforest can lead to sudden rainstorms.    | In this example, VeriFastScore exhibits precise semantic alignment between extracted claim and model response while VeriScore does not. |
| Response … JSON-formatted letter quoting Admiral Chester W. Nimitz: “Courage is not the absence of fear …” … VeriFastScore: (Unsupported) Admiral Chester W. Nimitz said, “Courage is not the absence of fear, but rather the judgment that something else is more important than fear.” VeriScore: No verifiable claim.    | VeriFastScore remains robust even when facts are buried in noisy, non-standard contexts (here, a JSON letter). |
| Response … The fast-paced editing, over-the-top physical comedy, and clever sound effects have become hallmarks of animation, influencing everything from anime to Pixar films … VeriFastScore: (Unsupported) Over-the-top physical comedy is a hallmark of animation. VeriScore: (Supported) Classic cartoons influenced the use of over-the-top physical comedy in animation.    | Spurious inference via clause-conflation: VeriFastScore sometimes glues fragments into an unsupported cause–effect claim. |

Table 4: Qualitative analysis: VeriFastScore exhibits generalization and robustness at test time due to diverse training, but still inherits some undesirable behavior from VeriScore.

### 3.1 Main results

#### High correlation between outputs from VeriFastScore and those from VeriScore:

In Table 8, we observe that VeriFastScore outputs have both a high factual precision and factual recall with outputs from VeriScore as ground truth irrespective of the provenance of the evidence. There is a drop in claim accuracy when using sentence-level evidence which manifests itself as an increase in incorrect verification label and in missing claims. The higher percentage of missing claims can possibly be mitigated by more training on sentence-level evidence.

#### GPT-4o Baseline:

For a baseline, we prompt GPT-4o with three few-shot demonstrations. Despite the high API cost (roughly \$300 for our evaluation), GPT-4o is about 50% less accurate than VeriFastScore which can even be run locally. A closer inspection revealed that GPT-4o failed to extract any verifiable claim from about 29% of the instances. These results underscore the complexities involved in simultaneous claim extraction and verification.

### 3.2 Speedup

|               | Average time spent (s) |          |
|---------------|------------------------|----------|
|               | Evidence retrieval     | Modeling |
| VeriScore     | 21.4                   | 83.0     |
| VeriFastScore | 13.5                   | 9.5      |
| Speedup       | 1.9x                   | 9.9x     |

Table 5: Execution time: VeriFastScore spends significantly lesser time than VeriScore in the modeling stages i.e. extraction and verification stages. Overall, VeriFastScore is 6.6x faster than VeriScore¹⁰¹⁰ 10 Estimated from 200 instances.

We measured the execution time for both the VeriFastScore and VeriScore pipelines. By retrieving evidence at a coarser granularity, VeriFastScore achieves a 39% reduction in API costs and cuts retrieval time by almost half. Additionally, VeriScore takes significantly longer due to its sequential claim extraction and verification processes. VeriFastScore is approximately 10 times faster in extracting and verifying claims without sacrificing performance (see Table 8). Overall, VeriFastScore achieves a 6.64x speedup compared to VeriScore. Longer model responses further increase speedup, as VeriScore’s sentence-by-sentence processing is particularly slow and expensive, in-part due to the larger number of SERPER queries VeriScore makes compared to VeriFastScore (see Table 6).

|  |  |  |  |
|----|----|----|----|
|  | Retrieval time (%) | Average SERPER queries | Cost estimate¹¹¹¹ 11 Estimated using the tier priced at \$0.75/1000 queries (\$) |
| VeriScore | 20.5 | 23 | \$0.01725 |
| VeriFastScore | 58.8 | 14 | \$0.0105 |

Table 6: Cost estimates: VeriFastScore makes lesser search queries than VeriScore thereby reducing cost⁰.

### 3.3 Ranking factuality of models with VeriFastScore

We randomly sample 100 prompts from the Tulu3-personas test set to obtain responses from 12 different LLMs:

- •

  Closed-weight: GPT-4o, GPT-4o-mini, o3-mini OpenAI (2025), Claude-3.7-Sonnet Anthropic (2025), Gemini-2.0-Flash Google (2025)

- •

  Open-weight: Llama3.1 8B, Mistral v0.3 7B, Mixtral v0.1 8x7B, Qwen2.5 1.5B Qwen et al. (2025), Deepseek-R1-distill Qwen 7B DeepSeek-AI et al. (2025), Olmo2 7B OLMo et al. (2025)

As shown in Figure 2, factuality scores produced by VeriFastScore correlate strongly with those from VeriScore (Pearson \$r=0.94\$ , p= \$1.1e^{-5}\$ ), indicating alignment despite differing approaches. Given that VeriFastScore operates over a single model pass and avoids per-claim retrieval, it delivers these rankings with significantly reduced latency and cost (see Table 5, 6).

## 4 Runtime Analysis

To more precisely quantify the efficiency difference, we implemented a parallelized version of VeriScore and compared it directly with VeriFastScore. We distributed sentence-level claim decomposition and claim-level verification across 8 GPUs on a H100 node.

#### Parallelized VeriScore Implementation:

For a 100–instance subset of the test set, this setup reduced the claim-decomposition time to an average of 59.7s (compared to 253s for the standard single-GPU implementation), with a total modeling time (decomposition + verification) of approximately 235s.

#### Comparison with Unparallelized VeriFastScore:

By contrast, VeriFastScore processes the same 100 instances in only 29s on a single GPU on the same H100 node, while performing both claim extraction and verification in one pass.

#### Limits of Parallelization:

Although parallelization yields moderate speedups, VeriScore remains fundamentally constrained by its sequential pipeline: (1) claims must first be extracted sentence-by-sentence, and (2) each extracted claim must then be verified individually. These dependencies create repeated tokenization and input-formatting costs, along with inter-process communication overhead, all of which limit scalability and make efficient batching difficult. In contrast, VeriFastScore integrates decomposition and verification into a single forward pass over the entire response and consolidated evidence, eliminating intermediate stages and achieving consistent, end-to-end efficiency gains.

## 5 Qualitative Analysis

To better understand VeriFastScore’s behavior, the first author conducted a small-scale human evaluation of 401 (response, evidence, claim, label) tuples, drawn from 21 test instances in the Tulu3 Personas dataset. The evaluation focused on three core aspects of VeriFastScore’s output: claim extraction, claim verifiability, and verification accuracy.

#### Claim grounding and hallucination:

All 401 extracted claims were grounded in the original model response, with no instances of hallucinated or fabricated claims. This is a crucial property for a factuality metric, particularly in downstream use cases like hallucination detection and RLHF training where spurious claim hallucination could mislead supervision.

#### Extraction coverage and omissions:

VeriFastScore was generally effective at identifying claims, especially in responses rich with factual content. However, it showed reduced reliability in responses that interweave factual and non-factual content, or contain few factual claims overall. Claim omission was observed in about 6 out of the 21 evaluated responses, though 4 of these cases involved fewer than four missing claims. Notably, in 3 of the omission cases, VeriFastScore extracted claims only from the final few sentences of the response, missing earlier factual content—suggesting a positional bias or early truncation.

#### Unverifiable and ill-formed claims:

About 42 out of the 401 extracted claims were judged to be unverifiable due to missing key details (e.g., named entities, dates) in the original model response. In rare cases, VeriFastScore also extracted claims from inherently unverifiable sentences, such as advice or vague generalizations. Ill-formed claims, those missing critical contextual elements, were rare (around 4 claims out of the total 401 claims), but they did alter the meaning of the original sentence in notable ways.

#### Verification accuracy:

VeriFastScore was largely accurate in labeling claims against the provided evidence, with an estimated verification error rate of 91.5%. Among the 34 incorrect verification labels, 25 of them were false positives: instances where VeriFastScore incorrectly marked a claim as supported. These errors often arose when partial matches or topical overlaps misled the model, particularly in cases where evidence spanned multiple unrelated contexts or referenced similar entities in different time periods or locations.

#### Evidence quality and noise:

Finally, we observed that the retrieved evidence was often noisy, especially in cases where the original response contained few or vague factual claims. This is likely due to the sentence-level retrieval strategy used by VeriFastScore, which may issue underspecified queries and produce loosely related results. These limitations in evidence quality can contribute both to omission in extraction and errors in verification.

## 6 Related work

#### Factuality evaluation via decomposition and verification

FactScore computes factual precision over atomic claims (Min et al., 2023), while SAFE uses GPT-4 for claim-wise verification (Wei et al., 2024). VeriScore extracts only verifiable claims and uses Google Search to verify them (Song et al., 2024). Other systems like FacTool (Chern et al., 2023), RARR (Gao et al., 2023), and CoVe (Elazar et al., 2021) operate similarly albeit with document-level or retrieval-augmented reasoning.

#### Decomposition Quality and Claim Granularity.

Wanner et al. (2024) introduce DecompScore to quantify decomposition consistency. Chen et al. (2023) and Yue et al. (2024) report failures tied to vague or anaphoric claims. Hu et al. (2025) catalog common decomposition errors and tradeoffs. VeriScore explicitly avoids unverifiable content like opinions or suggestions (Song et al., 2024).

#### End-to-End and Lightweight Approaches.

MiniCheck avoids decomposition entirely, using a small model to classify sentence-level factuality (Tang et al., 2024). LLM-OASIS introduces a synthetic benchmark for scalable factuality evaluation (Scirè et al., 2025), while FactCheck-GPT trains an end-to-end verifier integrating retrieval and judgment (Wang et al., 2024).

## 7 Conclusion

We present VeriFastScore, a model that unifies claim decomposition and verification into a single model pass. Trained on synthetic data derived from VeriScore, our method processes long-form outputs with consolidated evidence and produces fine-grained factuality judgments.

Despite the complexity of the task, VeriFastScore closely matches the accuracy of VeriScore (Pearson \$r=0.80\$ ), while achieving a 6.6 \$\times\$ speedup in evaluation time. It also outperforms strong few-shot prompting baselines such as GPT-4o, and provides interpretable, claim-level outputs suitable for evaluation and alignment.

We release the model and data to support scalable, efficient factuality assessment and to facilitate further research on long-form factuality and reward modeling.

## 8 Limitations

#### Latency remains a bottleneck.

While VeriFastScore offers substantial speedups over multi-stage pipelines like VeriScore, it still requires full-sequence generation conditioned on long evidence and response contexts. This makes it less suited for real-time or low-latency feedback settings such as RLHF. Although we explored a scoring-head variant (Appendix A.3) to reduce inference cost, it struggled to match the accuracy and reliability of the generative approach.

#### Reliance on synthetic supervision.

VeriFastScore is trained on synthetic labels produced by VeriScore, which, while effective, is not free of noise or bias. Errors in claim decomposition, incomplete evidence, or incorrect verifiability judgments in the teacher outputs may propagate into the learned model, potentially reinforcing systemic weaknesses in downstream predictions.

#### Retrieval noise and specificity.

Our retrieval strategy issues Google search queries for each sentence in the model response, aggregating the results into a shared evidence context. While this aligns with the single-pass structure of VeriFastScore, it can introduce irrelevant or insufficient evidence, especially for vague or underspecified sentences. More adaptive or agentic retrieval, allowing the model to detect failures and issue improved follow-up queries, may yield higher evidence quality.

#### Lack of explicit rationales.

VeriFastScore produces fine-grained factuality labels for claims but does not provide natural language justifications. Although rationale generation adds computational cost, it could improve interpretability and trustworthiness, especially in sensitive domains. Training with rationales, even if only used during finetuning (e.g., as in Qwen3’s “reasoning mode” Yang et al. (2025)), may offer benefits without incurring runtime overhead at inference time. Initial experiments on training a model to reason first using GRPO showed promise.

#### Noise in evaluation signals.

We use GPT-4o-mini to assess label correctness and semantic equivalence, which enables scalable evaluation but introduces potential noise, particularly for nuanced paraphrase detection. This may affect metric estimates such as precision and recall, and obscure more subtle performance differences across models.

#### Language and configuration limitations.

Our experiments focus primarily on English-language outputs. Although some non-English generations were present, we did not conduct language-specific analysis. Additionally, we only minimally modified prompts from VeriScore and did not exhaustively tune training configurations. Future work could explore multilingual robustness and systematically investigate the effects of prompt and hyperparameter choices.

## Ethics Statement

This work involves training and evaluating factuality metrics for long-form language generation. All model outputs analyzed in this study were generated by publicly available language models. The human evaluation was conducted by the first author and involved no sensitive or private user data. No personally identifiable information (PII) was collected, and no crowdworkers or third-party annotators were employed. The synthetic data used to train our model was generated automatically using existing metrics and publicly available datasets. We will release our model and training data upon publication to support reproducibility and future research.

## Acknowledgments

We extend our special gratitude to Yixiao Song for sharing data and details about VeriScore with us. We also extend gratitude to members from the NGRAM lab at UMD for their feedback. This project was partially supported by awards IIS- 2046248, IIS-2312949, and IIS-2202506 from the National Science Foundation (NSF).

## References

- Anthropic (2025) Anthropic. 2025. Claude 3.7 sonnet system card.
- Chen et al. (2023) Shiqi Chen, Yiran Zhao, Jinghan Zhang, I-Chun Chern, Siyang Gao, Pengfei Liu, and Junxian He. 2023. Felm: Benchmarking factuality evaluation of large language models. Preprint, arXiv:2310.00741.
- Chern et al. (2023) I-Chun Chern, Steffi Chern, Shiqi Chen, Weizhe Yuan, Kehua Feng, Chunting Zhou, Junxian He, Graham Neubig, and Pengfei Liu. 2023. Factool: Factuality detection in generative ai – a tool augmented framework for multi-task and multi-domain scenarios. Preprint, arXiv:2307.13528.
- Chiang et al. (2023) Wei-Lin Chiang, Zhuohan Li, Zi Lin, Ying Sheng, Zhanghao Wu, Hao Zhang, Lianmin Zheng, Siyuan Zhuang, Yonghao Zhuang, Joseph E. Gonzalez, Ion Stoica, and Eric P. Xing. 2023. Vicuna: An open-source chatbot impressing gpt-4 with 90%\* chatgpt quality.
- DeepSeek-AI et al. (2025) DeepSeek-AI, Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Ruoyu Zhang, Runxin Xu, Qihao Zhu, Shirong Ma, Peiyi Wang, Xiao Bi, Xiaokang Zhang, Xingkai Yu, Yu Wu, Z. F. Wu, Zhibin Gou, Zhihong Shao, Zhuoshu Li, Ziyi Gao, Aixin Liu, Bing Xue, Bingxuan Wang, Bochao Wu, Bei Feng, and Chengda Lu… 2025. Deepseek-r1: Incentivizing reasoning capability in llms via reinforcement learning. Preprint, arXiv:2501.12948.
- Elazar et al. (2021) Yanai Elazar, Nora Kassner, Shauli Ravfogel, Abhilasha Ravichander, Eduard Hovy, Hinrich Schütze, and Yoav Goldberg. 2021. Measuring and improving consistency in pretrained language models. Preprint, arXiv:2102.01017.
- Gao et al. (2023) Luyu Gao, Zhuyun Dai, Panupong Pasupat, Anthony Chen, Arun Tejasvi Chaganty, Yicheng Fan, Vincent Y. Zhao, Ni Lao, Hongrae Lee, Da-Cheng Juan, and Kelvin Guu. 2023. Rarr: Researching and revising what language models say, using language models. Preprint, arXiv:2210.08726.
- Google (2025) Google. 2025. Gemini 2.0 flash. https://cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-0-flash. Accessed: 2025-05-16.
- Grattafiori et al. (2024) Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, Amy Yang, Angela Fan, Anirudh Goyal, and Anthony Hartshorn… 2024. The llama 3 herd of models. Preprint, arXiv:2407.21783.
- Hu et al. (2025) Qisheng Hu, Quanyu Long, and Wenya Wang. 2025. Decomposition dilemmas: Does claim decomposition boost or burden fact-checking performance? Preprint, arXiv:2411.02400.
- Jiang et al. (2023) Albert Q. Jiang, Alexandre Sablayrolles, Arthur Mensch, Chris Bamford, Devendra Singh Chaplot, Diego de las Casas, Florian Bressand, Gianna Lengyel, Guillaume Lample, Lucile Saulnier, Lélio Renard Lavaud, Marie-Anne Lachaux, Pierre Stock, Teven Le Scao, Thibaut Lavril, Thomas Wang, Timothée Lacroix, and William El Sayed. 2023. Mistral 7b. Preprint, arXiv:2310.06825.
- Lambert et al. (2025) Nathan Lambert, Jacob Morrison, Valentina Pyatkin, Shengyi Huang, Hamish Ivison, Faeze Brahman, Lester James V. Miranda, Alisa Liu, Nouha Dziri, Shane Lyu, Yuling Gu, Saumya Malik, Victoria Graf, Jena D. Hwang, Jiangjiang Yang, Ronan Le Bras, Oyvind Tafjord, Chris Wilhelm, Luca Soldaini, Noah A. Smith, Yizhong Wang, Pradeep Dasigi, and Hannaneh Hajishirzi. 2025. Tulu 3: Pushing frontiers in open language model post-training. Preprint, arXiv:2411.15124.
- Liu et al. (2025) Siyi Liu, Kishaloy Halder, Zheng Qi, Wei Xiao, Nikolaos Pappas, Phu Mon Htut, Neha Anna John, Yassine Benajiba, and Dan Roth. 2025. Towards long context hallucination detection. In Findings of the Association for Computational Linguistics: NAACL 2025, pages 7827–7835, Albuquerque, New Mexico. Association for Computational Linguistics.
- Maienborn (2003) Claudia Maienborn. 2003. Event-internal modifiers: Semantic underspecification and conceptual interpretation, pages 475–510. De Gruyter Mouton, Berlin, Boston.
- Maienborn (2019) Claudia Maienborn. 2019. Events and States. In The Oxford Handbook of Event Structure. Oxford University Press.
- Min et al. (2023) Sewon Min, Kalpesh Krishna, Xinxi Lyu, Mike Lewis, Wen tau Yih, Pang Wei Koh, Mohit Iyyer, Luke Zettlemoyer, and Hannaneh Hajishirzi. 2023. Factscore: Fine-grained atomic evaluation of factual precision in long form text generation. Preprint, arXiv:2305.14251.
- OLMo et al. (2025) Team OLMo, Pete Walsh, Luca Soldaini, Dirk Groeneveld, Kyle Lo, Shane Arora, Akshita Bhagia, Yuling Gu, Shengyi Huang, Matt Jordan, Nathan Lambert, Dustin Schwenk, Oyvind Tafjord, Taira Anderson, David Atkinson, Faeze Brahman, Christopher Clark, Pradeep Dasigi, Nouha Dziri, Michal Guerquin, Hamish Ivison, Pang Wei Koh, Jiacheng Liu, Saumya Malik, William Merrill, Lester James V. Miranda, Jacob Morrison, Tyler Murray, Crystal Nam, Valentina Pyatkin, Aman Rangapur, Michael Schmitz, Sam Skjonsberg, David Wadden, Christopher Wilhelm, Michael Wilson, Luke Zettlemoyer, Ali Farhadi, Noah A. Smith, and Hannaneh Hajishirzi. 2025. 2 olmo 2 furious. Preprint, arXiv:2501.00656.
- OpenAI et al. (2024) OpenAI, :, Aaron Hurst, Adam Lerer, Adam P. Goucher, Adam Perelman, Aditya Ramesh, Aidan Clark, AJ Ostrow, Akila Welihinda, Alan Hayes, Alec Radford, Aleksander Mądry, Alex Baker-Whitcomb, Alex Beutel, Alex Borzunov, Alex Carney, Alex Chow, Alex Kirillov, Alex Nichol, Alex Paino, and Alex Renzin… 2024. Gpt-4o system card. Preprint, arXiv:2410.21276.
- OpenAI (2025) OpenAI. 2025. Openai o3-mini system card. https://cdn.openai.com/o3-mini-system-card-feb10.pdf. Accessed: 2025-05-16.
- Qwen et al. (2025) Qwen, :, An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, Huan Lin, Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin Yang, Jiaxi Yang, Jingren Zhou, Junyang Lin, Kai Dang, Keming Lu, Keqin Bao, Kexin Yang, Le Yu, Mei Li, Mingfeng Xue, Pei Zhang, Qin Zhu, Rui Men, Runji Lin, Tianhao Li, Tianyi Tang, Tingyu Xia, Xingzhang Ren, Xuancheng Ren, Yang Fan, Yang Su, Yichang Zhang, Yu Wan, Yuqiong Liu, Zeyu Cui, Zhenru Zhang, and Zihan Qiu. 2025. Qwen2.5 technical report. Preprint, arXiv:2412.15115.
- Scirè et al. (2025) Alessandro Scirè, Andrei Stefan Bejgu, Simone Tedeschi, Karim Ghonim, Federico Martelli, and Roberto Navigli. 2025. Truth or mirage? towards end-to-end factuality evaluation with llm-oasis. Preprint, arXiv:2411.19655.
- Song et al. (2024) Yixiao Song, Yekyung Kim, and Mohit Iyyer. 2024. Veriscore: Evaluating the factuality of verifiable claims in long-form text generation. Preprint, arXiv:2406.19276.
- Tang et al. (2024) Liyan Tang, Philippe Laban, and Greg Durrett. 2024. Minicheck: Efficient fact-checking of llms on grounding documents. Preprint, arXiv:2404.10774.
- Team et al. (2024) Gemma Team, Morgane Riviere, Shreya Pathak, Pier Giuseppe Sessa, Cassidy Hardin, Surya Bhupatiraju, and Léonard Hussenot … 2024. Gemma 2: Improving open language models at a practical size. Preprint, arXiv:2408.00118.
- Vu et al. (2023) Tu Vu, Mohit Iyyer, Xuezhi Wang, Noah Constant, Jerry Wei, Jason Wei, Chris Tar, Yun-Hsuan Sung, Denny Zhou, Quoc Le, and Thang Luong. 2023. Freshllms: Refreshing large language models with search engine augmentation. Preprint, arXiv:2310.03214.
- Wang et al. (2024) Yuxia Wang, Revanth Gangi Reddy, Zain Muhammad Mujahid, Arnav Arora, Aleksandr Rubashevskii, Jiahui Geng, Osama Mohammed Afzal, Liangming Pan, Nadav Borenstein, Aditya Pillai, Isabelle Augenstein, Iryna Gurevych, and Preslav Nakov. 2024. Factcheck-bench: Fine-grained evaluation benchmark for automatic fact-checkers. In Findings of the Association for Computational Linguistics: EMNLP 2024, pages 14199–14230, Miami, Florida, USA. Association for Computational Linguistics.
- Wanner et al. (2024) Miriam Wanner, Seth Ebner, Zhengping Jiang, Mark Dredze, and Benjamin Van Durme. 2024. A closer look at claim decomposition. In Proceedings of the 13th Joint Conference on Lexical and Computational Semantics (\*SEM 2024), pages 153–175, Mexico City, Mexico. Association for Computational Linguistics.
- Wei et al. (2024) Jerry Wei, Chengrun Yang, Xinying Song, Yifeng Lu, Nathan Hu, Jie Huang, Dustin Tran, Daiyi Peng, Ruibo Liu, Da Huang, Cosmo Du, and Quoc V. Le. 2024. Long-form factuality in large language models. Preprint, arXiv:2403.18802.
- Xu et al. (2023) Fangyuan Xu, Yixiao Song, Mohit Iyyer, and Eunsol Choi. 2023. A critical evaluation of evaluations for long-form question answering. Preprint, arXiv:2305.18201.
- Yang et al. (2025) An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao, Chengen Huang, Chenxu Lv, Chujie Zheng, Dayiheng Liu, Fan Zhou, Fei Huang, Feng Hu, Hao Ge, Haoran Wei, Huan Lin, Jialong Tang, Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin Yang, Jiaxi Yang, Jing Zhou, Jingren Zhou, Junyang Lin, Kai Dang, Keqin Bao, Kexin Yang, Le Yu, Lianghao Deng, Mei Li, Mingfeng Xue, Mingze Li, Pei Zhang, Peng Wang, Qin Zhu, Rui Men, Ruize Gao, Shixuan Liu, Shuang Luo, Tianhao Li, Tianyi Tang, Wenbiao Yin, Xingzhang Ren, Xinyu Wang, Xinyu Zhang, Xuancheng Ren, Yang Fan, Yang Su, Yichang Zhang, Yinger Zhang, Yu Wan, Yuqiong Liu, Zekun Wang, Zeyu Cui, Zhenru Zhang, Zhipeng Zhou, and Zihan Qiu. 2025. Qwen3 technical report. Preprint, arXiv:2505.09388.
- Yang et al. (2024) An Yang, Baosong Yang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Zhou, Chengpeng Li, Chengyuan Li, Dayiheng Liu, Fei Huang, Guanting Dong, Haoran Wei, Huan Lin, Jialong Tang, Jialin Wang, Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin Ma, Jianxin Yang, Jin Xu, Jingren Zhou, Jinze Bai, Jinzheng He, Junyang Lin, Kai Dang, Keming Lu, Keqin Chen, Kexin Yang, Mei Li, Mingfeng Xue, Na Ni, Pei Zhang, Peng Wang, Ru Peng, Rui Men, Ruize Gao, Runji Lin, Shijie Wang, Shuai Bai, Sinan Tan, Tianhang Zhu, Tianhao Li, Tianyu Liu, Wenbin Ge, Xiaodong Deng, Xiaohuan Zhou, Xingzhang Ren, Xinyu Zhang, Xipin Wei, Xuancheng Ren, Xuejing Liu, Yang Fan, Yang Yao, Yichang Zhang, Yu Wan, Yunfei Chu, Yuqiong Liu, Zeyu Cui, Zhenru Zhang, Zhifang Guo, and Zhihao Fan. 2024. Qwen2 technical report. Preprint, arXiv:2407.10671.
- Yue et al. (2024) Zhenrui Yue, Huimin Zeng, Lanyu Shang, Yifan Liu, Yang Zhang, and Dong Wang. 2024. Retrieval augmented fact verification by synthesizing contrastive arguments. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 10331–10343, Bangkok, Thailand. Association for Computational Linguistics.

## Appendix A Appendix

### A.1 Training VeriFastScore

We follow a two-stage pipeline to train our VeriFastScore model.

- •

  In the first stage, we finetune Llama3.1 8B on the combined train split of VeriScore data and Tulu3 Personas data using claim-level evidence.

- •

  In the second stage, we further finetune the best model from stage 1 on the same dataset but with a mixture (60%:40%) of claim-level and sentence-level evidence.

#### Motivation for multi-stage training:

In our synthetic data, ground-truth claim verification labels were obtained from VeriScore using claim-level evidence. To ensure correctness of labels and model’s reliance on evidence provided in the input during generation of output labels, the first stage trains VeriFastScore model using consolidated claim-level evidence.

#### Drop in accuracy with sentence-level evidence:

As seen in Table 8, there was a \$\sim\$ 20% drop in claim accuracy when using sentence-level evidence, which is our true test setting, instead of claim-level evidence. This is possibly due to differences in quality of retrieved search results and length of consolidated evidence depending on the granularity at which evidence was collected. To mitigate this, the model was further trained on a mixture of claim- and sentence-level evidence in the second stage of training.\

#### Compute details:

We finetune our models for 10 epochs on 4 A100 GPUs for about 1-2 day(s). We evaluate the model after every epoch on our validation split and save the best model based on claim accuracy. Test evaluations of the model were performed on a single GH200 GPU node.

### A.2 Automatic Evaluation

To evaluate the factuality labels produced by VeriFastScore, we perform automatic evaluation using GPT-4o-mini as an entailment judge. Given an extracted claim and a set of reference claims, the model is prompted to determine whether the claim can be inferred from the reference set. If supported, the model also identifies a minimal subset of reference claims that together entail the extracted claim. More concretely, GPT-4o-mini was prompted to judge factual consistency of each predicted claim against gold claims, and vice versa. Factual precision is computed from predicted claims given the gold claims as the reference set, while factual recall is computed from gold claims given the predicted claims as the reference set. This two-way setup accounts for granularity mismatches (e.g., one composite claim vs. multiple atomic claims), which precludes one-to-one alignment while also ensuring that factual consistency is assessed in a targeted, evidence-grounded manner while minimizing overreliance on superficial textual overlap.

#### 

For scoring purposes, we use the original VeriScore verification labels assigned to the retrieved subset of justifying reference claims. If any of the claims in this minimal set are labeled as Unsupported by VeriScore, the extracted claim is marked as Unsupported for evaluation. This setup enables us to scale the evaluation of thousands of (claim, evidence) pairs with approximate but consistent supervision.

### A.3 VeriFastScorer model

To take the cost-efficiency one-step further, we trained a model with a scoring head to directly produce the factuality score given the model response and consolidated sentence-level evidence without going through the whole process of claim decomposition and verification. We envision such a model being used as a reward model in RLHF setups to train models to produce more factual responses.

#### Model architecture:

We experimented with starting from the base model as well as from the best model from our multi-stage training pipeline. We explored two different architecture for the scoring head:

- •

  Linear output layer on top of the last hidden state of the last token in the input prompt

- •

  Linear projection layer on top of a learnable attention layer over the last hidden state of all tokens in the input prompt followed by a linear output layer

To avoid overfitting, we added a dropout layer in both of these configurations and ablated by freezing the language model parameters. We also experimented with a multi-task learning setup with losses computed with both the scoring head output and the decomposition and verification outputs from the language modeling head.

#### Abysmal generalization:

Our best model achieved 75% score accuracy on the train split, 55% on the validation split and 45% on the test split. Due to poor correlation with ground-truth scores, this avenue was abandoned. We leave it for future work to explore more complex scoring head architectures and training configurations.

Table 7: Automatic Evaluation: Prompt used for automatic evaluation with GPT-4o-mini. Given an extracted claim and a list of reference claims, the task is to judge whether the extracted claim can be inferred from the provided list of claims. If that is true, the model also needs extract a minimal subset of claims from the provided list of claims which entails the extracted claim.

|  |
|----|
| You are a helpful assistant tasked with judging the factuality of a statement given some evidence by retrieving a minimal set of facts in the evidence that is necessary and sufficient to justify your judgement of the factuality of the statement. A fact is justifying your judgement if and only if the fact needs to be true for your judgement to be true. Below are the definitions of the two categories: Supported: A fact is supported by the evidence if everything in the fact is supported and nothing is contradicted by the evidence. Evidence may contain other information not fully related to the fact. Unsupported: A fact is unsupported by the evidence if something in the fact is either contradicted by some information in the evidence or cannot be verified from the evidence. Input format: \### Evidence 1. \<fact 1 here\> 2. \<fact 2 here\> … n. \<fact n here\> \### Statement \<statement here\> Response format: \### Thoughts \<your thoughts here\> \### Justifying Facts \<justifying fact number 1\>, \<justifying fact number 2\>, …, \<justifying fact number k\> \### Judgement Supported / Unsupported Guidelines: Only mention fact numbers as a comma separated list under justifying facts and not the entire text of the claims. Do not include facts that are not strictly required to be true to justify your judgement of the factuality of the statement. If there are no justifying facts, return None. |
| \### Claims 1. Colleen Hoover’s Without Merit book is a work by Colleen Hoover. 2. Several titles by Colleen Hoover have become New York Times bestsellers. 3. Colleen Hoover’s Heart Bones book is a work by Colleen Hoover. 4. Colleen Hoover’s Slammed series includes 3 books. 5. Colleen Hoover has published 24 books as of February 2023. 6. Colleen Hoover’s books include series. 7. Colleen Hoover’s All Your Perfects book is a work by Colleen Hoover. 8. Colleen Hoover’s Reminders of Him book is a work by Colleen Hoover. 9. Colleen Hoover’s Hopeless series includes 2 books. |
| 10\. Colleen Hoover’s books have gained immense popularity in recent years. 11. Colleen Hoover is a prolific writer in the New Adult genre. 12. Colleen Hoover’s Layla book is a work by Colleen Hoover. 13. Colleen Hoover’s It Starts with Us book is a sequel to It Ends with Us. 14. Colleen Hoover’s It Ends with Us book is a work by Colleen Hoover. 15. Colleen Hoover is a prolific writer in the romance genre. 16. Colleen Hoover’s books include standalone novels. 17. Colleen Hoover’s books include novellas. \### Statement Colleen Hoover has published a book titled “Hopeless” as part of the “Hopeless” series. |

[TABLE]

Table 8: Exact match metrics for different test splits. VeriFastScore-Stage-1 is the best model from Stage 1 training with claim-level evidence. Evidence Granularity indicates whether provided evidence was collected using claims or sentences in the model responses as search queries. Precision measures how many claims produced by VeriFastScore is also produced by VeriScore. Recall measures how many claims produced by VeriScoreis also produced by VeriFastScore. Under Claim accuracy, Correct measures the accuracy of the verification label produced by VeriFastScore with label produced by VeriScore as the ground truth. Incorrect (Label) measures how many claims produced by both VeriFastScore and VeriScore but with differing labels. Missing (Claim) measures how many claims produced by VeriScore but not by VeriFastScore. Correlation b/w factuality scores is the Pearson’s correlation between factuality scores computed by VeriFastScore and VeriScore for model responses.

[TABLE]

Table 9: Automatic performance metrics across test splits. VeriFastScore-Stage-1 refers to the best model trained with claim-level evidence. Evidence Granularity denotes whether evidence was retrieved using full sentences or claims. Precision and Recall measure overlap between claims identified by VeriFastScore and VeriScore. Under Claim Accuracy, Correct, Incorrect (Label), and Missing (Claim) capture agreement, label mismatches, and omissions relative to VeriScore. A small fraction of instances were marked Erroneous (not shown) due to ambiguities in automatic evaluation (see A.2). Correlation reports Pearson \$r\$ between factuality scores (see Eq. 1) assigned by VeriFastScore and VeriScore. For all Pearson’s correlation scores reported in this paper, p\<0.001, unless stated otherwise.

Table 10: VeriFastScore prompt format: Sample input and output prompt

[TABLE]

Table 11: Automatic Filtering: Prompt used for automatic filtering of Tulu3-personas prompts with GPT-4o-mini.

[TABLE]
