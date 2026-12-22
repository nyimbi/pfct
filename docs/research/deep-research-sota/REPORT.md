# Deep research by AI agents: a report for someone new to it

<!-- docs-qa: ignore-file SLOP001 -->

Sources were read on 2026-12-12. Product features, prices and benchmark scores move quickly, so treat every number as true on the date of its source and no later.

## In short

"Deep research" is the name several companies give to software that takes a question, spends minutes searching and reading on its own, and writes a long report with citations. Under the hood it is a loop: break the question into parts, search, read, use what was just read to decide what to search next, stop, and write. A large language model (a program trained on huge amounts of text to predict and produce language) drives each step.

Four things matter more than the rest.

1. Searching in a loop, where each search depends on what the last one found, beats searching once. Many questions have a second step that nobody can name until the first step is answered.
2. A citation shows that a source was pointed at. It does not show that the source says what the sentence says, that the source is right, or that the report found the important facts. Those are three separate things, and each has to be measured.
3. The reports read far better than they are. In one 2026 evaluation the best system scored about 89 out of 100 on presentation and about 40 on finding the facts an expert expected.
4. A model asked to check its own answer, with nothing new to check it against, can make the answer worse. Checking needs something from outside: the source text, a different reviewer, or a test.

What to do with this: use deep research tools for gathering and first drafts, check the claims your decision rests on against their sources, and do not read length, polish or citation count as a sign of quality. The second and fourth points are the firmest, resting on papers archived and read in full. The first rests partly on papers where only the summary was read, and the third rests on one evaluation of products as they stood in late 2025. Judging whether a source itself is right is a separate skill this report touches only in [what to do](#what-to-do).

## The domain and why it matters

Suppose a facilities manager has to choose a company to monitor alarms at twelve sites. She needs to know which firms operate in her country, what the law requires of them, what they charge, and what their customers complain about. Done by hand, that is two or three days of searching, reading, copying into a spreadsheet and chasing claims that turn out to be marketing. (This case is invented to make the problem concrete.)

A deep research tool promises to do the reading for her. OpenAI's [launch announcement](https://openai.com/index/introducing-deep-research/) in February 2025 said its version does "in tens of minutes what would take a human many hours", and that a single task takes 5 to 30 minutes. Google had announced [a similar feature in Gemini](https://blog.google/products-and-platforms/products/gemini/google-gemini-deep-research/) in December 2024, and Perplexity [followed](https://www.perplexity.ai/hub/blog/introducing-perplexity-deep-research), saying most tasks finish in under three minutes.

The value is real when a question is hard to search. OpenAI built a test called [BrowseComp](https://arxiv.org/abs/2504.12516): 1,266 questions whose answers are buried and need many connected lookups. People given the questions, without AI help, gave up after two hours on about 71 percent of them and solved 29 percent. An ordinary chat model with a web search button answered 1.9 percent. OpenAI's deep research model answered 51.5 percent, although the paper notes it had been trained partly on questions of this kind.

The risk is just as real. The reports are long, confident and footnoted, which is exactly what makes a reader stop checking. If the facilities manager signs a three-year contract because a report said a firm held a licence it does not hold, the footnote beside that sentence will not have saved her. OpenAI's own announcement says the tool "can sometimes hallucinate facts in responses or make incorrect inferences". To hallucinate, in this field, is to state something invented as though it were known.

## Vocabulary

| Term | Plain meaning |
|---|---|
| Large language model (LLM) | The program that reads and writes text. GPT, Claude and Gemini are families of them. |
| Token | The unit models read and are billed in: a word or part of a word. A page of English is several hundred. |
| Agent | A model that is allowed to take actions, such as running a search, and to decide the next action itself. |
| Orchestrator and subagents | One agent that plans and hands out work, and the helper agents that each take a piece. |
| Context window | How much text a model can hold in view at once. Anything outside it is, for that moment, forgotten. |
| Retrieval | Fetching documents or passages that might answer a query. |
| RAG (retrieval-augmented generation) | Fetching passages first and then having the model write from them. |
| Query reformulation | Rewording a search to catch documents the first wording missed. |
| Reranking | A second, more careful pass that reorders search results so the useful ones come first. |
| One-shot retrieval | Searching once per question and working with whatever comes back. |
| Multi-hop question | A question where you must learn one thing before you know what to look up next. |
| Hallucination | A confident statement with nothing behind it. |
| Grounding | Keeping each statement tied to a source that supports it. |
| Entailment check | Asking whether a passage really implies the sentence that cites it. |
| Citation precision and recall | Precision: of the citations given, how many support their sentence. Recall: of the sentences that need support, how many have it. |
| Information recall | Of the facts a good report should contain, how many it does contain. |
| Calibration | Whether stated confidence matches how often the answer is right. |
| Benchmark | A fixed set of test questions with a scoring method, used to compare systems. |
| Rubric | A checklist of specific things a good answer must do, each marked pass or fail. |
| LLM judge | A model used to score another model's output. |
| Prompt | The written instructions given to a model. A rule that lives only in the prompt is a request, not a guarantee. |
| Preprint | A paper posted by its authors before other experts have reviewed it. |
| Points | The difference between two percentages: 40 to 55 is 15 points. |

## How it works

A deep research system has a handful of parts, whatever it is called. A planner turns the question into sub-questions. A searcher sends queries to a search engine and opens pages. A reader pulls the relevant passages out. Something keeps track of what has been learned and what is still missing. A writer turns it into a report with citations. In some systems one model plays all these roles; in others they are separate agents.

```mermaid
flowchart TD
    Q[Your question] --> P[Plan: split into sub-questions]
    P --> S[Search]
    S --> R[Read and extract passages]
    R --> M[Record what is known and what is missing]
    M -->|something is missing| S
    M -->|enough, or nothing new turns up| W[Write the report with citations]
    W --> V[Check claims against their sources]
    V -->|a claim fails| S
    V --> O[Report]
```

The arrow from "missing" back to "search" is what separates this from a chat model with a search button. The last check, from report back to search, shows good practice, not usual practice: in the open systems we read, citations were handled by instructions in the prompt, with no program that tests them.

### Why the loop matters

Take the question "Which regulator licenses the parent company of our current alarm vendor?" The first search can only be for the vendor. The result reveals the parent company. Only now can anyone search for the parent company's licence. A system that wrote all its searches at the start could not have written the second one, because it did not know the name.

Researchers call this conditioning the next query on what was found. In [IRCoT](https://arxiv.org/abs/2212.10509), alternating between reasoning and retrieval improved the share of needed passages found by up to 21 points, and answer quality by up to 15 points, over searching once, on four question sets. [Search-R1](https://arxiv.org/abs/2503.09516), which trains a model to decide for itself when and what to search, reported that it did 41 percent better than fixed retrieve-then-write methods with one small model and 20 percent better with a still smaller one. These four figures come from the papers' summaries, which is all we archived and which do not spell out the scoring, so take them as a direction rather than a size. The idea goes back to [ReAct](https://arxiv.org/abs/2210.03629) in 2022.

The loop has a weakness. If the first step produces a wrong parent company, every later search chases the wrong firm. Iteration magnifies mistakes as well as progress.

### Who decides when the plan is right

Products differ on where the person sits. Google's Gemini writes a research plan and waits for you to [revise or approve it](https://blog.google/products-and-platforms/products/gemini/google-gemini-deep-research/). OpenAI's version launched running [on its own](https://openai.com/index/introducing-deep-research/) once started, and added the ability to steer it part way through in February 2026. Anthropic describes an [orchestrator that hands work to parallel subagents](https://www.anthropic.com/research/multi-agent-research-system), with a separate step at the end that attaches citations. Perplexity describes a version in which the model [writes code that runs its own searches](https://www.perplexity.ai/hub/blog/deep-research-now-in-computer). We found no study that compares these arrangements on the same questions.

### Splitting the work

Several helpers can read more in the same time, each with its own context window. Anthropic reports that its multi-agent system [beat a single agent by 90.2 percent](https://www.anthropic.com/research/multi-agent-research-system) on an internal test that it has not published, so the size cannot be checked, and that parallel work cut research time by up to 90 percent for complex questions. It also reports the cost: such systems use about 15 times the tokens of an ordinary chat.

Splitting goes wrong when the instructions are thin. Anthropic found that helpers given short instructions sometimes [ran the exact same searches](https://www.anthropic.com/research/multi-agent-research-system) as each other. The fix is to give each one a goal, the form its answer should take, which tools to use, and where its territory ends. A study of [why multi-agent systems fail](https://arxiv.org/abs/2503.13657), covering 1,642 recorded runs (not only research runs), found agents repeating steps in 15.7 percent of cases, not noticing they were finished in 12.4 percent, and stopping too early in 6.2 percent.

### A worked example with real numbers

LangChain publishes an open system and a [table of what it cost to run](https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md) on a set of 100 research tasks. Follow the default settings through.

- The default settings use GPT-4.1 as the research model. All 100 tasks used 58,015,332 tokens, so one task used about 580,000. That is more than a thousand pages of text read and written for a single report.
- All 100 cost 45.98 US dollars, so one report cost about 46 cents.
- The system scored 0.4309 on a quality measure called RACE. A model acting as judge marks both the system's report and a strong reference report against the same criteria, and the score is the system's marks divided by the sum of both. So 0.50 means as good as the reference, below 0.50 means weaker, and 1.00 would mean the reference scored nothing.

For scale, the authors of this [benchmark](https://arxiv.org/abs/2506.11763) reported 0.489 for Gemini's deep research product, 0.470 for OpenAI's and 0.423 for Perplexity's in 2025, using the model Gemini 2.5 Pro as judge. LangChain says its own [scores come from the same method](https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md) with a Gemini model as judge, but does not say which version. So the two sets are only roughly comparable: 0.4309 is in the neighbourhood of the commercial products of that time, and even the 0.4943 reached with GPT-5 further down is not proof of beating them. Nobody in these sources says how much the score wobbles from one run to the next, so treat gaps of about 0.01 as possibly noise.

Now change the settings. With Claude Sonnet 4 doing the research instead of GPT-4.1, the table shows 138,917,050 tokens, 187.09 dollars and 0.4401: a different model, more than twice the tokens and four times the money, for a gain of about 2 percent. A third setting kept GPT-4.1 for research but used a smaller, cheaper model to summarise pages. It used 207,005,549 tokens at 87.83 dollars and scored 0.4344, so 3.6 times the tokens bought under 1 percent. The table does not say why a smaller summariser led to so many more tokens. A fourth, with GPT-5 as the research model, used 204,640,896 tokens and scored 0.4943; no cost is given.

The third and fourth rows use almost the same number of tokens, and the fourth scores about 14 percent higher (15 percent above the default). The lesson is that a rise in tokens did not by itself bring a rise in quality, that which model does the research can matter a great deal, and that a dearer model is not automatically that model. It is one table from one project, two rows differ in more than one way, and each was run once, so hold the conclusion loosely.

## How it got here

In 2020, [RAG](https://arxiv.org/abs/2005.11401) set the first pattern: retrieve passages once from a fixed collection, then write. It grounds answers in documents but cannot follow a trail.

In late 2022, ReAct and IRCoT let the model alternate between thinking and searching. The next search could now depend on the last result. Every system described here descends from that change.

In 2023 and 2024, open projects added planning. [STORM](https://arxiv.org/abs/2402.14207) interviews imagined experts from several viewpoints and builds an outline before writing. Against a system that only gathers documents and writes from an outline, the share of its articles that experienced Wikipedia editors judged organised was 25 points higher, and broad in coverage 10 points higher. Its authors also reported that it could carry over bias from its sources and link facts that are not related, and the [project page](https://raw.githubusercontent.com/stanford-oval/storm/main/README.md) says its output is not ready for publication.

In the same years, researchers worked out how to measure whether citations hold up. [ALCE](https://arxiv.org/abs/2305.14627) defined citation precision and recall, and found that on one set of open-ended questions even the best models of 2023 lacked complete citation support half the time.

From December 2024 the large companies shipped products under the "deep research" name. The mechanisms were then about two years old. From 2025 the newer work trains models to search well, not only to be prompted to.

Then the measuring caught up. [BrowseComp](https://arxiv.org/abs/2504.12516) appeared in April 2025, [DeepResearch Bench](https://arxiv.org/abs/2506.11763) in June, and its successor with expert checklists, [DeepResearch Bench II](https://arxiv.org/abs/2601.08536), in January 2026. The successor showed how much the products miss.

Three approaches have been tried and found wanting, and are worth not repeating: searching once for a question with several steps, counting citations as a measure of quality, and asking a model to correct itself with no new information.

## Who is who

**Companies with products.** OpenAI ([ChatGPT deep research](https://openai.com/index/introducing-deep-research/)), Google ([Gemini Deep Research](https://gemini.google/overview/deep-research/)), Perplexity ([Deep Research](https://www.perplexity.ai/hub/products/deep-research)) and Anthropic (the Research feature whose [engineering account](https://www.anthropic.com/research/multi-agent-research-system) is the most detailed public description of a multi-agent design).

**Open projects you can read and run.** [STORM](https://raw.githubusercontent.com/stanford-oval/storm/main/README.md) from Stanford, [GPT Researcher](https://raw.githubusercontent.com/assafelovic/gpt-researcher/master/README.md), LangChain's [Open Deep Research](https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md), and Hugging Face's [smolagents example](https://huggingface.co/blog/open-deep-research). LangChain's is useful to study because its limits are written in [its configuration](https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/src/open_deep_research/configuration.py): at most 5 helpers at once, 6 rounds by the planner and 10 by each helper.

**Search providers.** Tavily ([interface](https://docs.tavily.com/documentation/api-reference/endpoint/search.md)), Exa ([deep search](https://exa.ai/docs/search/deep-search.md)) and Brave ([search interface](https://api-dashboard.search.brave.com/app/documentation/Web-Search-API)) sell the search step to people building their own. Their features look alike. We found no independent comparison of their quality.

**People who measure.** The teams behind BrowseComp, DeepResearch Bench, ALCE, [VeriScore](https://arxiv.org/abs/2406.19276) and [FACTS Grounding](https://arxiv.org/abs/2501.03200). No regulator or standards body appears in what we read; this field's yardsticks are academic and vendor benchmarks.

## The state of the art

### Finding things

The current best practice has four habits. Let each search depend on what came before. Treat rewording a query as something with a budget, because more variants drift off the subject ([a reproduction study](https://arxiv.org/abs/2604.27421) found gains often fail to carry over between search engines). Spend on reranking before letting the model think longer: in [one 2026 study](https://arxiv.org/abs/2611.32917), a fast reranker at each step raised a small model's (GPT-5.4 Mini) share of correct answers on BrowseComp-Plus, a version of BrowseComp with a fixed document collection, from 73.9 to 84.7 percent while cutting searches from 23 to 14. And when searching in parallel, keep a shared record of what is still missing: a system called [Argus](https://arxiv.org/abs/2605.16217) reported that, averaged over eight tests, it beat the same underlying setup without its method by 12.7 points with eight searchers and by 5.5 with one. These are recent preprints that others have not yet repeated.

### Checking what was written

The strongest method is to split a report into single claims and test each against the passage it cites. This is measurable: ALCE's automatic test agreed with human judges about 85 percent of the time on recall and 78 percent on precision. Full checking is slow, upwards of 100 seconds per answer with [VeriScore](https://arxiv.org/abs/2406.19276), and a [faster single-pass checker](https://arxiv.org/abs/2505.16973) runs 6.6 times as fast while largely agreeing with the slow one (a correlation of 0.80, where 1 is perfect agreement). It also has a ceiling: in VeriScore's study only 55 percent of claims could be confirmed from the top search results, and many of the rest could not be decided either way.

Checking while writing seems to help. A system that keeps a [working memory with fact-check feedback](https://arxiv.org/abs/2412.18069) raised the share of its claims that could be confirmed by 2 to 6 points. In the open systems we read, citation handling was left to instructions in the prompt.

What does not work is self-review with nothing new to go on. In [a careful 2023 study](https://arxiv.org/abs/2310.01798), asking GPT-3.5 to correct itself on a common-sense test took it from 75.8 percent right to 38.1, because it talked itself out of correct answers. When the model was told which answers were wrong, the same process helped. A related paper, [Self-Refine](https://arxiv.org/abs/2303.17651), found self-feedback improving scores by about 20 points on average across seven tasks such as writing dialogue. The reading that fits both is that self-review can polish writing but should not be trusted to fix facts. The failure was measured on reasoning questions with older models. That a second reviewer helps only when given the source text is our reasoning from these results, not something they tested.

### What is best, what is common, what is claimed

| Step | Best practice in the research | Usual practice | Typical marketing wording (our paraphrase) |
|---|---|---|---|
| Search | Loop conditioned on findings, with a record of gaps | In the open systems, a loop capped at a fixed number of rounds (a round is one set of searches followed by a look at the results); vendors do not publish the details | "Searches hundreds of sources" |
| Citations | Each claim tested against its passage | Link attached by the writing model | "Every claim is cited" |
| Review | Outside check: source text, separate reviewer | The same model rereads its draft | "Verified" |
| Quality | Facts found, measured against expert checklists | Length, polish, number of citations | A single benchmark score |

"Cited" also means different things in different products: links written as the text is generated, links added afterwards by a separate step, or a list of sources at the end. Do not assume two cited reports were checked the same way.

## What the numbers say

| Measure | Value | Date and source | What it does not show |
|---|---|---|---|
| Share of expert checklist items met, all three parts together. Best of the systems tested: OpenAI's deep research on its o3 model | 45.4 out of 100, over 132 tasks | Products as of late 2025: [Bench II](https://arxiv.org/abs/2601.08536) | How newer versions do |
| The same system, part by part | Finding expected facts 40.0, analysis 49.8, presentation 89.2, each out of 100 | [Bench II](https://arxiv.org/abs/2601.08536) | Whether the missing facts would change a decision |
| Share of cited statements that the cited page supports (citation precision) | Perplexity 90.2%, Gemini 81.4%, OpenAI 78.0%, judged by the model Gemini 2.5 Flash | 2025: [DeepResearch Bench](https://arxiv.org/abs/2506.11763) | Whether the page is true, or what was left out |
| Hard lookup questions answered correctly | OpenAI deep research 51.5%, a chat model (GPT-4o) with browsing 1.9%, people 29.2% | April 2025: [BrowseComp](https://arxiv.org/abs/2504.12516) | Report writing, which it does not test |
| References that do not exist, when a chat model writes from memory with no search | 55% (GPT-3.5), 18% (GPT-4) | 2023: [Walters and Wilder](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484980/) | Behaviour with search turned on |

The second row splits the first into its three parts. The sources we checked for this report do not give the weighting that combines them, so the combined figure is not their simple average. The judge for both rows was Gemini 2.5 Pro.

The BrowseComp paper also measured whether models know when they are wrong, by asking each to state its confidence. Models that could browse judged their own certainty worse than models that could not. For example, GPT-4o with browsing was slightly more accurate than without (1.9 against 0.6 percent) and also more often sure of wrong answers. A confident tone from a browsing system tells you very little.

The citation row and the facts row together explain the main trap. A report can cite accurately and still miss most of what matters, because it only cites what it happened to find.

On price: a company building its own tool pays by the token. In December 2026 OpenAI listed 10 dollars per million tokens read and 40 per million written for [o3-deep-research](https://developers.openai.com/api/docs/models/o3-deep-research.md), and 2 and 8 for the smaller [o4-mini-deep-research](https://developers.openai.com/api/docs/models/o4-mini-deep-research.md). The total depends on how much a task reads, and these are different models from those in the worked example, so the 46 cents there does not carry over. A person using a chat product pays a subscription with a monthly limit on reports instead; plans and limits change often, so check the current page.

Vendors' own scores need care. Perplexity's [launch page](https://www.perplexity.ai/hub/blog/introducing-perplexity-deep-research) reported 21.1 percent on a very hard exam of expert questions called Humanity's Last Exam. Its [later product page](https://www.perplexity.ai/hub/products/deep-research) gives 36.4 percent for what it calls the legacy version and 50.5 for the new one. The legacy product had presumably changed since launch, but the pages do not say how, so the two figures for it cannot be compared.

## Disputes and unknowns

**Should a person approve the plan?** One side says approval catches a wrong reading of the question before money is spent on it. The other says people approve plans without reading them and want the result. No study we found compares the two on the same tasks. A controlled trial would settle it.

**Can a model judge another model's report?** A judge is a model marking work. The case for it: a 2023 study of chat answers found GPT-4 [agreeing with human judges 85 percent of the time](https://arxiv.org/abs/2306.05685), more than the 81 percent at which humans agreed with each other. The case against: the [FACTS team](https://arxiv.org/abs/2501.03200) found different judge models scoring the same answers about 8 to 15 points apart out of 100, when marking whether answers stuck to a given document, and models rating their own answers about 3 percent higher. A study of [position bias](https://arxiv.org/abs/2406.07791) found judges favouring an answer for where it appears. The likely explanation is that judges do well at picking the better of two answers and worse at strict claim-by-claim grading, though no study tested that. The safe practice is to name the judge next to any score and to check it against human judgements on your own material.

**Does more reading help?** Anthropic found that [token use alone explained 80 percent of the variation](https://www.anthropic.com/research/multi-agent-research-system) in scores on BrowseComp. In LangChain's table, changing only the summarising model raised total tokens 3.6 times and the score by under 1 percent. That was not a designed test of reading more, since the research model may not have seen any extra pages. The two results measure different things on different tasks, and whether more reading helps with report writing is open.

**Do scores show progress over the years?** Tests that search the live web cannot be repeated, since the web changes. [BrowseComp-Plus](https://arxiv.org/abs/2508.06600) fixes the collection of documents to solve this, so its scores and the live ones cannot be lined up.

**What nobody knows from public evidence:** how often shipped products cite pages that do not exist; which search provider is best; how the products compare today on identical questions; and whether the gains reported for parallel searching hold up when others repeat them.

**How far to trust this report.** It draws on about 68 sources gathered in a single round of searching, with no second round to fill gaps. The main figures were matched against saved copies of the sources. For many academic papers only the summary page was saved, so those figures are as the authors state them, without the conditions the full text may attach. No human expert has reviewed it. It was written by an AI system, the kind of tool it describes.

## What to do

**Should you use a deep research tool at all?** Yes for gathering on questions that need many connected lookups, where you will check what you rely on. No for a quick fact, where an ordinary search is faster. If you use it only to gather, a bad report costs you some minutes. If you act on it unchecked, it can cost whatever the decision is worth.

**How much should you check?** Check every claim your decision depends on by opening the source and finding the words. For the alarm vendor, that means the licence, the price and the contract terms, not the company history. Then ask whether the source is in a position to know: a regulator's register beats the firm's own page, which beats an unsigned article. There is no safe error rate to accept for a claim you will sign a contract on.

**How should you judge a report, or a vendor's claim?** Ask what is missing before asking whether what is there is right. Before reading, write down what you must know to decide (for the alarm vendor: licensed, price, notice period, complaints) and see which are answered. To compare tools, or to test a claim such as "90 percent accurate with citations", give each the same five or so questions you already know the answers to (pick ones like your real work, including at least one that takes several lookups), run each twice, and count wrong statements, missed facts and citations that do not support their sentence separately. Five questions will expose a bad tool, though they cannot rank two close ones or confirm a figure like 90 percent. More than one unsupported or wrong statement in ten checked is evidence against that claim. Ask the vendor what was measured, on which questions, by whom, and who judged.

**What should you keep out of it?** Whatever you type, and any file you attach, goes to the provider. We collected nothing on how providers store or use it, so read their terms before entering anything confidential. Web pages can also carry text written to steer a model that reads them, known as [indirect prompt injection](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/). Be wary of connecting a research tool to your email or private files while it is also reading the open web.

**If you are building one.** Let searches follow findings. Give every helper a goal, an output shape and a boundary. Set limits in code, since LangChain's prompt asks for about five searches while its code allows ten rounds, and the code is what binds. Test claims against passages. Never let the writer be the only checker. Once the needed pages are being found, try a different research model or a checking step before paying for more reading, and measure the gain, since a dearer model may add little. These would change if a fixed, repeatable comparison showed otherwise.

**When to look again.** By December 2027, or sooner if a successor to DeepResearch Bench appears or someone publishes a repeatable comparison of products or search providers.

## Further reading

- [Anthropic on its multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system): the clearest account of how one is built and what goes wrong.
- [DeepResearch Bench II](https://arxiv.org/abs/2601.08536): how to measure what a report missed, with the sobering results.
- [Large language models cannot self-correct reasoning yet](https://arxiv.org/abs/2310.01798): why checking must come from outside.
- [ALCE](https://arxiv.org/abs/2305.14627): what it takes for a citation to support a sentence.
- [LangChain's Open Deep Research](https://raw.githubusercontent.com/langchain-ai/open_deep_research/main/README.md): a working system with its settings and costs laid out.
