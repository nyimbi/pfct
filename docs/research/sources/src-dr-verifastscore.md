# VeriFastScore: Speeding up long-form factuality evaluation

- locator-scope: archived extract for src-dr-verifastscore
- url: https://arxiv.org/abs/2505.16973
- fetched: 2026-12-12 (re-archived full text 2026-12-12 after independent review found the abstract-only archive insufficient)
- tier: T1 | kind: review | credibility: 0.75
- sha256: 71988cf1e5e31a0147c7adef9079e561cb3f5fd2569dc366ee1b7bb267ff94cd
- raw: docs/research/sources/raw/src-dr-verifastscore.html | markdown: docs/research/sources/md/src-dr-verifastscore.md

## Passage 1
- locator: "Verification cost"

> by decomposing an input response into atomic claims and then individually verifying each claim. While effective and interpretable, these methods incur numerous LLM calls and can take upwards of 100 seconds to evaluate a single response, limiting their practicality in large-scale evaluation and training scenarios. To address this, we propose VeriFastScore, which leverages synthetic data to fine-tune Llama3.1 8B for *simultaneously* extracting and verifying all verifiable claims within a given text based on evidence from Google Search. We show that this task cannot be solved via few-shot prompting with closed LLMs due to its complexity: the model receives 4K tokens of evidence on average and needs to concurrently decompose claims, judge their verifiability, and verify them against noisy evidence.

## Passage 2
- locator: "Speedup"

> However, our fine-tuned VeriFastScore model demonstrates strong correlation with the original VeriScore pipeline at both the example level () and system level () while achieving an overall speedup of 6.6 (9.9 excluding evidence retrieval) over VeriScore. To facilitate future factuality research, we publicly release our VeriFastScore model and synthetic datasets.11 1 Code and data available at https://github.com/RishanthRajendhran/VeriFastScore. ## 1 Introduction Modern methods to evaluate the factuality of long-form generation, such as FactScore Min et al. (2023), Safe Wei et al. (2024), and VeriScore Song et al. (2024), rely on a pipelined approach that uses LLMs to decompose an input text into “atomic” claims and then verify each claim against retrieved evidence documents.

## Claim

VeriFastScore: full claim verification costs upwards of 100s per response; a fine-tuned single-pass verifier speeds it 6.6x at r=0.80 example-level correlation.

## Stop

Speedup measured against VeriScore-style verification on the authors' setup; correlation, not equivalence with human judgement.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output) (full text re-archived 2026-12-12); quotes verbatim from that conversion, whitespace collapsed.
