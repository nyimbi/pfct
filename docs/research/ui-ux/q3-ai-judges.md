<!-- docs-qa: ignore-file SLOP001 -->
<!-- 'holistic' is the sources' term for whole-design scoring without criteria (FigmaEval, AUV-Bench). -->
# Q3: models as judges and testers of interfaces

Researcher note for sub-question Q3 of `README.md`. Research date: 2026-12-11. Protocol: `DEEP-RESEARCH.md`, `RESEARCH.md`. Register rows: `fragments/q3-sources.yaml` (21 sources) and `fragments/q3-findings.yaml` (F-UIUX-Q3-01 to 20). One prior source reused by id after a sha256 check: `src-judge-bias` (hash 54ac265b... matched).

## Question and framing

**Question.** How reliable are models as judges and testers of interfaces (screenshot judgement, pairwise preference, simulated users, agent usability testing), and which protocols make them more reliable?

**Why it is load-bearing.** `prompts/review.md` step 2 decides *use* and *look* by blind A/B comparison of screenshots or recordings, judged by a model. If models cannot make that call, the reviewer's `ours` verdicts are noise, and the run's definition of done rests on noise.

**Hidden assumptions checked.**

- "Agreement with humans" depends on which humans and which ground truth: crowd perception of a static screen, expert taste, measured task behaviour, or A/B conversion. These give different answers, so every finding below names its ground truth.
- Human ground truth is itself noisy. A judge cannot be held to 100% agreement when two designers agree at kappa 0.1 or alpha 0.25.
- Model generation matters. Most factor-level studies used 2024 models (GPT-4o, Claude 3.5 Sonnet). Four 2026 studies (UXBench, AUV-Bench, FigmaEval, Design Theater) use current models. Where a result exists only for 2024 models, it is labelled so.

**Framings considered.** (1) *Can a model replace the user?* Rejected: no source claims it, and the behavioural studies show it cannot. (2) *For which judgements, under which protocol, is a model good enough to steer a build?* Chosen, because PFCT needs a working reviewer, not a verdict on AI. (3) *Which judge model is best?* Rejected as the main frame: rankings change every release (UXBench shows leadership trading across surfaces), while protocol effects recur across model generations.

## Search lanes

Lane 1: native web search (WebSearch), plus direct fetch with `curl` of arXiv HTML and NN/G pages. Firecrawl search is refused on this network; Firecrawl scrape was used once, for the AIES landing page, which blocks plain fetches with a bot check. All queries 2026-12-11.

| # | Engine | Query (verbatim) | Hits | Kept |
|---|---|---|---:|---|
| 1 | WebSearch | `WiserUI-Bench arXiv 2505.05026 UI design A/B test MLLM` | 10 | src-uiux-q3-wiserui |
| 2 | WebSearch | `UI-Bench arXiv 2508.20410 AI design tools benchmark expert pairwise` | 10 | src-uiux-q3-ui-bench |
| 3 | WebSearch | `UICrit arXiv 2407.08850 LLM UI critique few-shot visual prompting` | 10 | src-uiux-q3-uicrit |
| 4 | WebSearch | `"Design Theater" AIES 2026 LLM design critique` | 10 | AIES page (bot check) |
| 5 | WebSearch | `UXAgent LLM agent simulated usability testing web design arXiv` | 10 | src-uiux-q3-uxagent |
| 6 | WebSearch | `FigmaEval benchmark arXiv` | 11 | src-uiux-q3-figmaeval (id 2611.32321 verified on arxiv.org) |
| 7 | WebSearch | `AUV-Bench arXiv agent usability evaluation benchmark` | 10 | none for AUV-Bench; led to src-uiux-q3-uxbench |
| 8 | WebSearch | `Can LLM agents simulate multi-turn human behavior real online customer behavior data arXiv action prediction accuracy` | 10 | src-uiux-q3-shopping-sim |
| 9 | WebSearch | `Nielsen Norman Group AI prototyping tools study generic designs` | 10 | src-uiux-q3-nng-ai-prototyping |
| 10 | WebSearch | `LLM heuristic evaluation user interface compared to expert evaluators study GPT-4 accuracy` | 10 | src-uiux-q3-gpt4o-heuristic, src-uiux-q3-synthetic-heuristic, src-uiux-q3-gpt4-feedback |
| 11 | WebSearch | `LLM agents usability testing compared with human participants findings overlap study 2025` | 10 | src-uiux-q3-synthetic-cw (UXCascade fetched, then dropped: no human comparison) |
| 12 | WebSearch | `Judging LLM-as-a-judge MT-Bench Chatbot Arena position bias swap agreement 80% human` | 10 | src-uiux-q3-mtbench, src-uiux-q3-position-bias |
| 13 | WebSearch | `UIClip UI design quality relevance model human preferences arXiv 2404.12500` | 10 | src-uiux-q3-uiclip |
| 14 | WebSearch | `UXBench arXiv 2606.16262 interaction-grounded UX judges actionability` | 10 | src-uiux-q3-uxbench |
| 15 | WebSearch | `"Design Theater" generative UI tools rationale implementation arXiv Imteyaz` | 10 | src-uiux-q3-design-theater (arXiv 2607.22928) |
| 16 | arXiv API | `search_query=ti:"Design Theater"` | 0 | none (negative result) |
| 17 | WebSearch | `"AUV-Bench"` | 16 | src-uiux-q3-auv-bench (arXiv 2609.34854) |
| 18 | WebSearch | `Nielsen Norman Group synthetic users AI-simulated participants study compared real users` | 10 | src-uiux-q3-nng-synthetic-users |
| 19 | WebSearch | `multimodal LLM detect accessibility issues from screenshots WCAG accuracy compared with experts arXiv` | 10 | none archived; no screenshot-versus-expert study found |
| 20 | WebSearch | `self-preference bias vision language model judge UI design generated by same model` | 10 | src-uiux-q3-vlm-self-pref, src-uiux-q3-designpref |

PRISMA count: 20 queries, about 200 result links screened by title and snippet; 23 documents fetched; 2 excluded after reading (UXCascade: no comparison with human findings; the AIES landing page: replaced by the arXiv full text of the same paper); 21 archived and cited, plus 1 reused.

## Findings

Credibility follows `DEEP-RESEARCH.md` stage 4: kind `review` (peer-reviewed or preprint research with a stated method), base 0.70, plus 0.10 where the sample is stated. Every arXiv source here states its sample, so 0.80; the NN/G prototyping article states none, so 0.70. Where two independent research groups agree, the finding carries max + 0.10 = 0.90. "Observed" means the source measured it; "inferred" means I derived it.

| Id | Claim | Sources | Cred. | Models (date) | Basis |
|---|---|---|---|---|---|
| Q3-01 | Pairwise judgement of static screenshots agrees with crowd perception about 60% overall: 64 to 69% on aesthetics, 75 to 78% on "interesting", 47 to 51% (chance) on "looks easy to use". General vision models picked the designer-preferred screen at chance (GPT-4V 51.6%). | mllm-ui-judge, uiclip | 0.90 | Claude 3.5 Sonnet, GPT-4o, Llama 3.2, GPT-4V (2024) | observed |
| Q3-02 | Agreement depends on the gap: near chance when humans rate two options close, rising with the gap (text judges: about 70% to nearly 100%). Position bias is driven mostly by the quality gap. | mllm-ui-judge, mtbench, position-bias | 0.90 | 2023 to 2024 | observed |
| Q3-03 | Models cannot tell which of two real UI variants won its A/B test: order-consistent accuracy 15 to 35% against a 25% chance baseline. | wiserui | 0.80 | o1, GPT-4o, Claude 3.5 Sonnet, Qwen2.5-VL, InternVL (2024 to early 2025) | observed |
| Q3-04 | Image pairs carry severe position bias: Claude 3.5 Sonnet picked the A/B winner 86.7% of the time when it was second, 26.1% when first; o1 97.8% and 16.6%. | wiserui, mtbench, position-bias, src-judge-bias | 0.90 | 2024 | observed |
| Q3-05 | An anchored rubric raised agreement with blinded professional designers from 65.6% (holistic) to 71.2% (six dimensions) to 76.6% (22 criteria), scores averaged over three judges and three passes. Few-shot examples raised text-judge order consistency from 65.0% to 77.5%. | figmaeval, mtbench | 0.90 | Claude Opus 5.5, GPT-6.1 Sol, DeepSeek V4.1 Flash (2026); GPT-4 (2023) | observed |
| Q3-06 | Chain of thought, self-refine and multi-agent debate did not raise accuracy at predicting A/B winners; one debate round helped order consistency only by reducing position bias, three rounds hurt. | wiserui | 0.80 | GPT-4o, Claude 3.5 Sonnet | observed |
| Q3-07 | Model heuristic evaluation finds single-screen layout, consistency and text issues and misses cross-screen and global problems, flexibility and efficiency issues, and conventions; it hallucinates some issues. | gpt4o-heuristic, gpt4-feedback, synthetic-heuristic | 0.90 | GPT-4, GPT-4o, Gemini 1.5, Claude 3.5 Sonnet | observed |
| Q3-08 | "Model heuristic evaluation matches or exceeds experts" is contradicted (see Contradictions). | same three | n/a | as above | contradicted |
| Q3-09 | Agents are more competent than people: 15 of 16 agent runs completed every task while 6 of 10 people struggled; agents reported 0.5 to 0.6 failure points per run against 7.5 per person; prompted agents reproduce a real shopper's next action at most 11.7% of the time. | synthetic-cw, shopping-sim, uxagent | 0.90 | GPT-4, Gemini 2.5 Pro, Claude 3 to 3.7 | observed |
| Q3-10 | Asking the walkthrough agent to name likely failure points at each step, with the whole journey in context, moves its findings toward the failure points people hit; single screens without context do not. | synthetic-cw | 0.80 | GPT-4, Gemini 2.5 Pro | observed |
| Q3-11 | Interaction-grounded judging (explore the running UI under a coverage gate, tie each finding to an observed interaction) yields critiques that measurably improve interfaces with 2026 models; blind expert ratings confirm the coarse ranking. Screenshot-only review misses interactional and cross-screen failures. | uxbench, synthetic-heuristic, gpt4-feedback | 0.90 | GPT-5.4, Claude Sonnet 4.6, Gemini 3.1 and others (2026) | observed |
| Q3-12 | The human reference is noisy: expert kappa about 0.1 on heuristic suggestions; single-designer aesthetic ICC 0.33 to 0.43 (three designers 0.64); designer alpha 0.25 on close UI pairs; expert taste correlates only moderately with lay users; expert screen ratings show no correlation (0.007 to 0.023) with app store ratings. | gpt4-feedback, auv-bench, designpref, ui-bench, uicrit | 0.90 | n/a | observed |
| Q3-13 | AI-built interfaces look right at a glance but are generic, and generators' stated rationales are about 25% unimplemented (34% for functional requirements). | nng-ai-prototyping, design-theater | 0.90 | 2025 to 2026 tools incl. Claude, ChatGPT, v0, Bolt | observed |
| Q3-14 | A small model trained on designer pairs and synthetic defects (UIClip, 75.1%) beat general vision models (about 52 to 55%) at choosing the better design. | uiclip | 0.80 | 2024 | observed |
| Q3-15 | 2026 judges are better than the 2024 models in the factor-level studies, but nobody has rerun the ease-of-use or A/B-outcome tasks on them. | figmaeval, uxbench, auv-bench, mllm-ui-judge, wiserui | 0.80 | mixed | inferred, unresolved |
| Q3-16 | 2026 frontier models rank aesthetics about as well as one designer (Spearman 0.55 to 0.57 against single-designer ICC 0.33 to 0.43), but their absolute scores are lenient (GPT-5.4 MAE 0.95 on a 1 to 5 scale, positive on all eight dimensions) until calibrated on designer ratings. | auv-bench | 0.80 | Claude Opus 5, GPT-5.6 Sol, GPT-5.4 (2026) | observed (metrics differ, so "about as well" is inferred) |
| Q3-17 | Telling a clean UI from one with an injected defect is easy (balanced accuracy up to 91.1%, Claude Opus 5), naming the violated principle exactly is not (at most 24.7%), and holistic scores of two Qwen models did not change after injection in 83.5% and 86.4% of cases. | auv-bench | 0.80 | 2026 | observed |
| Q3-18 | Synthetic respondents reproduce headline conclusions but collapse variation (93% of synthetic product managers used UX terminology against 44% of real ones). | nng-synthetic-users, shopping-sim | 0.90 | 2026 platform | observed |
| Q3-19 | Multimodal judges favour their own and sibling models' outputs; an ensemble of different models reduces it. | vlm-self-pref, src-judge-bias, mtbench | 0.90 | 12 MLLMs (2026), GPT-4 | observed for captions and text; inferred for UIs |
| Q3-20 | On close pairs of generated UIs, GPT-5 predicts an individual designer's choice 57.7% of the time; that designer's own few examples help more than 20 times as many pooled ones. | designpref | 0.80 | GPT-5, Gemini 2.5 Pro, Qwen3-VL (2025) | observed |

## What models can and cannot judge

Ground truth named per row. "Close" means two designs that humans rate similarly; "clear" means a large human-rated gap or an injected defect.

| Factor | From screenshots, clear gap | From screenshots, close call | By using the running product | Evidence | Verdict for PFCT |
|---|---|---|---|---|---|
| Aesthetics (holistic) | Good: defect detection up to 91%; ranking about one designer's reliability | Weak: 55 to 69% depending on generation; designers themselves at alpha 0.25 | Not needed | Q3-01, 05, 16, 17, 20 | Judge, with protocol below |
| Aesthetics (which principle is broken) | Weak: exact diagnosis at most 24.7% | Weak | Not tested | Q3-17 | Ask for evidence, verify the named fix |
| Interest, novelty | Best factor in 2024 (75 to 78%), but absolute scores underestimate | Unknown | Not tested | Q3-01 | Weak signal only |
| Clarity, visual hierarchy | 55 to 61% (2024) | Near chance | Better: goal-state clarity is a strong UXBench dimension | Q3-01, 11 | Judge by use, not by look |
| Trust | 59 to 62%; Likert means close to humans (2024) | Unknown | Feedback and trust transparency measured in UXBench | Q3-01, 11 | Supporting signal; deception is a checklist, not a taste call |
| Ease of use | Chance (47 to 51%, 2024) | Chance | Agents complete tasks humans fail; they find failure points only when prompted per step with journey context | Q3-01, 09, 10, 11 | Never from screenshots; measure by doing |
| Accessibility | No study found | No study found | Partly: UXBench treats focus, labels, errors and status messages as interactional | Q3-11; negative result | Measure with tools and keyboard and screen-reader runs, not judgement |
| Behaviour impact (conversion, A/B winner) | Near chance once order is controlled | Near chance | Not tested | Q3-03, 06 | Do not judge; do not claim |
| Single-screen heuristic issues | Good on layout, consistency, text, aesthetic-minimalist | n/a | n/a | Q3-07 | Use as a defect finder, then verify |
| Cross-screen, global, efficiency issues | Poor (43 to 50% of cross-screen violations against experts' 83 to 86%) | n/a | Better when the journey is walked | Q3-07, 10, 11 | Walk the journey |
| Builder's own design rationale | n/a | n/a | About 25% of stated rationales absent from the build | Q3-13 | Never accept; verify in the product |

## Protocols that improve reliability

| Protocol | Effect measured | Evidence | Strength |
|---|---|---|---|
| Judge both orders; a winner only if it wins in both, otherwise a tie | Removes a second-position preference of up to 98% against 17%; reveals that apparent 56 to 60% accuracy is 15 to 35% order-consistent | Q3-04 (wiserui, mtbench) | Strong, two groups |
| Report order-consistent accuracy, not average accuracy | Average accuracy hides position bias | wiserui §5.1.1 | Strong |
| Anchored, fine-grained rubric, scored per design, then compared | Human agreement 65.6% to 71.2% to 76.6% | Q3-05 (figmaeval) | Medium: one study, 2026 judges, pairs with large gaps |
| Several judges from different model families, several passes, averaged | Reduces self and family preference; FigmaEval's 76.6% is a three-judge, three-pass mean | Q3-05, 19 | Medium |
| Few-shot examples close to the case (task and visual similarity) | Text-judge order consistency 65.0% to 77.5%; UI critique quality +55% over zero-shot | mtbench, uicrit | Medium, 2023 to 2024 models |
| The owner's own labelled examples as references | A few personal examples beat 20 times as many pooled ones at predicting one designer | Q3-20 (designpref) | Medium; small absolute gains (57.7% to 58.9% for GPT-5 RAG) |
| Calibrate absolute scores against human ratings before using thresholds | Corrects systematic leniency (MAE 0.95, all positive) | Q3-16 (auv-bench) | Medium |
| Use the running product: explore under a coverage gate and link every finding to an observed interaction | Critiques that measurably improve interfaces; experts confirm the ranking | Q3-11 (uxbench) | Medium-strong, 2026 models |
| Walkthrough agent prompted to name failure points at each step, with the whole journey in context | Findings move toward human failure points; single-screen prompting does not | Q3-10 (synthetic-cw) | Weak-medium: 10 people, two apps |
| Scenario framing and multi-screen instruction for heuristic review | Raised cross-screen findings from none to some; coverage 73 to 77% of a master set | synthetic-heuristic | Weak: prompt tuned on the test apps |
| Only trust verdicts on clear gaps; call close ones even | Agreement near chance on close pairs, high on large gaps | Q3-02 | Strong, three groups |
| Not effective: chain of thought, self-refine, multi-round debate for predicting behaviour | No accuracy gain; three debate rounds worse | Q3-06 (wiserui) | Medium |
| Specialist model trained on designer pairs | 75.1% against about 52% for 2024 general models | Q3-14 | Medium; may be overtaken by 2026 general models |

## Contradictions

1. **Heuristic coverage.** Synthetic heuristic evaluation (GPT-4) covered 73% and 77% of issues against 57% and 63% for five pooled experts (synthetic-heuristic). GPT-4o found only 21.2% of expert issues (gpt4o-heuristic), and GPT-4 alone found 29% of shared violations while experts alone found 62% (gpt4-feedback). Not resolved by averaging. Likely causes: the favourable study built its master set partly from the model's own findings and tuned the prompt on the same apps; the others used experts as the reference. I treat "matches experts" as contradicted and "finds a different, partly overlapping set" as supported.
2. **"Approximators" against "near random".** mllm-ui-judge calls MLLMs useful approximators; wiserui finds them near random. Both hold: the first measures perception of static screens with a mix of gaps, the second measures behavioural outcome of small changes with order controlled. The reconciling variables are ground truth type and gap size.
3. **Position bias "addressed" against "dominant".** MT-Bench reports that GPT-4's position bias can be handled by swapping and that GPT-4 is "less suffered" from it; wiserui finds o1 and Claude 3.5 Sonnet choosing the second image 87 to 98% of the time. Image pairs of near-identical variants are a harder case than text answers, so swapping is necessary but not sufficient.
4. **2024 pessimism against 2026 optimism.** UIClip found GPT-4V at chance on designer pairs; FigmaEval finds 76.6% agreement with 2026 judges. Model generation explains part; pair difficulty explains part (FigmaEval compares outputs of different generator models, often far apart; DesignPref's close pairs leave GPT-5 at 57.7%).

## Gaps

- No 2026 replication of the ease-of-use or A/B-outcome tasks. The core negative results for *use* rest on 2024 models (Q3-15).
- No study measuring model accuracy at judging accessibility from screenshots against experts (query 19).
- No study of self-preference when a model judges interfaces built by its own family (query 20 found captions and text only). PFCT's builder and reviewer are usually the same family, so this is the most relevant unmeasured bias.
- No study comparing agent-found usability problems with real users' problems on the same product at scale; synthetic-cw has 10 people.
- No evidence on judging delight, peak moments or motion from recordings rather than screenshots.

## Quantities

| Quantity | Value | Unit | Source | Date of models |
|---|---|---|---|---|
| Pairwise agreement, all factors | 59.98 / 59.60 / 52.96 | % (Claude 3.5, GPT-4o, Llama 3.2) | mllm-ui-judge Table 4 | 2024 |
| Pairwise agreement, aesthetics | 68.53 / 64.03 | % (Claude 3.5, GPT-4o) | same | 2024 |
| Pairwise agreement, interesting | 78.49 / 75.10 | % | same | 2024 |
| Pairwise agreement, ease of use | 47.01 / 50.99 | % | same | 2024 |
| A/B winner, order-consistent accuracy | 24.22 / 30.11 / 15.56 | % (Claude 3.5, GPT-4o, o1), chance 25 | wiserui Table 2 | 2024 |
| Second-position pick rate when winner is second | 86.67 / 88.33 / 97.78 | % | same | 2024 |
| Rubric effect on human agreement | 65.6 / 71.2 / 76.58 | % (holistic, 6 dims, 22 criteria) | figmaeval Table 3 | 2026 |
| Aesthetic ranking agreement | 0.55 to 0.57 | Spearman | auv-bench | 2026 |
| Single-designer aesthetic reliability | 0.329 to 0.431 | ICC(1,1) | auv-bench | n/a |
| Designer agreement on close UI pairs | 0.25 | Krippendorff's alpha | designpref | n/a |
| Exact aesthetic diagnosis, best model | 24.7 | % | auv-bench | 2026 |
| Clean against degraded detection, best | 91.10 | balanced accuracy % | auv-bench | 2026 |
| Text judge agreement with experts | 85 (humans with humans 81) | % non-tie | mtbench | 2023 |
| Agent next-action accuracy, best prompted | 11.69 | % | shopping-sim | Claude 3.5 Sonnet v2 |
| Failure points found per session | 7.5 people, 0.6 GPT-4, 0.5 Gemini 2.5 | count | synthetic-cw | 2025 |
| GPT-4o share of expert-found issues | 21.2 | % | gpt4o-heuristic | 2024 to 2025 |
| Cross-screen violations found | 43 and 50 (model), 86 and 83 (experts) | % | synthetic-heuristic | GPT-4 |
| Unimplemented stated rationales | 25 (34 functional) | % | design-theater | 2026 tools |

## Decisions

Each decision cites the result, discharges its conditions against PFCT's reviewer, and names what would reverse it.

**D1. *Use* is measured by doing the job, not judged from screenshots.**
Requirement: perceived ease of use from static screens is at chance for 2024 models (Q3-01), and behavioural outcome is at chance with order controlled (Q3-03). Conditions: (1) the reviewer's judgement is pairwise from images or recordings; (2) the property is effort, doubt and mistakes in use. Discharge: `review.md` step 2 *Use* asks exactly this from "screenshots or recordings", so both hold. Derivation: the reviewer must instead run each job in both products and record, per job, steps, decisions, errors, recoveries, dead ends and time to done, plus failure points named at each step by a walkthrough agent with the whole journey in context (Q3-10), and decide *use* from those records. Because agents are more competent than people (Q3-09), an agent finishing a job is necessary, not sufficient: every point where a first-time user could hesitate counts, even if the agent did not. Stop: the sources do not show how many agent runs or personas are enough, and none validates agent findings against real users at scale. Reverse if a 2026 or later study shows order-consistent screenshot accuracy above about 80% against measured task performance.

**D2. *Look* stays pairwise and blind, under a stricter protocol.**
Requirement: protocol effects in Q3-02, 04, 05, 16, 19. Conditions: (1) judging is pairwise; (2) the judge may share a family with the builder; (3) close pairs are common in a run that is chasing a strong benchmark. Discharge: all hold for PFCT. Derivation, the protocol:
- Each pair judged in both orders; `ours` or `theirs` only if both orders agree, else `even`.
- At least two judges, from different model families where the harness has them, none of which built the product, each scoring an anchored rubric per screen before comparing (composition, hierarchy, type, colour, space, rhythm, finish, fit to `aim.md`, each with written anchors), plus a holistic call.
- Full pages and several states per job (empty, loaded, error, narrow), not one hero view.
- A verdict only on a clear gap: when rubric totals are within a small margin or judges split, the verdict is `even`, and `even` is not a pass (as `review.md` already says).
- Absolute rubric scores are never compared with a fixed bar unless calibrated against the owner's own ratings.
Stop: FigmaEval's 76.6% is one study, with mostly large gaps. Reverse if order-consistent agreement on close pairs exceeds the designers' own agreement in a replication.

**D3. *Delight* is not a judged verdict; it is a list of named moments, each checked by use.**
Requirement: "interesting" is the best-judged factor (Q3-01), but nothing measures delight, and designers disagree most on taste (Q3-20). Derivation: the reviewer names concrete moments (a transition that explains state, copy that answers the user's real worry, a default that saves a step) and confirms each by doing it; no `ours` verdict rests on "feels delightful". Reverse if a study validates model judgement of delight against user ratings.

**D4. The landing page is judged on checkable items, never on predicted conversion.**
Requirement: Q3-03, Q3-06. Discharge: `review.md` step 3 already lists checkable items (recognition in the user's words, traceable evidence, smallest next step, deception). Derivation: keep those; forbid "which would convert better" as a reason. Reverse if a model beats chance on order-consistent A/B selection.

**D5. Accessibility and behaviour under failure are executed checks.** No study supports judging them from images; UXBench treats them as interactional (Q3-11). They belong in Q4's executed checks (axe-class scans, keyboard-only runs, screen-reader runs, narrow viewports, slow network).

**D6. Verify, never accept, what the builder says it did.** Q3-13: about a quarter of generators' stated rationales are not in the build. `review.md` already withholds the builder's reasoning; extend this to `catalog.md` claims about design intent: each is checked in the product.

**D7. Calibrate taste to the owner.** Q3-20 and the repository's recent commit on learning the owner's judgement from their edits point the same way: the few pairs the owner has ruled on are the best reference examples for the judge's prompt. Stop: the measured gain is small (1 to 3 points) and from 2025 models.

## Rejected options

- **Single holistic screenshot judge, one order** (the reading of `review.md` most agents would take): rejected by Q3-01, 03, 04.
- **Multi-round debate or self-refine to "think harder" about which design users prefer:** no gain, sometimes loss (Q3-06).
- **Simulated personas as evidence of what users want or do:** reject as evidence; allowed only to generate hypotheses and pilot tasks (Q3-09, 18; UXAgent's own framing).
- **Absolute 1 to 10 design scores with a pass bar:** rejected without calibration (Q3-16).
- **A specialist judge model (UIClip-style):** not adopted. It beat 2024 general models, but 2026 general models with a rubric reach comparable agreement, and PFCT cannot train one per run.
- **Expert heuristic evaluation by a model as a substitute for walking the journey:** rejected for cross-screen and efficiency problems (Q3-07); kept as a single-screen defect finder.

## Negative results

- `AUV-Bench arXiv agent usability evaluation benchmark` found nothing named AUV-Bench; the exact-phrase query `"AUV-Bench"` found it (arXiv 2609.34854). It is an aesthetics benchmark, not a usability one.
- arXiv API title search for "Design Theater" returned 0 entries; web search found arXiv 2607.22928.
- The AIES landing page (ojs.aaai.org) returned a bot check to a plain fetch; the arXiv HTML of the same paper is archived instead.
- No study of model accessibility judgement from screenshots against experts (query 19).
- No study of self-preference for interfaces judged by the builder's model family (query 20).
- UXCascade (arXiv 2601.15777) was fetched and dropped: it evaluates a tool with eight professionals, not agent findings against human findings.

## Depth review

Scores before repair, then after.

| Axis | Before | After | Reason |
|---|---|---|---|
| Specificity | 3 | 3 | Every finding carries numbers, model names, dates and ground truth type. |
| Independence | 2 | 3 | First pass leaned on arXiv benchmark authors; added NN/G (practitioner research, sells no judge or generator), DesignPref and a VLM-bias study from groups outside the UI-judge benchmark set. Two sources disagree openly (heuristic coverage). |
| Corroboration | 1 | 2 | First pass had single-source findings for the 2026 picture (FigmaEval only) and for synthetic users (UXAgent only). Repaired by adding AUV-Bench (2026 aesthetics, calibration, defect detection), NN/G synthetic users, DesignPref (close pairs with GPT-5) and the VLM self-preference study. Still single-source: Q3-06, Q3-10, Q3-14, Q3-16, Q3-17, Q3-20. |
| Contradiction | 3 | 3 | Four contradictions recorded with both sides and a reconciling variable or an unresolved status. |
| Completeness | 2 | 2 | The factor table covers the reviewer's job; accessibility, delight from recordings and same-family self-preference are gaps with no source, recorded, not filled. |
| Actionability | 3 | 3 | Each decision names the protocol change, its measurement and its reversal condition. |

1. **Weakest claim.** D1's premise that 2026 models are still at chance on perceived ease of use from screenshots. The measurement is from 2024 models (Q3-01, Q3-03), and every 2026 study I found improved on 2024 results for other factors. I keep D1 because the decision does not depend on the premise alone: even a good screenshot judge cannot see interactional failures (Q3-11), and agents' over-competence (Q3-09) is a property of the method, not the model generation.
2. **Evidence that would change it.** A 2026 replication of WiserUI-Bench or the MLLM-UI-judge pairwise task with order-consistent accuracy well above chance; a study showing agent-found usability problems match real users' problems on the same product; a study of self-preference on interfaces.
3. **Not checked.** The full appendices of every paper (I read results, methods and limitations sections); papers behind paywalls; the Design Arena and UXCascade results; non-English studies. Time and the protocol's focus on load-bearing claims.
4. **Fixed after asking.** Corroboration was 1: added four sources (AUV-Bench, NN/G synthetic users, DesignPref, VLM self-preference) and their findings Q3-16 to 20; reworded D2 to require judges from different families (from Q3-19) and D7 (from Q3-20); added the close-pair caveat to the FigmaEval figure after DesignPref showed GPT-5 at 57.7% on close pairs.
