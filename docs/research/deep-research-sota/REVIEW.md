# Independent review: deep-research-sota

Date: 2026-12-12. Reviewer: separate agent session (hostile spot-check; read-only, no files edited by the reviewer). Method: 19 load-bearing claim bundles checked against archived extracts and converted markdown; all 37 F-DEEPRES ids resolved in `docs/research/findings.yaml`; all 136 quoted passages across the topic's extracts verified verbatim (whitespace-normalized) in stored markdown. Zero fabricated quotes.

Verdict: **not sound as archived**: the coordinator had archived arXiv abstract pages while researchers read full texts, so most headline numbers were unverified against the archive however true in the papers. Sound after the re-archive and text repairs below; this file records both the defects and the repairs so the trail stays honest.

## What passed mechanically

- Registry linkage complete: all 37 findings present, every source id in every finding resolves in `sources.yaml`, every inline `[src-dr-*](url)` link in the synthesis resolves. <!-- docs-qa: ignore LINK001 (placeholder link syntax in a code span) -->
- Quote verbatimity: 136/136 passages appear in stored markdown (vacuously for boilerplate second passages: see defect D13).
- LangChain cost bundle verified arithmetically from the archived table (3.57× tokens, +0.8% relative RACE, $0.46/$0.88/$1.87 per task derived correctly).

## Defects found and repairs applied

**D13 (core): archive contained abstract pages, not the artefacts read.** Q2 read arXiv PDFs, Q7 read MAST HTML v3, while the coordinator archived `arxiv.org/abs/...` pages whose extracts truncated abstracts and padded Passage 2 with arXivLabs boilerplate. Result: Bench II percentages, BrowseComp calibration, FACTS judge numbers, ALCE agreement figures, Huang self-correction numbers, and all five MAST rates were in neither extract nor markdown. **Repair:** re-archived full texts for 14 papers (arXiv HTML versions; FACTS/ALCE/VeriScore as PDFs via pdftotext where HTML was unavailable), regenerated extracts with passages containing the cited numbers, fixed registry titles from generic arXiv page titles to paper titles, updated sha256/bytes; Perplexity product page archived via firecrawl-local scrape for the 36.4% figure; Anthropic extract gained Passage 3 (80%-variance analysis). Second passages added where extracts had only one (FActScore, SAFE, MT-Bench, position bias).

**D1: Phantom stage-9 amendment.** Synthesis claimed a stage-9 checker-relativity rule that did not exist in DEEP-RESEARCH.md. **Repair:** rule added to §9 Interrogate citing F-DEEPRES-Q2-04.

**D2: Skill contradicted the packet rule; cost rule missing from skill.** The skill prescribed a "question-only packet" the under-specified form Q7-02 warns against: and had no cost recording. **Repair:** skill §Coordinator discipline now lists the four packet elements; cost-recording sentence added citing F-DEEPRES-Q6-01/02.

**D3: Eight-question floor unjustified and inconsistent.** No claim supported "eight"; the new floor landed while the stage-2 market table still listed seven questions. **Repair:** floor labelled an editorial protocol choice (not evidence-derived) in both DEEP-RESEARCH.md and the skill; eighth market-table row added (cost/worth-it).

**D4: "Up to" dropped; preprint strength upgraded.** Stage-4 paragraph stated IRCoT/Search-R1 gains flatly and labelled 2026 preprints "measured". **Repair:** restored "up to", scoped Search-R1 by model size, relabelled reported/preprint.

**D5: Logarithmic law from two uncontrolled points.** "+0.8%" was relative, configs differed in model mix, and the same table's GPT-5 row (+14.7% relative) contradicted a pure log-tokens law. **Repair:** rewritten as config-scoped observations with relative percentages labelled; no law fitted.

**D6: Stage-7 count error.** "Four outputs" listed five. **Repair:** "Five outputs"; verification item carried once re-archiving landed.

**D7: MAST transfer labelling lost.** DEEP-RESEARCH cited MAST flatly; synthesis dropped ChatDev/ProgramDev scoping. **Repair:** transfer-as-inference label restored in protocol; system scoping restored in synthesis and registry Q7-04.

**D8: "Established" labels vs registry `reported`.** **Repair:** synthesis theory labels downgraded to reported/reported-preprint/derived wording matching the registry.

**D9: "Halve accuracy" overgeneralisation.** One cell (GPT-3.5 CommonSenseQA 75.8→38.1); GPT-4 degraded modestly. **Repair:** scoped sentence in SOTA table.

**D10: Argus +12.7 mis-scoped** as coordinated-vs-uncoordinated delta (actually vs baseline at 1 vs 8 searchers). **Repair:** restated with backbone and averaging scope.

**D11: F-DEEPRES-Q1-02 mis-described.** README claimed it justified economics recording (no protocol text cites it) and omitted Anthropic's joint-95% framing. **Repair:** statement amended with the 95% joint context; README weakest-claim sentence corrected.

**D12: Bench II version mixing.** Percentages from v3 (2026-09-10) while the archived copy was v1. **Repair:** v3 labelling in registry Q2-01 and synthesis; full text re-archived at v3.

**D14: Stale README plan text.** "Q6, synthesis… Q1 to Q5" contradicted the Q6, Q8 table; Method named only q1, q5; PRISMA counts did not add up; depth table lacked per-axis synthesis sentences; Q1 independence=0 discharge unrecorded. **Repair:** all corrected (Q9 synthesis framing, q1: q8, reconciled PRISMA 70−2=68 +1 repair addition = 69 topic sources, axis sentences, explicit Q1 discharge via Q2).

**D15: Timeline rows without claim pointers.** **Repair:** pointer paragraph added mapping rows to F-DEEPRES ids; unmapped rows marked background.

**D16: Registry compressions.** Q4-02's "47% relative" basis unstated in source; Q6-01 range endpoints misaligned; Q3-02 compressed three papers into one causal sentence. **Repair:** each scoped to its source wording.

## Residual caveats (unchanged by repairs)

- Q1 architectures remain vendor claims (independence 0 inside that note), discharged at topic level by Q2's independent benchmarks; Perplexity Sonar primaries remain unfetched.
- BrowseComp-Plus full results were not in the Q2 lane (arXiv API 429s); Q8 archived its abstract page only: its 3.86%/55.9% figures rest on the abstract, flagged in Q8's note.
- Cost evidence remains one open system's table (Q6 corroboration 2); the protocol now says so wherever the numbers are used.
- MAST rates remain general-trace measurements; transfer to research delegation is labelled inference everywhere it is used.
