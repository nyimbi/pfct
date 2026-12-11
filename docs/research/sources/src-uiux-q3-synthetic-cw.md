# Synthetic Cognitive Walkthrough: Aligning Large Language Model’s Performance with Human Cognitive Walkthrough

- locator-scope: archived extract for src-uiux-q3-synthetic-cw
- url: https://arxiv.org/html/2512.03568v1
- fetched: 2026-12-11
- published: 2025-12
- tier: T2 | kind: review | credibility: 0.8
- models and dates: GPT-4 and Gemini-2.5-pro; 10 human participants; two mobile apps, 6 tasks each
- sha256: 698bd897426be954f3cf7f0787e202d209d06f72e090275773121dada35c6f73
- raw: docs/research/sources/raw/src-uiux-q3-synthetic-cw.html | markdown: docs/research/sources/md/src-uiux-q3-synthetic-cw.md

## Passage 1
- locator: "Abstract"

> Conducting usability testing like cognitive walkthrough (CW) can be costly. Recent developments in large language models (LLMs), with visual reasoning and UI navigation capabilities, present opportunities to automate CW. We explored whether LLMs (GPT-4 and Gemini-2.5-pro) can simulate human behavior in CW by comparing their walkthroughs with human participants. While LLMs could navigate interfaces and provide reasonable rationales, their behavior differed from humans. LLM-prompted CW achieved higher task completion rates than humans and followed more optimal navigation paths, while identifying fewer potential failure points. However, follow-up studies demonstrated that with additional prompting, LLMs can predict human-identified failure points, aligning their performance with human participants. Our work highlights that while LLMs may not replicate human behaviors exactly, they can be leveraged for scaling usability walkthroughs and providing UI insights, offering a valuable complement to traditional usability testing.

## Passage 2
- locator: "§4.1 Results, completion and paths"

> As shown in Figure 3, regarding completion rate, we found that all but one of the 16 LLM runs was able to navigate the screens and complete all user tasks. Whereas 6 out of 10 human participants encountered some difficulties. On average, humans achieved a lower completion rate () than both GPT () and Gemini (). We also found that comparing those who did complete the tasks, humans had to take more steps () than GPT () and Gemini () did. When compared to the optimal path, we also found that the the LLMs’ walkthroughs were closer to the optimal path than humans, with the humans () achieving a statistically significantly higher JS score than both GPT () and Gemini ().

## Passage 3
- locator: "§4.1 Results, failure points"

> We also found that LLMs noted fewer issues in their think-aloud when navigating the interfaces. On average, human evaluators identified 7.5, whereas GPT runs identified 0.6, and Gemini runs identified 0.5. In total, all human users identified 10 potential failure points, whereas all GPT and Gemini runs aggregated only found 3. This illustrates that LLM achieved a much lower coverage of the potential failure points in contrast to the human users, which again confirms LLMs’ ability to navigate the interfaces more successfully and optimally, as it fails to identify the potential breakdowns. For instance, when prompted to find a lesson about food and drink on 1(b), a human participant’s (P5’s) thought process was: “the course option or the everyday conversation both seem to be reasonable to contain info about food and drink, though probably the everyday conversation may have more conversational content and the other one may have more targeted words and phrases content related. I’m not sure what to do here.” P5 explicitly pointed out a potential failure point. However, though LLM similarly observed that the two options – tap on course blocks or tap on everyday conversation – could both serve the purpose here, it did not explicitly mention that this would be confusing. Instead, it was able to prioritize one of the options. LLM shared that tap on course blocks is more likely to be the next step than tap on everyday conversation because the courses section might offer “a structured way to locate and select a specific lesson about ordering food and drink.”

## Claim

LLM agents walking through apps completed tasks more often and more directly than people (15 of 16 runs completed every task; 6 of 10 people struggled) and surfaced far fewer failure points (0.5 to 0.6 per run against 7.5 per person); explicit prompting for failure points with full journey context brought them closer to human findings.

## Stop

Small sample (10 people, two apps); GPT-4 and Gemini 2.5; the authors suspect their own rational-navigation prompt made agents more competent than users.

## Conversion

Raw bytes fetched with curl (plain GET). Stored markdown converted from the raw bytes with trafilatura (markdown output, tables and formatting kept); quotes are verbatim from that conversion. The converter drops inline MathML, so some numbers that the paper typesets as math are missing from prose passages; table rows keep them.
