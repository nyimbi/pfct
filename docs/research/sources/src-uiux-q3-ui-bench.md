# UI-Bench: A Benchmark for Evaluating Design Capabilities of AI Text-to-App Tools

- locator-scope: archived extract for src-uiux-q3-ui-bench
- url: https://arxiv.org/html/2508.20410v3
- fetched: 2026-12-11
- published: 2025-08-28 (v1), v3 2025-09-03
- tier: T2 | kind: review | credibility: 0.8
- models and dates: 10 commercial text-to-app tools available in 2025; judges are human experts (4,000+ blinded pairwise votes), not models
- sha256: 37eb5bd6aae5f7c9db40ea926494f28275f47582a2f96406167c57202f75839a
- raw: docs/research/sources/raw/src-uiux-q3-ui-bench.html | markdown: docs/research/sources/md/src-uiux-q3-ui-bench.md

## Passage 1
- locator: "§1 Introduction, paragraph on aesthetic ground truth"

> Aesthetic quality lacks a single objective ground truth, and is fundamentally perception-driven [Lavie and Tractinsky, 2004; Moshagen and Thielsch, 2010; Ngo et al., 2003]. Previous HCI work reports only moderate agreement across raters and substantial unexplained variance in aesthetic evaluations [von Wangenheim et al., 2018; Reinecke et al., 2013]. Public, non-blind crowd voting also suffers from social-influence herding: a single early up-vote can raise a post’s final score by about 25% [Muchnik et al., 2013].

## Passage 2
- locator: "§1 Introduction, primary endpoint"

> For this study, we use blinded pairwise judgements from expert designers as the primary endpoint. We omit automated image proxies as primary metrics because their alignment with human aesthetic preference is weak in our setting. For instance, though FID and CLIP are widely used automated proxies for image quality and alignment [Heusel et al., 2017; Radford et al., 2021], recent work shows such proxies can mis-rank or even contradict human preferences—especially for aesthetics and design-heavy images [Jayasumana et al., 2024; Kirstain et al., 2023; Xu et al., 2023; Lee et al., 2023]; see §2.3 for a survey and scope caveats. Procedural details for our pairwise protocol and ranking appear in §3.

## Passage 3
- locator: "§6 Limitations"

> Our findings reflect AI tools available in *2025* and desktop layouts, so they may not generalize to future tool releases, mobile layouts, or print media. Judgements from seasoned professionals reflect industry standards of polish, but expert taste correlates only moderately with lay-user appeal [Ngo et al., 2003]. Consumer perceptions can be influenced more by brand familiarity or novelty than by subtle typographic refinements. Next steps include testing AI generated designs against human-made designs to measure effect sizes versus AI, and a failure-mode dataset with a public codebook (typography, balance, color/contrast, detail work, responsiveness, brief adherence, resonance), and expert gold labels.

## Claim

For judging visual design quality, blinded expert pairwise comparison aggregated with a rating model is used as the primary endpoint because automated image proxies mis-rank human aesthetic preference and rater agreement on aesthetics is only moderate.

## Stop

Does not test model judges at all; excludes accessibility, load time and task usability; expert taste correlates only moderately with lay users.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
