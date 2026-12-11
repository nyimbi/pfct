# UXBench: Measuring the Actionability of LLM-Generated UX Critiques

UXBench: Measuring the Actionability of LLM-Generated UX Critiques

* Corresponding author: xzhang33@nd.edu.

## 1 Introduction

LLMs are increasingly used not only to generate code and interface mockups but also to review existing interfaces, diagnose usability problems, and propose repairs (Beltramelli, 2017; Si et al., 2025; Wu et al., 2024b; Duan et al., 2024). This shift makes UX judgment a natural target for model evaluation (Liu et al., 2023; Zheng et al., 2023). Recent work further extends this direction from static UI generation and critique to LLM-assisted usability testing, simulated user studies, and automated UX flaw detection (Lu et al., 2025b; Calvano et al., 2025; Gao et al., 2026). A useful judge should browse a page, recognize when users cannot infer the current state or next action, identify missing feedback or recovery paths, and communicate these issues in a form developers can act on (Parlakkılıç, 2021; Shneiderman, 1983). Yet it remains unclear whether current frontier models are reliable UX judges, or whether models that appear similar in general capability produce equally actionable critiques. As illustrated in Figure 1, we study UX judging as an interaction-grounded evaluation problem: both human and LLM judges must inspect the running interface, exercise controls, observe feedback, and turn the resulting evidence into actionable critique.

Evaluating this capability is difficult because web UX is not fully visible from a screenshot or a static DOM snapshot. Many usability failures are interactional: a disabled control may have no explanation, a form may silently reject input, a destructive action may hide its consequences, or a mobile layout may collapse into an unusable state. Recent studies of digital forms and responsive interfaces show that usability depends on input organization, validation behavior, editing flow, and cross-device layout behavior, rather than only on the first rendered view (Iftikhar et al., 2020; Breitmayer et al., 2024; Parlakkılıç, 2021). Accessibility work similarly treats labels, error identification, focus behavior, status messages, and dynamic content changes as properties that must remain perceivable during interaction (World Wide Web Consortium (W3C), 2024; Mehralian et al., 2025). A judge that only inspects the first rendered view can therefore produce fluent but weakly grounded criticism. Reliable UX judging requires evidence collection: the model must exercise controls, observe state transitions, test error and recovery paths, and tie each finding to concrete behavior in the running interface.

Existing benchmarks only partially cover this setting. Web and GUI agent benchmarks typically measure whether an agent can complete user tasks in a browser or operating-system environment (Deng et al., 2023; Zhou et al., 2024; Koh et al., 2024; He et al., 2024; Xie et al., 2024; Cheng et al., 2024), while UI generation benchmarks evaluate whether models can synthesize interfaces from textual or visual specifications (Beltramelli, 2017; Si et al., 2025; Yun et al., 2024). Screenshot-level preference and design-evaluation setups can compare visual appeal or layout quality, or region-level design critiques (Wu et al., 2024a; Duan et al., 2024), but they do not isolate whether a model can produce interaction-grounded UX reports whose recommendations lead to better interfaces. As a result, the community lacks a controlled benchmark for measuring the actionability and reliability of LLM-generated UX critique across the heterogeneous product surfaces that users encounter in practice.

We introduce UXBench, a benchmark for evaluating LLMs as interaction-grounded UX judges. UXBench consists of local-first runnable web fixtures implemented as static HTML/CSS/JavaScript bundles, removing live-site drift from A/B tests, personalization, backend failures, and third-party outages. The benchmark spans ten surface families—from landing pages and checkout flows to dashboards, chatbot interfaces, and mobile micro-UIs. Within each family, UXBench pairs real-product anchors with independently authored synthetic siblings: anchors preserve recognizable interaction patterns, while siblings vary branding, text, layout, and visual identity so that models must judge the interface in front of them rather than recall memorized impressions of familiar products.

Each UXBench run evaluates a judge model through a coverage-gated browser trajectory. The model prescans the fixture, forms an exploration plan, then repeatedly observes the rendered page, takes user-like actions, and inspects the resulting feedback. A coverage gate prevents premature termination: if the model attempts to stop before collecting sufficient evidence, the environment returns the unmet conditions and resumes exploration. After the trajectory, the model produces an evidence-grounded UX report over seven rubric dimensions. To measure whether the critique is actionable rather than merely plausible, UXBench passes the report to a fixed repair agent that edits the fixture while preserving the original product intent, brand identity, and interaction semantics. The repaired interface is then scored under a fixed evaluator, turning report actionability into a comparable signal.

We evaluate eight frontier models with two complementary protocols: an automated sweep and a blind human validation study. Across both, UXBench reveals that UX judging is neither saturated nor one-dimensional: repair lift varies meaningfully across models, rubric-level signatures diverge, fixture-level reliability differs even among similarly ranked models, and the leading model changes across product-surface categories.

Our contributions are threefold:

We formulate LLM-based UX judging as an interaction-grounded, report-conditioned repair evaluation problem, where the quality of a judge is measured by whether its evidence-backed critique supports downstream interface improvement.

We introduce UXBench, a local-first suite of runnable web fixtures spanning ten product-surface families, with real anchors, synthetic siblings, coverage-gated browser exploration, and evidence-grounded UX reporting.

We evaluate eight frontier models under automated and human protocols, showing that UX judge models differ in report actionability, rubric-level strengths, fixture-level reliability, and surface-conditioned competence.

## 2 Related Work

### 2.1 Web and GUI Agent Benchmarks

Recent web and GUI agent benchmarks evaluate whether language and multimodal agents can perceive interface state, act in interactive environments, and complete user-specified tasks. Early controlled platforms such as World of Bits and MiniWoB/MiniWoB++ established web interaction as a measurable learning problem, while later benchmarks extend the setting to realistic websites, visual web environments, enterprise software, desktop operating systems, and mobile devices. Collectively, Mind2Web, WebArena, VisualWebArena, WebVoyager, SeeClick, OSWorld, WorkArena, BrowserGym, WebLINX, Android in the Wild, AndroidWorld, and GUIOdyssey measure abilities such as instruction following, multi-step navigation, visual grounding, desktop control, conversational web interaction, and cross-app mobile operation (Shi et al., 2017; Liu et al., 2018a; Deng et al., 2023; Zhou et al., 2024; Koh et al., 2024; He et al., 2024; Cheng et al., 2024; Xie et al., 2024; Drouin et al., 2024; Chezelles et al., 2025; Lù et al., 2024; Rawles et al., 2025; Rawles et al., 2023; Lu et al., 2025a). These benchmarks make interaction a central evaluation object, but their success criteria are usually task completion, final-state correctness, or action accuracy. In contrast, UXBench studies a different capability: the model is not asked to complete a user task, but to inspect a running interface, gather evidence about usability failures, and produce findings that can support downstream interface repair.

### 2.2 UI Generation and Automated Design

Another line of work studies interface understanding, UI generation, and automated design evaluation. Large-scale UI datasets and design-search systems such as Rico, learned mobile design semantics, WebUI, Gallery D.C., and VINS support component understanding, semantic annotation, retrieval, visual search, and data-driven design assistance (Deka et al., 2017; Liu et al., 2018b; Wu et al., 2023; Chen et al., 2019; Bunian et al., 2021). UI generation methods and benchmarks, including pix2code, Design2Code, Web2Code, UICoder, and DCGen, further evaluate whether models can synthesize interface code from screenshots, webpages, text specifications, or multimodal prompts (Beltramelli, 2017; Si et al., 2025; Yun et al., 2024; Wu et al., 2024b; Wan et al., 2025). Closer to evaluation, UIClip and UICrit assess visual design quality, screenshot–description alignment, or region-level design critiques (Wu et al., 2024a; Duan et al., 2024). This work shows that models can reason over UI structure, appearance, and code, but the evaluation target is often the generated artifact or a static visual/design judgment. In contrast, UXBench evaluates critiques produced after browser interaction: missing feedback, silent validation, hidden consequences, weak recovery paths, and other UX failures are treated as interactional evidence that should be observed, reported, and tested through report-conditioned repair.

### 2.3 LLM-Assisted Usability Testing

Recent work has begun to use LLMs and multimodal agents for usability testing, heuristic evaluation, accessibility testing, and simulated user studies. Earlier automated-usability-evaluation research surveyed how software tools can support usability inspection, testing, inquiry, analytical modeling, and simulation, while also emphasizing the difficulty of automating context-sensitive interface judgment (Ivory and Hearst, 2001). Newer LLM-based systems revisit this problem with stronger language and UI-understanding capabilities: UXAgent simulates usability testing with LLM agents, AXNav replays natural-language accessibility tests through assistive-technology navigation, and recent studies explore LLM-based UX testing, heuristic evaluation, and comparison with human experts (Lu et al., 2025b; Taeb et al., 2024; Hsueh et al., 2024; Guerino et al., 2025). These works are closest to UXBench because they treat usability evaluation as an interactive or expert-like process rather than a purely visual judgment. UXBench differs mainly in its evaluation framing: instead of using LLMs as open-ended testing assistants, it fixes the fixtures, exploration protocol, repair agent, and scorer to compare judge models by whether their evidence-grounded reports produce measurable interface improvement.

## 3 Benchmark Construction

Figure 2provides an overview of the UXBench construction and evaluation pipeline. The benchmark is built around four connected components: local-first fixture construction, coverage-gated browser exploration, evidence-grounded UX reporting, and report-conditioned repair.

### 3.1 Fixture Design and Catalog

Local-First Fixtures. UXBench consists of local-first web fixtures implemented as static HTML/CSS/JavaScript bundles, each servable from a local file server without backend dependencies. Pinning the interface in this way removes the major sources of drift that confound live-site evaluation (e.g., A/B tests, personalization, and third-party outages), so that any score difference between models reflects the models themselves rather than the environment in which they were evaluated.

Surface Categories. Rather than building one or two deep applications, UXBench prioritizes breadth across the kinds of product surfaces web users routinely encounter (e.g., marketing, transactional, operational, and mobile surfaces; the full taxonomy is given in Table 3). Different surfaces stress qualitatively different UX competences: a judge that handles one family well (e.g., a static marketing page) may still misread another (e.g., a transactional flow whose failures only emerge mid-interaction).

Anchors and Synthetic Siblings. Within each surface category, UXBench pairs one or more real-product anchors with several independently authored synthetic siblings (Table 3). The anchor grounds the category in a recognizable interaction pattern (e.g., the structure of a familiar checkout or dashboard), while the siblings preserve that interaction model but vary the surface (e.g., re-skinning the visual identity and rewriting the textual content). The anchor supplies external validity, while the siblings test whether the judge evaluates the interface currently in front of it rather than memorized impressions of well-known products. More details are provided in Appendix B.

### 3.2 Agent Execution Flow

Overview.
A single UXBench run proceeds in four stages: the judge agent executes a lightweight *prescan* and produces an exploration *plan*; it enters a closed-loop *observe–act trajectory* in a real browser; on termination it emits an evidence-grounded UX *report*; and the report is consumed by a fixed code-editing agent to perform localized *repair* on the fixture source.

Prescan and Planning. Each run begins with a prescan that compiles a brief structural summary of the site (e.g., visible pages and salient controls) and converts it into an explicit exploration plan stating what the agent intends to verify and when it may stop. The plan is adaptive, not scripted: the agent re-routes when feedback is ambiguous (e.g., switching to a recovery path or revisiting under a mobile viewport) rather than following a fixed click sequence.

Browser-Based Trajectory. Following the prescan and plan, the agent evaluates the runnable interface by repeatedly observing the current page state, taking a user-like action, and inspecting the resulting feedback. Interactive evaluation is necessary because many UX failures only emerge during interaction (e.g., silent form validation or a disabled control with no visible response). Formally, at step the agent receives an observation of the current page (combining textual, structural, and visual cues, e.g., rendered text, a screenshot, and any runtime warnings) and selects an action (e.g., a click, a text entry, or a viewport switch), yielding an interaction trajectory

UXBench treats this trajectory as the primary evidence source: reported issues are expected to correspond to concrete interaction events (e.g., a state transition that occurred without feedback) rather than to unsupported visual impressions.

### 3.3 Evidence-Grounded Reporting and Repair

After exploration, UXBench produces a final UX report using the accumulated trajectory, coverage summary, and final browser state. Each metric-level judgment must be supported by concrete trace evidence, so a finding is considered valid only when it can be linked to an observed interaction event. This makes the report auditable rather than merely rhetorical. To further test whether the critique is actionable, UXBench performs report-conditioned repair. Given the ranked findings and the fixture source code, we invoke Claude Code as an independent code-editing agent with a restricted file-editing toolset. The original interface, brand identity, and interaction intent are specified as invariants, ensuring that any improvement in repaired UX quality reflects the actionability of the generated report rather than an unconstrained redesign.

### 3.4 Coverage-Gated Termination

The trajectory loop terminates only when the collected evidence is substantive enough to back the report. UXBench enforces this with a coverage gate: at each step, the system recomputes a compact coverage state that operationalizes evidential sufficiency over the interaction trace and the current plan (e.g., whether the agent has actually exercised the salient controls of the page, not merely visited it). If the judge proposes to stop before this threshold is reached, the environment rejects the finish decision and returns the unmet conditions, pushing the agent back toward under-explored regions. The gate therefore constrains only evidence collection, not the downstream report or repair stage, and its role is to ensure that final UX findings are grounded in observed interaction consequences rather than in superficial browsing. Algorithm 1 summarizes this loop; detailed algorithm is provided in Appendix A.

| Overall | Per-dimension () | |||||||||
|---|---|---|---|---|---|---|---|---|---|---|
| Model | Base. | Repaired | Goal | Nav | Fdbk | Flow | Err | Trust | Scan | |
| GPT 5.4 | 3.27 | 3.49 | +0.22 | +0.13 | +0.15 | +0.36 | +0.05 | +0.36 | +0.21 | +0.26 |
| Kimi k2.5 | 3.27 | 3.48 | +0.21 | +0.12 | +0.17 | +0.44 | +0.05 | +0.12 | +0.27 | +0.29 |
| Sonnet 4.6 | 3.27 | 3.45 | +0.19 | +0.15 | +0.05 | +0.35 | +0.03 | +0.28 | +0.15 | +0.35 |
| GPT Mini | 3.27 | 3.45 | +0.19 | +0.13 | +0.13 | +0.38 | +0.05 | +0.18 | +0.13 | +0.33 |
| GLM 5.1 | 3.27 | 3.45 | +0.17 | +0.17 | +0.32 | +0.05 | +0.20 | +0.20 | +0.32 | |
| GPT Nano | 3.27 | 3.44 | +0.17 | +0.07 | +0.05 | +0.34 | +0.10 | +0.20 | +0.05 | +0.37 |
| Qwen 3.6 | 3.27 | 3.42 | +0.15 | +0.02 | +0.07 | +0.24 | +0.12 | +0.07 | +0.12 | +0.39 |
| Gemini 3.1 | 3.27 | 3.41 | +0.14 | +0.08 | +0.03 | +0.24 | +0.08 | +0.11 | +0.11 | +0.34 |

## 4 Experimental Setup

### 4.1 Protocols

UXBench evaluates judge models using two complementary protocols: an automated LLM-as-judge sweep and a blind human validation study.

Automated sweep. Each evaluated model drives the same coverage-gated exploration agent over the runnable fixtures in Table 3 under a fixed exploration budget, producing one complete evaluation run per model–fixture pair. Each run is converted into an evidence-grounded UX report and scored by a fixed scoring judge, GPT-5.4-Mini. The fixed scoring judge is blinded to the identity of the judge model that produced each repair report.

Human evaluation. To validate whether automated repair-lift rankings align with human UX judgment, we conduct a blind expert review of the repaired candidate interfaces. We recruit six participants with UX or front-end design experience. For each fixture, reviewers inspect the rendered repaired webpage produced from an anonymized judge report and rate the interface on the same seven rubric dimensions, with model identities, presentation order, and automated scores hidden throughout. Reviewers may revisit reports within the same group before submission, allowing local recalibration across candidates.

### 4.2 Scoring Rubric

UXBench scores each fixture along the seven default dimensions in Table 5. The rubric reuses constructs measured by the standard family of validated UX questionnaires (e.g., SUS, UEQ, and NASA-TLX; details in Appendix C), but re-grounds each construct as a criterion that can be answered from the interaction trace rather than from a post-task self-report. Each metric is rated on a 1–5 ordinal scale (5 indicates no meaningful issue, 1 a blocking failure), and the rubric score is the equally weighted mean of its metrics.

### 4.3 Dataset Characterization.

UXBench contains 41fixtures: 11 real anchors and 30 synthetic siblings. Figure 3 characterizes UXBench fixtures along three structural axes. The clearest separation appears in accessibility exposure: synthetic siblings have a higher interquartile range and mean than real anchors, suggesting that they introduce more localized implementation-level risks such as missing labels, weak accessibility cues, or placeholder interactions. In contrast, real anchors show higher information-architecture breadth, with both the mean and upper range shifted slightly upward, reflecting broader navigation structures and more system-like page organization. Cross-page coupling does not clearly separate real and synthetic fixtures: both groups span almost the full score range and have highly overlapping distributions. This overlap suggests that coupling is not primarily determined by whether a fixture is real or synthetic, but instead reflects within-benchmark heterogeneity. Overall, the figure shows that UXBench is not organized along a single difficulty axis; it combines fixtures that stress global reasoning over navigation and state consistency with fixtures that stress local inspection of feedback, accessibility, and recovery behavior.

| Model | Land. | Price | Onbd. | Book. | Dash | Docs | Privacy | Visual. | Chatbot | Mobile |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT 5.4 | 0.667 | 0.714 | 0.375 | 0.411 | 0.583 | 0.738 | 0.589 | 0.333 | 0.417 | 0.446 |
| Kimi k2.5 | 0.637 | 0.518 | 0.429 | 0.661 | 0.381 | 0.637 | 0.464 | 0.786 | 0.643 | 0.286 |
| Sonnet 4.6 | 0.476 | 0.196 | 0.536 | 0.393 | 0.589 | 0.690 | 0.250 | 0.381 | 0.851 | 0.411 |
| GPT Mini | 0.452 | 0.661 | 0.521 | 0.536 | 0.292 | 0.286 | 0.643 | 0.571 | 0.500 | 0.536 |
| GLM 5.1 | 0.411 | 0.393 | 0.543 | 0.536 | 0.625 | 0.560 | 0.554 | 0.595 | 0.417 | 0.714 |
| GPT Nano | 0.429 | 0.804 | 0.664 | 0.768 | 0.476 | 0.250 | 0.518 | 0.262 | 0.482 | 0.536 |
| Qwen 3.6 | 0.548 | 0.500 | 0.461 | 0.482 | 0.363 | 0.315 | 0.571 | 0.524 | 0.381 | 0.571 |
| Gemini 3.1 | 0.381 | 0.214 | 0.471 | 0.214 | 0.690 | 0.524 | 0.411 | 0.548 | 0.310 | 0.500 |

## 5 Results

Judge models differ in their ability to produce repair-actionable UX reports. Table 1 shows that UXBench exposes measurable differences among judge models under a paired evaluation protocol. Since every model is evaluated on the same fixture set, repaired by the same fixed agent, and scored by the same evaluator, the remaining variation reflects differences in the reports produced by the judge models. Although all models improve over the unrepaired baseline, the size of the improvement differs across judges: GPT-5.4 obtains the largest repair lift (+0.22), while Gemini-3.1-Pro obtains the smallest (+0.14), yielding an 0.08-point spread on the 1–5 rubric scale. This gap indicates that UX report generation is not saturated among current frontier models: models are not interchangeable as UX judges, even when downstream repair and scoring are held fixed. At the same time, the narrow absolute spread suggests that adjacent ranks should be interpreted cautiously and analyzed together with fixture-level variation rather than treated as a definitive global ordering. Appendix G reports site-paired significance tests, bootstrap confidence intervals, and effect sizes for repair-lift estimates.

Judge models exhibit distinct rubric-level repair signatures. The per-dimension deltas in Table 1 show that models differ not only in the amount of repair lift they produce, but also in the UX dimensions where that lift appears. GPT-5.4 obtains the strongest gain on error recovery, Kimi-K2.5 leads on feedback and trust transparency, Claude-Sonnet-4.6 is strongest on goal-state clarity, and Qwen-3.6-Plus reaches the largest gains on flow and scanability/accessibility. These model-specific signatures indicate that UX report quality is not a one-dimensional ability: two models with similar aggregate scores may still support different kinds of downstream repair.

Judge models vary in fixture-level reliability. Figure 4 shows that models also differ in how consistently their reports transfer across individual fixtures. GPT-5.4 achieves the highest mean repaired score and mean lift, but its site-level interval is wide, indicating uneven performance across the benchmark. Some lower-mean models show tighter site-level distributions, suggesting more stable but less peak-performing behavior. This variation matters in practice: a judge can produce highly actionable reports on some interfaces while yielding weak repair outcomes on others.

UX repair decomposes into surface-conditioned subcompetences. Figure 5 shows that surface families differ in both the leading model and the headroom they expose. Documentation and pricing pages reach relatively high repaired scores, whereas dashboard and chatbot/agent interfaces remain lower on average, suggesting that some surfaces are easier to improve once actionable issues are identified, while others require harder diagnosis of dense state, interaction history, or conversational feedback. Table 2 provides a complementary pairwise view: the strongest model in one category often fails to dominate in another, and winning margins vary across columns rather than following the aggregate ranking. Thus, category-level variation is not merely a visualization artifact of mean scores; it reflects surface-conditioned differences in what UX evidence a judge can collect, prioritize, and translate into actionable findings. UXBench should therefore be read as a multi-granularity benchmark that separates global report quality from surface-specific diagnostic competence.

Pairwise win rates expose the stability of model separation. Mean repaired scores summarize average report actionability, but they do not show whether a model wins broadly across fixtures or is driven by a few large gains. Figure 6 addresses this by converting overall performance into paired fixture-level comparisons. The matrix reveals a top cluster rather than a single dominant judge: GPT-5.4, Kimi-K2.5, and GLM-5.1 each average about 0.57 pairwise win rate against the other models, while several head-to-head cells among nearby models remain at or near 0.5. This means that aggregate leaders are separated, but not by a strict total order. Conversely, Gemini-3.1-Pro shows a broadly weak pairwise profile, losing to most alternatives even though it can still lead a specific surface family such as dashboards. Pairwise win rates therefore refine the aggregate results: UXBench does not merely rank models by mean repair lift, but reveals whether those advantages persist across heterogeneous interfaces or depend on localized strengths.

Human evaluation confirms the broad signal but sharpens the top-tier separation. Figure 7 reports blind human ratings of the repaired interfaces produced from different judge-model reports. The human results broadly support the automated protocol at the coarse level: interfaces repaired from stronger judge reports are generally perceived as more usable by expert reviewers. However, the human ratings also make the separation less like a strict leaderboard and more like a top-tier cluster. GPT-5.4 and Claude-Sonnet-4.6 form the clearest upper group, with small dimension-level differences rather than a uniformly dominant model across all criteria. Meanwhile, some models that are competitive under automated repair lift do not translate that advantage into equally strong perceived interface quality. This distinction is important because automated repair lift measures whether a report helps a fixed repair agent improve rubric scores, whereas human evaluation captures whether the resulting webpage feels clearer, easier to navigate, more responsive, and more trustworthy to reviewers. Thus, the human study calibrates UXBench by supporting its actionability signal while showing that close model comparisons should be interpreted through human-perceived interface quality rather than automated scores alone. More detailed human–LLM comparison results are provided in Appendix E.

## 6 Conclusion

We proposed UXBench, a benchmark for evaluating LLMs as interaction-grounded UX judges. UXBench combines runnable fixtures, coverage-gated exploration, evidence-grounded reports, and report-conditioned repair to test whether model critiques can drive real interface improvements. Our results show that UX judging remains unsaturated and multi-dimensional, with models differing across actionability, reliability, rubric dimensions, and product surfaces.

## Limitations

This work has several limitations. First, UXBench uses local-first static fixtures to ensure control and reproducibility, but this design cannot fully capture the dynamics of live production systems, such as personalization, backend failures, or long-term user behavior. Second, report actionability is measured through a fixed repair agent and fixed scorer, so the results reflect how well reports support this controlled repair pipeline rather than all possible developer workflows. Finally, our human validation uses expert reviewers but remains limited in scale; broader studies with more diverse users and deployment contexts would further clarify how automated UX-judge signals translate to real-world UX improvement.

## Ethical Considerations

This work evaluates LLMs as UX judges in controlled, local-first web fixtures rather than on live user-facing services. The benchmark does not require user accounts, collect personal user data, or interact with production systems. Human validation is conducted through blind review of anonymized model reports, with model identities and automated scores hidden from reviewers. A potential risk is that automated UX judges may be over-trusted or used as substitutes for human-centered design practice. We emphasize that UXBench measures report actionability under a controlled repair pipeline and should complement, rather than replace, human usability studies, accessibility audits, and domain-specific expert review.

## References

- Introducing claude sonnet 4.6. Note: https://www.anthropic.com/news/claude-sonnet-4-6Accessed: 2026-05-26 Cited by: Appendix D.
- Pix2code: generating code from a graphical user interface screenshot. External Links: 1705.07962, Link Cited by: §1, §1, §2.2.
- Exploring user editing preferences in electronic forms: an empirical study. Inf. Syst. E-Bus. Manag. 22 (1), pp. 171–207. External Links: ISSN 1617-9846, Link, Document Cited by: §1.
- SUS: a quick and dirty usability scale. Usability Eval. Ind. 189, pp. . Cited by: Appendix C.
- VINS: visual search for mobile user interface design. External Links: 2102.05216, Link Cited by: §2.2.
- Leveraging large language models for usability testing: a preliminary study. In Companion Proceedings of the 30th International Conference on Intelligent User Interfaces, pp. 78–81. External Links: Document Cited by: §1.
- Gallery d.c.: design search and knowledge discovery through auto-created gui component gallery. Proc. ACM Hum.-Comput. Interact. 3 (CSCW). External Links: Link, Document Cited by: §2.2.
- SeeClick: harnessing gui grounding for advanced visual gui agents. External Links: 2401.10935, Link Cited by: §1, §2.1.
- The browsergym ecosystem for web agent research. External Links: 2412.05467, Link Cited by: §2.1.
- Rico: a mobile app dataset for building data-driven design applications. In Proceedings of the 30th annual ACM symposium on user interface software and technology, pp. 845–854. Cited by: §2.2.
- Mind2Web: towards a generalist agent for the web. External Links: 2306.06070, Link Cited by: §1, §2.1.
- Stop trying to delight your customers. Harvard business review 88 (7/8), pp. 116–122. Cited by: Appendix C.
- WorkArena: how capable are web agents at solving common knowledge work tasks?. External Links: 2403.07718, Link Cited by: §2.1.
- UICrit: enhancing automated design evaluation with a uicritique dataset. External Links: 2407.08850, Link Cited by: §1, §1, §2.2.
- Training computer use agents to assess the usability of graphical user interfaces. External Links: 2604.26020, Link Cited by: §1.
- Gemini 3.1 pro: a smarter model for your most complex tasks. Note: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/Accessed: 2026-05-26 Cited by: Appendix D.
- Can gpt-4o evaluate usability like human experts? a comparative study on issue identification in heuristic evaluation. In Human-Computer Interaction – INTERACT 2025, pp. 381–402. External Links: ISBN 9783032050052, ISSN 1611-3349, Link, Document Cited by: §2.3.
- Development of nasa-tlx (task load index): results of empirical and theoretical research. Advances in psychology 52, pp. 139–183. External Links: Link Cited by: Appendix C.
- WebVoyager: building an end-to-end web agent with large multimodal models. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), L. Ku, A. Martins, and V. Srikumar (Eds.), Bangkok, Thailand, pp. 6864–6890. External Links: Link, Document Cited by: §1, §2.1.
- Applying large language model to user experience testing. Electronics 13, pp. 4633. External Links: Document Cited by: §2.3.
- Comparing single-page, multipage, and conversational digital forms in health care: usability study. JMIR Human Factors 8. External Links: Link Cited by: §1.
- The state of the art in automating usability evaluation of user interfaces. ACM Comput. Surv. 33 (4), pp. 470–516. External Links: ISSN 0360-0300, Link, Document Cited by: §2.3.
- Kimi k2.5: visual agentic intelligence. External Links: 2602.02276, Link Cited by: Appendix D.
- VisualWebArena: evaluating multimodal agents on realistic visual web tasks. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), L. Ku, A. Martins, and V. Srikumar (Eds.), Bangkok, Thailand, pp. 881–905. External Links: Link, Document Cited by: §1, §2.1.
- Construction and evaluation of a user experience questionnaire. In Proceedings of the 4th Symposium of the Workgroup Human-Computer Interaction and Usability Engineering of the Austrian Computer Society on HCI and Usability for Education and Work, USAB ’08, Berlin, Heidelberg, pp. 63–76. External Links: ISBN 9783540893493, Link, Document Cited by: Appendix C.
- UMUX-lite: when there’s no time for the sus. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, CHI ’13, New York, NY, USA, pp. 2099–2102. External Links: ISBN 9781450318990, Link, Document Cited by: Appendix C.
- Psychometric evaluation of an after-scenario questionnaire for computer usability studies: the asq. ACM SIGCHI Bull. 23, pp. 78–81. External Links: Link Cited by: Appendix C.
- IBM computer usability satisfaction questionnaires: psychometric evaluation and instructions for use. Int. J. Hum.-Comput. Interact. 7 (1), pp. 57–78. External Links: ISSN 1044-7318, Link, Document Cited by: Appendix C.
- Psychometric evaluation of the pssuq using data from five years of usability studies. International Journal of Human–Computer Interaction 14, pp. 463 – 488. External Links: Link Cited by: Appendix C.
- Reinforcement learning on web interfaces using workflow-guided exploration. External Links: 1802.08802, Link Cited by: §2.1.
- Learning design semantics for mobile apps. Proceedings of the 31st Annual ACM Symposium on User Interface Software and Technology. External Links: Link Cited by: §2.2.
- G-eval: NLG evaluation using gpt-4 with better human alignment. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, H. Bouamor, J. Pino, and K. Bali (Eds.), Singapore, pp. 2511–2522. External Links: Link, Document Cited by: §1.
- GUIOdyssey: a comprehensive dataset for cross-app gui navigation on mobile devices. External Links: 2406.08451, Link Cited by: §2.1.
- WebLINX: real-world website navigation with multi-turn dialogue. External Links: 2402.05930, Link Cited by: §2.1.
- UXAgent: a system for simulating usability testing of web design with llm agents. External Links: 2504.09407, Link Cited by: §1, §2.3.
- Automated accessibility analysis of dynamic content changes on mobile apps. In Proceedings of the IEEE/ACM 47th International Conference on Software Engineering, ICSE ’25, pp. 2689–2701. External Links: ISBN 9798331505691, Link, Document Cited by: §1.
- Introducing gpt-5.4 mini and nano. Note: https://openai.com/index/introducing-gpt-5-4-mini-and-nano/Accessed: 2026-05-26 Cited by: Appendix D.
- Introducing gpt-5.4. Note: https://openai.com/index/introducing-gpt-5-4/Accessed: 2026-05-26 Cited by: Appendix D.
- Evaluating the effects of responsive design on the usability of academic websites in the pandemic. Education and Information Technologies 27, pp. . External Links: Document Cited by: §1, §1.
- Qwen3.6-plus: towards real world agents. Note: https://qwen.ai/blog?id=qwen3.6Accessed: 2026-05-26 Cited by: Appendix D.
- AndroidWorld: a dynamic benchmarking environment for autonomous agents. External Links: 2405.14573, Link Cited by: §2.1.
- Android in the wild: a large-scale dataset for android device control. External Links: 2307.10088, Link Cited by: §2.1.
- Comparison of three one-question, post-task usability questionnaires. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, CHI ’09, New York, NY, USA, pp. 1599–1608. External Links: ISBN 9781605582467, Link, Document Cited by: Appendix C.
- SUPR-q: a comprehensive measure of the quality of the website user experience. Journal of Usability Studies archive 10, pp. 68–86. External Links: Link Cited by: Appendix C.
- World of bits: an open-domain platform for web-based agents. In Proceedings of the 34th International Conference on Machine Learning - Volume 70, ICML’17, pp. 3135–3144. Cited by: §2.1.
- Direct manipulation: a step beyond programming languages. Computer 16 (8), pp. 57–69. External Links: ISSN 0018-9162, Link, Document Cited by: §1.
- Design2Code: benchmarking multimodal code generation for automated front-end engineering. In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), L. Chiruzzo, A. Ritter, and L. Wang (Eds.), Albuquerque, New Mexico, pp. 3956–3974. External Links: Link, Document, ISBN 979-8-89176-189-6 Cited by: §1, §1, §2.2.
- AXNav: replaying accessibility tests from natural language. In Proceedings of the CHI Conference on Human Factors in Computing Systems, CHI ’24, pp. 1–16. External Links: Link, Document Cited by: §2.3.
- Divide-and-conquer: generating ui code from screenshots. Proceedings of the ACM on Software Engineering 2 (FSE), pp. 2099–2122. External Links: ISSN 2994-970X, Link, Document Cited by: §2.2.
- Web content accessibility guidelines (wcag) 2.2. Note: https://www.w3.org/TR/WCAG22/W3C Recommendation, World Wide Web Consortium (W3C), 12 December 2024 Cited by: §1.
- UIClip: a data-driven model for assessing user interface design. External Links: 2404.12500, Link Cited by: §1, §2.2.
- UICoder: finetuning large language models to generate user interface code through automated feedback. In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), K. Duh, H. Gomez, and S. Bethard (Eds.), Mexico City, Mexico, pp. 7511–7525. External Links: Link, Document Cited by: §1, §2.2.
- WebUI: a dataset for enhancing visual ui understanding with web semantics. External Links: 2301.13280, Link Cited by: §2.2.
- OSWorld: benchmarking multimodal agents for open-ended tasks in real computer environments. External Links: 2404.07972, Link Cited by: §1, §2.1.
- Web2Code: a large-scale webpage-to-code dataset and evaluation framework for multimodal llms. External Links: 2406.20098, Link Cited by: §1, §2.2.
- GLM-5.1: towards long-horizon tasks. Note: https://z.ai/blog/glm-5.1Accessed: 2026-05-26 Cited by: Appendix D.
- Judging llm-as-a-judge with mt-bench and chatbot arena. External Links: 2306.05685, Link Cited by: §1.
- Webarena: a realistic web environment for building autonomous agents. In International Conference on Learning Representations, Vol. 2024, pp. 15585–15606. Cited by: §1, §2.1.

## Appendix A Details of Coverage Gate Algorithm

| # | Category | Real anchor | Synthetic siblings |
|---|---|---|---|
| 1 | Landing Page | notion | pelagic, meadowos, stratabox |
| 2 | Pricing Page | slack | codekite, lattice, vaultkey |
| 3 | Onboarding | shopify, govuk-passport | solstice-bank, greengrove, civicport |
| 4 | Booking | booking | orbitride, moonlight-tickets, tablerose |
| 5 | Dashboard | cloudflare-radar | fleetatlas, aeroiq, pulsegrid |
| 6 | Docs | stripe-docs | tessera, weaveapi, runeforge-docs |
| 7 | Privacy | microsoft-privacy | privacy-dashboard, aurora-network, meadowid |
| 8 | Visualization | owid-population | fred-unrate, climate-almanac, migration-atlas |
| 9 | ChatBot | chatgpt | lumen-research, forge-coder, atlas-tutor |
| 10 | Mobile UI | ridenow | brewlog, harborwallet, larkfit |

## Appendix B Surface Categories

#### Fixture Design and Catalog.

UXBench is built from local-first web fixtures implemented as static HTML/CSS/JavaScript bundles. Each fixture can be served from a local file server and evaluated without accounts, backend services, third-party APIs, or live-site dependencies. This design makes the benchmark reproducible: model comparisons are not affected by A/B tests, personalization, network failures, or changes in production websites. At the same time, the fixtures remain interactive rather than screenshot-only, allowing judge models to click controls, enter text, switch viewports, observe feedback, and ground their reports in actual interface behavior.

As shown in Table 3, UXBench spans ten product-surface families, covering common web experiences such as landing pages, pricing pages, onboarding flows, booking interfaces, dashboards, documentation, privacy/settings pages, data visualizations, chatbot interfaces, and mobile micro-UIs. Within each family, we pair real-product anchors with independently authored synthetic siblings. The real anchors ground each category in recognizable public-product interaction patterns, while the synthetic siblings preserve the same broad interaction model but vary branding, copy, layout, and visual identity. This anchor–sibling structure balances external validity with control: anchors expose models to realistic UX conventions, while siblings test whether a judge evaluates the current interface rather than relying on memorized impressions of familiar products.

## Appendix C Rubric Construction

UXBench derives its rubric from established usability and user-experience instruments, but does not directly administer these instruments as questionnaires. Instead, as summarized in Table 5, we use them as construct references and translate recurring notions such as clarity, navigation support, feedback, effort, recovery, trust, and scanability into browser-grounded evaluation questions. This lets the rubric preserve links to prior UX measurement practice while remaining answerable from interaction evidence collected in a live web interface.

#### System Usability Scale (SUS).

SUS provides a compact reference for perceived usability, learnability, consistency, and user confidence (Brooke, 1995). In UXBench, these constructs mainly support goal-state clarity and trust/consequence transparency.

#### User Experience Questionnaire (UEQ).

UEQ covers both pragmatic and hedonic aspects of user experience, including perspicuity, efficiency, dependability, stimulation, and attractiveness (Laugwitz et al., 2008). We primarily use its pragmatic dimensions to motivate clarity, flow efficiency, and scanability.

#### Post-Study System Usability Questionnaire (PSSUQ).

PSSUQ emphasizes system usefulness, information quality, and interface quality (Lewis, 1995; Lewis, 2002). These constructs inform our treatment of navigation cues, action feedback, recovery guidance, and task-supporting information.

#### Standardized User Experience Percentile Rank Questionnaire (SUPR-Q).

SUPR-Q is especially relevant to website-level evaluation because it covers usability, trust, appearance, and loyalty (Sauro, 2015). We use it to ground navigation scent, trust transparency, and scanability for web interfaces.

#### UMUX-Lite.

UMUX-Lite reduces perceived usability to whether the system meets user requirements and is easy to use (Lewis et al., 2013). These two judgments align with goal fit, discoverability, and confidence in continuing.

| Model | Provider | Open |
|---|---|---|
| GPT-5.4 | OpenAI | ✗ |
| Kimi-K2.5 | Moonshot AI | ✓ |
| Claude-Sonnet-4.6 | Anthropic | ✗ |
| GPT-5.4-Mini | OpenAI | ✗ |
| GLM-5.1 | Zhipu AI | ✓ |
| GPT-5.4-Nano | OpenAI | ✗ |
| Qwen-3.6-Plus | Alibaba | ✗ |
| Gemini-3.1-Pro | ✗ |

#### Single Ease Question (SEQ).

SEQ captures the perceived difficulty of a completed task (Sauro and Dumas, 2009). We use it as a task-local reference for flow efficiency, especially when a path requires unnecessary steps, repeated input, or backtracking.

#### After-Scenario Questionnaire (ASQ).

ASQ focuses on satisfaction with task completion, time required, and supporting information (Lewis, 1991). It motivates our use of action feedback, flow efficiency, and error recovery as interaction-path properties.

#### Customer Effort Score (CES).

CES highlights the effort users must expend to accomplish a goal or resolve a problem (Dixon et al., 2010). In UXBench, it supports our attention to friction, repeated work, hidden requirements, and avoidable detours.

#### NASA Task Load Index (NASA-TLX).

NASA-TLX provides vocabulary for workload, effort, time pressure, and frustration (Hart and Staveland, 1988). We use it to capture cognitive burden in dense flows, unclear states, and difficult recovery paths.

| # | UXBench metric | In-browser evaluation question | Reference scales | Operationalized constructs |
|---|---|---|---|---|
| 1 | Goal-state clarity | Can users quickly understand the page purpose, current state, available options, and most sensible next action? | UEQ, PSSUQ, SUS, UMUX-Lite | Perspicuity; information quality; perceived ease of use; confidence in using the system |
| 2 | Navigation scent | Do labels, menus, tabs, search, and filters provide reliable cues toward the right content or next step? | SUPR-Q, PSSUQ, UEQ | Ease of navigation; ease of finding information; clarity of organization; learnability cues |
| 3 | Action feedback | Are user actions followed by clear feedback for selection, input, loading, validation, success, and failure states? | ASQ, PSSUQ, NASA-TLX | Ease of task completion; support information; system-status visibility; error feedback; frustration |
| 4 | Flow efficiency | Can users complete multi-step or cross-page tasks without unnecessary detours, repetition, waiting, or backtracking? | SEQ, ASQ, CES, UEQ | Task ease; time satisfaction; perceived effort; efficiency; cognitive burden |
| 5 | Error recovery | Does the interface prevent likely mistakes and provide clear ways to correct, undo, retry, or return when problems occur? | PSSUQ, ASQ, NASA-TLX | Error prevention; recovery from mistakes; helpful guidance; support information; effort and frustration |
| 6 | Trust transparency | Before committing, can users understand costs, permissions, privacy-relevant choices, and consequences of sensitive actions? | SUPR-Q, SUS, PSSUQ, UMUX-Lite | Trust; confidence transacting; confidence using the system; clarity of consequences; information quality |
| 7 | Scanability and accessibility | Is the page easy to scan, visually prioritized, readable across screen sizes, and operable with basic accessibility cues? | SUPR-Q, UEQ, PSSUQ | Appearance; attractiveness; readability; organized information; responsive usability; basic accessibility support |

## Appendix D Evaluated Judge Models

UXBench evaluates eight frontier LLMs as UX judge models: GPT-5.4, GPT-5.4-Mini, GPT-5.4-Nano (OpenAI, 2026b; OpenAI, 2026a), Claude-Sonnet-4.6 (Anthropic, 2026), Gemini-3.1-Pro (Google, 2026), Kimi-K2.5 (Kimi Team, 2026), GLM-5.1 (Z.AI, 2026), and Qwen-3.6-Plus (Qwen Team, 2026). These models span major closed API systems and competitive open or open-weight-oriented model families, covering recent progress in agentic reasoning, coding, multimodal understanding, and computer-use capabilities. In our benchmark, each model is used only as a judge/report generator: it inspects the same web fixtures, produces UX reports under the same rubric, and is compared through the same downstream repair-and-scoring protocol. Table 4 summarizes the evaluated models and their providers.

## Appendix E LLM-Human Judge Comparison

| Model | Land. | Price | Onbd. | Book. | Dash | Docs | Privacy | Visual. | Chatbot | Mobile |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT 5.4 | 0.696 | 0.804 | 0.886 | 0.732 | 0.696 | 0.696 | 0.482 | 0.786 | 0.554 | 0.821 |
| Kimi k2.5 | 0.393 | 0.304 | 0.614 | 0.339 | 0.429 | 0.196 | 0.464 | 0.452 | 0.321 | 0.321 |
| Sonnet 4.6 | 0.607 | 0.607 | 0.443 | 0.732 | 0.857 | 0.643 | 0.768 | 0.905 | 0.571 | 0.714 |
| GPT Mini | 0.286 | 0.429 | 0.371 | 0.446 | 0.429 | 0.732 | 0.339 | 0.429 | 0.714 | 0.589 |
| GLM 5.1 | 0.446 | 0.268 | 0.400 | 0.339 | 0.446 | 0.482 | 0.554 | 0.524 | 0.857 | 0.554 |
| GPT Nano | 0.500 | 0.643 | 0.543 | 0.304 | 0.232 | 0.286 | 0.375 | 0.333 | 0.375 | 0.339 |
| Qwen 3.6 | 0.518 | 0.464 | 0.257 | 0.357 | 0.321 | 0.393 | 0.375 | 0.262 | 0.196 | 0.286 |
| Gemini 3.1 | 0.554 | 0.482 | 0.486 | 0.750 | 0.589 | 0.571 | 0.643 | 0.310 | 0.411 | 0.375 |

## Appendix F Human Evaluation Details

We provide additional details on the human evaluation interface and procedure. The evaluation instructions is shown in Figure 10, and interface is shown in Figure 12, Figure 11, Figure 13. We recruited six participants with UX or front-end design experience. The evaluation was conducted through a custom web interface that presented each webpage together with its README, which described the project context and intended interaction scenario. Participants were asked to read the README before inspecting the webpage, so that their judgments were grounded in the intended use case rather than in visual appearance alone.

Before submitting ratings, participants explored each webpage directly. They were instructed to interact with salient reachable controls, inspect navigation behavior, check visible state changes and feedback messages, and test failure or recovery paths when applicable. After this exploration step, participants opened the scoring panel and rated the candidate webpage on the same seven UX dimensions used in the main evaluation. For dimensions involving mobile experience, participants switched the rendering device in the evaluation interface and evaluated the corresponding mobile layout and interaction behavior.

Model identities were hidden throughout the study. Candidate webpages were shown under anonymous labels such as A, B, and C, and participants could not access model names, automated scores, or aggregate rankings. After all ratings were collected, we restored the hidden label–model mapping and aggregated the human scores across participants, webpages, and rubric dimensions.

Human pairwise judgments break the automated top-cluster ambiguity. The automated LLM-based pairwise results suggest a relatively flat top group, where several strong models remain close in head-to-head comparisons. In contrast, the human pairwise matrix in Figure 6 produces a much sharper hierarchy. GPT-5.4 wins nearly all human head-to-head comparisons with large margins, while Claude-Sonnet-4.6 becomes the only model that consistently challenges it. This pattern is also reflected in the human category-level pairwise results in Table 6: GPT-5.4 leads several task- and conversion-oriented surfaces, whereas Claude-Sonnet-4.6 leads multiple information-dense or trust-sensitive surfaces. Thus, human evaluation does not merely reproduce the automated LLM ranking; it separates models whose reports lead to similarly score-improving repairs into those whose repaired webpages are more clearly preferred by expert reviewers.

Human–LLM gaps reveal where automated scoring underestimates perceived UX quality. Figure 8 compares human ratings with automated LLM-based scores at the model–surface level. The differences are not uniform: human ratings are especially higher on visually dense, stateful, or mobile-facing surfaces such as dashboard, visualization, chatbot, and mobile UI, while some simpler surfaces show smaller gaps or even weak reversals for particular models. This indicates that the automated scorer captures a useful repair-actionability signal, but it is less sensitive to some qualities that human reviewers perceive directly in the repaired webpage, such as visual coherence, interaction legibility, and surface-level polish. The comparison therefore calibrates UXBench rather than contradicting it: automated repair lift is effective for broad model screening, but human evaluation remains necessary for interpreting close ranks and for judging whether repaired interfaces actually feel better to users.

| Model | Automated Lift | Human Mean | Automated Rank | Human Rank |
|---|---|---|---|---|
| GPT-5.4 | +0.216 | 3.84 | 1 | 1 |
| Kimi-K2.5 | +0.205 | 3.70 | 2 | 6 |
| Claude-Sonnet-4.6 | +0.174 | 3.81 | 3 | 2 |
| GPT-5.4-Mini | +0.172 | 3.75 | 4 | 3.5 |
| GLM-5.1 | +0.171 | 3.75 | 5 | 3.5 |
| GPT-5.4-Nano | +0.162 | 3.69 | 6 | 7 |
| Qwen-3.6-Plus | +0.148 | 3.67 | 7 | 8 |
| Gemini-3.1-Pro | +0.136 | 3.71 | 8 | 5 |
| Spearman’s Kendall’s . |

Human validation supports automated repair lift as a coarse actionability signal. Table 7 compares automated repair lift with blind human ratings at the model-aggregate level. The two signals are positively associated, with Spearman’s and Kendall’s across the eight evaluated models, indicating that reports producing larger automated repair gains generally also lead to repaired interfaces that human reviewers perceive as more usable. However, the agreement is not a strict ranking match: GPT-5.4 remains the strongest model under both protocols, but several middle-ranked models shift noticeably between automated and human evaluation. This pattern suggests that automated repair lift captures a useful report-actionability signal, while human ratings capture additional perceptual qualities of the repaired webpage, including clarity, polish, and interaction legibility. Thus, the human study calibrates UXBench rather than replacing the automated protocol: automated scores are effective for broad model screening, but close model comparisons should be interpreted through human-perceived interface quality.

## Appendix G Statistical Validation of Repair Lift and Human Alignment

We validate the repair-lift signal with site-paired statistical tests, bootstrap confidence intervals, and model-level human–automatic rank correlations. For both automated and human protocols, lift is computed by pairing each repaired score with the corresponding fixture’s unrepaired baseline. This paired design asks whether a judge model’s report leads to consistent improvement on the same site, rather than merely achieving a higher unpaired average. Confidence intervals are computed using percentile bootstrap resampling. We report paired -test and Wilcoxon signed-rank -values, together with paired Cohen’s as an effect-size measure.

| Model | Mean Lift | 95% boot. CI | -test | Wilcoxon | ||
|---|---|---|---|---|---|---|
| GPT-5.4 | 39 | 0.629 | ||||
| Kimi-K2.5 | 41 | 0.628 | ||||
| Claude-Sonnet-4.6 | 40 | 0.001 | 0.002 | 0.546 | ||
| GPT-5.4-Mini | 39 | 0.001 | 0.002 | 0.570 | ||
| GLM-5.1 | 41 | 0.002 | 0.002 | 0.531 | ||
| GPT-5.4-Nano | 41 | 0.002 | 0.004 | 0.504 | ||
| Qwen-3.6-Plus | 41 | 0.005 | 0.007 | 0.462 | ||
| Gemini-3.1-Pro | 38 | 0.018 | 0.027 | 0.400 | ||
| Pooled model–site rows | 320 | – | 0.538 |

| Model | Mean Lift | 95% boot. CI | -test | Wilcoxon | ||
|---|---|---|---|---|---|---|
| GPT-5.4 | 41 | 1.015 | ||||
| Claude-Sonnet-4.6 | 41 | 1.282 | ||||
| GPT-5.4-Mini | 41 | 0.967 | ||||
| GLM-5.1 | 41 | 0.798 | ||||
| Gemini-3.1-Pro | 41 | 0.585 | ||||
| Kimi-K2.5 | 41 | 0.786 | ||||
| GPT-5.4-Nano | 41 | 0.846 | ||||
| Qwen-3.6-Plus | 41 | 0.691 |

| Statistic | Estimate | 95% boot. CI | |
|---|---|---|---|
| Spearman’s | 0.635 | 0.091 | |
| Kendall’s | 0.546 | 0.061 |

Table 8and Table 9 show that repair lift is consistently positive under both automated and human protocols. In the automated protocol, the pooled lift across model–site rows is on the 1–5 scale, with a 95% bootstrap confidence interval of and a paired effect size of . Each individual model also has a positive confidence interval excluding zero. Human validation shows the same direction with larger effects: all repaired interfaces improve over their corresponding site baselines under blind expert ratings, with mean lift ranging from to and all paired tests significant. These results support the interpretation that evidence-grounded reports contain actionable information for downstream interface repair.

Table 10compares automated repair lift with human-rated interface quality at the model level. The association is positive but uncertain: Spearman’s and Kendall’s , but both confidence intervals are wide and include zero. This uncertainty is expected because the rank-correlation analysis contains only eight model-level points. We therefore interpret the automated protocol as a useful actionability signal that is directionally aligned with human judgment, while treating close model rankings as suggestive rather than definitive.