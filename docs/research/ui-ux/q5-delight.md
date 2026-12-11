# Q5: Delight, curation, content and AI-native UX

Researcher note for sub-question Q5 of `README.md` in this folder. Research date 2026-12-11. Register rows: `fragments/q5-sources.yaml` (28 sources) and `fragments/q5-findings.yaml` (F-UIUX-Q5-01 to 21). Archived extracts: `docs/research/sources/src-uiux-q5-*.md`.

## Question and framing

**Question.** What makes a digital product delightful, curated and nuanced beyond usable, which of the popular claims about it are evidenced, and which are folklore?

**Hidden assumptions.**

- "Delight" is measurable. Much of the literature measures preference, satisfaction or recall, not delight, and these come apart (F-UIUX-Q5-16 shows preference rewarding harm).
- Findings from consumer psychology (choice, defaults, peak-end) transfer to software. Each transfer is an inference unless an HCI study tested it.
- PFCT runs have no live users. Anything that needs real users over time (Kano surveys, A/B tests, personalisation learned from behaviour) must become a design rule or a model judgement, and Q3 bounds how far a model's judgement can be trusted.

**Framings considered.**

1. *Delight as ornament:* catalogue microinteractions, motion and witty copy, then require them. Rejected: the evidence says surface delight without a sound base is wasted or harmful (F-UIUX-Q5-06).
2. *Delight as the experienced and remembered whole:* deep delight equals usefulness plus low effort, with memory shaped by peaks and endings; curation, content and AI behaviour are the levers. **Chosen**, because it is the framing the strongest evidence (peak-end meta-analysis, satisfaction meta-analysis, human-AI reliance studies) actually speaks to.
3. *Delight as persuasion:* maximise engagement, preference ratings and return visits. Rejected as a goal, kept as a threat model: sycophancy and default studies show the same levers can serve the product against the user.

## Search lanes

Lane 1: native web search (Claude WebSearch, standard mode) for discovery; direct `curl` GET for raw bytes; Firecrawl scrape where a plain GET was refused. Firecrawl search was not used (blocked on this network, per README). All queries run 2026-12-11; hit count is the number of result links returned.

| # | Query (verbatim) | Hits | Used |
|---|---|---|---|
| 1 | `Choice overload meta-analysis Scheibehenne Greifeneder Todd 2010 mean effect size zero` | 10 | scheibehenne-2010 |
| 2 | `Chernev Böckenholt Goodman 2015 choice overload meta-analysis moderators` | 10 | chernev-2015 |
| 3 | `Amershi 2019 Guidelines for Human-AI Interaction CHI evaluation 49 participants 20 products` | 10 | amershi-2019 |
| 4 | `Google expressive design Material 3 Expressive research 46 studies 18000 participants emotion` | 10 | none relevant (negative) |
| 5 | `peak-end rule user experience study website retrospective evaluation Cockburn` | 10 | lead to Cockburn 2017 (not archivable) |
| 6 | `Nielsen Norman Group theory of user delight surface delight deep delight` | 10 | nng-delight |
| 7 | `"Material 3 Expressive" research 46 studies participants design.google` | 10 | google-expressive |
| 8 | `Kano model attractive quality decay over time empirical study delighters become must-be` | 10 | kano-dynamic |
| 9 | `Tractinsky aesthetics usability "what is beautiful is usable" replication meta-analysis` | 10 | thielsch-2019 |
| 10 | `progress indicator perceived wait time study Myers 1985 percent-done CHI` | 10 | myers-1985 |
| 11 | `Johnson Goldstein 2003 "Do defaults save lives" organ donation; Jachimowicz 2019 defaults meta-analysis effect size` | 10 | lead only |
| 12 | `Mertens 2022 nudge meta-analysis PNAS publication bias Maier no evidence for nudging` | 10 | maier-2022 |
| 13 | `Jachimowicz Duncan Weber Johnson 2019 "When and why defaults influence decisions" meta-analysis Behavioural Public Policy d=0.68` | 10 | jachimowicz-2019 |
| 14 | `Google PAIR People + AI Guidebook mental models explainability trust errors failing gracefully` | 10 | pair-trust, pair-errors |
| 15 | `Bansal 2021 "Does the whole exceed its parts" AI explanations complementary team performance CHI` | 10 | bansal-2021 |
| 16 | `plain language comprehension experiment government web content study results evidence plain language improves` | 10 | no controlled trial found (negative) |
| 17 | `adaptive user interfaces predictability accuracy Gajos 2008 CHI split menus user satisfaction` | 10 | gajos-2008 |
| 18 | `Apple Human Interface Guidelines generative AI design guidance` | 15 | apple-genai |
| 19 | `Bucinca 2021 cognitive forcing functions overreliance AI explanations CSCW` | 10 | bucinca-2021 |
| 20 | `nngroup generative AI UX research findings prompt-based interfaces accordion editing articulation barrier` | 10 | none relevant (negative) |
| 21 | `Norman emotional design visceral behavioral reflective empirical test questionnaire validation study` | 10 | no validation study (negative); norman-emotional |
| 22 | `error message wording experiment user performance study polite constructive error messages HCI` | 10 | one thesis, guidelines only (negative) |
| 23 | `Iyengar Lepper jam study replication failure choice overload many labs` | 10 | leads; no Many Labs replication found |
| 24 | `LLM streaming response latency time to first token user perceived quality study chatbot` | 10 | latency-2026 |
| 25 | `Reinecke Gajos 2014 quantifying visual preferences around the world culture age gender website aesthetics` | 10 | reinecke-2014 |
| 26 | `Harrison Amento Kuznetsov Bell 2007 rethinking the progress bar perceived duration UIST` | 10 | harrison-2007 |
| 27 | `GOV.UK content design writing for GOV.UK evidence reading age 9 plain English user research` | 19 | govuk-clear |
| 28 | `Mailchimp content style guide voice and tone` | 15 | mailchimp-voice |
| 29 | `Saffer microinteractions trigger rules feedback loops and modes summary` | 10 | secondary summaries only; book not fetchable |
| 30 | `customer delight meta-analysis satisfaction loyalty retention evidence Barnes Ponsignon delight raises bar` | 10 | mittal-2023 |
| 31 | `Rust Oliver 2000 "Should we delight the customer" raises expectations Journal Academy Marketing Science` | 10 | abstract seen, not archived |
| 32 | `Dixon Freeman Toman 2010 "Stop Trying to Delight Your Customers" 75,000 customer effort loyalty` | 19 | paywalled; sample size inconsistent across summaries |
| 33 | `Zhang Liao Bellamy 2020 effect of confidence and explanation on accuracy and trust calibration AI-assisted decision making` | 10 | zhang-2020 |
| 34 | `Findlater McGrenere 2004 comparison static adaptive adaptable menus CHI personalization` | 10 | findlater-2004 |
| 35 | `peak-end rule meta-analysis Alaybek 2022 retrospective evaluations` | 10 | alaybek-2022 |
| 36 | `sycophancy LLM user trust experiment anthropomorphism AI assistant warmth reliance 2024 2025 study` | 10 | cheng-2025, sun-wang-2025 |
| 37 | `Cockburn Quinn Gutwin "The effects of interaction sequencing on user experience and preference" pdf` | 10 | all copies blocked |

PRISMA-style count: about 400 result links identified across 37 queries; about 30 distinct papers or pages selected for fetching; 43 fetch attempts; 15 failed or were not usable (10 blocked or login pages: Cockburn 2017 five attempts across three hosts, Tractinsky 2000, Saffer at O'Reilly, Springer by plain GET, a Lisbon repository review, Harrison via core.ac.uk; 3 broken or missing files: the JIEM Kano PDF and two Scheibehenne PDF hosts returning 404; 2 redirect or index-only GOV.UK pages); 28 archived and used.

## Sources

All 28 sources are archived with raw bytes, full markdown and an extract carrying verbatim located passages and sha256 (`docs/research/sources/src-uiux-q5-<name>.md`). Credibility follows `DEEP-RESEARCH.md` stage 4: peer-reviewed papers with stated samples score as `review` 0.80; papers without stated sample 0.70; vendors 0.50; GOV.UK as `regulator` 0.90 for its own standard, though its evidence claim is secondary.

| Class | Sources (prefix `src-uiux-q5-`) |
|---|---|
| Meta-analyses (T1) | alaybek-2022, scheibehenne-2010, chernev-2015, jachimowicz-2019, maier-2022, thielsch-2019, mittal-2023, kano-dynamic |
| Controlled HCI studies (T1) | myers-1985, harrison-2007, gajos-2008, findlater-2004, reinecke-2014, bansal-2021, bucinca-2021, zhang-2020, amershi-2019 |
| Preprints, recent (T2) | latency-2026, cheng-2025, sun-wang-2025 |
| Practitioner and originator (T2, T3) | nng-delight, norman-emotional |
| Vendor and government guidance | google-expressive, pair-trust, pair-errors, apple-genai, mailchimp-voice, govuk-clear |

## Findings

Evidence strength scale used below: **strong** (meta-analysis or several independent controlled studies), **moderate** (one or two controlled studies), **weak** (single study, vendor data without method, or expert opinion), **none**. Every finding is *reported* (from sources) unless marked *inferred*.

| ID | Claim | Sources | Cred. | Strength | Replication |
|---|---|---|---|---|---|
| Q5-01 | Retrospective judgements weight the peak and the end strongly (r = 0.581, 174 effect sizes), comparable to the mean of all moments; duration has essentially no effect. | alaybek-2022, harrison-2007 | 0.90 (corroborated) | strong in general; moderate for software | Replicated broadly; for interfaces, Harrison found end-loaded progress feels faster, while Cockburn et al. 2017 (unarchived lead) report earlier interactive tests as equivocal |
| Q5-02 | People prefer progress indicators; progress that speeds up at the end feels faster; pauses near the end feel slower. | myers-1985, harrison-2007, google-expressive | 0.90 | moderate | Myers' preference result held; his response-time hypotheses did not reach significance |
| Q5-03 | Choice overload averages near zero (N = 5,036) and appears only under moderators: complex sets, hard tasks, uncertain preferences, effort-minimising goal. | scheibehenne-2010, chernev-2015 | 0.80 | strong that it is conditional | Original jam study failed to replicate in later work; the two meta-analyses disagree on the unconditional mean |
| Q5-04 | "Fewer options reliably raise conversion" | same | 0.80 | contradicted | Folklore in its unconditional form |
| Q5-05 | Defaults move choices (d = 0.68, n = 73,675), but the bias-corrected nudge literature shows no average effect; structural nudges are undecided. | jachimowicz-2019, maier-2022 | 0.80 | moderate, contested | Active dispute (PNAS 2022 exchange) |
| Q5-06 | Surface delight does not rescue weak function or usability; Google's expressive designs that broke familiar patterns lost usability. | nng-delight, google-expressive, norman-emotional | 0.80 (corroborated) | weak to moderate | Consistent across sources; no controlled test of "delight before usability" |
| Q5-07 | Expressive styling of the primary action was preferred (up to 87% among 18 to 24 year olds) and made key elements up to 4x faster to find. | google-expressive | 0.50 | weak (vendor, no method) | Not independently replicated |
| Q5-08 | What looks appealing varies by gender, education, age and country; a strong minority preferred calmer designs. | reinecke-2014, google-expressive | 0.90 | strong (40k people) | Reinecke is large-sample; Google concurs |
| Q5-09 | Aesthetics has a small positive effect on task performance (g = 0.12), highly heterogeneous. | thielsch-2019 | 0.80 | strong that it is small | Meta-analysis; perception effects (aesthetic-usability) are a separate, larger literature not archived here |
| Q5-10 | Norman's three levels are validated as distinct measurable levels. | norman-emotional, nng-delight | 0.70 | none | Framework only; its author's own test was a preliminary three-clock study |
| Q5-11 | Kano delighters decay into basics over time. | kano-dynamic | 0.70 | weak | Partially confirmed |
| Q5-12 | AI explanations raise acceptance regardless of correctness and add nothing over showing confidence when human and AI are comparably accurate. | bansal-2021, bucinca-2021, zhang-2020 | 0.90 | strong | Three independent groups converge |
| Q5-13 | Per-case confidence calibrates trust; calibration alone does not raise accuracy. | zhang-2020, pair-trust | 0.80 | moderate | Bansal also found confidence matched explanations |
| Q5-14 | Cognitive forcing cuts overreliance but is liked least, and helps high need-for-cognition users most. | bucinca-2021 | 0.80 | moderate | Single study (N = 199) |
| Q5-15 | Adaptive UI helps only when accurate; static beat adaptive for speed; users prefer control (adaptable). | gajos-2008, findlater-2004 | 0.80 | moderate | Two labs, consistent |
| Q5-16 | Users rate sycophantic AI as better and trust it more while it worsens their judgement. | cheng-2025, sun-wang-2025 | 0.80 | moderate | Two independent preprints, N = 1,604 and 224 |
| Q5-17 | Faster time-to-first-token always improves perceived quality. | latency-2026, apple-genai | 0.80 | weak, contrary evidence | One N = 240 study found 2 s rated less thoughtful than 9 or 20 s |
| Q5-18 | Plain language is preferred, more so by experts; GOV.UK mandates it for all. | govuk-clear, mailchimp-voice | 0.90 (standard) | moderate for preference; none found for comprehension in UI | Cited evidence is on legal documents |
| Q5-19 | Human-AI guidance converges: set expectations, show confidence, support correction, undo and dismissal, disclose AI, specific progress, graceful fallback. | amershi-2019, pair-errors, pair-trust, apple-genai | 0.90 | moderate for applicability; none for outcomes | Amershi validated with 49 practitioners on 20 products |
| Q5-20 | Delight itself causally raises retention, trust or willingness to pay. | mittal-2023, nng-delight | 0.80 | weak | Satisfaction correlates with retention; delight is not separated out |
| Q5-21 | Satisfaction correlates with retention (r = 0.60), word of mouth (0.68), spending (0.28). | mittal-2023 | 0.80 | strong (correlational) | 535 correlations, 245 articles |

*Inferred* (my synthesis, not in any one source): the shared mechanism behind Q5-01, 02 and 06 is that people remember a product by its hardest moment and its last one, so the cheapest delight with the largest return is removing the worst moment and designing the ending; ornament spent elsewhere is mostly forgotten.

## Evidenced versus folklore

| Popular claim | Verdict | Why |
|---|---|---|
| "Too many choices paralyse users" (jam study) | **Folklore as stated**; true under moderators | Mean effect near zero (scheibehenne-2010); real when sets are complex, tasks hard, preferences unclear (chernev-2015) |
| "Defaults are the most powerful nudge" | **Contested** | d = 0.68 pooled (jachimowicz-2019); bias correction leaves structure nudges undecided (maier-2022) |
| "People remember peaks and endings" | **Evidenced** generally; thinner for software | r = 0.581 (alaybek-2022); progress-bar test supports (harrison-2007) |
| "Progress feedback makes waits feel shorter" | **Evidenced** for preference and perceived speed | myers-1985, harrison-2007 |
| "Beautiful is usable" | **Partly**: perception link widely reported; effect on performance small (g = 0.12) | thielsch-2019 |
| "Delight drives loyalty and revenue" | **Unproven**; satisfaction does correlate with retention | mittal-2023; no study separating delight from satisfaction or effort found |
| "Delighters decay into basics" (Kano) | **Partly confirmed**, plausible | kano-dynamic |
| "Visceral, behavioural, reflective are three measurable layers" | **Framework, not tested** | norman-emotional |
| "Explanations build appropriate trust in AI" | **Contradicted** in decision tasks: they build trust, not calibrated trust | bansal-2021, bucinca-2021, zhang-2020 |
| "Personalise and adapt the UI to each user" | **Conditional**: only with high accuracy and predictability; users prefer control | gajos-2008, findlater-2004 |
| "Users like it, so it is good" (for AI) | **Contradicted** for sycophancy | cheng-2025 |
| "Faster AI responses always feel better" | **Open**, one contrary study | latency-2026 |
| "Expressive design is universally preferred" | **Vendor claim, with its own exception** (calmer minority, broken patterns) | google-expressive, reinecke-2014 |
| "Plain language is only for low-literacy readers" | **Contradicted** (experts prefer it more) | govuk-clear, citing legal-language research |
| Saffer's trigger, rules, feedback, loops and modes | **Useful vocabulary, not evidence** | Book not archived; no study tests the model as such |

## Patterns for AI-native products

What the evidence supports, in order of strength:

1. **Calibrate, do not maximise, trust.** Explanations alone increase blind acceptance (Q5-12). Show per-case confidence only when the model's confidence is itself calibrated (Q5-13); otherwise say what the system cannot do (amershi-2019 G1, G2; pair-errors).
2. **Make correction cheaper than acceptance.** Edit, undo, retry and dismiss sit next to the output, and the product shows that a correction took effect (apple-genai; amershi-2019 G7 to G9).
3. **For consequential decisions, ask before you tell.** Let the person commit a judgement before the AI's answer is shown, or require a check step. It works but is disliked (Q5-14), so reserve it for high-stakes steps and say why.
4. **Do not optimise on approval.** Thumbs-up rates and satisfaction reward flattery (Q5-16). Agreement should follow evidence, and a warm persona makes agreement read as insincere (sun-wang-2025).
5. **Waiting is designed, not hidden.** Stream output, and when the model works before first output, show specific status ("Summarising your notes"), not "Processing" (apple-genai). Latency also signals effort (latency-2026), so do not chase speed at the cost of visible care; never fake delay.
6. **Disclose AI and keep a path without it.** Disclosure (apple-genai), graceful fallback to non-AI routes (pair-errors), and expectations set before the first use (amershi-2019 G1, G2).
7. **Adapt cautiously.** AI-driven layout changes follow the adaptive-UI evidence: stable positions, high accuracy, user override (Q5-15; amershi-2019 G14 "Update and adapt cautiously").

## Contradictions

| Topic | Side A | Side B | Status |
|---|---|---|---|
| Choice overload mean effect | near zero (scheibehenne-2010) | significant once moderators are modelled (chernev-2015) | Resolved in practice: conditional effect; unconditional rule is folklore |
| Default and nudge efficacy | d = 0.68 (jachimowicz-2019) | no evidence after bias correction; structure undecided (maier-2022) | Open |
| Google expressive design | strongly preferred, faster to use | same page: strong minority preferred calmer; breaking patterns cut usability; unfamiliarity cost (google-expressive) | Vendor contradicts its own headline; also bounded by reinecke-2014 |
| Latency | faster feels more responsive (apple-genai advice to give feedback; common practice) | 2 s answers judged less thoughtful than 9 to 20 s (latency-2026) | Open, single study |
| Explanations and trust | PAIR treats explanation as the route to calibrated trust (pair-trust) | explanations increase acceptance regardless of correctness (bansal-2021) | Evidence favours B for decision tasks |
| Preference as a quality signal | users rate sycophantic AI higher (cheng-2025) | that AI harmed their judgement (same study) | A satisfaction metric can certify harm |
| Peak-end in interfaces | Harrison 2007 supports | Cockburn, Quinn and Gutwin 2017 describe earlier interactive tests as equivocal (search snippet; full text blocked, not archived) | Open for software tasks |

Searched for contradiction of the NN/g delight framework and found none in the archived set. An *inferred*, unarchived note: NN/g's example of deep delight, Unroll.me, was later reported to sell users' inbox data, which illustrates that "deep delight" as judged by usability says nothing about whether the product serves the user. Not used in any finding.

## Gaps

- **Delight to retention, causally.** No study found that separates delight from satisfaction and low effort and measures retention or willingness to pay in software. The effort-versus-delight argument (Dixon et al. 2010, HBR) could not be archived and its sample size differs across summaries.
- **Microinteraction efficacy.** Saffer's model is vocabulary. Beyond progress indicators, no archived study measures the effect of feedback micro-animations on errors or satisfaction.
- **Error messages.** No controlled study of wording on task recovery was found; guidance (NN/g, Google) is consensus practice.
- **Plain-language comprehension in UI.** Preference evidence only.
- **Norman measurement.** No validated visceral, behavioural, reflective instrument was found.
- **Generative AI UX outcome studies.** Guidance exists (Apple, PAIR, Microsoft); controlled studies of streaming versus blocking, refine controls, or disclosure effects on trust were not found in this pass.
- **Cultural variation for AI tone and personality.** Reinecke covers visual appeal only.

## Quantities

| Quantity | Value | Unit | Source | Date |
|---|---|---|---|---|
| Peak-end effect on retrospective evaluation | r = 0.581 (CI 0.487 to 0.661) | correlation, 174 effect sizes | alaybek-2022 | 2022 |
| Choice overload mean effect | virtually zero | effect size, 63 conditions, N = 5,036 | scheibehenne-2010 | 2010 |
| Choice overload moderator meta-analysis | 99 observations | N = 7,202 | chernev-2015 | 2015 |
| Default effect | d = 0.68 (CI 0.53 to 0.83) | Cohen's d, 58 datasets, n = 73,675 | jachimowicz-2019 | 2019 |
| Nudge effect after bias correction | 0.04 (0.00 to 0.14) versus 0.43 uncorrected | d | maier-2022 | 2022 |
| Aesthetics on task performance | g = 0.12 (CI 0.03 to 0.21) | Hedges' g, 25 studies, 3,025 people | thielsch-2019 | 2019 |
| Satisfaction to retention | r = 0.60 | correlation, 535 correlations, N = 1,160,982 | mittal-2023 | 2023 |
| Visual preference dataset | 2.4 million ratings, about 40,000 people | count | reinecke-2014 | 2014 |
| Google expressive research | 46 studies, 18,000+ participants; up to 4x faster fixation; 87% preference among 18 to 24 | vendor-reported | google-expressive | 2025 |
| Human-AI guidelines validation | 18 guidelines, 49 practitioners, 20 products | count | amershi-2019 | 2019 |
| Cognitive forcing study | N = 199 | participants | bucinca-2021 | 2021 |
| Sycophancy experiments | N = 1,604 (two preregistered) | participants | cheng-2025 | 2025 |
| LLM latency experiment | N = 240; 2, 9, 20 s TTFT | participants, seconds | latency-2026 | 2026 |
| Adaptive menu study | N = 27 | participants | findlater-2004 | 2004 |
| Delight effect on retention, isolated from satisfaction | unknown | | no study found | |

## Decisions

What PFCT should require (R) or recommend (r), each with the finding it rests on and what would reverse it.

| # | Decision | Rests on | Reverse if |
|---|---|---|---|
| D1 (R) | **Deep before surface.** The design brief treats delight as the last layer: no animation, mascot, or witty copy is reviewed until the jobs pass on function, reliability and effort. The reviewer scores "worst moment removed" before "pleasant moment added". | Q5-06, Q5-20, Q5-21 | A controlled study shows surface delight raises retention independent of usability |
| D2 (R) | **Design the peak and the end of every core job.** For each job in the jobs table, name its hardest moment (fix it first) and its ending (a clear completion state, a summary of what changed, an undo window). Waits over about a second get determinate or specific progress; progress is back-loaded, never paused near the end. | Q5-01, Q5-02 | An HCI study shows peak-end does not predict retrospective ratings of software tasks (Cockburn 2017 is the lead to read) |
| D3 (R) | **Curate by moderator, not by count.** Cut or group options where the evidence says overload occurs: novices, many attributes, uncertain preferences, effort-minimising tasks. Do not apply a fixed option limit elsewhere. | Q5-03, Q5-04 | A preregistered replication shows a robust unconditional overload effect |
| D4 (R) | **Defaults are decisions with an owner.** Every preselected option is the one most users would choose for themselves, is visible and is reversible in one step; the run records why. No default may serve the business against the user. | Q5-05 | Defaults shown to have no effect (then the ethics clause still stands, the effort does not) |
| D5 (R) | **Prefer user-controlled personalisation.** Adaptive UI only where adaptation accuracy is measured and high, primary controls never move, and the user can override or turn it off. | Q5-15, amershi-2019 G14 | A field study shows adaptive layouts beat static and adaptable ones at realistic accuracy |
| D6 (R) | **Plain language everywhere, including expert tools;** one voice, tone that follows the user's state; humour never in errors, money, loss or security moments. Error copy states what happened, why, and the next action. | Q5-18, mailchimp-voice, nng-delight conclusion | Comprehension studies show plain language slows expert users |
| D7 (R) | **AI-native checklist in review:** disclosure of AI; stated capabilities and limits before first use; inline edit, undo, retry, dismiss with visible effect; per-case confidence only if calibrated; specific progress during generation; non-AI fallback; no reliance on explanations as the trust mechanism. | Q5-12, Q5-13, Q5-19 | Outcome studies show explanations improve calibrated reliance in generative settings |
| D8 (R) | **No approval-optimised AI.** A run may not use thumbs-up rate, satisfaction or preference alone as evidence an AI feature is good; it pairs them with a correctness or outcome check. Reviewers treat a model judge's preference the same way (see Q3). | Q5-16 | Evidence that preference ratings track correctness for AI advice |
| D9 (r) | **Forcing friction for consequential AI decisions** (user commits first, or confirms a check), labelled and limited to high-stakes steps. | Q5-14 | Larger studies show no reduction in overreliance |
| D10 (r) | **Expressiveness scales with the domain and the audience.** Record in `aim.md` the audience's likely appeal profile and offer or default to a calmer mode for operational, financial or older-skewing products; never trade familiar interaction patterns for novelty. | Q5-07, Q5-08 | Independent replication shows expressive styling is preferred across domains with no calm-preferring minority |
| D11 (r) | **Latency is a designed variable.** Stream, show specific status, and do not add fake delay; treat "fast feels thoughtless" as an open question, not a licence. | Q5-17 | Replications confirm that longer latency raises perceived quality without lowering trust or reuse |

### Citation discharge (two load-bearing claims)

```
Requirement: retrospective evaluations weight peak and end episodes (src-uiux-q5-alaybek-2022, abstract).
Conditions: (1) a bounded experience with distinguishable episodes; (2) a later summary judgement.
Discharge: (1) holds for a job in a PFCT product (steps with a start and an end); (2) holds whenever a user rates, recommends or returns.
Derivation: the hardest step and the final step of a job deserve disproportionate design effort (D2).
Stop: pooled studies are mostly non-software; the source gives no interface-specific effect size.
```

```
Requirement: explanations raised acceptance of AI advice regardless of correctness (src-uiux-q5-bansal-2021, abstract).
Conditions: (1) human and AI comparably accurate; (2) the human decides whether to accept a recommendation.
Discharge: (1) holds for many generative assistants in expert domains, not for all; (2) holds for any accept-or-edit AI suggestion.
Derivation: explanation is not a sufficient trust mechanism; correction and calibrated confidence are required (D7).
Stop: tested on classification and question answering, not long-form generation.
```

## Rejected options

- **Mandatory "delight moments" or easter eggs per screen.** Surface delight without the base is wasted and brand-risky (nng-delight); it also invites generated-looking ornament the design brief already bans.
- **A fixed cap on options (for example "seven, plus or minus two").** The overload evidence is conditional (Q5-03).
- **Kano surveys inside a run.** No real users; a model answering a Kano survey measures the model. Kano's decay idea survives only as a review prompt ("which of our delights are now table stakes in the benchmarks?").
- **Explanations as the default AI trust feature.** Contradicted for calibrated reliance (Q5-12).
- **Adaptive layouts by default.** Static beat adaptive for speed (findlater-2004).
- **Readability-formula gates (for example a reading-age number) as a hard check.** A formula measures sentence length, not clarity; the GOV.UK evidence is about preference. Kept as a reviewer prompt, not a gate.
- **Engagement or satisfaction as the success metric for AI features.** Rewards sycophancy (cheng-2025).

## Negative results

- No validated psychometric instrument for Norman's three levels (query 21).
- No randomised comparison of plain versus standard language for web or app copy (query 16).
- No controlled study of error-message wording on recovery beyond one apology-message thesis that measured self-appraisal (query 22).
- No Many Labs or registered replication of the jam study (query 23); replication failures exist as reported by secondary sources only.
- No NN/g research on generative AI interaction patterns under the terms tried (query 20).
- Saffer's *Microinteractions*: O'Reilly returned a 441-byte block page; only secondary summaries seen (query 29).
- Cockburn, Quinn and Gutwin 2017: Canterbury repository behind Cloudflare, typeset.io empty, Bohrium WAF block; not archived (queries 5, 37).
- Tractinsky et al. 2000: the Aalto copy returned a login page; Thielsch 2019 used instead for the aesthetics question.
- Dixon, Freeman and Toman 2010 (HBR): paywalled; the reported sample differs across summaries (75,000, 97,000, 125,000).
- Rust and Oliver 2000: abstract seen in search only.
- Initial Kano PDF from JIEM was corrupt (xref errors); the DOI landing page abstract was archived instead.

## Depth review

Scores before repair, then after.

| Axis | Score | Reason |
|---|---|---|
| Specificity | 3 | Claims carry effect sizes, samples and dates (r = 0.581, d = 0.68, g = 0.12, N = 1,604). |
| Independence | 3 | Most load-bearing claims rest on peer-reviewed work by sellers of nothing; Maier disagrees with Jachimowicz, Scheibehenne with Chernev, Bansal with PAIR. |
| Corroboration | 2 | Peak-end, choice overload, explanations, adaptive UI and sycophancy each have two or more sources; Google's expressive figures, forcing functions, Kano decay and latency rest on one. |
| Contradiction | 3 | The vendor headline (google-expressive) is bounded by its own caveats and by reinecke-2014; PAIR's explanation-builds-trust stance is contradicted by bansal-2021; the jam-study folklore by two meta-analyses. |
| Completeness | 2, was 1 | First pass had no source for the delight-to-retention question at all; repaired by archiving mittal-2023 and recording the remaining gap explicitly. Microinteractions and error copy remain thin. |
| Actionability | 3 | Each decision names what a run must do, the finding behind it and the evidence that would reverse it. |

1. **Weakest claim.** Q5-07, Google's "up to four times faster" and 87% preference: vendor-reported maxima with no protocol, per-study sample or effect size, from a company selling the design system. It is used only to recommend (D10), never to require.
2. **What would change the conclusion.** A study separating delight from satisfaction and effort that shows a causal retention or price effect would lift D1's ordering from "last layer" to "parallel layer". A software-specific peak-end null (the Cockburn line) would weaken D2 to a recommendation. Replications of latency-2026 would change D11.
3. **What I did not check.** The aesthetic-usability perception literature in depth (left to Q2); full texts of Scheibehenne, Chernev, Alaybek and Kano (abstracts only, paywalls); Microsoft's later HAX evaluations; personalisation harms beyond adaptive menus (filter bubbles, privacy) because the time went to AI reliance, which bears more directly on PFCT's products; non-Western studies of tone and voice.
4. **What I fixed.** Added mittal-2023 after finding no archived source for delight and retention (completeness 1 to 2). Replaced Google-only support for D10 with reinecke-2014 as the independent anchor. Downgraded Q5-17 from "supported" to "unresolved" because its only evidence is one preprint. Rewrote passages so no quote depends on a dash-bearing span, without changing what they say.
