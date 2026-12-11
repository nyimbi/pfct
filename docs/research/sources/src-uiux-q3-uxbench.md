# UXBench: Measuring the Actionability of LLM-Generated UX Critiques

- locator-scope: archived extract for src-uiux-q3-uxbench
- url: https://arxiv.org/html/2606.16262
- fetched: 2026-12-11
- published: 2026-06
- tier: T2 | kind: review | credibility: 0.8
- models and dates: Eight 2026 frontier models including GPT-5.4, Claude Sonnet 4.6, Gemini 3.1, Kimi K2.5, Qwen; fixed scorer GPT-5.4-Mini; blind expert human ratings
- sha256: c6e31dd69ec2ccde4c29f03df49e5e982b8a4d0bc487d33583e15fdd0596b26a
- raw: docs/research/sources/raw/src-uiux-q3-uxbench.html | markdown: docs/research/sources/md/src-uiux-q3-uxbench.md

## Passage 1
- locator: "§1 Introduction, second paragraph"

> Evaluating this capability is difficult because web UX is not fully visible from a screenshot or a static DOM snapshot. Many usability failures are interactional: a disabled control may have no explanation, a form may silently reject input, a destructive action may hide its consequences, or a mobile layout may collapse into an unusable state. Recent studies of digital forms and responsive interfaces show that usability depends on input organization, validation behavior, editing flow, and cross-device layout behavior, rather than only on the first rendered view (Iftikhar et al., 2020; Breitmayer et al., 2024; Parlakkılıç, 2021). Accessibility work similarly treats labels, error identification, focus behavior, status messages, and dynamic content changes as properties that must remain perceivable during interaction (World Wide Web Consortium (W3C), 2024; Mehralian et al., 2025). A judge that only inspects the first rendered view can therefore produce fluent but weakly grounded criticism. Reliable UX judging requires evidence collection: the model must exercise controls, observe state transitions, test error and recovery paths, and tie each finding to concrete behavior in the running interface.

## Passage 2
- locator: "§1 Introduction, protocol paragraph"

> Each UXBench run evaluates a judge model through a coverage-gated browser trajectory. The model prescans the fixture, forms an exploration plan, then repeatedly observes the rendered page, takes user-like actions, and inspects the resulting feedback. A coverage gate prevents premature termination: if the model attempts to stop before collecting sufficient evidence, the environment returns the unmet conditions and resumes exploration. After the trajectory, the model produces an evidence-grounded UX report over seven rubric dimensions. To measure whether the critique is actionable rather than merely plausible, UXBench passes the report to a fixed repair agent that edits the fixture while preserving the original product intent, brand identity, and interaction semantics. The repaired interface is then scored under a fixed evaluator, turning report actionability into a comparable signal.

## Passage 3
- locator: "§5 Results, human evaluation"

> Human evaluation confirms the broad signal but sharpens the top-tier separation. Figure 7 reports blind human ratings of the repaired interfaces produced from different judge-model reports. The human results broadly support the automated protocol at the coarse level: interfaces repaired from stronger judge reports are generally perceived as more usable by expert reviewers. However, the human ratings also make the separation less like a strict leaderboard and more like a top-tier cluster. GPT-5.4 and Claude-Sonnet-4.6 form the clearest upper group, with small dimension-level differences rather than a uniformly dominant model across all criteria. Meanwhile, some models that are competitive under automated repair lift do not translate that advantage into equally strong perceived interface quality. This distinction is important because automated repair lift measures whether a report helps a fixed repair agent improve rubric scores, whereas human evaluation captures whether the resulting webpage feels clearer, easier to navigate, more responsive, and more trustworthy to reviewers. Thus, the human study calibrates UXBench by supporting its actionability signal while showing that close model comparisons should be interpreted through human-perceived interface quality rather than automated scores alone. More detailed human–LLM comparison results are provided in Appendix E.

## Passage 4
- locator: "§7 Limitations"

> This work has several limitations. First, UXBench uses local-first static fixtures to ensure control and reproducibility, but this design cannot fully capture the dynamics of live production systems, such as personalization, backend failures, or long-term user behavior. Second, report actionability is measured through a fixed repair agent and fixed scorer, so the results reflect how well reports support this controlled repair pipeline rather than all possible developer workflows. Finally, our human validation uses expert reviewers but remains limited in scale; broader studies with more diverse users and deployment contexts would further clarify how automated UX-judge signals translate to real-world UX improvement.

## Claim

With 2026 frontier models, UX judging that must explore the running interface under a coverage gate and tie each finding to an observed interaction produces reports that measurably improve interfaces when repaired, and blind expert ratings broadly confirm the ranking, while automated scores alone overstate close differences.

## Stop

Static local fixtures, a fixed repair agent and scorer, and a small expert panel; measures actionability of critiques, not agreement with real user behaviour.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
