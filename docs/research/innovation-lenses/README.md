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
