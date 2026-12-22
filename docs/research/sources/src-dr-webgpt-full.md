# WebGPT: Browser-assisted question-answering with human feedback

- locator-scope: archived extract for src-dr-webgpt-full
- url: https://arxiv.org/html/2112.09332
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: ce2b14b598b5e97eb906c1b855666c246f035e2d42dd89f547b0e78caa711837
- raw: docs/research/sources/raw/src-dr-webgpt-full.html | markdown: docs/research/sources/md/src-dr-webgpt-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Reiichiro Nakano ^(††)thanks: Equal contribution, order randomized. Correspondence to: reiichiro@openai.com, jhilton@openai.com, suchir@openai.com, joschu@openai.com Jacob Hilton¹¹footnotemark: 1 Suchir Balaji¹¹footnotemark: 1 Jeff Wu Long Ouyang Christina Kim Christopher Hesse Shantanu Jain Vineet Kosaraju William Saunders Xu Jiang Karl Cobbe Tyna Eloundou Gretchen Krueger Kevin Button Matthew Knight Benjamin Chess John Schulman OpenAI

## Passage 2
- locator: "opening prose, paragraph 2"

> We fine-tune GPT-3 to answer long-form questions using a text-based web-browsing environment, which allows the model to search and navigate the web. By setting up the task so that it can be performed by humans, we are able to train models on the task using imitation learning, and then optimize answer quality with human feedback. To make human evaluation of factual accuracy easier, models must collect references while browsing in support of their answers. We train and evaluate our models on ELI5, a dataset of questions asked by Reddit users. Our best model is obtained by fine-tuning GPT-3 using behavior cloning, and then performing rejection sampling against a reward model trained to predict human preferences. This model’s answers are preferred by humans 56% of the time to those of our human demonstrators, and 69% of the time to the highest-voted answer from Reddit.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
