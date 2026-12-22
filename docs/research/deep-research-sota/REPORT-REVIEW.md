# Reader review

Report sha256: 1763285e14abb32b8c7945bf18a941e69c87a203d7717ba394f58c7e30ac6d9c
Verdict: understandable

## What I can now explain

A deep research tool is a language model run in a loop. It splits a question into parts, searches, reads, notes what is still missing, searches again using what it just learned, and then writes a cited report. The loop matters because some searches cannot be written until an earlier one has turned up a name. The same loop can also compound an early mistake. Some products hand the work to parallel helpers, which reads more but costs far more tokens and wastes effort when the helpers get thin instructions.

A footnote only shows that a source was pointed at. Whether the source supports the sentence, whether it is right, and whether the report found the facts that matter are three different questions. The tools tested in late 2025 wrote well and missed a lot (the best scored about 89 on presentation and 40 on expected facts). Citations were right roughly 78 to 90 percent of the time, as judged by another model. A model rereading its own draft with nothing new can make facts worse, so checking has to use the source text, another reviewer or a test.

When practitioners talk, I can follow planner, orchestrator and subagents, context window, retrieval, reranking, multi-hop, grounding, citation precision and recall, rubric and LLM judge. I know a benchmark score means little without the test, the judge and the date, and that live web scores and fixed collection scores cannot be lined up.

To test a vendor, I would give each tool about five real questions whose answers I know, run each twice, and count wrong statements, missed facts and unsupported citations separately, then ask what was measured, on what, by whom and who judged. To decide, I would use these tools for gathering and first drafts, open the source for every claim my decision rests on, keep confidential material out until I have read the provider's terms, and be careful about connecting private files while the tool reads the open web.

## What I could not understand or answer

1. What to do, judging a vendor's claim (minor). "More than one unsupported or wrong statement in ten checked is evidence against that claim" does not say it is weak evidence on a small sample: a tool that really is 90 percent accurate would show two or more errors in ten checks about one time in four. It also mixes wrong statements with unsupported citations. Fix: say how many statements to check before the rate means much, and which count applies to which claim.
2. The state of the art, Finding things (minor). "Spend on reranking before letting the model think longer" gives the reranker's gain but no figure for what longer thinking achieved, and does not say what "think longer" is as a setting. Fix: add the comparison or drop the clause.
3. How it works (minor). "The last check, from report back to search" does not match the diagram, where the check comes before the report. Fix: "from the claim check back to search".
4. What to do, If you are building one (minor). "About five searches" is set against "ten rounds", and a round holds a set of searches, so the two units do not compare directly. Fix: say the prompt's soft target is well below the code's ceiling, in one unit.
5. The state of the art, Checking what was written (minor). "In the open systems we read" never says which systems were read for code. Fix: name them once.
6. How it works, Why the loop matters (minor, the report says the sources are summaries only). The Search-R1 gains of 41 and 20 percent have no named measure. Fix: none without the full paper.
7. What to do (minor, the report says this was not collected or changes often). There is no subscription price range and nothing on how providers handle entered data. Fix: a later round could collect both.
