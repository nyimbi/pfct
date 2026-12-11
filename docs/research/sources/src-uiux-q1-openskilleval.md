# OpenSkillEval: Automatically Auditing the Open Skill Ecosystem for LLM Agents (arXiv 2605.23657v2)

- locator-scope: archived extract for src-uiux-q1-openskilleval
- url: https://arxiv.org/html/2605.23657v2
- fetched: 2026-12-11
- tier: T1 | kind: review | credibility: 0.8 | publisher_sells: false
- sha256: 6b2e50b2387eb92afe6cfd1ad561b5038a59bc4267c9b40dd679e9324dc38be2
- raw: docs/research/sources/raw/src-uiux-q1-openskilleval.html | markdown: docs/research/sources/md/src-uiux-q1-openskilleval.md

## Passage 1
- locator: "Section 3, skill effects across agents"

> For example, GPT-5.3-codex agents generally make weaker use of skills, and in many cases perform worse with skills than without them. This suggests that skill augmentation is not universally beneficial

## Passage 2
- locator: "Section 3, analysis of visual tasks"

> In terms of output quality, our analysis reveals a clear relationship between skill design and observed performance. First, after introducing skills, models almost always achieve higher visual-design scores than in the *no-skills* setting (in all 6 presentation-generation settings, and in roughly half of the poster-generation and front-end web design settings). Moreover, this improvement tends to grow with the richness of the skill’s *design priors*. This suggests that well-designed visual priors can directly raise the lower bound of visual artifact quality by providing concrete design guidance that the model can readily exploit.
> At the same time, however, content-related metrics such as *Completeness* and *Fidelity* may be slightly degraded. One reason is that skills themselves introduce additional input content and instructions, which the model must process and adapt during generation, thereby placing additional burden on both layout planning and content allocation.

## Claim

Across 600+ generated tasks and 30 skills, design skills raised VLM-judged visual scores in only about half of front-end web design settings, cost 3 to 5 times the tokens, and could lower content completeness.

## Stop

Preprint; judged by Claude Opus 4.6 as VLM judge validated by four NLP researchers, not designers or end users; does not test impeccable, frontend-design or ai-design-check.

## Conversion

trafilatura 2.0.0 extract(output_format=markdown, include_formatting, favor_recall, include_tables); quotes are verbatim from that conversion.
