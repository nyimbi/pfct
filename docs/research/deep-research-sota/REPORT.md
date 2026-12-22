# Deep research agents: mechanisms, measurement and open problems

<!-- docs-qa: ignore-file SLOP001 -->

Written for a reader fluent in mathematics and in reading papers but new to this literature. Sources were read on 2026-12-12 and, for equations and experimental detail, from archived full text on 2026-12-22. Prices, products and leaderboard numbers are true on the date of their source and no later. Passages marked "my formalisation" are the author's framing, not a result from the literature. The author is an AI system.

## In short

A deep research agent is a language model in a loop with a search engine: it issues queries, reads results, conditions the next query on what it read, decides when to stop, and writes a cited report. Each ingredient has a clean formal description (ranking functions, retrieval-augmented marginalisation, confidence-triggered retrieval, reinforcement learning over search traces). The loop as a whole does not: in the sources read here I found no system that states a utility for the report and derives its stopping rule from it.

Four conclusions, ordered from the one that follows from definitions to the ones that depend most on particular experiments.

1. **Attribution, truth and coverage are three different quantities.** A cited sentence can be supported by its source while the source is wrong, and every sentence can be supported while most of the facts that matter are absent.
2. **Iterative retrieval beats single-shot retrieval on multi-hop questions** in controlled question-answering experiments. Transfer to long-form reports is assumed more than measured.
3. **Recall of required content is low on the one rubric benchmark read here.** On DeepResearch Bench II (132 tasks) the best system tested passed 40% of information-recall checklist items. It passed 89% of presentation items, but the two checklists differ in difficulty by an unknown amount, and one model judged both.
4. **Self-correction without new information hurt accuracy** in a study of 2023 models on reasoning benchmarks.

None of the system comparisons in the results table below comes with a confidence interval, and most rest on a model acting as judge.

## The domain and why it matters

The task: given a question $q$ and access to a corpus $\mathcal{C}$ (usually the live web), produce a report $y$ whose claims are correct, supported by citations into $\mathcal{C}$, and sufficient for the decision the reader has to make. Support can be checked from $y$ and $\mathcal{C}$. Correctness cannot without a trusted reference or a judgement about which sources to believe, and sufficiency needs a description of what should have been in $y$.

Vendors began shipping the loop as a product from [December 2024](https://blog.google/products-and-platforms/products/gemini/google-gemini-deep-research/); [OpenAI's launch](https://openai.com/index/introducing-deep-research/) in February 2025 described tasks taking 5 to 30 minutes, and [Perplexity](https://www.perplexity.ai/hub/blog/introducing-perplexity-deep-research) reported most finishing in under three.

The capability is large where answers require chained lookups. [BrowseComp](https://arxiv.org/html/2504.12516) contains 1,266 questions built to be hard to find and easy to verify. Human solvers (without AI help) attempted 1,255, gave up after two hours on 70.8%, and submitted answers for 29.2%, of which 86.4% matched the reference: 25.3% correct overall. GPT-4o with browsing scored 1.9%; OpenAI's deep research model scored 51.5%, with the paper's own footnote that the model had been trained on data that taught it this kind of task. The benchmark measures finding a short answer. It says nothing about writing a report.

The risk, as I see it (not something measured in the sources), is that a long, fluent, footnoted document invites less checking than it needs, while its footnotes certify less than they appear to (see the metrics in [how it works](#how-it-works)).

## Vocabulary

Symbols are local to the section that introduces them and mostly follow each source, so a letter such as $\theta$, $\beta$, $S$ or $N$ means different things in different sections.

| Term or symbol | Meaning as used here |
|---|---|
| LLM | Large language model: a network giving a distribution $p(y_t \mid x, y_{<t})$ over the next token given the input and the tokens so far. |
| Token | The unit of model input, output and billing: a word or word fragment. |
| Context window | The maximum number of tokens a model can condition on at once. |
| Agent | An LLM whose outputs include actions (a search, a page fetch) that are executed, with results fed back as input. |
| Trajectory, rollout | One complete sequence of thoughts, actions and observations for one question. |
| Orchestrator, subagent | An agent that decomposes and delegates, and the agents that receive the pieces, each with its own context. |
| Retrieval, retriever | Selecting documents or passages from a corpus for a query, and the system that does it. |
| Sparse and dense retrieval | Matching on the terms themselves (inverted index) versus on learned vector embeddings. |
| RAG | Retrieval-augmented generation: generation conditioned on retrieved passages. |
| Reranker | A slower, more accurate scorer applied to the top results of a first-stage retriever. |
| Cross-encoder, late interaction | A reranker that reads query and document jointly, versus one that encodes them separately and compares token vectors afterwards. |
| Multi-hop question | One where the second query cannot be written until the first has been answered. |
| Hallucination | Generated content asserted as fact with no support. |
| Grounding, attribution | Tying each statement to a source passage that supports it. |
| NLI, entailment | Natural language inference: a classifier $\phi(\text{premise}, \text{hypothesis}) \in \{0,1\}$ for whether one text implies another. |
| Citation precision, recall | Share of citations that support their sentence; share of sentences needing support that get it. |
| Atomic fact, claim | A statement carrying one piece of information, the unit of factuality scoring. |
| Rubric | A list of specific pass or fail criteria a report is graded against. |
| LLM judge | A model used to grade another model's output. |
| Calibration | Agreement between stated confidence and observed accuracy. |
| RL, PPO, GRPO | Reinforcement learning; two policy-gradient algorithms, proximal and group relative policy optimisation, for updating a policy from reward. |
| KL divergence | $\mathbb{D}_{\mathrm{KL}}[P \,\|\, Q] = \sum_z P(z) \log \frac{P(z)}{Q(z)}$, zero only when the two distributions agree. |
| Policy | The rule, here the model, that picks the next action from the history. |
| QA | Question answering. |
| IDF | Inverse document frequency: a term weight that is larger for rarer terms. |
| Listwise reranker | A reranker that orders a list of candidates together instead of scoring each alone. |
| Qwen, GPT, Claude, Gemini | Model families; Qwen weights are openly released. |
| Cohen's kappa, $\kappa$ | Agreement between annotators corrected for chance; 1 is perfect. |
| Intrinsic self-correction | A model revising its own answer with no outside information. |
| BM25 | "Best Matching 25", the standard term-based ranking function. |
| ReAct, IRCoT, FLARE | Systems named for reasoning plus acting, interleaved retrieval with chain-of-thought, and forward-looking active retrieval. |
| ALCE, SAFE, FACT | Citation benchmark; search-augmented factuality evaluator; the citation-checking half of DeepResearch Bench. |
| STORM, MAST, RACE, SOARS | A writing system; a failure taxonomy for multi-agent systems; the report-quality half of DeepResearch Bench; a search-step reranking method. |
| ELI5 | "Explain Like I'm Five", a set of open-ended questions needing long answers. |
| Preprint | A paper not yet peer reviewed. Most 2025 and 2026 work cited here is one. |

## How it works

### The loop

```mermaid
flowchart TD
    Q[Question q] --> P[Plan sub-goals]
    P --> S[Query the retriever]
    S --> R[Rerank and read]
    R --> M[Update evidence and gap list]
    M -->|gap remains| S
    M -->|stop rule fires| W[Write report with citations]
    W --> V[Verify claims against cited passages]
    V -->|claim fails| S
    V --> O[Report]
```

[ReAct](https://arxiv.org/html/2210.03629) (2022) is the template. It enlarges the action space from $A$ to $\hat{A} = A \cup L$, where $L$ is free-form language: a "thought" is an action that changes no external state and only adds text to the context $c_t = (o_1, a_1, \dots, o_{t-1}, a_{t-1}, o_t)$ of observations $o$ and actions $a$. The agent is then just the model sampling $a_t$ given $c_t$.

**My formalisation.** Deep research is a sequential decision problem. Let $E_t$ be the evidence after $t$ actions, $c(a)$ the cost of action $a$ in money or time, and $U(y)$ the value to the reader of report $y$. One wants a policy $\pi$ and stopping time $\tau$ maximising $\mathbb{E}\left[U(y(E_\tau)) - \lambda \sum_{t<\tau} c(a_t)\right]$, with $\lambda$ the price of cost in utility units. The obvious rule, stop when no single next action has expected gain above $\lambda c(a)$, is myopic and wrong for this problem: in a multi-hop question the first search can have no value on its own and all its value in the search it makes possible. Systems in practice stop on the model's own judgement or on a hard cap. LangChain's [configuration](https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/src/open_deep_research/configuration.py) allows 5 concurrent subagents, 6 supervisor iterations and 10 tool-calling steps per subagent.

### First-stage retrieval

Most sparse retrieval uses [BM25](https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf). A document's score is the sum over query terms $i$ of

$$w_i = \frac{tf_i}{k_1\left((1-b) + b\, \dfrac{dl}{avdl}\right) + tf_i}\; w_i^{RSJ}$$

where $tf_i$ is the term's frequency in the document, $dl$ and $avdl$ the document's length and the average length, $k_1$ sets how fast repeated occurrences saturate, and $b \in [0,1]$ how strongly length is penalised. $w_i^{RSJ}$ is the Robertson and Spärck Jones term weight derived from a probabilistic relevance model. With no relevance judgements and $n_i$ of $N$ documents containing the term, it reduces to an inverse document frequency, $\log \frac{N - n_i + 0.5}{n_i + 0.5}$. The fraction is below 1, so repetition can never push the size of a term's contribution past that of its weight $w_i^{RSJ}$, though a rare term can still dominate a score. The logarithmic form turns negative for a term in more than half the documents.

Dense retrievers embed query and document and compare vectors. [ColBERT](https://arxiv.org/html/2004.12832) keeps one vector per token and scores by late interaction,

$$S_{q,d} = \sum_{i \in [|E_q|]} \max_{j \in [|E_d|]} E_{q_i} \cdot E_{d_j}^{T},$$

where $E_q$ and $E_d$ are the matrices of query and document token vectors and $[n]$ means $\{1, \dots, n\}$: each query token finds its best match in the document, with the document side computable offline. To merge ranked lists from retrievers whose scores are not comparable, [reciprocal rank fusion](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf) scores $d$ as $\sum_{r \in R} \frac{1}{k + r(d)}$ over rankings $R$, with $r(d)$ the rank of $d$; its authors report $k = 60$ near-optimal and the choice not critical.

**Training a dense retriever.** [DPR](https://arxiv.org/html/2004.04906) (dense passage retrieval) scores a passage $p$ by $\mathrm{sim}(q,p) = E_Q(q)^{\intercal} E_P(p)$, with separate question and passage encoders, and trains them to minimise the negative log likelihood of the relevant passage $p^{+}$ against $n$ irrelevant ones $p_j^{-}$:

$$-\log \frac{e^{\mathrm{sim}(q, p^{+})}}{e^{\mathrm{sim}(q, p^{+})} + \sum_{j=1}^{n} e^{\mathrm{sim}(q, p_j^{-})}}.$$

The negatives are cheaply taken from the other examples in the same batch. On Natural Questions it put a passage containing the answer in the top 20 for 78.4% of questions, against 59.1% for BM25.

A reranker then rescores the head of the list. [monoT5](https://arxiv.org/html/2003.06713) frames this as generation: the model is trained to emit "true" or "false" for a query and document pair, and the probability of "true" is the relevance score.

### Retrieval-augmented generation

The [original RAG model](https://arxiv.org/html/2005.11401) treats the retrieved passage $z$ as a latent variable and marginalises over the top $k$, with retriever $p_\eta$ and generator $p_\theta$. RAG-Sequence uses one passage for a whole output:

$$p(y \mid x) \approx \sum_{z \in \text{top-}k} p_\eta(z \mid x) \prod_{i} p_\theta(y_i \mid x, z, y_{1:i-1}).$$

RAG-Token swaps sum and product, so each token may draw on a different passage:

$$p(y \mid x) \approx \prod_{i} \sum_{z \in \text{top-}k} p_\eta(z \mid x)\, p_\theta(y_i \mid x, z, y_{1:i-1}).$$

Current agents mostly drop the latent-variable treatment and concatenate passages into the context.

### When to retrieve

[IRCoT](https://arxiv.org/html/2212.10509) alternates: generate one reasoning sentence, use it as the next query, add the results, repeat until the model states an answer or a step limit is hit. On HotpotQA, 2WikiMultihopQA, MuSiQue and IIRC (all multi-hop question answering) it reports gains over one-step retrieval of up to 21 points in passage recall and up to 15 points in answer quality. "Up to" is a maximum over datasets and models, not an average.

[FLARE](https://arxiv.org/html/2305.06983) retrieves only when the model is unsure. It first drafts a sentence $\hat{s}_t$ without retrieval, then emits

$$y_t = \begin{cases} \hat{s}_t & \text{if every token of } \hat{s}_t \text{ has probability} \ge \theta \\ \mathrm{LM}([D_{q_t}, x, y_{<t}]) & \text{otherwise,} \end{cases}$$

where $\mathrm{LM}([\cdot])$ is the model generating from the concatenation of the bracketed texts, $D_{q_t}$ are documents retrieved for a query built from the draft, $x$ is the question and $y_{<t}$ the answer so far. Here $t$ indexes sentences, not tokens. $\theta = 0$ never retrieves and $\theta = 1$ retrieves for every sentence. The hidden assumption is that token probability tracks factual reliability, which fails when a model is confidently wrong. [Adaptive-RAG](https://arxiv.org/html/2403.14403) instead trains a small classifier to route each question to no retrieval, single-step or multi-step.

[Self-RAG](https://arxiv.org/html/2310.11511) trains the generator to emit "reflection tokens": whether to retrieve, whether a passage is relevant (IsRel), whether it supports the segment (IsSup: fully, partially, no), and how useful the segment is (IsUse, 1 to 5). Candidate segments are ranked by their model probability plus a weighted critique score $\sum_{G} w^{G} s_t^{G}$ over the critique groups $G$, where

$$s_t^{G} = \frac{p_t(\hat{r})}{\sum_{i=1}^{N^{G}} p_t(r_i)}$$

is the normalised probability of the most desirable token $\hat{r}$ among the $N^G$ tokens of group $G$. The weights $w^G$ can be changed at inference to trade fluency against support.

### Training the searcher

[Search-R1](https://arxiv.org/html/2503.09516) learns the policy. The model interleaves reasoning with search calls, and the reward is outcome-only: $r_\phi(x, y) = \mathrm{EM}(a_{\text{pred}}, a_{\text{gold}})$, exact match, 1 if the predicted answer $a_{\text{pred}}$ is the reference answer $a_{\text{gold}}$ and 0 otherwise. The objective is the usual KL-regularised one,

$$\max_{\pi_\theta}\; \mathbb{E}_{x \sim \mathcal{D},\, y \sim \pi_\theta(\cdot \mid x; \mathcal{R})}\left[r_\phi(x,y)\right] - \beta\, \mathbb{D}_{\mathrm{KL}}\left[\pi_\theta(y \mid x; \mathcal{R}) \,\|\, \pi_{\text{ref}}(y \mid x; \mathcal{R})\right],$$

with $x$ a question from dataset $\mathcal{D}$, $\mathcal{R}$ the search engine, $\beta$ the penalty weight and $\pi_{\text{ref}}$ a frozen reference model; the KL term is computed for the same questions $x$. The detail that matters is **retrieved token masking**: tokens that came back from the search engine are part of the context but are excluded from the loss, so the policy is not trained to imitate documents. It compares PPO, its default, with GRPO. The paper does not agree with itself on the size of the gain over retrieval-augmented baselines on seven question-answering datasets: the abstract says 24% (Qwen2.5-7B) and 20% (Qwen2.5-3B), the list of contributions says average relative improvements of 41% and 20%. Exact match on a short answer is available for QA and not for reports, which is the main obstacle to training report writers the same way.

### Scoring what was written

**Factuality.** SAFE, described below, judges each fact against Google Search results. [FActScore](https://arxiv.org/html/2305.14251) splits a response $y$ into atomic facts $\mathcal{A}_y$ and checks each against a knowledge source:

$$f(y) = \frac{1}{|\mathcal{A}_y|} \sum_{a \in \mathcal{A}_y} \mathbb{I}[a \text{ supported}], \qquad \mathrm{FActScore}(\mathcal{M}) = \mathbb{E}_{x}\left[f(\mathcal{M}_x) \mid \mathcal{M}_x \text{ responds}\right]$$

with $\mathcal{M}_x$ the model's response to prompt $x$ and $\mathbb{I}$ the indicator. It is precision only: one true sentence scores 1. [SAFE](https://arxiv.org/html/2403.18802) adds a length target. With $S(y)$ supported and $N(y)$ unsupported facts,

$$P = \frac{S}{S+N}, \quad R_K = \min\left(\frac{S}{K}, 1\right), \quad F_1@K = \frac{2 P R_K}{P + R_K}$$

(and 0 when $S = 0$), where $K$ is the number of supported facts a reader would want. $R_K$ is recall against a quota, not against the facts that matter: $K$ true trivialities score full recall. As $K \to \infty$, $K \cdot F_1@K \to 2S$, so with a large $K$ the metric mostly counts supported facts. [VeriScore](https://arxiv.org/html/2406.19276) applies $F_1@K$ only to verifiable claims (skipping advice and opinion) and sets $K$ per domain to the median claim count across models. Its cost is one extraction and verification pipeline per response; [VeriFastScore](https://arxiv.org/html/2505.16973) collapses that into one model pass, 6.6 times as fast (9.9 excluding retrieval), with Pearson correlation 0.80 to VeriScore per response and 0.94 per system.

**Attribution.** [ALCE](https://arxiv.org/html/2305.14627) takes statements $s_i$ with cited passage sets $\mathcal{C}_i$. Recall of $s_i$ is 1 if and only if $\mathcal{C}_i \neq \emptyset$ and $\phi(\mathrm{concat}(\mathcal{C}_i), s_i) = 1$, averaged over statements. A cited passage $c_{i,j} \in \mathcal{C}_i$ is irrelevant if and only if it does not support the statement alone, $\phi(c_{i,j}, s_i) = 0$, and the other citations still do without it, $\phi(\mathrm{concat}(\mathcal{C}_i \setminus \{c_{i,j}\}), s_i) = 1$. Its precision is 1 if $s_i$ has recall 1 and $c_{i,j}$ is not irrelevant, so a passage that only helps jointly with others counts. Neither measure asks whether the passage is true.

**Report quality.** [DeepResearch Bench](https://arxiv.org/abs/2506.11763) has two instruments. RACE has a judge generate task-specific criteria with weights $w_{d,k}$ (summing to 1 within dimension $d$, one of comprehensiveness, depth, instruction following and readability) and dimension weights $W_d$. The judge gives each report $R$, both the one being tested and a reference, a score $s_{d,k}(R)$ on each criterion (the reference is a high-quality report chosen for the task) (the text I read does not state the scale). The intermediate score is $S_{\mathrm{int}}(R) = \sum_d W_d \sum_k w_{d,k}\, s_{d,k}(R)$ (my compact rendering of the two-level weighting it describes in prose), and the final one is

$$S_{\mathrm{final}}(R_{\mathrm{tgt}}) = \frac{S_{\mathrm{int}}(R_{\mathrm{tgt}})}{S_{\mathrm{int}}(R_{\mathrm{tgt}}) + S_{\mathrm{int}}(R_{\mathrm{ref}})}.$$

So 0.5 is parity with the reference whatever the scale, and the ratio of the two intermediate scores is $S_{\mathrm{final}}/(1-S_{\mathrm{final}})$. FACT extracts (statement, URL) pairs, removes duplicates, fetches each page and has a judge mark support. Citation accuracy is the per-task share supported, $N_{s,t}/N_{u,t}$ with $N_{u,t}$ the number of unique statement and URL pairs in task $t$ and $N_{s,t}$ the number judged supported (set to 0 if a task has no citations), averaged over tasks $T$; "effective citations" is $\sum_t N_{s,t} / |T|$.

[DeepResearch Bench II](https://arxiv.org/abs/2601.08536) replaces holistic judging with 9,430 binary rubrics derived from expert-written articles, such as "Presented the change in gold prices in table form". A task's score is the share of its rubrics passed, broken down into information recall, analysis and presentation.

## How it got here

**2020.** [DPR](https://arxiv.org/html/2004.04906) and [RAG](https://arxiv.org/html/2005.11401): one retrieval from a fixed collection, then generation. It grounds the output and cannot follow a trail.

**2021.** [WebGPT](https://arxiv.org/html/2112.09332) trained a model to search and browse in a text browser and to collect references, by imitating humans and then optimising against a model of human preference (reinforcement learning, and picking the best of $n$ samples). Its long answers were preferred 56% of the time to those of its human demonstrators and 69% of the time to the highest-voted ELI5 answers. It is the direct ancestor of the products.

**Late 2022.** [ReAct](https://arxiv.org/html/2210.03629) and [IRCoT](https://arxiv.org/html/2212.10509) interleave reasoning and retrieval, so query $t+1$ can depend on result $t$. WebGPT had already searched iteratively; these two do it by prompting, without training on demonstrations, and this is the pattern current systems inherit.

**2023.** Retrieval becomes a decision (FLARE, Self-RAG), and measurement of long-form output begins: ALCE for citations, FActScore for atomic facts. ALCE found that on its open-ended ELI5 questions even the best models of the time lacked complete citation support about half the time.

**2024.** Planning and structure. [STORM](https://arxiv.org/html/2402.14207) simulates interviews between writers holding different viewpoints and a source-grounded expert, then builds an outline before drafting. Against an outline-driven retrieval baseline, experienced Wikipedia editors judged 25 percentage points more of its articles organised and 10 points more broad in coverage, and they flagged two new failure types: bias carried over from sources and unrelated facts linked together.

**December 2024 onwards.** Products under the "deep research" name.

**2025 and 2026.** Three lines at once. Policies trained by RL (Search-R1). Hard benchmarks: BrowseComp, then report benchmarks (DeepResearch Bench, then its rubric-based successor). Engineering of the retrieval step and of parallelism (reranking studies, evidence graphs).

Approaches the evidence argues against: one-shot retrieval for multi-hop questions, treating a cited sentence as a verified one, and self-correction with no external signal.

## Who is who

**Product vendors.** OpenAI ([deep research](https://openai.com/index/introducing-deep-research/), with a [system card](https://openai.com/index/deep-research-system-card/)), Google ([Gemini Deep Research](https://gemini.google/overview/deep-research/), which shows an editable plan before running), Perplexity ([Deep Research](https://www.perplexity.ai/hub/products/deep-research)) and Anthropic, whose [engineering account](https://www.anthropic.com/research/multi-agent-research-system) is the most detailed public description of an orchestrator with parallel subagents and a separate citation step.

**Open implementations.** [STORM](https://raw.githubusercontent.com/stanford-oval/storm/main/README.md), [GPT Researcher](https://raw.githubusercontent.com/assafelovic/gpt-researcher/master/README.md), LangChain's [Open Deep Research](https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md) and Hugging Face's [smolagents example](https://huggingface.co/blog/open-deep-research).

**Search suppliers.** [Tavily](https://docs.tavily.com/documentation/api-reference/endpoint/search.md), [Exa](https://exa.ai/docs/search/deep-search.md) and [Brave](https://api-dashboard.search.brave.com/app/documentation/Web-Search-API). I found no independent comparison of their retrieval quality.

**Research groups by contribution**, identified here by paper: retrieval control (FLARE, Self-RAG, Adaptive-RAG, IRCoT), RL for search (Search-R1), factuality scoring (FActScore, SAFE, VeriScore, VeriFastScore, [FACTS Grounding](https://arxiv.org/html/2501.03200)), attribution (ALCE, [LongCite](https://arxiv.org/html/2409.02897), which fine-tunes models to cite at sentence level), evaluation (BrowseComp, DeepResearch Bench and II). No standards body or regulator appears in the material read.

## The state of the art

### Searching

**Reranking before reasoning.** [Rerank Before You Reason](https://arxiv.org/html/2601.14224) studies agents on BrowseComp-Plus (BrowseComp with a fixed corpus) and compares spending tokens on a listwise reranker against raising the search agent's reasoning effort. It compares on effective token cost,

$$\mathrm{ETC} = \mathrm{Input}_{nc} + \alpha\, \mathrm{Input}_{c} + \beta\, \mathrm{Output}_t,$$

uncached input plus discounted cached input plus weighted output tokens. Here $\alpha$ and $\beta$ set the price of a cached input token and of an output token relative to an uncached input token. In its results the gpt-oss-120b agent at high reasoning effort with no reranking reached 51.20% accuracy, and at medium effort with 20 results reranked reached 53.96%. It concludes that moderate reranking is often the cheaper route to a given accuracy.

[SOARS](https://arxiv.org/html/2611.32917) reranks at every search step with a fast calibrated relevance model, using both the original question and the current sub-query. On BrowseComp-Plus it takes GPT-5.4 Mini from 73.9% to 84.7% accuracy and from 23 to 14 search calls, with no training of the agent. It is a recent preprint, not reproduced.

**Parallelism with shared state.** [Argus](https://arxiv.org/html/2605.16217) trains a Navigator that maintains a graph of evidence found and still missing, and dispatches ordinary ReAct searchers to fill gaps. It reports gains of 5.5 points with one searcher and 12.7 with eight, averaged over eight benchmarks, and 86.2% on BrowseComp with 64. The sentence reporting the gains names neither the comparator nor the metric; I read them as accuracy points over the searcher without the navigator. The average hides per-benchmark spread, and 64 searchers is a cost regime most users will not run.

**Multi-agent failure modes.** [MAST](https://arxiv.org/html/2503.13657) annotates 1,642 multi-agent traces (inter-annotator agreement $\kappa = 0.88$, on coding, maths and general agents, not research specifically). Among its 14 modes it reports step repetition at 15.7%, not recognising completion at 12.4% and premature termination at 6.2%. I read these as shares of annotated failures; the passage does not state the denominator.

### Verifying

The strongest available check decomposes the report into claims and tests each against retrieved or cited text. Its limits are measurable. ALCE's automatic recall and precision agreed with human judgement about 85% and 78% of the time. [SAFE](https://arxiv.org/html/2403.18802) agreed with crowd annotators on 72% of about 16,000 facts and was judged right in 76% of a sample of 100 disagreements, at under a twentieth of the cost. In VeriScore's study only 55% of claims could be confirmed from top search results.

### A cost and quality table

LangChain [reports](https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md) runs of its system on the 100 DeepResearch Bench tasks, scored by RACE with a Gemini judge (version unstated). The last column is my inversion $S_{\mathrm{final}}/(1-S_{\mathrm{final}})$, approximate because the published score averages per-task ratios.

| Configuration | Total tokens | Cost (US$) | RACE | Implied raw ratio to reference |
|---|---|---|---|---|
| GPT-4.1 research model (default) | 58,015,332 | 45.98 | 0.4309 | 0.76 |
| Claude Sonnet 4 research model | 138,917,050 | 187.09 | 0.4401 | 0.79 |
| Default with a smaller summarisation model | 207,005,549 | 87.83 | 0.4344 | 0.77 |
| GPT-5 research model | 204,640,896 | not given | 0.4943 | 0.98 |

Score is not monotone in tokens across rows. Each row is one run with no variance, several things change between rows, and three scores lie within 0.01 of each other, so the table ranks neither tokens nor model choice as a cause.

### Best, usual and claimed

| Step | Best supported by research | Usual in open systems (my reading) | Common product wording (my paraphrase) |
|---|---|---|---|
| Search | Conditioned on findings, explicit gap state, reranking | Loop with fixed caps | "Searches hundreds of sources" |
| Citation | Claim-level entailment against the cited passage | Instruction in the prompt | "Every claim is cited" |
| Review | External signal such as the source text; a separate verifier is my recommendation | Same model rereads | "Verified" |
| Evaluation | Expert-derived rubrics for recall | Holistic judge score | One benchmark number |

## What the numbers say

| Measure | Value | Source and date | Sample and judge | What it does not show |
|---|---|---|---|---|
| Rubrics passed overall, best system (OpenAI o3 deep research) | 45.40% | [Bench II](https://arxiv.org/abs/2601.08536), products late 2025 | 132 tasks, Gemini 2.5 Pro | Later versions; uncertainty |
| Same system: recall, analysis, presentation | 39.98%, 49.85%, 89.16% | same | same | Which missed facts would change a decision |
| Citation accuracy: Perplexity, Gemini, OpenAI | 90.24%, 81.44%, 77.96% | [DeepResearch Bench](https://arxiv.org/abs/2506.11763), 2025 | Gemini 2.5 Flash | Truth of pages; omissions |
| RACE overall: Gemini, OpenAI, Perplexity | 0.489, 0.470, 0.423 | same | Gemini 2.5 Pro | Run to run variance |
| BrowseComp: deep research, GPT-4o browsing, humans | 51.5%, 1.9%, 25.3% | [BrowseComp](https://arxiv.org/html/2504.12516), 2025 | 1,266 questions, short answers | Report writing |
| Fabricated references with no search: GPT-3.5, GPT-4 | 55%, 18% | [Walters and Wilder](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484980/), 2023 | Generated literature reviews | Behaviour with retrieval |

**Why the overall score is so close to recall.** Bench II tasks carry on average 52.9 recall, 12.8 analysis and 5.7 presentation rubrics, and a task's score pools them. Pooling the table's three rates by these counts gives about 45.7% (my arithmetic), near the reported 45.40%; a small gap is expected from averaging per task first. Presentation therefore carries under a tenth of the weight.

**Sampling error.** None of these rows reports an interval. For pass or fail accuracy near 0.5 over $n$ independent questions, the standard error of one system is $\sqrt{0.25/n}$ (1.4 points at $n = 1266$, 5 at $n = 100$), and of an unpaired difference between two systems $\sqrt{0.5/n}$, giving 95% half widths of about 3.9 and 13.9 points. Pairing on the same items narrows this by an amount that cannot be estimated without per-item results; run-to-run and judge variation widen it. The formula is for pass or fail items and does not apply to RACE, a mean of continuous ratios. By analogy only, on 100-task benchmarks I would not read a gap of a few points as a ranking without per-task data.

**Calibration.** A model is calibrated if, among answers given with confidence $c$, a fraction $c$ are right. The usual summary is expected calibration error, which [bins predictions by confidence](https://arxiv.org/html/1706.04599):

$$\mathrm{ECE} = \sum_{m=1}^{M} \frac{|B_m|}{n} \left| \mathrm{acc}(B_m) - \mathrm{conf}(B_m) \right|,$$

with $B_m$ the $m$-th of $M$ bins, $n$ the number of predictions, and acc and conf a bin's accuracy and mean confidence. BrowseComp reports "calibration error" of 69% for GPT-4o (accuracy 0.6%), 82% for GPT-4o with browsing (1.9%) and 91% for the deep research model (51.5%). The text I read does not define the statistic. An ECE arising from overconfidence alone could not exceed mean confidence minus accuracy, at most 48.5% in the last case, so treat these figures as uninterpreted.

**Price.** In December 2026 OpenAI listed US$10 and US$40 per million input and output tokens for [o3-deep-research](https://developers.openai.com/api/docs/models/o3-deep-research.md), and US$2 and US$8 for [o4-mini-deep-research](https://developers.openai.com/api/docs/models/o4-mini-deep-research.md).

**Vendor figures.** Perplexity's [launch page](https://www.perplexity.ai/hub/blog/introducing-perplexity-deep-research) reported 21.1% on Humanity's Last Exam (a hard expert-question benchmark); its [later product page](https://www.perplexity.ai/hub/products/deep-research) gives 36.4% for the "legacy" version and 50.5% for the new one, without saying what changed in the legacy one.

## Disputes and unknowns

**Can a model grade a model?** For: on chat answers, [GPT-4 agreed with human preference](https://arxiv.org/html/2306.05685) about 85% of the time, against 81% agreement between humans. Against: the same study found GPT-4 gave a consistent verdict under swapped answer order only 65.0% of the time with its default prompt (77.5% with examples). The two figures measure different things, agreement with people and stability when the order changes, so a judge can match people often and still flip on many pairs. A [later study](https://arxiv.org/html/2406.07791) of 15 judges and over 150,000 instances found position bias is not random noise, varies by judge and task, and depends strongly on the quality gap between answers. It separates position consistency (same winner after swapping), preference fairness (no favoured slot) and repetition stability (same verdict on rerun). [FACTS Grounding](https://arxiv.org/html/2501.03200) shows judge models disagreeing widely on the same responses (for Gemini 1.5 Flash on its open split, from 80.7% to 91.4% grounded depending on the judge) and reports that models rate their own outputs higher than others do, by 3.23% on average. Pairwise agreement on chat does not license trust in claim-by-claim grading of long reports. A judge score means something when the judge is named and validated against humans on that task.

**Can a model correct itself?** [Huang and colleagues](https://arxiv.org/html/2310.01798) found accuracy dropped for every model on every benchmark they tried under intrinsic self-correction; the sharpest case is GPT-3.5 on CommonSenseQA, 75.8% to 38.1%. Their oracle condition, which uses the true label to decide when to stop revising, gives gains (75.8% to 89.7%); it is an upper bound and cannot be deployed. Earlier positive results used such signals. The finding covers reasoning tasks and 2023 models, not research reports. That a second reviewer helps only when given the sources is my inference, not their experiment.

**Does more compute help?** Anthropic reports that [token usage alone explained 80% of the variance](https://www.anthropic.com/research/multi-agent-research-system) in BrowseComp performance, and that its multi-agent system beat a single agent by 90.2% on an unpublished internal evaluation while using about 15 times the tokens of a chat. The first is a correlation within their evaluation; the second cannot be checked. LangChain's table shows score is not monotone in tokens across configurations. These are compatible: compute may bind within a design and not across designs.

**Do search results transfer between engines?** A [reproduction study](https://arxiv.org/abs/2604.27421) of query reformulation found gains often do not carry across retrievers.

**Open, on the evidence gathered.** How often shipped products cite pages that do not exist. Which search supplier retrieves best. How current products compare on identical tasks with intervals. Whether rubric recall predicts decision quality. What a principled stopping rule would be. How error compounds in long chains: if each of $k$ dependent hops succeeds independently with probability $p$ and there is no recovery, the chain succeeds with $p^k$ (0.59 for $p = 0.9$, $k = 5$; my model). Real agents can backtrack, so measured values should differ, and I found no measurement of the gap.

**How far to trust this report.** The search was one round over eight sub-questions (architectures, evaluation, retrieval, verification, implementations, economics, coordination, trajectory), using web search and direct fetches of vendor pages, papers and repositories, with no formal inclusion criteria: it is not a systematic review. About 99 sources are archived, of which 31 are full texts added for this revision. Sources not read in full may carry conditions their abstracts omit. The classical theory of when to stop looking, value of information and optimal search (Weitzman's "Pandora's box" problem), bears on the stopping question and was not surveyed. No human expert has reviewed this report.

## What to do

**If you use a product.** Use it to gather and draft where lookups chain. Before reading the report, list what you must know to decide, then check which items are answered: that is a manual recall rubric, and recall is where the measured weakness is. Open the source for every claim the decision rests on, and ask separately whether that source is in a position to know.

**If you compare products.** Write rubrics before running anything, run each system more than once on the same tasks, and report unsupported claims, false claims and missed items separately. Small samples bound little: with zero errors in $n$ independent checks the 95% upper bound on the error rate is roughly $3/n$ (the rule of three), so 30 clean claims still allow a rate near 10%.

**If you build one.** In rough order of evidential support: condition queries on findings; rerank search results (two preprints; one of them compares this with buying more reasoning); keep an explicit record of gaps and give each subagent a goal, output format and boundary; verify claims against passages with a component other than the writer; set hard caps in code, since a limit written only in a prompt is a request. Measure recall with expert-derived rubrics before optimising anything else, and validate your judge on a sample graded by hand.

**If you want a research problem.** Three gaps look tractable: a stopping rule with a stated utility that handles the non-myopic structure of multi-hop search; a reward for report writing as cheap and hard to game as exact match is for short answers; and interval estimates for judge-based benchmarks.

**Data and safety.** Queries and uploads go to the provider; this research did not examine retention terms. Retrieved pages can carry instructions aimed at the model ([indirect prompt injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/)), so do not give an agent that reads the open web write access to anything sensitive.

**Revisit** by December 2027, or when a repeatable product comparison with intervals appears.

## Further reading

- [DeepResearch Bench II](https://arxiv.org/abs/2601.08536): read the rubric construction and the per-dimension results.
- [ALCE](https://arxiv.org/html/2305.14627): the clearest definitions of attribution quality.
- [SAFE](https://arxiv.org/html/2403.18802): claim-level factuality with a search tool, and the $F_1@K$ argument.
- [Search-R1](https://arxiv.org/html/2503.09516): the cleanest statement of search as a learned policy.
- [Large language models cannot self-correct reasoning yet](https://arxiv.org/html/2310.01798): how to run the control that matters.
- [Anthropic's engineering account](https://www.anthropic.com/research/multi-agent-research-system): what breaks in delegation.
