# Q6 — Deep-research economics: cost, latency, and when it beats search/RAG

## Question and framing

**Question (Q6).** What does deep research cost (tokens, latency, price per task), and when is it worth more than plain search or single-shot RAG, per published measurements?

**Framing chosen.** Cost is reported in three non-commensurable units that published sources actually use, and this note keeps them separate: (1) **measured tokens and dollars per 100 benchmark tasks** for an open implementation (LangChain Open Deep Research on Deep Research Bench); (2) **vendor subscription/API prices and latency claims** (labelled vendor claims throughout); (3) **quality deltas against simpler baselines** (no-browse, browse-only, search-tool LLMs, parallel sampling) from benchmark papers, used as the "worth it" evidence. A fourth framing — converting subscription prices into a per-query price — was rejected: vendors publish query quotas, not marginal prices, at subscription tiers, so any per-query figure derived from them would be invented (see Rejected options).

Hidden assumptions surfaced: "cost per task" depends on task difficulty (BrowseComp tasks were screened to be unsolvable in 10 minutes by a human and unsolved by GPT-4o/o1/early Deep Research); token counts in the LangChain table aggregate summarisation + research + compression + final-report models across providers; vendor latency claims describe different systems at different dates (2024-12 to 2025-07) and are not directly comparable.

Sub-questions decomposed: (a) tokens/$ per task for an open system; (b) vendor subscription and per-token API prices; (c) vendor latency claims; (d) quality gain over search/browse/no-browse baselines; (e) marginal return on more test-time compute; (f) evaluation (judge) cost as a second-order cost. (a)–(f) are answered below to the extent fetched sources allow; the rest are gaps.

## Search lanes

Session constraints (measured 2026-12-12, per topic README): built-in websearch keyless-refused, DuckDuckGo possibly anomaly-blocked, Firecrawl cloud needs sign-in. All fetches below were direct known-URL `curl` or `firecrawl-local scrape`. Exact requests, verbatim:

| # | Lane/tool | Exact URL / query | Date | Result |
|---|---|---|---|---|
| 1 | curl | `https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md` | 2026-12-12 | 10,265 bytes; Deep Research Bench results table retrieved |
| 2 | curl | `https://arxiv.org/abs/2504.12516` (BrowseComp) | 2026-12-12 | Abstract page retrieved |
| 3 | curl | `https://arxiv.org/html/2504.12516v1` (BrowseComp HTML) | 2026-12-12 | 233,758 bytes; Table 3 and §4.3/4.4 retrieved |
| 4 | curl | `https://arxiv.org/abs/2506.11763` (DeepResearch Bench) | 2026-12-12 | Abstract page retrieved |
| 5 | curl | `https://arxiv.org/html/2506.11763v1` (DeepResearch Bench HTML) | 2026-12-12 | 352,581 bytes; Table 1 (DR agents vs search-tool LLMs) retrieved |
| 6 | curl | `https://raw.githubusercontent.com/Ayanami0730/deep_research_bench/main/README.md` | 2026-12-12 | 16,522 bytes; benchmark definition retrieved (100 tasks) |
| 7 | firecrawl-local scrape | `https://openai.com/index/introducing-deep-research/` | 2026-12-12 | Success; latency 5–30 min, quota updates retrieved |
| 8 | firecrawl-local scrape | `https://openai.com/chatgpt/pricing/` | 2026-12-12 | Markdown retrieved but dollar amounts absent (JS-rendered; see Negative results) |
| 9 | firecrawl-local scrape | `https://www.perplexity.ai/pro` | 2026-12-12 | Retrieved: Pro US$17/month billed annually; Max US$167/month billed annually |
| 10 | firecrawl-local scrape | `https://gemini.google/subscriptions/` | 2026-12-12 | Retrieved in KES locale: Google AI Pro KES 3,700/month (Kenya region page) |
| 11 | curl | `https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers` | 2026-12-12 | Retrieved: Pro tiers US$100 / US$200 / US$500 per month |
| 12 | firecrawl-local scrape | `https://blog.google/products/gemini/google-gemini-deep-research/` | 2026-12-12 | Retrieved: "Over the course of a few minutes" latency claim |
| 13 | firecrawl-local scrape | `https://www.perplexity.ai/hub/blog/introducing-perplexity-deep-research` | 2026-12-12 | Retrieved: 2–4 minutes, "dozens of searches, hundreds of sources" (2025-02-14) |
| 14 | curl | `https://developers.openai.com/api/docs/models/o3-deep-research.md` | 2026-12-12 | Retrieved: $10 / $40 per 1M input/output tokens; model retired 2026-07-23 |
| 15 | curl | `https://developers.openai.com/api/docs/models/o4-mini-deep-research.md` | 2026-12-12 | Retrieved: $2 / $8 per 1M input/output tokens (vendor claim, via grep of Text tokens table) |
| 16 | firecrawl-local scrape | `https://one.google.com/about/ai-pro` | 2026-12-12 | Empty markdown (len 0); see Negative results |
| 17 | firecrawl-local scrape | `https://support.google.com/googleone/answer/14534408?hl=en` | 2026-12-12 | 569 chars, no price figure; see Negative results |
| 18 | curl | `https://support.google.com/googleone/answer/14534408` | 2026-12-12 | No output/price figure extracted |
| 19 | curl | `https://help.openai.com/en/articles/8345546-what-is-chatgpt-plus` | 2026-12-12 | 31,793 bytes fetched; no price or deep-research figure extracted |
| 20 | curl | `https://developers.openai.com/api/docs/pricing.md` (grep `deep-research`) | 2026-12-12 | 26,951 bytes; grep returned no deep-research rows (pricing taken from model pages instead) |

No search-engine lane was used; every source was fetched at a known URL. PRISMA-style count: 20 fetch attempts, 14 productive, 6 negative/empty (rows 8-partial, 16, 17, 18, 19, 20-partial), 0 excluded sources read-and-rejected on content (no listicles were fetched).

## Findings

All vendor figures are **vendor claims**. Per-task figures marked *derived* are this note's arithmetic (totals ÷ 100 tasks), executed 2026-12-12, not printed in the source.

| # | Claim (with numbers/dates) | Source title | Exact URL | Kind guess | Locator |
|---|---|---|---|---|---|
| F1 | Open Deep Research (Defaults: GPT-4.1 research): 58,015,332 total tokens and $45.98 for 100 Deep Research Bench tasks → *derived* 580,153 tokens/task, $0.46/task; RACE 0.4309 | Open Deep Research (GitHub README) | https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md | oss | § Evaluation › Results table, "Defaults" row; benchmark = 100 tasks (§ Evaluation ¶1) |
| F2 | Claude Sonnet 4 as research model: 138,917,050 tokens, $187.09 per 100 tasks → *derived* 1,389,171 tokens/task, $1.87/task; RACE 0.4401 (vs 0.4309 defaults) | Open Deep Research (GitHub README) | https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md | oss | § Evaluation › Results table, "Claude Sonnet 4" row |
| F3 | DRB submission config: 207,005,549 tokens, $87.83 per 100 tasks → *derived* 2,070,055 tokens/task, $0.88/task; RACE 0.4344. GPT-5 config: 204,640,896 tokens, cost blank, RACE 0.4943 → *derived* 2,046,409 tokens/task | Open Deep Research (GitHub README) | https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md | oss | § Evaluation › Results table, "Deep Research Bench Submission" and "GPT-5" rows |
| F4 | Repo warning: "Running across the 100 examples can cost ~$20-$100 depending on the model selection" — the Claude row ($187.09) exceeds this range | Open Deep Research (GitHub README) | https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md | oss | § Evaluation › Usage, blockquote warning |
| F5 | **Vendor claim:** o3-deep-research API pricing $10 per 1M input tokens, $40 per 1M output tokens (cached input $2.5); 200,000-token context; model shut down 2026-07-23 | o3-deep-research model page (OpenAI developer docs) | https://developers.openai.com/api/docs/models/o3-deep-research.md | vendor | § Model details; § Text tokens table |
| F6 | **Vendor claim:** o4-mini-deep-research $2 per 1M input, $8 per 1M output tokens (5× cheaper than o3-deep-research on both) | o4-mini-deep-research model page (OpenAI developer docs) | https://developers.openai.com/api/docs/models/o4-mini-deep-research.md | vendor | § Text tokens table |
| F7 | **Vendor claim:** ChatGPT Pro tiers US$100/$200/$500 per month; Pro "includes … deep research" | About ChatGPT Pro tiers (OpenAI Help Center) | https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers | vendor | § "Pro plans" pricing table |
| F8 | **Vendor claim (2025-04-24 update):** Plus/Team/Enterprise/Edu 25 deep-research queries/month, Pro 250/month, Free 5/month; lightweight o4-mini version after full-version limit | Introducing deep research (OpenAI) | https://openai.com/index/introducing-deep-research/ | vendor | April 24, 2025 update banner |
| F9 | **Vendor claim:** "Deep research may take anywhere from 5 to 30 minutes"; "very compute intensive. The longer it takes … the more inference compute is required" | Introducing deep research (OpenAI, 2025-02-02) | https://openai.com/index/introducing-deep-research/ | vendor | § How to use; § Access |
| F10 | **Vendor claim (2025-02-14):** Perplexity Deep Research "completing in 2-4 minutes what would take a human expert many hours"; "performs dozens of searches, reads hundreds of sources"; most tasks "under 3 minutes" | Introducing Perplexity Deep Research | https://www.perplexity.ai/hub/blog/introducing-perplexity-deep-research | vendor | Lead paragraph; § How it works; § Stats |
| F11 | **Vendor claim (2024-12):** Gemini Deep Research works "over the course of a few minutes" browsing iteratively | Try Deep Research … in Gemini (Google blog) | https://blog.google/products/gemini/google-gemini-deep-research/ | vendor | Body ¶2–3 of announcement |
| F12 | **Vendor claim (fetched 2026-12-12):** Perplexity Pro US$17/month billed annually (includes "Deep research"); Max US$167/month billed annually | Perplexity Pro pricing page | https://www.perplexity.ai/pro | vendor | § Choose your plan |
| F13 | **Vendor claim (fetched 2026-12-12, Kenya locale):** Google AI Pro KES 3,700/month with "4x higher usage access than Free"; Deep Research listed in Gemini app features. No USD figure retrieved | Gemini subscriptions page | https://gemini.google/subscriptions/ | vendor | Google AI Pro plan card; Gemini app feature list |
| F14 | BrowseComp accuracy: GPT-4o 0.6%, GPT-4o w/ browsing 1.9%, GPT-4.5 0.9%, o1 (no browsing) 9.9%, Deep Research 51.5% (1,266 tasks) | BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents (arXiv:2504.12516, 2025-04-16) | https://arxiv.org/html/2504.12516v1 | review | Table 3; §4.1 text ("from 0.6% to 1.9%") |
| F15 | BrowseComp *derived ratios*: Deep Research = 27.1× browse-only GPT-4o accuracy, 5.2× o1. Tasks screened: not solvable by a person in 10 min; GPT-4o±browsing, o1 and early DR failed them | BrowseComp (arXiv:2504.12516) | https://arxiv.org/html/2504.12516v1 | review | §4.1/Table 3; §1 task-design checks |
| F16 | Test-time-compute scaling: "performance scales smoothly as a function of the amount of test-time compute" (Fig. 1, log-scale compute axis); 64 parallel samples/task with best-of-N / weighted / majority voting improves performance "by 15% to 25% compared to just using a single attempt" at 64× the samples | BrowseComp (arXiv:2504.12516) | https://arxiv.org/html/2504.12516v1 | review | §4.3; §4.4 + Figure 4 |
| F17 | DeepResearch Bench (100 PhD-level tasks, 22 fields): RACE Overall — Gemini-2.5-Pro Deep Research 49.44, OpenAI Deep Research 47.14, Perplexity Deep Research 44.28, Grok Deeper Search 44.05; best search-tool baseline Claude-3.7-Sonnet w/Search 41.46, GPT-4o-Search-Preview 41.23 | DeepResearch Bench (arXiv:2506.11763, 2025-06-13) | https://arxiv.org/html/2506.11763v1 | review | Table 1 |
| F18 | Effective citations per task (E. Cit.): Gemini DR 111.21, OpenAI DR 40.79, Perplexity DR 31.26, Grok 8.15; search-tool LLMs 4.35–32.88 (Claude-3.7 w/Search 32.48) | DeepResearch Bench (arXiv:2506.11763) | https://arxiv.org/html/2506.11763v1 | review | Table 1, E. Cit. column |
| F19 | *Derived from F17:* Gemini DR leads best search-tool baseline by 7.98 RACE points (+19.2% relative); citation counts 3.4× Claude-3.7 w/Search. But citation accuracy (C. Acc.) is *lower* for Gemini DR (81.44) than for Claude w/Search (93.68) and Perplexity DR (90.24) | DeepResearch Bench (arXiv:2506.11763) | https://arxiv.org/html/2506.11763v1 | review | Table 1, Overall and FACT columns |
| F20 | Evaluation cost: RACE judge (Gemini 2.5 Pro Preview) average cost $0.13 per query; human evaluation ≈30–60 min per report (PhD evaluators), ≈1.5 hours per query per expert in the validation subset, 225 person-hours total | DeepResearch Bench (arXiv:2506.11763) | https://arxiv.org/html/2506.11763v1 | review | §4.3.4 + Table 3; Appendix G.1 |

## Theory

Deep research is a **test-time-compute purchase**: instead of paying for a better model once, a system pays for many sequential model calls (search → read → reason → re-search) per task. Three statements organise the fetched evidence; each is formalisable and each bites on a number above.

**1. Cost identity.** For one task through stages *s* ∈ {summarise, research, compress, write}:

`C_task = Σ_s (T_in,s · p_in,s + T_out,s · p_out,s) + N_search · p_search`

where *T* are tokens and *p* prices per token. Worked instance (F1–F3): the identity is dominated by *T*, not *p* — the DRB-submission config burns the *most* tokens (2.07M/task) yet costs less per task ($0.88) than the Claude config (1.39M/task, $1.87) because its tokens are cheaper (GPT-4.1 vs Claude Sonnet 4 research model; derived $0.42 vs $1.35 per 1k tokens). Corollary: routing expensive tokens to a cheap model tier is worth more than reducing token count. With the vendor API prices in F5/F6 ($10/$40 vs $2/$8 per 1M), a single 580k-token GPT-4.1-style task (F1) priced at o3-deep-research rates would cost several dollars in output tokens alone — which is why the subscription/quota model (F7–F9) exists: vendors ration *queries/month*, not tokens.

**2. Logarithmic returns to test-time compute.** BrowseComp Fig. 1 plots accuracy against test-time compute on a log axis and reports smooth scaling (F16); §4.4 finds 64 samples/task buys "15% to 25%" over one attempt — i.e. a 64× compute multiplier for a sub-2× accuracy multiplier. Formally `Q(C) ≈ a + b·log C` locally, so marginal quality per dollar falls as `b/C`. Worked instance (F1 vs F3, same benchmark): 3.57× the tokens (207.0M vs 58.0M) buys RACE 0.4344 vs 0.4309 (+0.0035, +0.8% relative) — effectively flat. The GPT-5 row is the exception that proves the slope is not pure compute: 3.53× tokens vs defaults for RACE 0.4943 (+14.7% relative, F3), i.e. the gain came from a *better research model*, with token spend as a correlate, not the cause. Boundary condition: these are single-benchmark, single-system points; no fetched source fits `Q(C)` with an error bar.

**3. Worth-it threshold.** Deep research is worth its premium over a search-tool baseline iff `(Q_dr − Q_base) · V > (C_dr − C_base) + λ·(L_dr − L_base)`, where *V* is the value of one quality point for the task and λ prices latency. The fetched evidence populates the left side only on *hard* tasks: BrowseComp gaps are enormous (51.5% vs 1.9% browse-only, F14) because tasks were screened to defeat the baselines (F15) — on such tasks the inequality holds for almost any *V*. On report-quality tasks (DeepResearch Bench), the gap narrows to +19% relative RACE over the best search-tool LLM (F19), and *citation accuracy* actually favours the cheaper baseline (93.68 vs 81.44, F19) — so for tasks where a search-tool LLM already answers in one pass, the premium buys volume (F18: 111 vs 32 effective citations) rather than correctness, and the threshold is *not* met unless volume itself is the deliverable. Latency enters as a hard constraint, not a price: vendor claims span 2–4 min (Perplexity, F10) to 5–30 min (OpenAI, F9), i.e. two orders of magnitude slower than a single search call, which disqualifies deep research from interactive loops regardless of *V*.

## Contradictions

1. **Repo warning vs repo table (F4 vs F2).** The README warns a 100-task run costs "~$20-$100 depending on the model selection", yet its own Claude Sonnet 4 row reports $187.09. The warning understates the table it sits above; the table is the more specific evidence and is used here.
2. **Citation volume vs citation accuracy (F18 vs F19).** Gemini Deep Research produces 3.4× the effective citations of the best search-tool baseline but at *lower* citation accuracy (81.44 vs 93.68). "More deep research" buys more citations, not more reliable ones — a direct tension with any vendor framing that equates depth with trustworthiness. (Vendor pages F9–F11 make no citation-accuracy claim; the contradiction is between benchmark metrics, not against a fetched vendor sentence.)
3. **Latency claims are not comparable (F9 vs F10 vs F11).** 2–4 min (Perplexity, 2025-02), "a few minutes" (Google, 2024-12), 5–30 min (OpenAI, 2025-02) describe different systems, task mixes and definitions (median vs range vs typical). No fetched source reports a measured latency distribution for the same tasks across vendors, so no latency ranking is asserted.
4. **Deep-research agent vs search LLM (F17).** The paper's text says Claude-3.7 w/Search's overall score exceeds Grok Deeper Search, but Table 1 shows Grok Overall 44.05 > Claude 41.46. Either the text refers to a sub-dimension or it is an error; this note cites the table values and flags the text as unreliable on this point.

## Gaps

- **No published per-task cost for single-shot RAG / plain search on the same tasks.** F17/F19 give quality and citation counts for search-tool baselines but no tokens or dollars, so a true quality-per-dollar curve (theory §3) cannot be plotted from fetched sources. The worth-it judgement above is therefore ordinal (DR ≫ baseline on hard tasks; DR > baseline by ~19% RACE on report tasks), not cardinal.
- **GPT-5 row cost is blank** in the LangChain table (F3): the best RACE score (0.4943) has no dollar figure, blocking cost-effectiveness ranking of the frontier config.
- **No measured latency distribution** for any system on a shared task set; only vendor range claims (F9–F11) and the LangChain repo's silence on wall-clock time.
- **ChatGPT Plus and Google AI Pro USD prices not retrieved** (F8 gives quotas without price; F13 is KES-denominated). The fetched Pro-tier prices (F7) and Perplexity prices (F12) bound the market ($17–$500/month vendor claims) but do not pin the two mid tiers named in the question.
- **Search-API cost per query is absent** from the LangChain table (totals are LLM tokens/dollars per the table headers; whether Tavily charges are included is unstated), so F1–F3 are lower bounds on true per-task cost if search fees are excluded.
- **No fetched study measures deep research vs a human analyst's time/cost** beyond vendor "hours saved" claims (F9, F10) and OpenAI's unquantified pass-rate-by-tool-calls chart (no numbers in text). Human evaluation *cost* is measured (F20: ~1.5 expert-hours/query) but that is benchmark overhead, not a baseline.

## Quantities

| Quantity | Value | Unit | Source | Date |
|---|---|---|---|---|
| Tokens per task, GPT-4.1 defaults (derived F1) | 580,153 | tokens/task | LangChain ODR README table | fetched 2026-12-12 |
| Dollars per task, GPT-4.1 defaults (derived F1) | 0.46 | USD/task | LangChain ODR README table | fetched 2026-12-12 |
| Tokens per task, Claude research (derived F2) | 1,389,171 | tokens/task | LangChain ODR README table | fetched 2026-12-12 |
| Dollars per task, Claude research (derived F2) | 1.87 | USD/task | LangChain ODR README table | fetched 2026-12-12 |
| Tokens per task, DRB submission (derived F3) | 2,070,055 | tokens/task | LangChain ODR README table | fetched 2026-12-12 |
| Dollars per task, DRB submission (derived F3) | 0.88 | USD/task | LangChain ODR README table | fetched 2026-12-12 |
| Tokens per task, GPT-5 research (derived F3) | 2,046,409 | tokens/task | LangChain ODR README table | fetched 2026-12-12 |
| RACE scores, four ODR configs | 0.4309–0.4943 | score (0–1) | LangChain ODR README table | fetched 2026-12-12 |
| o3-deep-research API price (vendor claim) | $10 in / $40 out | USD per 1M tokens | OpenAI model page | fetched 2026-12-12 |
| o4-mini-deep-research API price (vendor claim) | $2 in / $8 out | USD per 1M tokens | OpenAI model page | fetched 2026-12-12 |
| ChatGPT Pro tiers (vendor claim) | $100 / $200 / $500 | USD/month | OpenAI Help Center | fetched 2026-12-12 |
| ChatGPT deep-research quotas (vendor claim) | Free 5, Plus/Team 25, Pro 250 | queries/month | OpenAI announcement update | 2025-04-24 |
| Perplexity Pro / Max (vendor claim) | $17 / $167 billed annually | USD/month equiv. | Perplexity pricing page | fetched 2026-12-12 |
| Google AI Pro (vendor claim, Kenya locale) | KES 3,700 | KES/month | Gemini subscriptions page | fetched 2026-12-12 |
| Latency, OpenAI DR (vendor claim) | 5–30 | minutes/task | OpenAI announcement | 2025-02-02 |
| Latency, Perplexity DR (vendor claim) | 2–4 (most <3) | minutes/task | Perplexity announcement | 2025-02-14 |
| Latency, Gemini DR (vendor claim) | "a few" | minutes/task | Google blog | 2024-12 |
| BrowseComp accuracy: DR / browse-only / o1 | 51.5 / 1.9 / 9.9 | % (1,266 tasks) | BrowseComp paper Table 3 | 2025-04-16 |
| DRB RACE Overall: Gemini DR / best search LLM | 49.44 / 41.46 | RACE points (100 tasks) | DeepResearch Bench Table 1 | 2025-06-13 |
| DRB effective citations: Gemini DR / best search LLM | 111.21 / 32.48 | citations/task | DeepResearch Bench Table 1 | 2025-06-13 |
| RACE judge cost | 0.13 | USD/query | DeepResearch Bench §4.3.4 | 2025-06-13 |
| Single-shot RAG cost on same tasks | unknown | — | no fetched source (see Gaps) | — |
| Measured cross-vendor latency on shared tasks | unknown | — | no fetched source (see Gaps) | — |

## Decisions

- **Use the LangChain table as the sole measured per-task cost source**, because it is the only fetched source reporting tokens *and* dollars for a complete deep-research pipeline on a named benchmark. Its "Total Cost" is taken at face value; whether search-API fees are included is unstated (recorded as a gap, not adjusted).
- **Label every vendor price/latency figure "vendor claim"** and never average vendor latencies into a ranking (Contradiction 3).
- **Treat BrowseComp and DeepResearch Bench as complementary, not competing**: BrowseComp prices the *hard-search* regime (worth-it threshold trivially met), DeepResearch Bench prices the *report* regime (threshold contestable). Neither is extrapolated to ordinary queries.
- **Report per-task figures as derived** (totals ÷ 100) and distinguish them from printed totals in every table row.
- **Do not convert KES pricing to USD** (F13): no exchange rate was fetched, so conversion would invent a number.

## Rejected options

- **Deriving per-query subscription prices** (e.g. $200 ÷ 250 queries = $0.80/query for ChatGPT Pro): rejected — quota ÷ price assumes full utilisation and equal marginal cost, neither stated by any fetched source; the arithmetic would look measured while being invented.
- **Ranking vendors by latency claims** (Perplexity 2–4 min "beats" OpenAI 5–30 min): rejected per Contradiction 3 — different dates, task mixes, and range definitions; no shared measurement exists in the fetched corpus.
- **Using the LangChain warning range ($20–$100) instead of the table**: rejected — the table is the primary measurement and contradicts the warning (Contradiction 1).
- **Presenting DeepResearch Bench RACE gaps as cost-effectiveness**: rejected — the paper publishes no baseline costs, so "49.44 for unknown dollars vs 41.46 for unknown dollars" cannot support a per-dollar claim (see Gaps).

## Negative results

- `https://one.google.com/about/ai-pro` via firecrawl-local: empty markdown (len 0). Negative.
- `https://support.google.com/googleone/answer/14534408?hl=en` via firecrawl-local: 569 chars, no price figure. Negative.
- `https://help.openai.com/en/articles/8345546-what-is-chatgpt-plus` via curl: 31,793 bytes fetched, no price/deep-research figure extracted. Negative for Q6 purposes.
- `https://openai.com/chatgpt/pricing/`: markdown retrieved but all dollar amounts absent (JS-rendered prices do not survive local scrape). Partial negative — tier *features* (incl. "Expanded deep research" on Plus) retrieved, prices not.
- `https://developers.openai.com/api/docs/pricing.md`: fetched (26,951 bytes) but grep for `deep-research` returned no rows; per-token prices were instead taken from the model pages (F5, F6). Negative for that URL, recovered via lanes 14–15.
- No fetched source reports: single-shot RAG/search cost on DeepResearch Bench tasks; LangChain ODR wall-clock latency; GPT-5 config dollar cost (blank in table); USD price for Google AI Pro / ChatGPT Plus. Each is recorded in Gaps rather than estimated.

## Depth review

Scores (0–3 per DEEP-RESEARCH.md stage 9), with the repair each score demanded:

- **Specificity: 3.** Every load-bearing claim carries numbers, units and dates (Quantities table); derived figures are labelled and reproducible from printed totals.
- **Independence: 2.** Two independent benchmark papers (BrowseComp, DeepResearch Bench) and one open-source measurement (LangChain) sit alongside vendor claims, and the papers contradict vendor-adjacent framings (Contradictions 2, 4). Not 3: all three independent sources are 2025-vintage and two share the DeepResearch Bench task set with the cost table, so corroboration is narrower than the score-3 bar.
- **Corroboration: 2.** Cost-per-task rests on a single table (F1–F3) from a single repo — the weakest structural point. Quality gaps are corroborated across two benchmarks (F14, F17). Repair made: the single-source cost claim is explicitly flagged and bounded ("lower bound if search fees excluded") rather than silently generalised.
- **Contradiction: 3.** Four contradictions recorded, including one inside a source (F4 vs F2) and one metric-internal tension (F18 vs F19).
- **Completeness: 2.** All three requested facets covered (open-system measured cost, vendor pricing, baseline comparisons), but the single-shot-RAG cost baseline does not exist in the fetched corpus — named as a gap with the consequence (ordinal, not cardinal, worth-it judgement) stated.
- **Actionability: 3.** Theory §3 gives a decision rule with named quantities; the protocol implication is concrete: budget deep research per task in tokens (0.58M–2.07M observed), escalate only when the task defeats search-tool baselines, and treat citation *accuracy*, not volume, as the acceptance metric.

**Weakest claim.** F3's GPT-5 row: the best RACE score in the cost table (0.4943) has no dollar cost, so the frontier config cannot be placed on a cost curve; theory §2's "better model, not more compute" reading rests partly on this incomplete row.

**What evidence would change the conclusion.** (i) A published token/dollar cost for a search-tool baseline on DeepResearch Bench tasks — would convert §3 from ordinal to a computable threshold. (ii) The GPT-5 row's dollar total. (iii) Any measured cross-vendor latency distribution on shared tasks.

**What was not checked, and why.** USD subscription prices for ChatGPT Plus and Google AI Pro (pages are JS-rendered or region-locked; three lanes attempted, all negative); Tavily/search-API per-query pricing (outside the question's scope and unstated in the cost table); post-2025 benchmark repetitions (no fetched source).

**What was fixed after asking.** Initial framing considered ranking vendors by latency claim; Contradiction 3 was written and the ranking removed. The KES price was initially a candidate for USD conversion; Decision 5 removed the conversion. Per-task figures were recomputed by script (not mental arithmetic) before writing.
