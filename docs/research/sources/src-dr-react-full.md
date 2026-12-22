# ReAct: Synergizing Reasoning and Acting in Language Models

- locator-scope: archived extract for src-dr-react-full
- url: https://arxiv.org/html/2210.03629
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: a30111b3cc386f2f8d443d6d60ae2b3ad66fd3b4567ec9160088cd3a98c6eb15
- raw: docs/research/sources/raw/src-dr-react-full.html | markdown: docs/research/sources/md/src-dr-react-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Shunyu Yao ^(††)thanks: Work during Google internship. Projet page with code: https://react-lm.github.io/. Affiliation: Department of Computer Science, Princeton University Affiliation: {shunyuy,karthikn}@princeton.edu Jeffrey Zhao Affiliation: Google Research, Brain team Affiliation: {jeffreyzhao,dianyu,dunan,izhak,yuancao}@google.com Dian Yu Affiliation: Google Research, Brain team Affiliation: {jeffreyzhao,dianyu,dunan,izhak,yuancao}@google.com Nan Du Affiliation: Google Research, Brain team Affiliation: {jeffreyzhao,dianyu,dunan,izhak,yuancao}@google.com Izhak Shafran Affiliation: Google Research, Brain team Affiliation: {jeffreyzhao,dianyu,dunan,izhak,yuancao}@google.com Karthik Narasimhan Affiliation: Department of Computer Science, Princeton University Affiliation: {shunyuy,karthikn}@princeton.edu Yuan Cao Affiliation: Google Research, Brain team Affiliation: {jeffreyzhao,dianyu,dunan,izhak,yuancao}@google.com

## Passage 2
- locator: "opening prose, paragraph 2"

> While large language models (LLMs) have demonstrated impressive performance across tasks in language understanding and interactive decision making, their abilities for reasoning (e.g. chain-of-thought prompting) and acting (e.g. action plan generation) have primarily been studied as separate topics. In this paper, we explore the use of LLMs to generate both reasoning traces and task-specific actions in an interleaved manner, allowing for greater synergy between the two: reasoning traces help the model induce, track, and update action plans as well as handle exceptions, while actions allow it to interface with and gather additional information from external sources such as knowledge bases or environments. We apply our approach, named ReAct, to a diverse set of language and decision making tasks and demonstrate its effectiveness over state-of-the-art baselines in addition to improved human interpretability and trustworthiness. Concretely, on question answering (HotpotQA) and fact verification (Fever), ReAct overcomes prevalent issues of hallucination and error propagation in chain-of-thought reasoning by interacting with a simple Wikipedia API, and generating human-like task-solving trajectories that are more interpretable than baselines without reasoning traces. Furthermore, on two interactive decision making benchmarks (ALFWorld and WebShop), ReAct outperforms imitation and reinforcement learning methods by an absolute success rate of 34% and 10% respectively, while being prompted with only one or two in-context examples.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
