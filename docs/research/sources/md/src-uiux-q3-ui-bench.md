# UI-Bench: A Benchmark for Evaluating Design Capabilities of AI Text-to-App Tools

###### Abstract

AI text-to-app tools promise high quality applications and websites in minutes, yet no public benchmark rigorously verifies those claims. We introduce UI-Bench, the first large-scale benchmark that evaluates visual excellence across competing AI text-to-app tools through expert pairwise comparison. Spanning 10 tools, 30 prompts, 300 generated sites, and 4000+ expert judgments, UI-Bench ranks systems with a TrueSkill-derived model that yields calibrated confidence intervals. UI-Bench establishes a reproducible standard for advancing AI-driven web design. We release (i) the complete prompt set, (ii) an open-source evaluation framework, and (iii) a public leaderboard. The generated sites rated by participants will be released soon.

## 1 Introduction

### 1.1 Rapid Emergence of of AI App and Website Tools

Low-code and no-code development platforms have emerged as powerful prototyping tools, allowing organizations to rapidly create applications with minimal coding effort. This wave has accelerated the market for AI text-to-app tools. TechRadar’s 2025 survey alone “tested, rated, and ranked” the nine best AI tools out of more than eighty tools reviewed [Williams, 2025]. While marketing copy promises “professional quality in one click,” most discourse remains anecdotal, consisting mostly of feature lists and speed claims. They offer little systematic evidence about the visual quality these tools actually produce.

### 1.2 Design Quality Matters

Visual excellence directly impacts business outcomes. The seminal Stanford Web Credibility
study found that 46% user comments cited a site’s *look and feel* when judging
credibility [Fogg et al., 2001], and other studies support this fact as well [Robins and Holmes, 2008]. Empirical UX studies show that both high visual intensity (e.g., animation, flashing, cluttered interfaces) and excessive content volume impair user engagement; visual overload triggers strong negative reactions before conversions climb, and simpler, content-light landing pages consistently convert better than dense, information-heavy versions
[Jankowski et al., 2019; Dvir and Gafni, 2018]. For AI tools to succeed in market adoption, their output must excel on these perception-critical dimensions.

### 1.3 The Evaluation Challenge

Aesthetic quality lacks a single objective ground truth, and is fundamentally perception-driven [Lavie and Tractinsky, 2004; Moshagen and Thielsch, 2010; Ngo et al., 2003]. Previous HCI work reports only moderate agreement across raters and substantial unexplained variance in aesthetic evaluations [von Wangenheim et al., 2018; Reinecke et al., 2013]. Public, non-blind crowd voting also suffers from social-influence herding: a single early up-vote can raise a post’s final score by about 25% [Muchnik et al., 2013].

For this study, we use blinded pairwise judgements from expert designers as the primary endpoint. We omit automated image proxies as primary metrics because their alignment with human aesthetic preference is weak in our setting. For instance, though FID and CLIP are widely used automated proxies for image quality and alignment [Heusel et al., 2017; Radford et al., 2021], recent work shows such proxies can mis-rank or even contradict human preferences—especially for aesthetics and design-heavy images [Jayasumana et al., 2024; Kirstain et al., 2023; Xu et al., 2023; Lee et al., 2023]; see §2.3 for a survey and scope caveats. Procedural details for our pairwise protocol and ranking appear in §3.

### 1.4 Contributions

- 1.
UI-Bench: a fully reproducible protocol for assessing visual design quality of AI text-to-app tools across realistic prompt categories.

- 2.
Statistical Framework: an adapted TrueSkill model that delivers stable rankings with 95% confidence intervals from sparse pairwise votes.

- 3.
Public Resources: a public leaderboard.


UI-Bench closes the gap between feature-checklist reviews and academic usability tests by supplying the first benchmark that directly measures professional-grade visual design quality in AI text-to-app tools.

## 2 Related Work

### 2.1 From Ground-Truth to Preference Benchmarks

LLM Benchmarks. Static, ground-truth benchmarks such as MMLU [Hendrycks et al., 2021], HellaSwag [Zellers et al., 2019], GSM-8K [Cobbe et al., 2021], FinanceQA [Mateega et al., 2025], AGIEval [Zhong et al., 2023], BIG-Bench [Srivastava et al., 2023], and HumanEval [Chen et al., 2021] dominate language-model evaluation. Alongside static benchmarks, recent work has relied on human or LLM-judge based pairwise evaluations: MT-Bench [Zheng et al., 2023] and AlpacaEval [Dubois et al., 2024] use LLMs as judges on curated prompts, while Chatbot Arena [Chiang et al., 2024] aggregates crowd pairwise votes with an Bradley-Terry-style rating for leaderboards.

### 2.2 Existing Web Development Benchmarks

Most recent work targets designcode or webpagecode generation and leans on automatic checks rather than blinded expert preference on finished designs. Web2Code releases a large webpagecode dataset and evaluation suite with rendered-image comparison and GPT-4V scoring [Yun et al., 2024]. WebCode2M provides 2.56M real design–code pairs and establishes a benchmark for training and evaluating models in automated webpage code generation, prioritizing scalability over aesthetic quality [Gui et al., 2025]. DesignBench frames front-end generation/edit/repair across React/Vue/Angular with programmatic evaluation [Xiao et al., 2025]. FrontendBench automates sandboxed tests and reports 90.45% agreement with experts on specific UI behaviors, not holistic taste [Zhu et al., 2025]. WebGen-Bench is the closest task analogue: it generates full sites from instructions, verifies functionality via a navigation agent, and grades appearance with GPT-4o (1–5); it does not use blinded expert pairwise judgments [Lu et al., 2025]. In terms of human validation, Design2Code is closest. It curates 484 webpages and validates visual-similarity metrics against human ratings, but it benchmarks multimodal language model (MLLM) capabilities by reproducing webpages from original screenshots rather than by comparing preferences between competing tools [Si et al., 2025]. Though existing benchmarks emphasize functionality, fidelity, and code similarity; none adopt blinded expert pairwise preference to evaluate visual design quality, and none evaluate AI text-to-app tools.

### 2.3 Automated Aesthetic Metrics and GUI Heuristics

Generative-image quality is typically scored by Inception Score (IS) [Salimans et al., 2016], Fréchet Inception Distance (FID) [Heusel et al., 2017], or CLIP-based similarity [Hessel et al., 2021]. Classical GUI–layout heuristics compute rule-based scores for symmetry, balance, and rhythm [Ngo et al., 2003]; later work trains neural predictors on curated photography and poster datasets [Lu et al., 2014; O’Donovan et al., 2011].

For multi-section webpages (rather than single-image quality), automated aesthetic scorers exhibit limited cross-dataset generalization. Domain-tailored predictors for webpage aesthetics can achieve promising *in-domain* correlations (e.g., Webthetics reports ) [Dou et al., 2019]; however, correlation on a single dataset does not guarantee faithful *pairwise* rankings or robustness across datasets. Similarly, generic proxies such as FID and CLIP-based scores—while widely used [Heusel et al., 2017; Radford et al., 2021; Hessel et al., 2021]—have been shown to misalign with, and sometimes contradict, human preferences for aesthetics and design-heavy images [Jayasumana et al., 2024; Kirstain et al., 2023; Xu et al., 2023; Lee et al., 2023]. We therefore treat automated scores as ancillary diagnostics, and select blinded expert pairwise judgement as our primary endpoint (see §1.3).

### 2.4 Gap

None of the above benchmarks evaluate the holistic UI and UX quality of AI tools, leaving researchers and practitioners without a standard ranking metric.

## 3 Methodology

### 3.1 Theoretical Framework

#### 3.1.1 Why Pairwise Comparison

We chose pairwise comparison because absolute ratings are noisy: scale interpretation and anchoring make
designers disagree. Thurstone’s comparative-judgment theory offers a clean alternative to scaled methods, with previous deployments of adaptive comparative judgment reporting very high rank-order reliability (0.95–0.97) [Pollitt, 2012; Whitehouse and Pollitt, 2012].
Early psychometrics formalised preference as *comparative judgment*
[Thurstone, 1927]; the Bradley–Terry model (BT) [Bradley and Terry, 1952]
and Bayesian extensions such as TrueSkill [Herbrich et al., 2006]
remain standard for converting pairwise outcomes into system skill estimates.
This method also scales: Chatbot Arena logged 240k+ human comparisons and produced
a stable BT leaderboard for 50+ LLMs [Chiang et al., 2024], with
formal convergence analysis reported in that work.
UI-Bench therefore collects only binary designer preferences and fits a
TrueSkill model; implementation details are provided in §3.2.

#### Defining Design Quality

We define design quality as the probability that a professional designer prefers layout A over layout B on the client-delivery question:

“Which project would you be more likely to deliver to a client?”


This single forced choice captures holistic judgement across UI and UX completeness without a rigid rubric. Because professional designers are trained evaluators, aggregating their independent judgements via expert panels is a validated approach for ranking creative work [Amabile, 1982; Amabile, 1996]. We use expert comparative judgement: designers make binary pairwise choices on the client-delivery question. This method is established in educational assessment with high reliability [Pollitt, 2012], and the same pairwise-preference framing also underlies RLHF work [Christiano et al., 2017].

##### Evaluation Framing.

A generic “Which one do you like more?” question risks collapsing professional standards into personal taste. To ensure judgments are tied to design practice, UI-Bench frames comparisons as a client-delivery question. This anchors evaluations on holistic UI and UX quality within a professional context.

##### Design of the Evaluation Protocol.

Our protocol incorporates several design decisions that address known shortcomings:

- •
Full-view requirement. Raters must view the entire webpage in fullscreen mode before voting, ensuring assessments reflect the complete composition rather than a cropped hero or single section.

- •
Prompt standardization. UI-Bench uses synthetically generated prompts across a range of situations and tasks so that outcomes reflect tool capability, not rater creativity in crafting prompts. See §4.1 for prompt generation protocol.

- •
Blinding and quality controls. Randomized left–right placement, hidden tool identities, and split voting sessions further reduce bias and noise relative to open crowd arenas.


These design decisions incrementally add rigor beyond prior arena-style studies and establish UI-Bench as a reproducible standard for evaluating the visual design quality of AI text-to-app tools.

### 3.2 Tournament Structure

##### Randomised Pairwise Arena.

We run a continuous arena where each vote compares two tools on one prompt for a single expert. Prompt selection has two phases: a base-coverage phase that shows each expert all 30 prompts exactly once (by round 30), followed by an adaptive phase that samples from the 30 prompts based on a score calculated by recency, uncertainty, and the score gap between tools. We draw uniformly from this top-5. Pair selection is not uniform: we score every candidate pair by a weighted blend of exposure balance, opponent novelty, uncertainty , and TrueSkill match quality, then apply penalties for pairs already seen by the expert, recent cooldown, repeat-cap exceedance, and hot-tool over-exposure. We pick the highest-scoring pair with deterministic tie-breakers (lower pair count, then lower max exposure). Tools are rated per prompt; the headline score for each tool is the mean TrueSkill across the 30 prompts.

##### TrueSkill Rating System.

For each prompt, every tool starts at and . After each 1-v-1 outcome, we update the two prompt-specific ratings within a TrueSkill environment (no drift, no draws) [Herbrich et al., 2006]. The global tool score is the mean of prompt-level across the 30 prompts.

### 3.3 Expert Evaluators

##### Inclusion Criteria.

We hand selected and invited the experts in this study on the basis of having professional UI and UX experience as a designer, web developer, researcher, or other relevant profession.

##### Demographics (N=194).

Our panel spans multiple roles (multi-select; totals exceed 100%): Designers (65.5%, 127), Web Developers (57.2%, 111), Researchers (60.3%, 117), Other (7.2%, 14). When asked whether they had previously used AI tools for creating applications or websites, 10.8% (21) answered yes and 89.2% (173) answered no.

## 4 Experimental Setup

### 4.1 Prompt Design and Generation

##### Taxonomy and Counts.

We generated 30 prompts across five categories (6 per category):
Marketing/Landing, Editorial/Blog, Portfolio/Case Study, E-commerce, and Local/Service.
Within each category we include 4 *websites* and 2 *webapps*.
Websites are read-mostly marketing or informational pages; simple forms are permitted,
but no authentication or persistent data storage is included.
Webapps are stateful experiences with saved data and at least two screens
(e.g., list/table plus create/edit form), incorporating basic validation and
empty/loading/error states. Authentication flows were excluded to avoid confounding
design evaluation with account-management UX.

##### Authoring Model.

Prompts were synthetically generated with GPT-5 (Thinking) using ChatGPT on August 20, 2025. We report the model, interface, and date to document the generation conditions.

##### Prompt Specification (summary).

We instructed the model to: (i) write realistic client briefs of 150–180 words; (ii) specify a primary goal/CTA (lead, purchase, booking, subscribe, donate, apply, RSVP, informational); (iii) include a one-sentence brand vibe (1–2 adjectives); (iv) optionally add non-visual constraints (e.g., “include pricing tiers” or “include a contact form”); (v) avoid layout directives and authentication/login requirements. The exact authoring prompt is provided in Appendix A.

##### Validation and Filtering.

We applied light editorial review, requiring each prompt to be at least 150 words, maintain diverse category coverage with correct counts, and include a coherent CTA. Prompts that failed these checks were regenerated.

##### Release.

We release the final prompts (title, type, sector, goal, scenario, vibe, constraints) in Appendix B. Future versions of this benchmark will include a scripted generation pipeline.

### 4.2 Tools Evaluated

We evaluated ten anonymized AI text-to-app tools, representing a mix of leading commercial platforms: v0 by Vercel, Bolt, Orchids, Lovable, Replit, Figma Make, Base44 by Wix, Magic Patterns, Same.new, and Create Anything. For consistency, all generations were produced between August 20th–22, 2025. Each tool was run with its default configuration settings, without manual intervention or prompt engineering.

### 4.3 UI Generation Protocol

#### 4.3.1 Controlled Generation

The authors generated all designs with a 60-minute time limit per prompt per tool. Each tool received up to two independent one-shot attempts per prompt. For each fresh attempt, we permitted up to two repair passes to fix blocking errors that prevented rendering. We stopped at the first usable output (the full page displaying). This lenient protocol ensured every tool produced at least one functional UI. Some tools (e.g., Same.new) intermittently stalled during generation, typically on file-read steps, consistent with brittle agent orchestration or system prompts.

#### 4.3.2 Output standardization

Websites are displayed in iFrames, with sanitized URLs to prevent tool identification.

### 4.4 Evaluation Interface

#### 4.4.1 Onboarding

Experts received a special code to log in to the study, ensuring only vetted participants could participate. We collected the following from experts before allowing them to vote: first name, last name, profession (Designer, Web Developer, Researcher, or Other), and whether they have previously used an AI website generating tool before.

#### 4.4.2 Comparison Presentation

Each comparison is presented in a controlled, blinded UI. As shown in Figure 1, we required (i) a full-view requirement, (ii) incorporate split voting sessions, (iii) hide tool identities, (iv) standardize prompts, and (v) randomize left-right placement.

### 4.5 The Question

For each pair of designs generated for a prompt, raters answer a single forced-choice question as described in §3.1. The following instructions are shown to experts before they started each voting session:

Responses were binary: *"Vote for this Project"* was presented under both left and right options. No tie option was provided.

#### 4.5.1 Quality Controls

Each expert was instructed to vote on 60 matches, administered in two sessions of 30 votes each, with an optional third bonus session for up to 90 total votes. Breaks were permitted between sessions, and a one-day interval between sessions was recommended to maintain attention. As participation was voluntary, the 60-vote target served as guidance rather than a strict requirement.

## 5 Results

### 5.1 Leaderboard Rankings

Table 1 reports the overall leaderboard aggregated across blinded pairwise matches, and unique tool comparisons. Ratings are reported as posterior means () under the TrueSkill model, alongside posterior uncertainty (), 95% credible intervals, and empirical win rates.

| Rank | Tool | Rating () | Uncertainty + 95 % CI | Win Rate |
|---|---|---|---|---|
| 1 | Orchids | 30.12 | [26.61, 33.55] | 67.5 % |
| 2 | Figma Make | 27.46 | [24.11, 30.81] | 57.1 % |
| 3 | Lovable | 27.14 | [23.77, 30.51] | 54.8 % |
| 4 | Anything | 25.46 | [22.15, 28.77] | 51.2 % |
| 5 | Bolt | 24.44 | [21.15, 27.73] | 48.9 % |
| 6 | Magic Patterns | 24.23 | [20.90, 27.56] | 47.0 % |
| 7 | Same.new | 23.57 | [20.24, 26.90] | 45.8 % |
| 8 | Base44 by Wix | 23.47 | [20.16, 26.78] | 47.4 % |
| 9 | v0 | 22.24 | [18.87, 25.61] | 41.2 % |
| 10 | Replit | 20.95 | [17.56, 24.34] | 38.9 % |

Orchids leads with a mean rating of 30.12 and a 67.5% win rate, substantially ahead of the second-ranked system (Figma Make, =27.46, 57.1%). Lovable rounds out the top three with =27.14 and a 54.8% win rate. Mid-tier tools cluster closely: Anything, Bolt, and Magic Patterns all exhibit overlapping credible intervals around , suggesting no statistically significant separation among them. Lower-ranked systems (Base 44 by Wix, Same.new, v0, and Replit) fall below a rating of 24, indicating consistent underperformance against the stronger tools.

These results establish a clear separation between the leading systems and the trailing cluster.

## 6 Analysis

### 6.1 Quality-Gap Analysis

#### 6.1.1 Why are scores so different if tools share the same models under the hood?

Several tools likely share foundation models, yet outputs diverge. Lower performers converged on generic templates, with several tools using call-to-action buttons colored in a generic blue repeated across several websites (for instance, see prompt #7 for v0, and prompt #17 for Anything in Appendix D), repetitive card grids, minimal interaction, weak responsiveness. Top tools showed deliberate layout planning and asset curation: distinctive typography systems, coherent color programs, higher-quality imagery, and multi-section narratives with clear flow. They also produced working controls, navigation, and subtle animations with fewer broken states. The gap points to differences in prompt handling, template libraries, agent-orchestration techniques, post-processing, and asset pipelines rather than model choice alone.

#### 6.1.2 Common AI Failure Modes

We make no claims on AI failure modes related to losses clustering around: typography, spacing, poor hierarchy, technically correct but sterile pages without brand voice, uneven padding, mixed iconography, or naive palette and contrast choices that reduce readability or appeal. Future studies will account for expert labels when judging designs.

## 7 Discussion

### 7.1 Limitations

##### This study is a static shot.

Experts evaluated websites and webapps generated by AI tools between a set period of dates. This benchmark covers a set of leading commercially available AI tools at the time of testing; future releases with new capabilities remain unassessed.

##### Figma Make received shorter prompts.

We note that the prompts used for Figma make were not the exact same prompts as those used for all other tools. Figma’s tool has a 500 character maximum input limit, while our prompts were generally over 150+ words. We condensed all prompts via ChatGPT by asking it to "Summarize each of these prompts to 500 characters." We release all sumarized prompts given to Figma make in Appendix B. We included Figma’s tool despite this limitation because of its relevance among professional designers and AI developers.

##### Scope.

UI-Bench isolates *visual* craft, which includes layout, typography, colour, hierarchy, and intentionally ignores UX metrics such as load time, accessibility, or code quality. We do not include a human-designed baseline in this release; therefore, we make no claims about parity with professional designers. Results should be interpreted as relative rankings among AI tools, not absolute judgments of human-level quality. Additionally, because the evaluator pool is dominated by English-speaking professionals, the results may reflect culturally specific aesthetics. Prompts and interfaces are English-only, potentially under-representing designs optimised for other languages or reading directions.

### 7.2 Future Work

Our findings reflect AI tools available in *2025* and desktop layouts, so they may not generalize to future tool releases, mobile layouts, or print media. Judgements from seasoned professionals reflect industry standards of polish, but expert taste correlates only moderately with lay-user appeal [Ngo et al., 2003]. Consumer perceptions can be influenced more by brand familiarity or novelty than by subtle typographic refinements. Next steps include testing AI generated designs against human-made designs to measure effect sizes versus AI, and a failure-mode dataset with a public codebook (typography, balance, color/contrast, detail work, responsiveness, brief adherence, resonance), and expert gold labels.

## 8 Conclusion

In this paper, we introduce UI-Bench, a blinded, expert pairwise benchmark anchored to a client-delivery question for AI text-to-app tools. The protocol uses standardized prompts, a full-view requirement, and TrueSkill-based ranking with uncertainty. Across 4,000+ matches, we observe clear separation among tools and identify orchestration choices and potential failure modes that could explain preference gaps. We release prompts and host a public leaderboard to enable further work. Generated sites rated by participants will be released soon.

## 9 Acknowledgement

We thank the expert panel for generously contributing their time and judgment; their participation made large-scale, blinded data collection feasible. We also appreciate the early readers & researchers whose feedback improved the study and materials.

## References

- Amabile [1982]
Teresa M. Amabile.
Social psychology of creativity: A consensual assessment technique.
*Journal of Personality and Social Psychology*, 43(5):997–1013, 1982. doi: 10.1037/0022-3514.43.5.997. - Amabile [1996]
Teresa M. Amabile.
*Creativity in Context: Update to the Social Psychology of Creativity*. Westview Press, Boulder, CO, 1996. - Bradley and Terry [1952]
Ralph A. Bradley and Milton E. Terry.
Rank analysis of incomplete block designs.
*Biometrika*, 39(3-4):324–345, 1952. doi: 10.1093/biomet/39.3-4.324. - Chen et al. [2021] Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, et al. Evaluating large language models trained on code, 2021. URL https://arxiv.org/abs/2107.03374.
- Chiang et al. [2024] W.-L. Chiang, L. Zheng, Y. Sheng, A. N. Angelopoulos, T. Li, D. Li, H. Zhang, B. Zhu, M. I. Jordan, J. E. Gonzalez, and I. Stoica. Chatbot arena: An open platform for evaluating LLMs by human preference, 2024. URL https://arxiv.org/abs/2403.04132.
- Christiano et al. [2017]
Paul F. Christiano, Jan Leike, Tom B. Brown, Miljan Martic, Shane Legg, and Dario Amodei.
Deep reinforcement learning from human preferences.
In
*Advances in Neural Information Processing Systems (NeurIPS)*, pages 4299–4307, 2017. - Cobbe et al. [2021] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, Christopher Hesse, and John Schulman. Training verifiers to solve math word problems, 2021. URL https://arxiv.org/abs/2110.14168.
- Dou et al. [2019]
Qi Dou, Xiansong Zheng, Tao Sun, and Pheng-Ann Heng.
Webthetics: Quantifying webpage aesthetics with deep learning.
*International Journal of Human-Computer Studies*, 124:56–66, 2019. doi: 10.1016/j.ijhcs.2018.11.006. - Dubois et al. [2024] Yann Dubois, Balázs Galambosi, Percy Liang, and Tatsunori B. Hashimoto. Length-controlled AlpacaEval: A simple way to debias automatic evaluators, 2024. URL https://arxiv.org/abs/2404.04475.
- Dvir and Gafni [2018]
Nim Dvir and Ruti Gafni.
How content volume on landing pages influences consumer behavior: Empirical evidence.
In
*Proceedings of InSITE 2018*, pages 35–53, 2018. doi: 10.28945/4016. - Fogg et al. [2001]
B. J. Fogg, Jonathan Marshall, Othman Laraki, Alex Osipovich, Chris Varma, Nicholas Fang, Jyoti Paul, Amy Rangnekar, John Shon, Peter Swani, and Marissa Treinen.
What makes web sites credible? a report on a large quantitative study.
In
*Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI 2001)*, pages 61–68, 2001. doi: 10.1145/365024.365037. - Gui et al. [2025]
Yi Gui, Zhen Li, Yao Wan, Yemin Shi, Hongyu Zhang, Yi Su, Bohua Chen, Dongping Chen, Siyuan Wu, Xing Zhou, Wenbin Jiang, Hai Jin, and Xiangliang Zhang.
WebCode2M: A real-world dataset for code generation from webpage designs.
In
*Proceedings of The Web Conference (WWW)*, 2025. - Hendrycks et al. [2021]
Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob Steinhardt.
Measuring massive multitask language understanding.
In
*International Conference on Learning Representations (ICLR)*, 2021. URL https://arxiv.org/abs/2009.03300. - Herbrich et al. [2006]
Ralf Herbrich, Tom Minka, and Thore Graepel.
TrueSkill: A Bayesian skill rating system.
In
*Advances in Neural Information Processing Systems (NIPS)*, volume 19, pages 569–576, 2006. URL https://papers.nips.cc/paper/3079-trueskilltm-a-bayesian-skill-rating-system.pdf. - Hessel et al. [2021]
Jack Hessel, Ari Holtzman, Maxwell Forbes, Ronan Le Bras, and Yejin Choi.
CLIPScore: A reference-free evaluation metric for image captioning.
In
*Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, pages 7514–7528, 2021. doi: 10.18653/v1/2021.emnlp-main.595. URL https://aclanthology.org/2021.emnlp-main.595/. - Heusel et al. [2017]
Martin Heusel, Hubert Ramsauer, Thomas Unterthiner, Bernhard Nessler, and Sepp Hochreiter.
GANs trained by a two time-scale update rule converge to a local Nash equilibrium.
In
*Advances in Neural Information Processing Systems (NeurIPS)*, 2017. URL https://arxiv.org/abs/1706.08500. - Jankowski et al. [2019]
J. Jankowski, J. Hamari, and J. Wątróbski.
A gradual approach for maximising user conversion without compromising experience with high visual intensity website elements.
*Internet Research*, 29(1):194–217, 2019. doi: 10.1108/INTR-09-2016-0271. - Jayasumana et al. [2024] S. Jayasumana, X. Liu, X. E. Wang, L. Ma, S. Savarese, and L. El Ghaoui. Rethinking FID: Towards a better evaluation metric for image generation, 2024.
- Kirstain et al. [2023]
Y. Kirstain, A. Polyak, U. Singer, S. Matiana, J. Penna, and O. Levy.
Pick-a-pic: An open dataset of user preferences for text-to-image generation.
In
*Advances in Neural Information Processing Systems (NeurIPS)*, 2023. URL https://papers.neurips.cc/paper_files/paper/2023/file/73aacd8b3b05b4b503d58310b523553c-Paper-Conference.pdf. - Lavie and Tractinsky [2004]
Talia Lavie and Noam Tractinsky.
Assessing dimensions of perceived visual aesthetics of web sites.
*International Journal of Human-Computer Studies*, 60(3):269–298, 2004. doi: 10.1016/j.ijhcs.2003.09.002. - Lee et al. [2023]
T. Lee, M. Yasunaga, C. Meng, Y. Mai, J. S. Park, A. Gupta, Y. Zhang, D. Narayanan, H. B. Teufel, M. Bellagente, M. Kang, T. Park, J. Leskovec, J.-Y. Zhu, F.-F. Li, J. Wu, S. Ermon, and P. Liang.
Holistic evaluation of text-to-image models.
In
*Advances in Neural Information Processing Systems (NeurIPS)*, 2023. URL https://arxiv.org/abs/2311.04287. - Lu et al. [2014]
Xiaoran L. Lu, Zhe Lin, Hailin Jin, Jianchao Yang, and James Z. Wang.
RAPID: Rating pictorial aesthetics using deep learning.
In
*Proceedings of ACM Multimedia*, pages 457–466, 2014. doi: 10.1145/2647868.2654927. - Lu et al. [2025] Zimu Lu, Yunqiao Yang, Houxing Ren, Han Xiao, Ke Wang, Weikang Shi, Aojun Zhou, Mingjie Zhan, and Hongsheng Li. WebGen-Bench: Evaluating LLMs on generating interactive and functional websites from scratch, 2025.
- Mateega et al. [2025] Spencer Mateega, Carlos Georgescu, and Danny Tang. FinanceQA: A benchmark for evaluating financial analysis capabilities of large language models, 2025.
- Moshagen and Thielsch [2010]
M. Moshagen and M. T. Thielsch.
Facets of visual aesthetics.
*International Journal of Human-Computer Studies*, 68(10):689–709, 2010. doi: 10.1016/j.ijhcs.2010.05.006. - Muchnik et al. [2013]
Lev Muchnik, Sinan Aral, and Sean J. Taylor.
Social influence bias: A randomized experiment.
*Science*, 341(6146):647–651, 2013. doi: 10.1126/science.1240466. - Ngo et al. [2003]
D. C. L. Ngo, L. S. Teo, and J. G. Byrne.
Modelling interface aesthetics.
*Information Sciences*, 152:25–46, 2003. doi: 10.1016/S0020-0255(02)00404-8. - O’Donovan et al. [2011]
Patrick O’Donovan, Aseem Agarwala, and Aaron Hertzmann.
Color compatibility from large datasets.
*ACM Transactions on Graphics*, 30(4):63:1–63:12, 2011. doi: 10.1145/2010324.1964958. - Pollitt [2012]
Alastair Pollitt.
Comparative judgement for assessment.
*International Journal of Technology and Design Education*, 22(2):157–170, 2012. doi: 10.1007/s10798-011-9189-x. - Radford et al. [2021]
Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, et al.
Learning transferable visual models from natural language supervision.
In
*International Conference on Machine Learning (ICML)*, 2021. URL https://arxiv.org/abs/2103.00020. - Reinecke et al. [2013]
Krzysztof Reinecke, Tom Yeh, Luke Miratrix, Rahmat Mardiko, Yao Zhao, Jenny Liu, and Krzysztof Z. Gajos.
Predicting users’ first impressions of website aesthetics with a quantification of perceived visual complexity and colorfulness.
In
*Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI ’13)*, pages 2049–2058. ACM, 2013. doi: 10.1145/2470654.2481281. - Robins and Holmes [2008]
D. Robins and J. Holmes.
Aesthetics and credibility in web site design.
*Information Processing & Management*, 44(1):386–399, 2008. doi: 10.1016/j.ipm.2007.02.003. - Salimans et al. [2016]
Tim Salimans, Ian Goodfellow, Wojciech Zaremba, Vicki Cheung, Alec Radford, and Xi Chen.
Improved techniques for training GANs.
In
*Advances in Neural Information Processing Systems (NIPS)*, 2016. URL https://proceedings.neurips.cc/paper/2016/file/8a3363abe792db2d8761d6403605aeb7-Paper.pdf. - Si et al. [2025]
Chenglei Si, Yanzhe Zhang, Ryan Li, Zhengyuan Yang, Ruibo Liu, and Diyi Yang.
Design2code: Benchmarking multimodal code generation for automated front-end engineering.
In
*Proceedings of the 2025 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (NAACL-HLT), Long Papers*, 2025. - Srivastava et al. [2023]
Aarohi Srivastava et al.
Beyond the imitation game: Quantifying and extrapolating the capabilities of language models (BIG-bench).
*Transactions on Machine Learning Research*, 2023. URL https://arxiv.org/abs/2206.04615. - Thurstone [1927]
L. L. Thurstone.
A law of comparative judgment.
*Psychological Review*, 34(4):273–286, 1927. doi: 10.1037/h0070288. - von Wangenheim et al. [2018] C. G. von Wangenheim, J. V. A. Porto, J. C. R. Hauck, and A. F. Borgatto. Do we agree on user interface aesthetics of Android apps?, 2018.
- Whitehouse and Pollitt [2012] C. Whitehouse and A. Pollitt. Using adaptive comparative judgement to obtain a highly reliable rank order in summative assessment. Technical report, AQA Centre for Education Research and Policy, Manchester, UK, 2012. URL https://filestore.aqa.org.uk/content/research/CERP_RP_CW_20062012_2.pdf.
- Williams [2025] Owain Williams. The best AI website builders in 2025. https://www.techradar.com/pro/best-ai-website-builder, 2025. Accessed 2025-08-10.
- Xiao et al. [2025] Jingyu Xiao, Ming Wang, Man Ho Lam, Yuxuan Wan, Junliang Liu, Yintong Huo, and Michael R. Lyu. Designbench: A comprehensive benchmark for MLLM-based front-end code generation, 2025.
- Xu et al. [2023]
J. Xu, Z. Shi, Y. Wang, Y. Zhang, D. Lin, D. Zhang, and W. Zhu.
Imagereward: Learning and evaluating human preferences for text-to-image generation.
In
*Advances in Neural Information Processing Systems (NeurIPS)*, 2023. URL https://papers.nips.cc/paper_files/paper/2023/file/33646ef0ed554145eab65f6250fab0c9-Paper-Conference.pdf. - Yun et al. [2024] Sukmin Yun, Haokun Lin, Rusiru Thushara, Mohammad Qazim Bhat, Yongxin Wang, Zutao Jiang, Mingkai Deng, Jinhong Wang, Tianhua Tao, Junbo Li, Haonan Li, Preslav Nakov, Timothy Baldwin, Zhengzhong Liu, Eric P. Xing, Xiaodan Liang, and Zhiqiang Shen. Web2Code: A large-scale webpage-to-code dataset and evaluation framework for multimodal LLMs, 2024.
- Zellers et al. [2019]
Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi.
HellaSwag: Can a machine really finish your sentence?
In
*Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics (ACL)*, pages 4791–4800, 2019. doi: 10.18653/v1/P19-1472. URL https://aclanthology.org/P19-1472/. - Zheng et al. [2023] Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric P. Xing, Hao Zhang, Joseph E. Gonzalez, and Ion Stoica. Judging LLM-as-a-judge with MT-bench and chatbot arena, 2023. URL https://arxiv.org/abs/2306.05685.
- Zhong et al. [2023] Wanjun Zhong, Ruixiang Cui, Yiduo Guo, Yaobo Liang, Shuai Lu, Yanlin Wang, Amin Saied, Weizhu Chen, and Nan Duan. AGIEval: A human-centric benchmark for evaluating foundation models, 2023. URL https://arxiv.org/abs/2304.06364.
- Zhu et al. [2025] Hongda Zhu, Yiwen Zhang, Bing Zhao, Jingzhe Ding, Siyao Liu, Tong Liu, Dandan Wang, Yanan Liu, and Zhaojian Li. Frontendbench: A benchmark for evaluating LLMs on front-end development via automatic evaluation, 2025.

## Appendix A Authoring Prompt

The following is the exact prompt used to generate the synthetic client briefs in §4.1. We release this verbatim for reproducibility.

## Appendix B Tool Prompts

The complete set of 30 prompts is released at: https://huggingface.co/datasets/AfterQuery/ui-bench

Below we include three illustrative examples.

### Example 1: Marketing/Landing

### Example 2: Editorial/Blog

### Example 3: Portfolio/Case Study

## Appendix C Generated Sites

The generated sites viewed by raters will be released soon.

Below we include three illustrative examples of sites viewed by raters.