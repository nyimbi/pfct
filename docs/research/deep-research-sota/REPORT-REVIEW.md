# Reader review

Report sha256: 38ffbbbe46c6bffa79178c41a58bbe2d42ee197c29ca87cafbfbca57fb524ba3

## What I can now explain

**The object.** A deep research agent is a language model in a loop: it issues searches, reads results, conditions the next query on them, decides when to stop and writes a cited report. ReAct adds free text ("thoughts") to the action space, so the policy is the model sampling the next action from the history of observations and actions.

**The decision problem (the author's framing).** Choose a policy and stopping time to maximise expected report utility minus priced cumulative action cost. The one-step rule fails on multi-hop questions because a search can be worthless alone and valuable only through the search it enables.

**Retrieval.** BM25 sums a saturating, length-normalised term frequency times a relevance weight that reduces to an IDF without judgements. ColBERT sums, over query tokens, the best dot product with any document token. Reciprocal rank fusion sums 1/(k + rank). DPR trains two encoders with a softmax contrastive loss. A reranker rescores the head of the list. RAG marginalises over top-k passages per output (sum of products) or per token (product of sums).

**Control and training.** IRCoT retrieves after each reasoning sentence, FLARE when a drafted token falls below a probability threshold, Adaptive-RAG by a routing classifier, Self-RAG through critique tokens. Search-R1 maximises exact-match reward minus a KL penalty and masks retrieved tokens out of the loss.

**Scoring.** FActScore is atomic-fact precision. SAFE's F1@K combines precision with recall against a quota, and K times F1@K tends to 2S. ALCE uses entailment for citation recall and precision. RACE scores a report as its share of the sum of its own and a reference report's weighted judge scores. Bench II is the share of binary rubrics passed, and pooling its per-dimension rates by rubric count recovers the overall score closely.

**Evidence and limits.** Attribution, truth and coverage differ. The best Bench II system passes about 40% of recall items. Comparisons lack intervals: for pass or fail items at n = 100 an unpaired difference has a 95% half width near 14 points. Judges show position and self-preference bias, and agreement with people is not the same as stability under order swap. Intrinsic self-correction hurt 2023 models on reasoning tasks.

## What I could not understand or answer

No blocking items. The arithmetic I rechecked (BrowseComp rates, Bench II pooling and rubric total, standard errors, the RACE inversions, 0.9^5, the rule of three) holds.

### Minor

1. "Rerank Before You Reason": ETC is defined, but no ETC value and no value of $\alpha$ or $\beta$ is shown, so "moderate reranking is often the cheaper route" rests on attribution alone. Only the two accuracies are visible.
2. "What to do" still places "verify claims against passages with a component other than the writer" in a list ordered by "evidential support". The table now calls a separate verifier "my recommendation", and no experiment shown compares it with the writer checking against the same sources.
3. RACE reference: "a high-quality report chosen for the task" does not say who or what wrote it, so the level that 0.5 represents is still unclear. The sentence also carries two parentheses back to back.
4. Search-R1: the metric and the baselines behind "24%" and "41%" are not given.
5. PPO and GRPO are expanded but how a policy-gradient method updates the policy is not explained.
6. Not explained or only named: "Natural Questions", "gpt-oss-120b", "reasoning effort", "inverted index" (used inside another definition), "evidence graphs".
7. Declared or source-limited gaps: the RACE score scale, the BrowseComp calibration statistic, the MAST denominator, the Argus comparator and metric, value of information and optimal stopping.

Verdict: understandable
