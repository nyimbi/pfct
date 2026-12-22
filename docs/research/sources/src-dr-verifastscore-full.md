# VeriFastScore: Speeding up long-form factuality evaluation

- locator-scope: archived extract for src-dr-verifastscore-full
- url: https://arxiv.org/html/2505.16973
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: e4f36dfcb036739702da2c796cb3dbe0f7a7b33dc6fed6bc346d0ee213c1891e
- raw: docs/research/sources/raw/src-dr-verifastscore-full.html | markdown: docs/research/sources/md/src-dr-verifastscore-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Rishanth Rajendhran Affiliation: University of Maryland, College Park Affiliation: {rishanth, miyyer}@umd.edu Amir Zadeh Affiliation: Lambda Labs Affiliation: {amirali.zadeh, matt.sarte, c}@lambdal.com Matthew Sarte Affiliation: Lambda Labs Affiliation: {amirali.zadeh, matt.sarte, c}@lambdal.com Chuan Li Affiliation: Lambda Labs Affiliation: {amirali.zadeh, matt.sarte, c}@lambdal.com Mohit Iyyer Affiliation: University of Maryland, College Park Affiliation: {rishanth, miyyer}@umd.edu

## Passage 2
- locator: "opening prose, paragraph 2"

> Metrics like FactScore and VeriScore that evaluate long-form factuality operate by decomposing an input response into atomic claims and then individually verifying each claim. While effective and interpretable, these methods incur numerous LLM calls and can take upwards of 100 seconds to evaluate a single response, limiting their practicality in large-scale evaluation and training scenarios. To address this, we propose VeriFastScore, which leverages synthetic data to fine-tune Llama3.1 8B for simultaneously extracting and verifying all verifiable claims within a given text based on evidence from Google Search. We show that this task cannot be solved via few-shot prompting with closed LLMs due to its complexity: the model receives \$\sim\$ 4K tokens of evidence on average and needs to concurrently decompose claims, judge their verifiability, and verify them against noisy evidence. However, our fine-tuned VeriFastScore model demonstrates strong correlation with the original VeriScore pipeline at both the example level ( \$r=\mathbf{0.80}\$ ) and system level ( \$r=\mathbf{0.94}\$ ) while achieving an overall speedup of 6.6 \$\times\$ (9.9 \$\times\$ excluding evidence retrieval) over VeriScore. To facilitate future factuality research, we publicly release our VeriFastScore model and synthetic datasets.¹¹ 1 Code and data available at https://github.com/RishanthRajendhran/VeriFastScore.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
