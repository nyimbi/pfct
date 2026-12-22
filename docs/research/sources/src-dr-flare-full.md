# Active Retrieval Augmented Generation

- locator-scope: archived extract for src-dr-flare-full
- url: https://arxiv.org/html/2305.06983
- fetched: 2026-12-22
- tier: T1 | kind: review | credibility: 0.75
- sha256: 00641c2a553cf27047631d3b81fbc01ecccaedd699197d795988f7586c307fff
- raw: docs/research/sources/raw/src-dr-flare-full.html | markdown: docs/research/sources/md/src-dr-flare-full.md

## Passage 1
- locator: "opening prose, paragraph 1"

> Zhengbao Jiang ^(††)thanks: ˜˜Lead contributors. Affiliation: Language Technologies Institute, Carnegie Mellon University Email: zhengbaj@cs.cmu.edu Frank F. Xu¹¹footnotemark: 1 Affiliation: Language Technologies Institute, Carnegie Mellon University Email: fangzhex@cs.cmu.edu Luyu Gao¹¹footnotemark: 1 Affiliation: Language Technologies Institute, Carnegie Mellon University Email: luyug@cs.cmu.edu Zhiqing Sun¹¹footnotemark: 1 Affiliation: Language Technologies Institute, Carnegie Mellon University Email: zhiqings@cs.cmu.edu Qian Liu Affiliation: Sea AI Lab Email: gneubig@cs.cmu.edu Jane Dwivedi-Yu Yiming Yang Jamie Callan Graham Neubig Affiliation: Language Technologies Institute, Carnegie Mellon University Affiliation: FAIR, Meta

## Passage 2
- locator: "opening prose, paragraph 2"

> Despite the remarkable ability of large language models (LMs) to comprehend and generate language, they have a tendency to hallucinate and create factually inaccurate output. Augmenting LMs by retrieving information from external knowledge resources is one promising solution. Most existing retrieval augmented LMs employ a retrieve-and-generate setup that only retrieves information once based on the input. This is limiting, however, in more general scenarios involving generation of long texts, where continually gathering information throughout generation is essential. In this work, we provide a generalized view of active retrieval augmented generation, methods that actively decide when and what to retrieve across the course of the generation. We propose Forward-Looking Active REtrieval augmented generation (FLARE), a generic method which iteratively uses a prediction of the upcoming sentence to anticipate future content, which is then utilized as a query to retrieve relevant documents to regenerate the sentence if it contains low-confidence tokens. We test FLARE along with baselines comprehensively over 4 long-form knowledge-intensive generation tasks/datasets. FLARE achieves superior or competitive performance on all tasks, demonstrating the effectiveness of our method.¹¹ 1 Code and datasets are available at https://github.com/jzbjyb/FLARE.

## Stop

Full text of the paper, archived so the domain report can state its definitions and equations. The passages only show the document is the one named.

## Conversion

HTML converted with pandoc, MathML replaced by its LaTeX alttext; PDF converted with pdftotext.
