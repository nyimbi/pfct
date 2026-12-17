# Synthesis: six more innovation lenses

## Executive synthesis

PFCT's 13 lenses all start from the product, its competitors and its current users. The six additions look elsewhere. Lead users and workarounds start from what users already built (F-INNOV-01). Non-consumption starts from people who use nothing (F-INNOV-02). Morphological analysis enumerates the solution space instead of sampling it (F-INNOV-03). Business model patterns change how value is captured (F-INNOV-05). The 10x question rules out incremental answers (F-INNOV-06). Working backwards generates a candidate from every question its FAQ cannot answer (F-INNOV-04). Every lens generates and none only cuts, so the lane gate sets floors (40 candidates, 20 kept, every lens heard from) and checks the pool row by row instead of looking for framework names.

## Problem framing

An innovation pass fails in two ways: it searches too narrowly and finds what competitors already have, or it generates novelty nobody needs. The first is a breadth problem, so the new generators cover populations and spaces the existing lenses miss. The second is an evidence problem, so every candidate must name a pain from `00-users.yaml` and, if kept, evidence. The old gate addressed neither. It passed any section that contained a framework's name.

## Historical context and evolution

Morphological analysis comes from Zwicky's work at Caltech in the 1940s to 1960s and was computerised by the Swedish Morphological Society (F-INNOV-03). Lead-user theory dates from von Hippel's 1986 paper and was consolidated in his 2005 book (F-INNOV-01). Christensen's non-consumption framing comes from *The Innovator's Solution* (2003) and is now carried by his institute (F-INNOV-02). Working backwards was described publicly by Vogels in 2006 (F-INNOV-04). The St. Gallen patterns were published in 2013 to 2014 (F-INNOV-05). The 10x principle comes from Google X in the 2010s (F-INNOV-06).

## Theoretical underpinnings

Morphological analysis has a formal core. A field of parameters with value counts n_1 to n_k has N = n_1 × n_2 × ... × n_k configurations; Ritchey's example has 4×4×4×3×3×4 = 2304. Cross-consistency assessment marks incompatible value pairs, and any configuration that contains one is removed. Checking all pairs costs O((Σ n_i)^2) judgements, against N configurations, which is why the pass is tractable when enumerating whole configurations is not. Lead-user theory is a two-condition definition: ahead of a trend, and expected benefit high enough to justify building a solution. The floors (pool >= 40, kept >= 20, every one of the 19 lenses heard from) are kit rules, not theorems: they rest on lenses finding different candidates, and no source measures that.

## SOTA synthesis

| Lens | Generates from | Output a lane records | Source |
|---|---|---|---|
| Lead users and workarounds | User-built scripts, spreadsheets, plugins, forum threads | The workaround, how many users show it, the need it reveals | F-INNOV-01 |
| Non-consumption | People with the job and no product | The barrier (time, access, skill, money) and who it blocks | F-INNOV-02 |
| Morphological analysis | Solution parameters and their values | The field, the pruned solution space, the configurations chosen | F-INNOV-03 |
| Business model patterns | 55 capture patterns | The pattern, and the job and evidence it fits | F-INNOV-05 |
| 10x forcing question | A 10x target on time, cost or skill | What would have to be true; the approach it forces | F-INNOV-06 |
| Working backwards | The domain's launch press release and its hardest FAQ | A candidate for every question without a good answer | F-INNOV-04 |

## Contested and open questions

- Whether breadth across lenses yields better candidates than depth in one is unmeasured. The kit treats convergence across lenses as a signal; that is a design bet.
- Lead-user search by agents in public forums may over-sample vocal users. The evidence check asks for the size of the population that shares the pain.
- The 10x principle is survivorship-prone: the source is the lab that chose it.

## Implications for design

- `prompts/innovation.md` gains the six lenses, makes Kano and working backwards generators too, and states the floors.
- `prompts/research.md` question 5 lists them.
- The lane template's Innovation analysis section becomes a candidate pool table: Candidate, Pain, Lenses, Evidence, Kano, Verdict.
- `pfct_gates/lanes.py` checks that table's facts. It does not judge whether an idea is good; that stays with the reviewer.

## Gaps and next research

- A comparative study of ideation methods by downstream product value would test the breadth floor.
- A method for estimating how many users share a workaround found in public sources, so lead-user candidates can be sized.
- The St. Gallen working paper from an official host, to replace the publisher's catalogue page.
