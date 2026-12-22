# Innovation brief

Use this for research question 5, what should exist that no product offers yet, once the research on users, the domain, the competitors and the product today is in hand. Each framework below is a lens for generating candidates, not a report to write. Lenses widen the search; evidence decides what survives.

## How to run it

1. **One lens per researcher.** Give each researcher a domain's research and one lens, in its own context. Agents that see each other's ideas converge on them; separate lenses find different things.
2. **Same form for every candidate:** whose pain it removes, at which step of which job; what they do today instead; the evidence they would value it; why no one has built it; and which lens produced it.
3. **Merge.** Different lenses often reach the same idea from different directions. Merge those into one candidate and keep every lens that found it: convergence is a strong signal.
4. **Check the evidence.** A candidate with no evidence of real pain is rejected with its reason, or kept as a named assumption with a way to test it. Lenses such as TRIZ produce clever ideas nobody needs; the evidence check keeps the pool honest. It never lowers the total: generate more to replace what it turns away.
5. **Refill to the floor.** Generate more until the pool and the kept candidates meet the floors in "Floors, not caps"; classify each kept candidate with Kano.
6. **Find the state of the art** for every survivor (`prompts/research.md`), and use the Ideal Final Result and the evolution trends to say where beyond it the capability should aim.

Write each step's narrative ("The narrative" below) as you go. Record the whole pool, with each candidate's lenses, in `docs/pfct/innovation/<domain-id>/pool.md`, including the rejected candidates and why they lost.

## The lenses

### TRIZ: contradictions

Take the domain's biggest pains and state each as a contradiction. A technical contradiction: improving one parameter worsens another (inspection thoroughness against line speed; alert sensitivity against false alarms). A physical contradiction: the system needs a property and its opposite (an alert that must be loud and quiet; data that must be shared and private).

Do not accept the trade-off. Resolve it:

- **Separation principles.** Separate the opposing requirements in time (thorough at night, fast by day), in space (here strict, there loose), on condition (deep inspection only where the fast check is uncertain or a process has just changed), or between the whole and its parts (the system is flexible while each part is rigid).
- **The 40 inventive principles**, chosen through the contradiction matrix where the parameters map onto it: segmentation, taking out, local quality, asymmetry, prior action, dynamics, feedback, self-service, intermediary, the other way round, and the rest.

A resolved contradiction is often a breakthrough, because competitors have settled for the compromise.

### TRIZ: Ideal Final Result

State the ideal outcome: the job is done, with no added system, cost, effort or harm. "Defective parts identify themselves." "The audit trail writes itself." "The schedule rebuilds itself when a machine stops." Then ask what gets closest to it, using resources already present. The ideal sets a direction past today's best product, so it is how a capability goes beyond the state of the art rather than matching it.

### TRIZ: trends of evolution

Place each product function on the trends systems follow over time, and take the next stage as a candidate:

- rigid, then jointed, then flexible, then field-driven (fixed rules, then configurable, then adaptive, then learned);
- manual, then assisted, then automated, then self-directed;
- one, then two, then many, then a system that folds the many back into one;
- macro to micro: from batches to parts to features within a part;
- coarse to fine control, and open loop to closed loop (feedback);
- trimming: functions absorbed by parts that already exist, so the system does more with less.

A function that is behind on a trend is a candidate; one that the whole market is behind on is a candidate no one else is building.

### TRIZ: resources

List what is already there and unused: data the product collects and ignores, idle time on machines and people, existing sensors and devices, the by-products of what users already do, and the history of every past decision. Capabilities built from existing resources are cheap, and often unique, because only this product has these resources.

### Outcome-driven jobs to be done

From the job maps in `prompts/product.md`: the outcomes that matter most and are worst served. These are the highest-value targets; the other lenses suggest how to serve them.

### Blue Ocean: eliminate, reduce, raise, create

Draw the strategy canvas: the factors the domain's products compete on, and how each benchmark scores on each. Then decide what to eliminate (factors the industry takes for granted that users do not value), reduce (well below the standard), raise (well above it) and create (factors no product offers). The created factors are new dimensions of value, which competitors cannot match by improving their existing scores. This is also where to decide where to compete: the users and jobs no one serves well.

### Wardley mapping

Start from a user need, map the chain of components that serve it, and place each component on its evolution from genesis through custom-built and product to commodity. Two kinds of candidate come out: building on what has just become a commodity (a capability that was a research project two years ago and is now a service), and investing where a component is still in genesis and could become the product's moat.

### Systematic Inventive Thinking

Work inside the product's existing parts, with five patterns:

- **Subtraction:** remove an apparently essential part, and find what the product can still do (no setup step; no dashboard).
- **Division:** split a function out and move it elsewhere in space or time.
- **Multiplication:** copy a component and change the copy (a second, stricter model; a shadow run of a rule change).
- **Task unification:** give an existing part a second job (the inspection camera also measures throughput).
- **Attribute dependency:** make one attribute depend on another where they are now independent (inspection depth depends on recent defect rate).

### Analogy across fields

State the problem abstractly ("many signals, few of which matter, and missing one is costly"), then find the field that solved it best: aviation alarm hierarchies, clinical triage, financial audit trails, logistics traceability, air traffic flow control. Borrow the solution and its evidence.

### Technology push

Cross the frontier capabilities of the moment (multimodal models, agents that act, on-device inference, causal inference, simulation and digital twins, privacy-preserving computation) with every step of every job map. Each crossing that removes a real pain is a candidate that could not have existed until recently.

### Autopilot: sell the work, not the tool

For every step of every job, ask whether it is intelligence (complex rules applied correctly: coding a record, filling a form, reconciling two ledgers, triaging an alert) or judgement (taste and experience: what to do next, when to make an exception, what good looks like). Then ask who does the job today: the user, an in-house team, or an outsourced firm.

- **Intelligence steps become autopilot candidates:** the product does the whole job and delivers the outcome, rather than helping a person do it. Most of today's best products are copilots, so this is often the shortest route past the state of the art, and every model release makes it better rather than making it obsolete.
- **Judgement steps stay with a person, recorded.** The product prepares the decision, the person makes it, and the product keeps every decision, override and its reason as data about what good judgement looks like. Design that record from the start: it is what lets the product take on more of the job over time, and a moat no competitor without the data can copy.
- **Start where the work is already outsourced.** A job a firm already pays an outside provider for has a budget, a buyer already purchasing an outcome, and a switch that is a vendor swap rather than a reorganisation.

The benchmark for an autopilot is the person or firm doing the work today, and its cost is their labour, not a software licence. An autopilot is only bought if its work can be trusted unseen, so it carries its trust with it: evidence for each result, a stated confidence, a hand-off to a person when unsure, and an audit record (`prompts/product.md`).

Source: `docs/research/services-autopilot/` (a venture investor's thesis; its framing is used here, its market figures are not).

### Kano

As a generator: list the must-bes of the domain and of adjacent products; every one this product lacks is a candidate, and so is every delighter in an adjacent product, because delighters become expected. As a classification: sort candidates by how users would react, from the evidence: must-be (absence is unacceptable, presence goes unnoticed), performance (more is better) and delighters (unexpected, and loved). Delighters differentiate; missing must-bes disqualify. Delighters decay into must-bes over time, so today's delighters in adjacent products are tomorrow's must-bes here.

### Inversion and pre-mortem

Ask how the domain fails its users worst, and what would guarantee that failure: a missed recall, an unprovable decision, an alert nobody saw. Invert each answer into a capability. Then imagine the product has failed in the market a year from now and write why; each reason is a capability or a risk.

### Lead users and workarounds

Find the users who have already built their own fix: spreadsheets kept beside the product, scripts and cron jobs, browser extensions, Zapier or n8n chains, plugins, forks, and forum threads where someone shares a recipe. Users who build for themselves are usually ahead of a trend and expect a large benefit from solving it, and what they build is often worth turning into a product (von Hippel). A workaround shows both the need and a design that works, so its candidate arrives with evidence. Record the workaround, where it was found, how many users show it, and what the product would do instead. Treat the count with care: public forums over-represent vocal users.

### Non-consumption

Look for the people who need the job done and use no product at all. Something blocks them: time, access, skill or money (Christensen). Name the barrier and who it blocks, then ask what version of the product would remove it: no setup, no expert, a price per outcome, an offline or low-bandwidth mode, an agent that does the job for them. Incumbents ignore these people because they are not anyone's customers, which is why a product that serves them faces little competition at first.

### Morphological analysis

Break the solution into its parameters, for example what triggers it, what input it takes, who or what acts, what it outputs, where it runs and how it is paid for. List the possible values of each parameter. The field holds every combination: six parameters with three or four values each give thousands. Prune it by marking pairs of values that cannot coexist and removing every combination that contains one (Zwicky; Ritchey's cross-consistency assessment). Then look through what is left for combinations no product uses. This is cheap for an agent and tedious for a person, so do it in full rather than sampling. Pruning removes impossible combinations, not bad ones, so the survivors still go through the evidence check.

### Business model patterns

Every other lens changes the product; this one changes how it creates and captures value. Go through the St. Gallen catalogue of recurring patterns (subscription, freemium, pay per use, razor and blade, performance-based contracting, crowdsourcing, data as a by-product, aikido and the rest) and ask which fits a job and its evidence better than the benchmarks' models do. Outcome pricing pairs with the autopilot lens. A pattern counts only where a job and a buyer support it.

### The 10x forcing question

For each important job, ask what the product would have to be if the job had to be done ten times faster, ten times cheaper, or with no training at all. A tenfold target cannot be met by refining what exists, so it pushes towards new approaches (Teller, Google X) and towards the Ideal Final Result from the cost and speed side. Write down what would have to be true for each answer; those conditions are the candidates. The principle comes from one lab's practice, not from a measured result, so it opens the search but does not justify a candidate.

### Working backwards

Write the launch press release for the domain as it should be in a year: who it is for, what it now does for them, why it matters now. Then write the ten hardest questions a user or buyer would ask, with honest answers (Vogels, Amazon). Every question without a good answer is a candidate: the capability that would answer it. Then do the same for each kept candidate. A release no user would care about, or an FAQ full of weak answers, means the candidate needs reworking, and the questions say how.

## Floors, not caps

Every lens generates. None exists to shrink the pool.

- **The pool holds at least 15 candidates per domain and 5 kept in a normal run, 40 and 20 in a deep one** (`prompts/research.md`, question 5). These are floors with no ceiling: every candidate that passes the evidence check is kept and goes into the plan, however many there are.
- **Every lens in the mode contributes.** A normal run applies jtbd, lead-users, triz-contradiction, autopilot, inversion and kano, with two researchers per domain; a deep run applies all 19. Each lens applied produces at least one candidate, or the lane writes `- No candidate from <lens>: <why>`, naming what was searched.
- **The evidence check turns candidates away; it does not reduce the total.** When a candidate fails it, record it as rejected with the reason, and generate more, starting with the lenses that have produced the most kept candidates, until the floor of kept candidates is met.
- **Kano is also a classification.** Every kept candidate carries its Kano class.

## Recording the pool

For each domain in `target.yaml`, `docs/pfct/innovation/<domain-id>/pool.md` holds the whole pool as one table, kept and rejected candidates alike. A run that writes domain lanes may also hold it in the lane's Innovation analysis section; `score` still needs `pool.md`.

| Candidate | Pain | Lenses | Evidence | Kano | Verdict | Must-be-true | First test | Risk |
|---|---|---|---|---|---|---|---|---|
| What it is, in a phrase | The pain or job id from the users research note (research question 1) | Every lens that produced it | Source or finding ids, or the workaround observed | must-be, performance or delighter | kept, rejected because ..., or assumption: how it will be tested | The condition under which it works (a fact, a capability, a legal premise) | The cheapest test that would show it working | What could make it fail or hurt |

The three deepened columns are the standard for every kept candidate: a
candidate is not documented until a reader can see what must be true for it,
how it would first be tested, and what could go wrong. They are recommended
rather than required by the gate (an existing pool stays valid), but a kept
candidate without them is thin and gets an advisory.

A pain id is a pain or job id (`P-02`, `J-01`): number the pains `P-01` upward in the users research note, and jobs take their `J` ids in step 2. Evidence is a source id, a finding id, or a file path in backticks.

`score` (and the lanes gate, for lane pools) checks the facts: at least 15 rows and 5 kept (40 and 20 deep; lane pools always 40 and 20), each row names a pain or job id (a lane pool's must exist in `00-users.yaml`) and a lens, every lens in the mode produced a candidate or a stated reason, each kept row cites evidence and a Kano class, and each rejected row says why. Whether a candidate is any good is for the reviewer to judge.

## The narrative

The pool row says what was found. The narrative says how, so a reader can follow and challenge the work without the session that did it. For each domain write `docs/pfct/innovation/<domain-id>/` (for a lane pool, `<lane-file-stem>/`): in a deep run, one `<lens-id>.md` per lens; in both modes, a `README.md` for the steps across lenses (merge, evidence check, refill, selection). Copy `$KIT/docs/pfct/_templates/innovation-narrative.md`.

Write it while the analysis runs, and mark it `**Provenance:** recorded`. One written afterwards is marked `**Provenance:** reconstructed YYYY-MM-DD` and says what is not known. Never narrate work that did not happen: apply the framework now and report what it shows, including ideas the pool lacks.

| Section | What it holds |
|---|---|
| Method | The framework, its source, and how it is applied to this domain |
| Process | The steps actually taken, with the inputs read |
| Analysis | The framework worked through on this domain's facts |
| Options considered | Every direction weighed, including the ones dropped |
| Considerations | Constraints, evidence gaps, assumptions, trade-offs |
| Outcomes | Lens file: a `Candidate` / `Verdict` table of exactly the pool rows naming this lens (names verbatim), or `No candidate` and why. README: `**Pool:** N candidates, K kept, R rejected, A assumptions` and, in a deep run, a link to every lens file |
| Discussion | What the lens showed that others did not, where it was weak, what to run next |
| Diagram | One mermaid block in the framework's own form |

| Lens | Diagram | Mermaid type | Must show |
|---|---|---|---|
| triz-contradiction | improving parameter, worsening parameter, principle | flowchart | improve, worsen |
| triz-ifr | today, intermediate, ideal | flowchart | today, ideal |
| triz-trends | stages of each trend, current and next | flowchart, timeline | next |
| triz-resources | unused resources by kind | mindmap, flowchart | resource |
| jtbd | job steps with satisfaction scores | journey, flowchart | job |
| errc | ERRC grid | flowchart, quadrantChart | eliminate, reduce, raise, create |
| wardley | value chain by evolution | quadrantChart | genesis, commodity |
| sit | five templates applied | flowchart | subtraction |
| analogy | source domain to this domain | flowchart | source |
| technology-push | new capability to jobs it unlocks | flowchart | capability |
| autopilot | levels of autonomy, current and target | flowchart, stateDiagram | human |
| inversion | failure to cause to counter | flowchart | failure |
| lead-users | workaround to product capability | flowchart | workaround |
| non-consumption | barriers that keep people out | flowchart | barrier |
| morphological | dimensions and chosen options | flowchart, mindmap | dimension |
| business-model | value flow between parties | flowchart, sequenceDiagram | value |
| 10x | target, constraint, route | flowchart | 10x |
| kano | candidates by class | quadrantChart, flowchart, mindmap | must-be, performance, delighter |
| working-backwards | press release to questions to work | flowchart, sequenceDiagram | release |
| README | lenses to pool to verdicts | flowchart, sankey | kept, rejected |

`score` and the lanes gate check that the files, sections, provenance and diagram are there and that the outcomes agree with the pool. The reviewer judges whether the thinking is any good.

## What good looks like

A domain's pool draws on many lenses, and the chosen capabilities include some that no single lens would have found. A pool from one or two lenses is a shallow search, whatever its size.
