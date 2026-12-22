# Methodology: deep research and innovation

| | |
|---|---|
| Audience | The person starting a PFCT run, the reviewer judging one, and anyone who has to act on its output |
| Scope | The research protocol in `DEEP-RESEARCH.md` and `RESEARCH.md`, the 29 innovation lenses in `prompts/innovation.md`, and how their output reaches the plan |
| Source of truth | The protocol files themselves. This document explains them; where it and they differ, they win |
| Written | 2026-12-22, after the known-answer test and the second batch of lenses |

A PFCT run answers two questions before it changes any code: what is true in this domain, and what should exist that does not. The first is research. The second is innovation. They use different methods because they answer different questions. Research converges on what the evidence supports. Innovation deliberately diverges, then lets the evidence decide what survives.

One rule connects them: a generated idea is a candidate, not a feature. It becomes work only when a real pain, a source, and a test support it.

```mermaid
flowchart LR
  Q["Question and target"] --> R["Research topics: users, domain, competitors, product today"]
  R --> S["Synthesis, report, depth review"]
  S --> L["29 lenses generate candidates per domain"]
  L --> E["Evidence check, merge, Kano, SOTA"]
  E --> P["Kept candidates in the pool"]
  P --> I["Plan items, one per kept candidate"]
  I --> B["Build, review, score"]
```

## How to read this document

This is a tutorial as well as a reference. It teaches the method by walking one small product through it, then explains each lens, then shows how the output becomes a plan. Read it in one of three ways.

| If you are | Read | Then |
|---|---|---|
| Starting a run | Sections 1 and 2, the worked example in 4.2, then section 14 | You will know what to ask for and what you will get |
| Reviewing a run | Section 13 and 13.1, then the checklists in 16 | You can audit a run in half an hour and know what to send back |
| Maintaining the method | Parts I to IV in order, then the protocol files | You can change a rule and predict which gate and test it touches |

Three conventions run through the document. Diagrams are process, not decoration: each arrow is a step whose output the next needs. Words such as "must" and "fails" describe what a gate enforces; "advises" and "judges" describe what a reviewer does. Ids are real: `P-1` is a pain, `J-1` a job, `F20-1` a finding, `src-` a source, `P-101` a plan item. Where a worked example uses numbers, they are illustrative unless a source is named.

### The running example

The worked examples use one product: a refunds feature inside a billing platform used by mid-market merchants. Finance teams cannot attribute a refund to its cause, so they cannot price the problem or stop it recurring. Operators refund from an order page; customers wait; the ledger and the payment provider drift apart.

| | |
|---|---|
| Buyer | Finance lead at a merchant |
| Users | Finance analysts (J-1) and support operators (J-2) |
| Pain | P-1: refunds cannot be attributed to a cause |
| Domains | `20-billing`, later `21-refunds` |
| Mode | Normal for the tutorial, because it keeps the pages short |

Nothing in the method depends on this example. Substitute your own product and the steps hold.

## 1. Two halves, one standard of proof

Research asks: what is the best method today, who uses it, what does it cost, what does regulation require, and what do buyers complain about? Its output is a synthesis a later lane can consume without reopening sources, an audit trail that lets someone re-run the search, and a report a near expert can read to understand the domain.

Innovation asks: what capability would change how this work is done, which no product offers yet? Its output is a pool of candidates, each attached to a pain, a lens, evidence, a Kano class and a first test. The pool is deliberately larger than the plan: a normal run looks for 15 candidates and keeps 5 per domain, a deep run looks for 40 and keeps 20.

Both halves share three commitments:

- **The evidence must be able to settle the claim.** A vendor blog cannot settle which method is best. A benchmark's raw table can. A user complaint can settle whether a pain exists. A regulator can settle what is required.
- **Judgement is written down, not implied.** A score, a verdict or a rejection carries a sentence behind it. A number without a unit, a date or a sample size is not evidence.
- **Negative results are content.** A search class that returned nothing, a rejected idea and the reason, a paper nobody reproduced: all are recorded, because they stop the next run repeating the work.

## 2. Choosing the depth: normal and deep

`target.yaml` carries `mode: normal` or `mode: deep`. Absent means normal. A request for a deep PFCT sets deep; anything else, including a request for deep research, stays normal.

| Per domain | Normal | Deep |
|---|---|---|
| New capabilities (floor, never a cap) | 5 | 20 |
| Candidates in the pool | 15 | 40 |
| Candidates kept | 5 | 20 |
| Lenses that must produce a candidate or a stated reason | jtbd, lead-users, triz-contradiction, autopilot, inversion, kano | all 29 |
| Narratives | `README.md` across the domain | `README.md` plus one file per lens |
| Lens researchers | Two, covering six lenses between them | One per lens |

Deep is not "more searches". It is a different amount of generation: every lens applied separately, every lens's reasoning recorded, and each domain ending with at least 20 new capabilities. Once a committed target says deep, a later target that says normal fails `score` until `reset` archives the run, so depth cannot be quietly reduced mid-flight.

---

# Part I: Deep research

## 3. What counts as evidence

Every source is filed under a kind, and the kind sets the highest credibility a claim drawn from it may carry. The ceilings are an editorial choice, not a measurement. They exist to stop a brochure being cited like a regulator.

| Kind | Base | Adjustment |
|---|---|---|
| `regulator` | 0.90 | none |
| `analyst` | 0.85 | +0.05 if the report is dated within 24 months |
| `review` | 0.70 | +0.10 if the sample size is stated; a publisher that sells into the list scores as `vendor_blog` |
| `review_platform` | 0.70 | +0.10 if the sample size is stated; `publisher_sells` is mandatory |
| `press` | 0.60 | -0.10 if the outlet is paid placement |
| `oss` | 0.60 | +0.10 if commits are recent |
| `vendor` | 0.50 | +0.10 if the claim is verifiable in the product, not the brochure |
| `vendor_blog` | 0.35 | never independent, never used to rank |
| `comparison` | 0.40 | -0.15 if the publisher sells into the list |
| `repo` | 0.30 | none; a README or issue thread never ranks a market |
| `benchmark` | 0.85 or 0.75 | a live leaderboard; 0.75 when those running it also compete on it |
| `paper` | by grade | the grade sets the ceiling; see below |

Corroboration raises a claim's ceiling to the highest kind score plus 0.10. A claim contradicted by an independent source is not averaged away: it goes into the contradictions register with both sides cited.

**Papers are graded by how the result was tested, not by where it appeared.** An arXiv preprint and a conference paper with the same experiment carry the same weight until someone checks it.

| Grade | Meaning | Ceiling |
|---|---|---|
| `reproduced` | someone other than the authors got the result | 0.85 |
| `shared_benchmark` | run on a benchmark others control, against named systems | 0.75 |
| `self_reported` | the authors' own evaluation | 0.55 |
| `asserted` | no experiment supports it | 0.35 |

`tested_note` says in one sentence who tested it and where. A seller's paper about its own product is not independent evidence.

### 3.1 Scoring a source, worked

Scoring is arithmetic, and the arithmetic is written down next to the finding so a reader can redo it. Take one sub-question from the running example: what do competitors charge, and on what basis?

| Source | Kind | Adjustment | Score |
|---|---|---|---|
| Payment scheme rulebook | `regulator` | none | 0.90 |
| Analyst report dated 2025-11 | `analyst` | +0.05, within 24 months of the run | 0.90 |
| Review of six refund tools, sample of 40 finance teams stated | `review` | +0.10, sample stated | 0.80 |
| Competitor A pricing page | `vendor` | +0.10, price verifiable in the product | 0.60 |
| Competitor A launch blog | `vendor_blog` | never independent | 0.35 |
| Paper on idempotent recovery, authors' own evaluation | `paper` | `self_reported` | 0.55 |

Two traps catch most first attempts.

The first is a review platform whose publisher also sells into the list. Its star ratings feel like independent evidence, but the protocol scores it as `vendor_blog`, 0.35, and it can never be the independent source a market ranking needs.

The second is corroboration done wrong. Two pages that repeat the same vendor sentence are one source. Two independent vendors documenting the same interface detail are two, and the claim moves to the higher score plus 0.10: 0.60 + 0.10 = 0.70. Corroboration raises a claim, never a source's own score.

Write the finding as a sentence plus its arithmetic: "Four of six tools require the operator to leave the tool to find the original reason; four vendor pages, 0.60 each, corroborated to 0.70; supported." A reader can now disagree with the number instead of with the conclusion.


**A state-of-the-art claim is specific.** Calling something best requires `task`, `metric`, `compared_with`, `measured_by`, `as_of`, `noise`, `cost`, `conditions` (data size, hardware, split, load), `licence` and `recheck_by`. Where the source is silent, the field says "not reported"; a missing field fails the gate. A claim that cannot fill them is written as promising, which is a different and honest word.

For fast-moving technical topics, the live evidence comes first: find the leaderboard or benchmark data and check its last change date before reading surveys, which can be months behind. Fetch the raw table, because search results often list leaders that the current data has replaced. Text generated by a search tool is a lead, never a source.

## 4. The nine stages

Each stage produces something the next consumes. Skipping one shows in the report.

| # | Stage | Output | Failure it prevents |
|---|---|---|---|
| 1 | Interpret | orientation reading, the question, its assumptions, two or three framings, the chosen one and why | researching the wrong question |
| 2 | Decompose | a DAG of sub-questions, one per unknown | one query standing in for a market |
| 3 | Plan | source class and queries per sub-question, inclusion and exclusion criteria, written before searching | criteria invented after the results |
| 4 | Execute | findings, each archived and scored | links without excerpts, excerpts without provenance |
| 5 | Ground | the standards and regulation that set table stakes | capability claims with no external reference |
| 6 | Quantify | numbers with units and dates, or `unknown` with a reason | adjectives where numbers belong |
| 7 | Synthesize | patterns, contradictions, gaps, variation, verification | a list of sources pretending to be analysis |
| 8 | Report | audit note, synthesis, domain report | a conclusion nobody can reproduce, or research its owner cannot understand |
| 9 | Interrogate | six axis scores, the weakest claim, what would change it, repairs, a reader's verdict | self-graded research |

Three details matter more than the rest.

**Orientation before framing (stage 1).** A frame written before reading the field asks the outsider's question. The protocol reads a survey, a standard or a regulator's overview first, records what changed between the first wording and the chosen one, and keeps the rejected framings.

**Plan before search (stage 3).** The source classes, Boolean queries, inclusion and exclusion criteria and a coverage list are written first. The coverage list is what a complete answer must contain, set by what a near expert would ask; stage 9 marks each item covered, absent or out of scope. Recall measured against a list is honest; recall felt in the moment is not.

Stage 3 also requires an implementation search for every method under study: GitHub, GitLab, Bitbucket, Codeberg, Hugging Face and the package registry, searched by paper title, method name and the problem itself. The researcher reads licence, last commit, releases, open issues and dependants. Issues are where failed replications and production faults appear. An independent implementation that reproduces the paper's number raises it to `reproduced`; one that merely runs does not. Stars measure attention.

**Archive what you read (stage 4).** The archived bytes are the document the claim came from: raw bytes, a converted markdown copy, an extract with at least two located passages, and a sha256. An abstract is not a paper. Licensed standards and paywalled books are recorded with an exception and a substitute summary, marked as such. `RESEARCH.md` carries the staleness rules: vendor and press claims are re-verified after 180 days, and every source carries the date it was fetched.

### 4.1 The stages, drawn

The protocol as a whole, then each stage's own process. The diagrams are the process, not an illustration of it: each arrow is a step whose output the next needs.

```mermaid
flowchart LR
  Q[Question] --> O[Orient]
  O --> D[Decompose]
  D --> P[Plan]
  P --> E[Execute and archive]
  E --> G[Ground]
  G --> N[Quantify]
  N --> S[Synthesize]
  S --> R[Report]
  R --> I[Interrogate]
  I -->|Score of 1 or less| F[Repair]
  F --> E
```

#### Stage 1: Interpret

```mermaid
flowchart LR
  B[Broad reading: survey, standard, regulator] --> V[Vocabulary and actors]
  V --> Q[Question and its assumptions]
  Q --> F[Two or three framings]
  F --> C[Chosen frame, rejected ones recorded]
```

#### Stage 2: Decompose

```mermaid
flowchart LR
  T[Topic] --> U[Unknowns]
  U --> S[Sub-question DAG]
  S --> A[Each answered or marked unanswered]
```

#### Stage 3: Plan

```mermaid
flowchart LR
  P[Prior corpus re-verified] --> C[Source classes per sub-question]
  C --> Q[Boolean queries]
  Q --> I[Implementation search on code hosts]
  I --> L[Coverage list]
  L --> X[Inclusion and exclusion criteria fixed]
```

#### Stage 4: Execute

```mermaid
flowchart LR
  Q[Query] --> F[Fetch]
  F --> A[Archive: raw, markdown, extract, hash]
  A --> K[Kind and grade]
  K --> S[Credibility score]
  S --> D[Finding: supported, contradicted or unresolved]
```

#### Stage 5: Ground

```mermaid
flowchart LR
  D[Discipline] --> S[Standards and regulators]
  S --> T[Table stakes]
  T --> B[Boundary and what they do not cover]
```

#### Stage 6: Quantify

```mermaid
flowchart LR
  Q[Quantity] --> V[Value, unit and date, or unknown with reason]
  V --> M[Measured or reported]
```

#### Stage 7: Synthesize

```mermaid
flowchart LR
  F[Findings] --> P[Patterns, contradictions, gaps, variation]
  P --> E[Entailment check against the archive]
  E --> S[Synthesis]
```

#### Stage 8: Report

```mermaid
flowchart LR
  A[Audit note] --> R[Report]
  S[Synthesis] --> R
  R --> P[Prefatory tables]
  P --> V[Reader review]
  V --> H[Verdict tied to the report hash]
```

#### Stage 9: Interrogate

```mermaid
flowchart LR
  A[Six axes scored] --> Q[Four questions answered]
  Q --> S{Score of 1 or less}
  S -->|Yes| R[Repair the note]
  R --> D[Record before and after]
  S -->|No| D
```

### 4.2 One sub-question, worked through the stages

Follow one sub-question from framing to finding. The question is the running example's: which refund tooling should this billing product build?

**Stage 1, interpret.** The first wording was "what refund features do competitors have". Reading two analyst overviews and the scheme rulebook changed it: features were not the gap, attribution was. The final question: "For a mid-market merchant on card rails in the EU, which refund capability would remove the finance team's attribution pain, and what does the market charge for it?" Assumptions recorded: mid-market (not enterprise), card refunds (not bank transfer), the operator works in finance, the merchant is in the EU.

| Framing | Why it lost or won |
|---|---|
| A payment-provider feature | The provider owns the rails, not the ledger; the buyer is not the provider |
| A finance operations tool | Chosen: the buyer is finance and the pain is attribution |
| A developer API | The operator, not a developer, performs the job |

**Stage 2, decompose.** Five sub-questions, each answerable or markable unanswered: who serves finance today; which tools refund end to end; what each charges and on what basis; what finance teams complain about; what the scheme rules require of a refund record.

**Stage 3, plan.** One row per sub-question, written before searching:

| Sub-question | Source classes | Query |
|---|---|---|
| What finance teams complain about | review, review_platform, press | `("refund" OR "chargeback") AND ("reconcil" OR "attribut") AND (forum OR review)` |
| What the scheme rules require | regulator | `site:eur-lex.europa.eu refund record requirements` |

Inclusion: serves a mid-market merchant, still sold, public evidence exists. Exclusion: enterprise-only, defunct, no public evidence, a vendor comparison used alone. Coverage list: standings, per-tool capability, pricing basis, complaints, scheme requirements, cost of the manual job. The implementation search adds code hosts: search each tool's public repository and package for a refund resume path.

**Stage 4, execute.** One finding, as it is written in the ledger:

```
F20-4  Four of six refund tools make the operator leave the tool to find
       the original reason; four vendor documentation pages, 0.60 each,
       corroborated to 0.70; status supported.
       Archive: docs/research/sources/src-refund-reason-codes.md
```

The archive holds raw bytes, a markdown copy, two located passages and a sha256. The extract is what makes the claim checkable later; the link alone is not evidence.

**Stages 5 to 8, briefly.** Ground adds what the scheme rulebook requires of a refund record, which turns "a reason field would be nice" into a table stake. Quantify records the operator minutes per refund and the price per seat, each with a date, and marks vendor customer counts as reported rather than measured. Synthesize turns the findings into a pattern (attribution is missing across the market), a contradiction (vendors claim one-click refunds while their docs show two screens), and a gap (a refund that carries its cause from the first click). Report writes the domain report and a fresh reader reviews it.

Stop and check before moving to innovation:

- The question changed after orientation, and the change is recorded.
- Every sub-question has a source class and a query, written before the first search.
- One finding has an archive, a kind, a score and a status.
- The synthesis names one contradiction with both sides and one gap a competitor could build.
- The coverage list has an entry for every subject a near expert would raise.

If any of these is missing, innovation will generate candidates against a hole.
## 5. Three documents, three readers

| Document | Reader | What it is for |
|---|---|---|
| Audit note (`README.md` per topic) | Someone re-running the work | Market definition, sub-questions, method, PRISMA counts, candidate table, capability matrix, grounding, quantities, contradictions, gaps, limitations, depth review |
| `SYNTHESIS.md` | A later lane or agent with limited context | The integrated answer: executive synthesis, framing, history, theory stated formally, state of the art, contested questions, implications for design, gaps and re-review triggers |
| `REPORT.md` | A person who does not know the domain | Post-doctoral level prose: what the domain is, how it works, who is who, the state of the art, what the numbers say, disputes, what to do, further reading |

The synthesis is built for maximum information per token, in layers a reader can stop at. Theory must be explicated mathematically where it admits formalisation: definitions, invariants, bounds, a worked numeric instance. A section of prose that calls itself theory without a statement a lane could conform to fails the depth review.

The report is judged by a fresh reader who records `REPORT-REVIEW.md`: what they can now explain, what they still cannot, and a verdict tied to the report's sha256. A separate source check verifies load-bearing claims against the archived full texts and writes `REVIEW.md`; a claim that does not appear in the archive is a defect, however plausible.

## 6. Quality control that cannot be automated

Stage 9 scores six axes from 0 to 3: specificity, independence, corroboration, contradiction, completeness, actionability. Then it answers four questions in writing: the weakest claim and why, what evidence would change the conclusion, what was not checked and why, and what was fixed as a result. A review that finds nothing is unfinished, not clean.

A score of 1 or less is a work order. The repair happens, and the depth review records the score before and what changed. Judge-based scores name the judge, its agreement evidence and its biases; a comparison is run twice with the order swapped, and a preference that flips is recorded as a tie. Numbers are compared against their noise: for pass or fail results on n independent items, a 95% half width for an unpaired difference is at most about 1.39 divided by the square root of n, so a gap of two points on 100 items is not a ranking.

**The known-answer test.** On 2026-12-22 the protocol was run on a question whose answer was already known: the state of the art in tabular prediction, with an answer key written from the TabArena leaderboard data before the run. The run passed six of seven criteria. It found the correct leaders, said the top four could not be separated, noticed that the top two were not licensed for commercial use, and found large-data evidence beyond the key. It failed to state a re-check date. It also exposed four gaps that were fixed the same day: no source kind for a live leaderboard, no licence or conditions field on a state-of-the-art claim, search summaries passing as sources, and surveys read before current data. The test is recorded in `docs/research/sota-backtest/` with its own limits: one run, an easy case where a public leaderboard exists, and a key scored by the same person who wrote it. Domains without a leaderboard remain untested.

---

# Part II: Innovation

## 7. How the lenses are used

A lens is a way of generating candidates, not a report to write. The rules of use matter as much as the lenses.

- **One lens per researcher, in its own context.** Agents that see each other's ideas converge on them. Separate lenses find different things; convergence later is a strong signal, not a reason to merge the searches.
- **Same form for every candidate:** whose pain it removes and at which step of which job, what they do today instead, the evidence they would value it, why nobody has built it, and which lens produced it.
- **Merge duplicates, keeping every lens that found them.** Two lenses reaching one idea from different directions is evidence for the idea.
- **The evidence check filters; it never shrinks the target.** A candidate without evidence of real pain is rejected with its reason, or kept as a named assumption with a test. Rejection triggers more generation, not a smaller plan.
- **Floors, not caps.** Every candidate that passes is kept and planned, however many there are. 15 and 5 are the normal floors; 40 and 20 the deep ones.
- **Every lens in the mode contributes.** A lens with no candidate writes one line saying why. Silence fails the gate.
- **Kano classifies after generation.** Every kept candidate is must-be, performance or delighter. A missing must-be disqualifies; a delighter differentiates; delighters decay into must-bes over time.

A candidate is not documented until three questions have answers. **Must-be-true**: what has to hold in the world for this to work. **First test**: the cheapest thing that would show it is wrong. **Risk**: what could go wrong in building or operating it. The gate advises on these; the reviewer treats a thin row as unfinished.

## 8. The lenses

The 29 lenses fall into six families. The families exist because they generate from different places: demand, inventing, systems, transactions, behaviour, design reasoning. Within a family the lenses overlap on purpose; the merge step turns overlap into confidence.

### 8.1 Demand: what people are trying to get done

**Outcome-driven jobs to be done.** Theory: Clayton Christensen's jobs framing and Tony Ulwick's outcome-driven method; people hire products to make progress, and the outcomes that matter most and are worst served are the targets. In our runs: the job maps from the product research are read, and the poorly served outcomes become candidates. Output: capabilities aimed at a specific job step, with the underserved outcome named. Tweaks: the lens generates rather than justifies an existing roadmap, and every candidate carries a job id so the plan can trace it.

```mermaid
flowchart LR
  J[Job map] --> O[Outcomes scored]
  O --> W[Worst served outcomes]
  W --> C[Candidate]
```

**Kano.** Theory: Noriaki Kano (1984); satisfaction is not linear in functionality. Must-bes are expected, performance attributes scale, delighters surprise and then decay. In our runs: as a generator, list the must-bes of the domain and of adjacent products, and every one this product lacks is a candidate; so is every delighter an adjacent product already has. As a classifier, every pool row gets a class. Output: candidate plus class. Tweaks: most methods use Kano only on finished features; we use it before the feature exists, which is why the prompt insists every lens, Kano included, generates.

```mermaid
flowchart LR
  M[Must-bes in the domain] --> G{Absent here}
  G -->|Yes| C[Candidate]
  A[Delighters in adjacent products] --> C
  C --> K[Kano class]
```

**Lead users and workarounds.** Theory: Eric von Hippel; users at the leading edge innovate for themselves, and their solutions are often commercially attractive. In our runs: find spreadsheets kept beside the product, scripts and cron jobs, browser extensions, automation chains, forks and forum recipes. Record what the workaround is, where it was found, how many users show it, and what the product would do instead. Output: a candidate that arrives with evidence, because the workaround proves the need and sketches the design. Tweaks: the count is treated with care, since public forums over-represent vocal users; a workaround seen once is a lead, not a market.

```mermaid
flowchart LR
  F[Forums, scripts, spreadsheets] --> W[Observed workaround]
  W --> N[How many users show it]
  N --> P[What the product would do]
  P --> C[Candidate with evidence]
```

**Non-consumption.** Theory: Christensen; new markets come from people blocked by time, access, skill or money, not from customers of incumbents. In our runs: name the barrier and who it blocks, then design the version that removes it: no setup, no expert, price per outcome, offline mode, an agent that does the work. Output: a candidate with a named blocked population. Tweaks: a barrier is not demand; the candidate still needs evidence that the blocked people would pay or switch.

```mermaid
flowchart LR
  B[Blocked people] --> R[Barrier: time, access, skill, money]
  R --> V[Version that removes it]
  V --> C[Candidate]
```

**Blue Ocean: eliminate, reduce, raise, create.** Theory: Kim and Mauborgne (2005); value innovation comes from changing the factors of competition, not from beating rivals on them. In our runs: draw the strategy canvas of the factors the domain competes on, score the benchmarks, then decide what to eliminate, reduce, raise and create. Output: candidates in the "create" column especially, since those are dimensions no product offers. Tweaks: ERRC shapes the output; on its own it is a frame, not a generator, which is why the six paths lens sits beside it.

```mermaid
flowchart LR
  S[Strategy canvas] --> E[Eliminate]
  S --> R[Reduce]
  S --> U[Raise]
  S --> C[Create]
  E --> N[New value curve]
```

**Blue Ocean: six paths.** Theory: the generative half of the same framework. In our runs: look across six boundaries (alternative industries, strategic groups, the chain of buyers, complementary offerings, functional versus emotional appeal, time) and name a factor for each. Output: factors no competitor comparison finds. Tweaks: added in 2026-12-22 when the kit had ERRC but not the half that generates its inputs; the lens widens search and proves nothing about demand.

```mermaid
flowchart LR
  X[Six boundaries] --> F[Factors named]
  F --> E[ERRC decisions]
  E --> C[Candidate]
```

**Wardley mapping.** Theory: Simon Wardley; components evolve from genesis through custom-built and product to commodity, and strategy follows from where they sit. In our runs: map the chain that serves a user need, place each component, and generate two kinds of candidate: build on what has just become a commodity, and invest where a component is still in genesis and could become a moat. Output: candidates about timing and position, which demand lenses cannot see. Tweaks: the map is a hypothesis about evolution, not evidence; a candidate from it still needs a pain or a job.

```mermaid
flowchart LR
  N[User need] --> V[Value chain]
  V --> P[Place each component]
  P --> B[Build on a commodity]
  P --> M[Invest in genesis]
```

**Business model patterns.** Theory: the St. Gallen catalogue (Gassmann, Frankenberger and Csik) of recurring ways to create and capture value. In our runs: walk the catalogue (subscription, freemium, pay per use, razor and blade, performance contracting, crowdsourcing, data as a by-product and the rest) against the jobs and their evidence. Output: candidates that change capture rather than the product. Tweaks: a pattern counts only where a job and a buyer support it; the catalogue's promotional claim that 55 patterns explain most successes is not used as evidence.

```mermaid
flowchart LR
  J[Job and buyer] --> C[Pattern catalogue]
  C --> F[Fit to job and evidence]
  F --> N[Capture change]
```

**The 10x forcing question.** Theory: Astro Teller's account of Google X; a tenfold target cannot be met by refining what exists. In our runs: ask what the product would have to be if the job had to be done ten times faster, ten times cheaper, or with no training, and write what would have to be true for each answer. Output: the conditions, which become candidates. Tweaks: treated as a question, never as evidence that 10x targets succeed.

```mermaid
flowchart LR
  J[Job] --> T[Ten times faster, cheaper, no training]
  T --> W[What must be true]
  W --> C[Candidate]
```

**Working backwards.** Theory: Amazon's practice (Werner Vogels); write the launch press release and the hardest FAQ before building. In our runs: write the release for the domain as it should be in a year, then the ten hardest questions a buyer would ask, honestly answered; every question without a good answer is a candidate. Then repeat for each kept candidate. Output: capabilities that survive a buyer's questions. Tweaks: a weak FAQ is a warning about the candidate, not a writing problem.

```mermaid
flowchart LR
  R[Launch release] --> Q[Ten hardest questions]
  Q --> U[Question without a good answer]
  U --> C[Candidate]
  C --> R2[Repeat for the candidate]
```

**Autopilot: sell the work, not the tool.** Theory: the services thesis that software increasingly delivers the outcome rather than helping a person do the work. In our runs: split each job step into intelligence (rules applied correctly) and judgement (taste and exceptions); ask who does it today, the user, an in-house team or an outsourced firm. Intelligence steps become autopilot candidates; judgement steps stay with a person, and the product records the decision, override and reason as data. Start where the work is already outsourced, because the budget and the switch already exist. Output: candidates that remove the tool from the loop. Tweaks: the benchmark is the person or firm doing the work today and their labour cost, and the candidate carries its trust artifacts (evidence per result, confidence, hand-off, audit record), because an autopilot is only bought if its work can be trusted unseen.

```mermaid
flowchart LR
  S[Job step] --> D{Intelligence or judgement}
  D -->|Intelligence| A[Autopilot candidate]
  D -->|Judgement| P[Person decides, record kept]
  A --> T[Evidence, confidence, hand-off, audit]
```

### 8.2 Inventing: resolving the problem as stated

**TRIZ: contradictions.** Theory: Genrich Altshuller, from 1946; most inventive problems are contradictions, and the 40 inventive principles plus separation in time, space, condition or scale resolve them. In our runs: state each major pain as a technical contradiction (improving one parameter worsens another) or a physical one (a property and its opposite), then refuse the trade-off and resolve it. Output: candidates that break a compromise competitors have settled for. Tweaks: separation principles are used first because they are concrete, and the matrix is a guide to principles rather than an oracle; a resolved contradiction is treated as a hypothesis until it is tested.

```mermaid
flowchart LR
  P[Pain] --> C{Technical or physical contradiction}
  C --> S[Separate in time, space, condition, scale]
  S --> I[Inventive principle]
  I --> R[Resolved candidate]
```

**TRIZ: Ideal Final Result.** Theory: state the outcome with no added system, cost, effort or harm, then approach it with resources already present. In our runs: write the ideal in the domain's own terms ("the audit trail writes itself") and ask what gets closest. Output: a direction past today's best product, used to aim beyond the state of the art rather than match it. Tweaks: the IFR is a direction, not a plan; it never excuses a missing test.

```mermaid
flowchart LR
  J[Job] --> I[Ideal result with no added system, cost, effort or harm]
  I --> R[Resources already present]
  R --> C[Direction past the current best]
```

**TRIZ: trends of evolution.** Theory: Altshuller's lines of engineering system evolution: rigid to flexible to field-driven, manual to assisted to automated to self-directed, one to many to a system that folds many back into one, macro to micro, open to closed loop, and trimming. In our runs: place each product function on each trend and take the next stage as a candidate. Output: functions that are behind a trend, especially where the whole market is behind. Tweaks: the trend is a prompt for the next stage, not a law; the candidate still needs a pain or a job.

```mermaid
flowchart LR
  F[Function] --> P[Place on the trend]
  P --> N[Next stage]
  N --> C[Candidate]
```

**TRIZ: resources.** Theory: systems contain unused substances, fields, time, space and information, and inventions that use them are cheap and hard to copy. In our runs: list data the product collects and ignores, idle capacity, existing sensors, by-products of user behaviour, and the history of past decisions. Output: capabilities only this product can build, because only it has these resources. Tweaks: the resource must exist today; a resource the product would have to start collecting is a different candidate, with its own cost.

```mermaid
flowchart LR
  D[Ignored data] --> R[Resource inventory]
  T[Idle time and capacity] --> R
  S[Sensors and by-products] --> R
  R --> C[Cheap candidate only this product can build]
```

**TRIZ: substance-field analysis and the standard solutions.** Theory: Altshuller's modelling method: two substances and a field, and 76 standard solutions classed by what is wrong with the model (incomplete, not working, harmful). In our runs: model the problem as S1, S2 and F, then apply the class that matches: class 1 builds or destroys the Su-Field, later classes develop it, move to the micro level, measure, or combine systems. Function trimming sits beside it: remove a component and redistribute its function. Output: structural alternatives where the contradiction lens treats a trade-off. Tweaks: added in 2026-12-22 to complete the TRIZ family; the prompt says to use the class that matches the model rather than the whole list, because the catalogue is large and most of it will not apply.

```mermaid
flowchart LR
  P[Problem] --> M[S1, S2, F model]
  M --> C{Which class of standard solution}
  C --> S[Structural change]
  S --> X[Candidate]
```

**Systematic Inventive Thinking.** Theory: a TRIZ-derived method (Ginat and Horowitz) that works inside a closed world of existing components with five templates. In our runs: subtract an essential part, divide a function in space or time, multiply a component and change the copy, unify two tasks in one part, or make one attribute depend on another. Output: candidates with a short path to a prototype. Tweaks: the closed-world rule is kept strictly, because the templates are only disciplined when the components are fixed.

```mermaid
flowchart LR
  C[Closed world of components] --> T[Subtract, divide, multiply, unify, depend]
  T --> X[Candidate]
```

**Analogy across fields.** Theory: analogical transfer, where a solution from one domain maps onto a problem in another once the problem is stated abstractly. In our runs: state the problem without its domain words ("many signals, few of which matter, and missing one is costly"), then search aviation alarms, clinical triage, financial audit, logistics traceability, air traffic control. Output: a borrowed solution plus the evidence from the source field. Tweaks: the mapping must be argued, not asserted; a surface resemblance is not an analogy, and the candidate records where the mapping could break.

```mermaid
flowchart LR
  P[Problem in domain words] --> A[Abstract statement]
  A --> F[Source field]
  F --> M[Mapping and where it breaks]
  M --> C[Candidate]
```

**Technology push.** Theory: the linear model of innovation, used critically: new capability creates possibility, but only a pain makes it a product. In our runs: cross the frontier capabilities of the moment with every step of every job map; each crossing that removes a real pain is a candidate. Output: candidates that could not have existed two years ago. Tweaks: no candidate survives on novelty; the crossing with a pain is the test, and the lens moves with the frontier rather than resting on a fixed list.

```mermaid
flowchart LR
  C[Frontier capability] --> X[Cross with each job step]
  X --> P{Pain removed}
  P -->|Yes| K[Candidate]
  P -->|No| N[Record as no candidate]
```

**Inversion and pre-mortem.** Theory: Jacobi's "invert, always invert" and Gary Klein's pre-mortem. In our runs: ask how the domain fails users worst and what would guarantee that failure, then invert each answer into a capability; then imagine the product failed a year from now and write why. Output: must-be candidates and risks, often the ones no positive lens finds. Tweaks: a pre-mortem reason that cannot be turned into a capability becomes a recorded risk, not a discarded note.

```mermaid
flowchart LR
  W[Worst failure] --> G[What guarantees it]
  G --> I[Invert]
  I --> C[Candidate]
  F[Failure a year from now] --> R[Reasons]
  R --> D[Candidate or recorded risk]
```

### 8.3 Systems: completeness of the product itself

**Quality attributes (ISO/IEC 25010).** Theory: the SQuaRE product quality model names the characteristics a product is judged on (functional suitability, performance efficiency, compatibility, usability, reliability, security, maintainability, portability) and their sub-characteristics (recoverability, operability, learnability, testability and so on). In our runs: for each characteristic, ask what the product does today and what a user would notice if it failed; every unaddressed characteristic is a candidate. Output: completeness capabilities that no user asks for by name. Tweaks: added in 2026-12-22 because the lens set was demand-only; the ISO text is licensed, so the archived source is the ISO 25000 portal's summary and the claim says so.

```mermaid
flowchart LR
  C[Eight characteristics] --> Q[What the product does today]
  Q --> A{Addressed}
  A -->|No| X[Candidate]
  A -->|Yes| E[Evidence recorded]
```

**Threat model (STRIDE and OWASP ASVS).** Theory: STRIDE enumerates six threat classes (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege); ASVS is a catalogue of verifiable security requirements at three assurance levels. In our runs: each threat with no control is a candidate, and so is each ASVS requirement the product fails. Output: security and privacy capability, generated rather than only checked. Tweaks: added in 2026-12-22. A threat model states what an attacker would do, not how likely it is, so the prompt ranks by exposure of real data rather than by threat count.

```mermaid
flowchart LR
  S[Endpoints, roles, records, logs] --> T[STRIDE threats]
  T --> C{Control covers it}
  C -->|No| X[Candidate]
  A[ASVS requirements] --> F{Fails}
  F -->|Yes| X
```

**Constraints and waste.** Theory: Goldratt's theory of constraints (throughput is set by the system constraint) and the Toyota Production System's account of waste and overburden (Ohno). In our runs: find the step where work queues, then walk the eight wastes (transport, inventory, motion, waiting, overproduction, overprocessing, defects, unused talent) over the same workflow; each instance is a step to remove. Output: throughput and cycle-time candidates. Tweaks: added in 2026-12-22, completing the cost side of the 10x question; the lens assumes a repeatable process with a measurable rate and yields nothing for a one-off task, which the prompt says.

```mermaid
flowchart LR
  W[User workflow] --> B[Bottleneck]
  B --> R[Capability that raises throughput]
  W --> X[Eight wastes]
  X --> S[Step removed]
  S --> C[Candidate]
```

**Viable System Model.** Theory: Stafford Beer's model of organisational viability: operations, coordination, control, intelligence and policy, with algedonic alerts that carry local failure straight to policy. In our runs: diagnose the product or the organisation around it against the five, and each missing or starved subsystem is a candidate, including the unglamorous ones (audit, escalation, health). Output: completeness candidates for platforms, not features. Tweaks: added in 2026-12-22; the source is an encyclopaedia summary of Beer's books, labelled tertiary. Viability is not desirability, so a candidate still needs demand evidence.

```mermaid
flowchart LR
  F[Five subsystems] --> M{Missing or starved}
  M -->|Operations| C1[Candidate]
  M -->|Coordination, control, intelligence, policy| C2[Candidate]
  M -->|Algedonic channel| C3[Candidate]
```

**Morphological analysis.** Theory: Fritz Zwicky's method, with Ritchey's cross-consistency assessment: enumerate the parameters of a solution and their values, then prune pairs that cannot coexist. In our runs: agents enumerate the full field because it is cheap for them, prune incompatible pairs, then look for combinations no product uses. Output: combinations no human would have listed. Tweaks: the prompt requires the full enumeration rather than sampling, and pruning removes impossible combinations, not unattractive ones.

```mermaid
flowchart LR
  P[Parameters and values] --> F[Full field]
  F --> R[Remove impossible pairs]
  R --> S[Scan combinations no product uses]
  S --> C[Candidate]
```

**Axiomatic design and the design structure matrix.** Theory: Nam Suh's two axioms (independence: each requirement met by its own parameter; information: prefer the design with less information content) and Steward's DSM, which exposes dependency cycles and clusters. In our runs: list functional requirements and parameters, mark couplings, and read cycles as work that cannot proceed in parallel and clusters as candidate modules. Output: architecture candidates: a boundary to move, an interface to narrow, a service to split. Tweaks: added in 2026-12-22 as a lens for the architecture lane, with the cost of change already being paid as its evidence; it does not produce user-facing features.

```mermaid
flowchart LR
  R[Functional requirements] --> P[Design parameters]
  P --> M[Coupling matrix]
  M --> C{Cycles or clusters}
  C --> S[Split, narrow or move the boundary]
  S --> X[Architecture candidate]
```

### 8.4 Transactions: designing the rules

**Mechanism design.** Theory: Hurwicz, Maskin and Myerson, and Roth's market design practice: the rules of a transaction are the design object, and a rule that makes truthful reporting the best strategy reaches outcomes no cleverer rule can improve on (the revelation principle). In our runs: find where interests conflict (seller wants volume, buyer wants fit; reviewer wants speed, reader wants accuracy), then design the rule that makes the useful behaviour the profitable one: an auction, a matching market, a reputation bond, payment on outcome, a published commitment. Output: pricing, matching and incentive capabilities. Tweaks: added in 2026-12-22; the theory assumes self-interested parties acting on information, so the prompt requires testing the rule on real behaviour.

```mermaid
sequenceDiagram
  participant B as Buyer
  participant P as Platform
  participant S as Seller
  B->>P: states the need
  S->>P: states the offer
  P->>B: rule
  P->>S: rule
  Note over B,S: misalignment found, rule redesigned so truthful reporting pays
```

### 8.5 Behaviour and adoption

**Adoption (Rogers and the behaviour model).** Theory: Rogers' five attributes (relative advantage, compatibility, complexity, trialability, observability) and Fogg's model (behaviour happens when motivation, ability and a prompt converge). In our runs: for each attribute, ask what the product must show for a user to perceive it; for each Fogg element, name a feature. Output: activation and retention capability, which Kano classifies but does not invent. Tweaks: added in 2026-12-22, with the Rogers source archived as a tertiary summary and Fogg's site as a vendor blog; both are descriptive models, so a candidate still needs a funnel observation as evidence.

```mermaid
flowchart LR
  R[Rogers attributes] --> S[What the product must show]
  F[Fogg: motivation, ability, prompt] --> E[Feature per element]
  S --> C[Candidate]
  E --> C
```

### 8.6 Design reasoning: what must become known

**C-K theory.** Theory: Hatchuel and Weil (2003); design is the joint expansion of a space of concepts (propositions with no logical status) and a space of knowledge. In our runs: take a kept candidate and add a property that is currently impossible, then ask what must become known for it to be decided; each unknown is a capability candidate, each known a constraint. Output: genuinely novel capabilities rather than refinements. Tweaks: added in 2026-12-22 and graded `asserted`, since the paper's cases are worked design examples, not a controlled test; it pairs with the must-be-true column.

```mermaid
flowchart LR
  C[Concept] --> P[Add a property currently impossible]
  P --> U{Undecidable}
  U --> K[Knowledge to learn] --> X[Candidate]
  U --> E[Knowledge that settles it] --> L[Constraint]
```

---

### 8.7 Two lenses worked, and one applied badly

**TRIZ contradictions, worked.** The pain is P-1, attribution. The current control is an approval step: finance must approve a refund, which protects the ledger but delays the customer. Written as a technical contradiction: improving control worsens speed. Written as a physical contradiction: the approval must exist and must not exist.

Neither trade-off is accepted. Separation on condition: approval is required only above an amount finance owns, where the risk justifies the delay. Separation in time: small refunds are approved after the fact, with the record written anyway. Separation between whole and part: the refund is immediate, the batch is reviewed. The candidate that results is "approval required only above a finance-owned amount", with the threshold as its must-be-true and a two-week shadow run as its first test.

A weak application of the same lens looks like this: "add an approval workflow to improve control". It restates the trade-off, names no contradiction, resolves nothing, and would have been proposed without reading the research.

**Quality attributes, worked.** Under reliability and its sub-characteristic recoverability, ask what happens when the provider times out mid-refund. The observation from the incident and the code: the refund is left pending, and the operator cannot resume it without risking a duplicate. The characteristic is unaddressed, so it yields a candidate: "refund retried from stored state after a provider timeout". Its row:

| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |
|---|---|---|---|---|---|---|---|---|
| Refund retried from stored state after a provider timeout | P-1 | quality attributes (recoverability) | F20-2, src-idempotent-provider-recovery | must-be | kept | A pending refund can be resumed from what is stored | Kill the provider mid-call and resume | A retry duplicates the payout without the idempotency key |

**The same row applied badly.** A candidate with no lens and no evidence reads: "Make refunds more reliable." It names no characteristic, no observation, no source, and no falsifier. The gate would let it through if a lens name and a finding id were attached; a reviewer should not.

Three tests separate a lens applied from a heading filled in. Did it produce something the other lenses did not? Does the candidate name an observation or a source? Can its first test be run this week? If any answer is no, the lens was restated, not applied.

# Part III: Integration

## 9. From research to candidates

Innovation runs after the research on users, the domain, competitors and the product today. Each lens reads that research: pains and jobs from the users note, gaps and contradictions from the synthesis, the state of the art from the report, and the product's own surface from the architecture and security work.

The pool holds one table per domain, at `docs/pfct/innovation/<domain-id>/pool.md` (a lane-based run may hold it in the lane's Innovation analysis section).

| Column | What it holds |
|---|---|
| Candidate | The capability in a phrase, specific enough to plan |
| Pain | The pain or job id it serves (`P-02`, `J-01`) |
| Lenses | Every lens that produced it, by name |
| Evidence | A source id, finding id, or file path in backticks; for a workaround, where it was observed |
| Kano | must-be, performance or delighter |
| Verdict | `kept`, `rejected because ...`, or `assumption: ... test ...` |
| Must-be-true | What has to hold in the world |
| First test | The cheapest falsifier |
| Risk | What could go wrong |

A rejected row keeps its reason and stays in the pool. Rejection is knowledge: it says what was considered and why it lost, which stops the next run re-deriving it and makes the evidence check visible.

## 10. From candidates to the plan

A kept candidate is not advice; it is work. Every kept candidate must appear on a plan item, in that item's `candidates` list, and the plan gate fails the run when one is missing. The plan item carries the id, title, workstream, effort, owner and an `exit_test` that can be run, plus the findings, capabilities or candidates it derives from and any dependencies.

The traceability chain is the point of the whole method:

```
candidate in pool -> plan item -> exit test -> build -> review verdict -> score
       ^                  ^
       |                  |
   finding id        source id, archived bytes
```

When a reviewer challenges a plan item, the chain lets them go back to the pool row, from there to the finding, and from there to the archived document. A break anywhere in it is a defect, not a matter of taste.

Sequencing follows the Kano classes and the tests. Must-bes come first, because their absence disqualifies the product whatever else is built. Performance attributes are scheduled where the evidence shows users notice. Delighters are built where they differentiate and tested before they are invested in. A candidate whose first test is cheap is tested before it is built; a candidate whose test is expensive needs a sharper must-be-true first.

### 10.1 A candidate becomes a plan item, worked

The kept row from 8.7 becomes one plan item. Nothing is copied by hand: the item's `candidates` list carries the candidate name, and the plan gate fails when a kept candidate is missing.

```yaml
- id: P-114
  title: Resume a refund from stored state after a provider timeout
  workstream: W-03
  effort: m
  owner: unassigned
  candidates:
  - Refund retried from stored state after a provider timeout
  findings: [F20-2]
  depends_on: [P-102]
  exit_test: pytest -q tests/test_refund_resume.py::test_timeout_resumes_without_duplicate
```

Three details make the item executable. The `exit_test` is a command a person can run, not a statement of intent: "refunds are resilient" cannot be run, and "the resume path does not duplicate a payout" can. The dependency records what must exist first, here the idempotency key on the provider handler. The effort is sized so a reviewer can see whether the test fits the work.

Read the item back through the chain: candidate, pain P-1, finding F20-2, source `src-idempotent-provider-recovery`, archived bytes. If any hop is missing, the item is a hunch with an id.

## 11. Narratives: how the thinking is recorded

In a deep run, each domain's `docs/pfct/innovation/<domain-id>/` holds one file per lens plus a `README.md`. Each file carries a provenance line (`recorded` during the run, or `reconstructed YYYY-MM-DD` afterwards, saying what is not known) and eight sections: Method, Process, Analysis, Options considered, Considerations, Outcomes, Discussion, Diagram.

The Method names the framework, its source and how it was applied here. Process records the steps and inputs. Analysis works the framework on this domain's facts. Options considered keeps the directions dropped. Considerations carries constraints, evidence gaps and trade-offs. Outcomes lists exactly the pool candidates the lens produced, with their verdicts, or says no candidate and why. Discussion says what this lens showed that others did not, where it was weak, and what to run next. Diagram is one mermaid drawing in the framework's own form: a contradiction for TRIZ, an ERRC grid for Blue Ocean, a value chain by evolution for Wardley, a coupling matrix for DSM.

A lens that produced no candidate records one line in the pool and gets no file. Eight sections describing an empty run are boilerplate; the line is the honest record.

The narratives are not decoration. They are what lets a reader challenge the work without replaying the session: which lens, applied to which facts, with which options dropped, producing which candidate. The gate checks their form and that the outcomes agree with the pool; the reviewer judges whether the thinking is any good, and the prompt's standard is that a pool drawing on one or two lenses is a shallow search whatever its size.

## 12. What the gates check, and what they cannot

| Gate | Checks |
|---|---|
| `research` | sources archived with extracts and hashes, findings traceable, papers graded, state-of-the-art claims complete, syntheses present, report and review current |
| `intake` | competitor evidence spans source classes, at least one independent; credibility within ceilings |
| `lanes` | each domain's pool meets the floors, every row names a pain, a lens and, if kept, evidence and a Kano class; every lens contributes or states why; narratives exist and agree |
| `plans` | every plan item has an owner, effort and runnable exit test; every kept candidate is on an item |
| `score` | the mode's floors, new capabilities per domain, coverage of jobs, review verdicts |
| `report` | the report and its reader's review exist, sections carry text, every link is an archived source, the verdict is about the current bytes |

The gates prove facts: files, counts, ids, hashes, agreement between tables. They cannot prove that a claim is true, a lens was applied well, or a candidate is worth building. That is the reviewer's and the owner's work, and the protocol writes the questions they should ask rather than pretending a check can answer them.

## 13. Reading the output

**Confidence.** A finding carries a credibility score from its source kinds, and a status: supported, contradicted or unresolved. A state-of-the-art claim carries its conditions and licence. When you read a number, look for the date, the comparison and the noise. A claim that is newer than the last independent test is untested, which is neither supported nor contradicted.

**Contested questions.** The synthesis keeps disagreements with both sides and says what evidence would settle each. Treat a contested point as a decision you may have to make, not as a defect in the research.

**A pool row.** Read the candidate, then the pain, then the evidence. If the evidence is a source you would not accept for that claim, reject the row yourself. If must-be-true is vacuous ("users want it"), the row is thin. If the first test cannot be run in a day, the row is a bet, not a plan item.

**A narrative.** Read Options considered before Discussion. A lens that considered no alternative usually applied no framework; it restated what was already known.

**The plan.** Every kept candidate should have an item, and every item an exit test you could run. If a candidate you care about is missing, the traceability chain is broken and worth reporting as a defect.

### 13.1 A 30-minute review

A run produces a lot of artifacts. This pass finds the defects that matter, in five steps.

1. **Report, 10 minutes.** Read In short, The state of the art and What to do. Mark every number without a date, every "best" without a comparison, and every claim you cannot check. Those marks are your questions, not necessarily defects.
2. **Synthesis, 5 minutes.** Open one contested claim and one state-of-the-art row. Check the status and the source id; the archive should open.
3. **Pool, 10 minutes.** Sample ten rows across lenses. Trace the evidence column: a source id, a finding id or a file. Count how many lenses appear; a pool drawing on two is shallow whatever its size.
4. **Plan, 3 minutes.** Pick three exit tests and ask whether you could run them. If they are sentences rather than commands, the build is unverifiable.
5. **Narratives, 2 minutes.** Read Options considered in two lens files. If no alternative was weighed, the framework was not applied.

Send back the smallest set of fixes that would change your decision, not the longest list. "This state-of-the-art claim has no licence field, and the licences decide our choice" is useful. "More detail needed" is not.

## 14. Running it, and what to expect

Start with the PFCT prompt and say whether the run is deep. The run then, per domain: researches users, the domain, competitors and the product today; writes the synthesis and report; generates candidates through the lenses in the mode; checks the evidence, merges duplicates, classifies Kano and finds the state of the art for the survivors; writes the pool and the narratives; turns every kept candidate into a plan item; builds against the exit tests; and reviews with a separate reader.

A normal run takes hours to days of agent time for a small product and produces a report, a pool per domain with five kept capabilities, and a plan. A deep run multiplies the research, the lenses and the narratives, and produces at least 20 new capabilities per domain. Neither number is a ceiling; they are floors, and the run keeps generating while candidates pass the evidence check.

What you get, in order of reading:

1. `docs/research/REPORT.md`, the domain report, with `REPORT-REVIEW.md` beside it.
2. `docs/research/<topic>/SYNTHESIS.md` per topic, the compact answer.
3. `docs/pfct/innovation/<domain>/pool.md`, the candidates and why they won or lost.
4. The narratives, one per lens, for the reasoning.
5. `docs/plans/`, the items with exit tests.
6. The review rounds, with verdicts and what changed.

## 15. Failure modes worth recognising

| Symptom | What it usually means | What to do |
|---|---|---|
| A pool full of candidates, thin evidence column | The lenses ran before the research, or the evidence check was skipped | Send the lenses back with the synthesis; require a source or finding id per kept row |
| One or two lenses in most rows | The lens separation was not kept; researchers saw each other's ideas | Re-run the empty lenses in fresh contexts |
| Every candidate is a delighter | Must-bes were never listed; the product will demo well and fail in use | Run Kano and quality attributes again on the product's own behaviour |
| State-of-the-art claim with no conditions or licence | The claim was written from a vendor page or an abstract | Fetch the benchmark data or full text; fill the fields or downgrade to promising |
| Sources all agree | Every source sells into the list | Add an independent and a dissenting source, or record the gap |
| Narratives read like the prompt | The lens was not applied to this domain's facts | Rewrite from the pool rows and the sources, or mark reconstructed and say what is unknown |
| A kept candidate with no plan item | The plan gate was bypassed | Add the item or reject the candidate, in writing |

---

## 16. Exercises: learn the method on your own repo

Each exercise takes 15 to 30 minutes and can be done on a repository you already know. What good looks like is stated so you can mark yourself.

**Exercise 1, score five sources.** Pick one question you care about and five sources you would use to answer it. Classify each, apply the adjustment, write the score and the arithmetic. Accept when: no source exceeds its ceiling, the independent one is marked, and you can name one source you would have over-rated before reading section 3.1.

**Exercise 2, write a contradiction.** Take the product's most expensive pain and state it twice, as a technical contradiction and as a physical one. Resolve each with one separation principle. Accept when: the resolution is not a trade-off, and you can write the candidate row with its must-be-true and first test.

**Exercise 3, run quality attributes.** List the eight ISO/IEC 25010 characteristics, mark each addressed or unaddressed by observed behaviour, and produce one candidate for an unaddressed one. Accept when: the candidate names the characteristic and the observation, and its first test could run this week.

**Exercise 4, fill a state-of-the-art claim.** Take a claim you rely on ("X is the best method for Y"). Fill the eleven fields. Accept when: every field holds a value or "not reported", and if you cannot fill `compared_with`, `measured_by` and `noise`, you have downgraded the claim to promising.

**Exercise 5, audit a pool.** Take an existing pool or write ten rows. Count the lenses, check each kept row's evidence and Kano class, and mark any row whose first test is not runnable. Accept when: you can say which rows you would build, which you would test first, and which you would reject, with a reason for each.

**Exercise 6, apply one lens badly, then well.** Write a "candidate" from a lens that restates an existing feature. Then apply the same lens to the same facts properly. Accept when: you can name the difference in one sentence, usually that the second version names an observation and a falsifier.

Run exercises 1 to 3 before starting a run, and 4 to 6 before reviewing one.

# Part IV: Limits

The method has four weaknesses worth stating.

**No measured comparison of lenses.** No archived source measures one ideation method against another by the value of the ideas it produces. The kit's rule that every lens contributes rests on the argument that separate lenses find different things, not on an experiment. Each lens in Part II is defended by its mechanism; none is defended by a yield measurement.

**Gates prove form, reviewers prove quality.** A run can satisfy every check and still be shallow. The protocol pushes judgement into written scores and four questions for that reason, but a reviewer who does not read the sources can be fooled by tidy artifacts.

**The known-answer test is one run.** It was on an easy question with a live leaderboard and an answer key written by the person scoring it. It found four real defects and fixed them; it cannot show the protocol works on a domain with no leaderboard, no archive and no consensus.

**Some sources are summarised, not archived.** Licensed standards, books and paywalled reports are recorded with a substitute at low credibility, and the claim says so. The archive is only as good as the substitute, and a reader who needs the primary text must go and get it.

The method improves the same way the product does: a defect seen in a run becomes a rule, a rule gets a test where a test is possible, and what cannot be tested is written down as a judgement with its reason. The known-answer test and the second batch of lenses are the two most recent examples.

## Appendix: vocabulary

| Term | Meaning |
|---|---|
| Lens | A generative framework applied to one domain's research |
| Pool | Every candidate a domain generated, kept and rejected |
| Kept | Passed the evidence check and classified; must appear on a plan item |
| Assumption | Kept as a named belief with a test, because the evidence is incomplete |
| Must-be-true | What has to hold in the world for the candidate to work |
| First test | The cheapest experiment that would show the candidate is wrong |
| Floor | The minimum number of candidates or capabilities; never a cap |
| Evidence grade | How well a paper's result was tested, from reproduced to asserted |
| Credibility ceiling | The highest score a source kind may carry |
| Depth review | The stage 9 judgement: six scores, the weakest claim, what would change it, what was fixed |
| Untested | A claim newer than the last independent test of it |
