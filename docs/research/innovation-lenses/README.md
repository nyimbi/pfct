# Six more innovation lenses

Question: which idea-generation methods should PFCT add to the 13 lenses in `prompts/innovation.md`, and what does each need to produce so the evidence check can judge its candidates?

Scope: one primary or originating source per lens, enough to state the method correctly and to say what it does not prove. This is a method check, not a comparative study. No source here measures one ideation method against another (see Negative results).

## Sources

| Source | Lens | Tier | What it supports |
|---|---|---|---|
| `src-innov-vonhippel-lead-users` | Lead users and workarounds | T1 | F-INNOV-01: innovating users are lead users; their solutions are often commercially attractive |
| `src-innov-christensen-nonconsumption` | Non-consumption | T2 | F-INNOV-02: new markets come from people blocked by time, access, skill or money |
| `src-innov-ritchey-gma` | Morphological analysis | T2 | F-INNOV-03: enumerate configurations, then prune incompatible pairs |
| `src-innov-vogels-working-backwards` | Working backwards | T2 | F-INNOV-04: press release and FAQ before implementation |
| `src-innov-bmi-patterns` | Business model patterns | T2 | F-INNOV-05: 55 recurring patterns as recombinable templates |
| `src-innov-teller-10x` | 10x forcing question | T3 | F-INNOV-06: a 10x target rules out refinement of existing methods |

## Decisions

- **Lead users and workarounds is a generator whose candidates arrive with evidence.** A workaround is observed behaviour, so it passes the evidence check by construction. It goes first in the new lenses.
- **Non-consumption widens the population**, which every other lens takes as the product's current users and competitors' users.
- **Morphological analysis is assigned to agents because enumeration is cheap for them.** The prompt requires the cross-consistency pass, since the raw field is combinatorial (Ritchey's example: 2304 configurations from six parameters).
- **Every lens generates, including Kano and working backwards.** Kano generates from the must-bes and delighters of adjacent products; working backwards generates a candidate from every FAQ question without a good answer. The owner's ruling (2026-12-18): frameworks add ideas and never reduce the total, so the kit sets floors, not caps.
- **Business model patterns change capture, not the product.** They pair with the autopilot lens (outcome pricing).
- **10x is a forcing question** that pushes toward the Ideal Final Result from the cost and speed side. It is cited as a principle, never as evidence that 10x targets succeed.
- **The lane gate checks each candidate's facts instead of words in the section.** The old check passed any section containing "triz" or "kano". The new one reads the candidate table: a pain id that exists in `00-users.yaml`, a known lens on each row, evidence that names a source or finding for kept candidates, a Kano class, a verdict, at least 40 candidates and 20 kept (the floors `prompts/research.md` already set), and every lens represented by a candidate or a stated reason. Whether a candidate is good remains a reviewer's judgement.

## Rejected

- **SCAMPER:** its prompts (substitute, combine, adapt, modify, put to other use, eliminate, reverse) mostly duplicate Systematic Inventive Thinking, which is already a lens and has the more disciplined closed-world rule.
- **Six Thinking Hats:** organises a discussion; it does not generate candidates.
- **The "55 patterns explain 90% of successful businesses" claim:** promotional text for the book, not evidenced in the archived page. Not used.

## Negative results

- No archived source compares ideation methods by the value of the ideas they produce. The rule that every lens contributes rests on the kit's own rule that separate lenses find different things (`prompts/innovation.md`), not on a measured effect.
- The Business Model Navigator working paper was not retrievable from an official host (the course-site copy returned an error); the publisher's pattern catalogue was archived instead.

## Search lanes

- Originating authors: von Hippel (MIT, author-hosted book), Ritchey (Swedish Morphological Society), Vogels (author's blog), Teller (Google blog).
- Theory owner: the Christensen Institute for non-consumption.
- Method owner: BMI Lab for the St. Gallen patterns.
- Search engine: WebSearch, standard mode. The Firecrawl API refused this network without a key.

## Citation discharge

- **F-INNOV-01 (von Hippel).** Hypotheses: users innovate for their own use; lead-user status is ahead of a trend with high expected benefit. Discharged: a target's forums, scripts and spreadsheets are user-built solutions, so the users who made them meet the first condition by observation. Conclusion carried: their solutions are a source of commercially attractive concepts. **Stop:** it does not say an agent can find them, or that a given workaround generalises; the evidence check still asks how many users share the pain.
- **F-INNOV-02 (Christensen Institute).** Hypothesis: barriers of time, access, skill or money block consumption. Discharged per domain by naming the barrier and the blocked population. **Stop:** no market size follows; the candidate needs its own evidence of demand.
- **F-INNOV-03 (Ritchey).** Hypothesis: the problem decomposes into parameters with discrete values. Discharged when the lane lists them. **Stop:** pruning removes impossible configurations, not bad ones; survivors still go through the evidence check.
- **F-INNOV-04 (Vogels).** Discharged as a generator: each unanswered FAQ question names a capability. **Stop:** no evidence the method improves outcomes; the candidates it produces still need evidence.
- **F-INNOV-05 (BMI Lab).** Discharged as a catalogue. **Stop:** the publisher sells the method; no effectiveness claim is used.
- **F-INNOV-06 (Teller).** Discharged as a question. **Stop:** practitioner opinion; no claim that 10x targets succeed more often.

## Depth review

Six sources for six lenses is thin by the protocol's standard for a decision with market consequences. It is adequate here because each lens is adopted as a way to generate candidates, and every candidate it produces must still pass the evidence check and the reviewer. Strengthening this would need a comparative study of ideation methods; none was found.

## Second batch: ten lenses (2026-12-22)

Question: which generative frameworks are missing from the 19 lenses, and what does each add that no existing lens can produce?

Finding: 19 lenses draw almost entirely on demand (pain, jobs, competitors, non-consumption). Only TRIZ and SIT look at the product's own structure, and both look at it through a problem statement. Nothing generated candidates from the product's qualities, threats, couplings, rules or viability, which is where most missing platform capability sits. Three frameworks were also half-present: Blue Ocean had its output frame (ERRC) but not its generator (six paths), TRIZ trends mentioned trimming without a method, and the 10x lens pushed cost without the waste checklist that says where cost sits.

| Source | Lens | Tier | Kind | What it supports |
|---|---|---|---|---|
| `src-innov-quality-attributes` | Quality attributes | T2 | review | F-INNOV-07: the ISO/IEC 25010 characteristics and sub-characteristics a product's quality is judged on |
| `src-innov-six-paths` | Six paths | T2 | vendor | F-INNOV-08: six boundaries to look across, the generative half of ERRC |
| `src-innov-toc` | Constraints and waste | T3 | review | F-INNOV-09: throughput is set by the system constraint |
| `src-innov-tps` | Constraints and waste | T2 | vendor | F-INNOV-10: improvement is the elimination of waste and overburden |
| `src-innov-stride` | Threat model | T1 | vendor | F-INNOV-11: six threat classes to enumerate |
| `src-innov-asvs` | Threat model | T1 | oss | F-INNOV-12: verifiable security requirements as a bounded catalogue |
| `src-innov-roth` | Mechanism design | T1 | review | F-INNOV-13: the rules of the transaction are the design object; stable matching; truthful reporting |
| `src-innov-ck-theory` | C-K theory | T1 | paper (asserted) | F-INNOV-14: design as joint expansion of concepts and knowledge |
| `src-innov-fogg` | Adoption | T3 | vendor_blog | F-INNOV-15: behaviour needs motivation, ability and a prompt at one moment |
| `src-innov-rogers` | Adoption | T3 | review | F-INNOV-16: five attributes on which adoption is judged |
| `src-innov-sufield` | Su-Field and standard solutions | T2 | review | F-INNOV-17: model the problem as substances and a field, then apply the class of standard solution |
| `src-innov-vsm` | Viable System Model | T3 | review | F-INNOV-18: five subsystems and the algedonic channel |
| `src-innov-dsm` | Axiomatic design and DSM | T2 | review | F-INNOV-19: dependency matrices expose cycles and modules |
| `src-innov-axiomatic` | Axiomatic design and DSM | T3 | review | F-INNOV-20: independence and information content as design criteria |

### Decisions

- **The gap was structural, not topical.** Every added lens generates from the product or its transactions rather than from observed demand, so it can produce a candidate no user has asked for yet. That is what platform completeness needs, and it is what the existing pool of 19 could not do.
- **Floors unchanged.** Lenses add candidates; the floor of 40 candidates and 20 kept stays, and each new lens must produce a candidate or write `- No candidate from <lens>: <why>`.
- **One narrative and one diagram per lens.** `pfct_gates/narratives.py` gained ten diagram specs so the existing per-lens requirement covers them.
- **Licensed and book sources are labelled.** The ISO/IEC 25010 text is licensed, so the iso25000.com summary is archived and the claim says so. Rogers, Beer and Suh are books; encyclopaedia summaries are archived at T3 and marked tertiary in the claim. Ohno's Toyota Production System account is a book; Toyota's own description of the system is archived instead.
- **C-K theory is a paper of grade `asserted`** (worked design cases, no controlled test), so it carries 0.35 and its candidates need the usual evidence check.
- **Half-present completions** are folded into the ten rather than added as four more: six paths beside ERRC, trimming inside Su-Field, eight wastes inside constraints.

### Citation discharge

- **F-INNOV-07 (ISO/IEC 25010 via iso25000.com).** Hypothesis: product quality decomposes into named characteristics. Discharged: any product can be scored against the eight. **Stop:** it says what quality comprises, not what users value; a candidate still needs demand evidence.
- **F-INNOV-08 (Blue Ocean).** Discharged as a generator: six named boundaries, each applied. **Stop:** method owner's own text; no evidence that six paths find better candidates than unaided search.
- **F-INNOV-09, 10 (TOC Institute, Toyota).** Hypothesis: a repeatable process has one binding constraint, and waste is removable work. Discharged by naming the bottleneck and the waste in the lane's workflow. **Stop:** says nothing about a one-off task, and nothing about whether users want the removed step back.
- **F-INNOV-11, 12 (Microsoft, OWASP).** Discharged by enumerating threats against the product's surface and ASVS requirements against its controls. **Stop:** completeness against a catalogue is not absence of vulnerabilities, and likelihood is out of scope.
- **F-INNOV-13 (Roth).** Discharged as a design stance: name the misalignment, design the rule. **Stop:** the stability and truthfulness results hold for the formal models; real users deviate, so the rule is tested on behaviour.
- **F-INNOV-14 (Hatchuel and Weil).** Discharged as a generative move: add a property, ask what must become known. **Stop:** worked design cases, no measured effect on idea value.
- **F-INNOV-15, 16 (Fogg, Rogers via encyclopaedia).** Discharged as checklists: three behaviour elements, five adoption attributes. **Stop:** descriptive models; neither says a feature built to them will be adopted.
- **F-INNOV-17 (MATRIZ standards).** Discharged by classifying the Su-Field model and applying the matching class. **Stop:** a heuristic catalogue, not a proof that the chosen solution works.
- **F-INNOV-18 (Beer via encyclopaedia).** Discharged by diagnosing the five subsystems and the alerting channel. **Stop:** viability is not desirability.
- **F-INNOV-19, 20 (DSM Web, Suh via encyclopaedia).** Discharged by listing requirements, parameters and couplings. **Stop:** independence is a design preference; it does not show a coupled design fails users.

### Rejected in this round

- **SCAMPER** (duplicates SIT, already rejected), **Synectics** (the analogy lens already borrows across fields), **biomimicry** (a specialised source for analogy, not a distinct mechanism; use AskNature inside the analogy lens).
- **Porter's five forces, VRIO** (analysis, and Wardley covers strategic position), **Cynefin** (sense-making, not generation), **design thinking and the double diamond, Lean Startup** (process), **RICE, WSJF, Pugh matrix** (rank candidates; they do not generate), **ARIZ** (heavy, and the contradiction lens covers most of it), **antifragility and the barbell** (no generative procedure), **random-entry lateral thinking** (the only mechanism is noise), **TRIZ feature transfer** (SIT's multiplication covers it).

### Negative results

- No archived source measures ideation methods against each other by the value of the ideas they produce; the earlier batch found none and this one did not look again.
- Three of the ten lens sources are tertiary summaries (Rogers, Beer, Suh), and one is a licensed standard summarised by a portal. They are recorded at T3/T2 with credibility 0.35 to 0.6 for that reason.
- The two code-host searches that would strengthen the DSM and ASVS lenses were not run: the lens text needs the method, not implementations.
