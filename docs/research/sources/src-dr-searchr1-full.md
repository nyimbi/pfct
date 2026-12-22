# Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning

- locator-scope: archived extract for src-dr-searchr1-full
- url: https://arxiv.org/html/2503.09516
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 951e464fbf3106938dd06f259ddfe50fc8143c6be42f4afed929f2d51261ab10
- raw: docs/research/sources/raw/src-dr-searchr1-full.html | markdown: docs/research/sources/md/src-dr-searchr1-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Bowen Jin Affiliation: Department of Computer Science, University of Illinois at Urbana-Champaign Email: jinsungyoon@google.com Hansi Zeng Affiliation: Center for Intelligent Information Retrieval, University of Massachusetts Amherst Email: soarik@google.com Zhenrui Yue Affiliation: Department of Computer Science, University of Illinois at Urbana-Champaign Jinsung Yoon Affiliation: Google Cloud AI Research{bowenj4,zhenrui3,dwang24,hanj}@illinois.edu, {hzeng, zamani}@cs.umass.edu Sercan Ö. Arık Affiliation: Google Cloud AI Research{bowenj4,zhenrui3,dwang24,hanj}@illinois.edu, {hzeng, zamani}@cs.umass.edu Dong Wang Affiliation: Department of Computer Science, University of Illinois at Urbana-Champaign Hamed Zamani Affiliation: Center for Intelligent Information Retrieval, University of Massachusetts Amherst Jiawei Han Affiliation: Department of Computer Science, University of Illinois at Urbana-Champaign

## Passage 2
- locator: "opening prose, paragraph 2"

> Efficiently acquiring external knowledge and up-to-date information is essential for effective reasoning and text generation in large language models (LLMs). Prompting advanced LLMs with reasoning capabilities to use search engines during inference is often suboptimal, as the LLM might not fully possess the capability on how to interact optimally with the search engine. This paper introduces Search-R1, an extension of reinforcement learning (RL) for reasoning frameworks where the LLM learns to autonomously generate (multiple) search queries during step-by-step reasoning with real-time retrieval. Search-R1 optimizes LLM reasoning trajectories with multi-turn search interactions, leveraging retrieved token masking for stable RL training and a simple outcome-based reward function. Experiments on seven question-answering datasets show that Search-R1 improves performance by 24% (Qwen2.5-7B) and 20% (Qwen2.5-3B) over various RAG baselines under the same setting. This paper further provides empirical insights into RL optimization methods, LLM choices, and response length dynamics in retrieval-augmented reasoning. The code and model checkpoints are available at https://github.com/PeterGriffinJin/Search-R1.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
