# Innovation brief

Use this for research question 5, what should exist that no product offers yet, once the research on users, the domain, the competitors and the product today is in hand. Each framework below is a lens for generating candidates, not a report to write. Lenses widen the search; evidence decides what survives.

## How to run it

1. **One lens per researcher.** Give each researcher a domain's research and one lens, in its own context. Agents that see each other's ideas converge on them; separate lenses find different things.
2. **Same form for every candidate:** whose pain it removes, at which step of which job; what they do today instead; the evidence they would value it; why no one has built it; and which lens produced it.
3. **Merge.** Different lenses often reach the same idea from different directions. Merge those into one candidate and keep every lens that found it: convergence is a strong signal.
4. **Filter by evidence.** A candidate with no evidence of real pain is dropped, or kept as a named assumption with a way to test it. Lenses such as TRIZ produce clever ideas nobody needs; the filter is what keeps the pool honest.
5. **Find the state of the art** for every survivor (`prompts/research.md`), and use the Ideal Final Result and the evolution trends to say where beyond it the capability should aim.

Record the whole pool, with each candidate's lenses, in the domain's research note, including the rejected candidates and why they lost.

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

Classify candidates by how users would react, from the evidence: must-be (absence is unacceptable, presence goes unnoticed), performance (more is better) and delighters (unexpected, and loved). Delighters differentiate; missing must-bes disqualify. Delighters decay into must-bes over time, so today's delighters in adjacent products are tomorrow's must-bes here.

### Inversion and pre-mortem

Ask how the domain fails its users worst, and what would guarantee that failure: a missed recall, an unprovable decision, an alert nobody saw. Invert each answer into a capability. Then imagine the product has failed in the market a year from now and write why; each reason is a capability or a risk.

## What good looks like

A domain's pool draws on many lenses, and the chosen capabilities include some that no single lens would have found. A pool from one or two lenses is a shallow search, whatever its size.
