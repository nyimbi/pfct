# Synthesis: selling the work, not the tool

## Executive synthesis

Sequoia's "Services: The New Software" argues that the larger market is the work itself, not tools for the people who do it, and that models now handle most rules-heavy work. PFCT adopts the argument as a testable lens, not as fact: for each step of each job, it asks whether the step is intelligence or judgement, who does it today and at what cost, and whether a product could do it with evidence a buyer can trust. Where it can, the product sells the outcome as an autopilot; where it cannot, a copilot records judgement until it can.

## Problem framing

The question: should PFCT's product thinking consider doing the work instead of assisting it, and how would a run decide? This is a single-source note on an investor's thesis. The source is not independent: by the kit's scale it scores as a vendor, since its opportunity map names the author's portfolio companies. Its market figures carry no citations, so PFCT uses the framing and none of the numbers.

## Historical context and evolution

Software first sold tools that made workers faster, priced per seat. Software as a service moved delivery online but kept the seat. Outsourcing moved whole functions to cheaper labour, priced per outcome or hour. The thesis is that capable models collapse the last two: a product can now deliver the outsourced outcome directly. Earlier waves of robotic process automation tried this for narrow rule-following work and stalled on exceptions, which is why trust and hand-off matter here.

## Theoretical underpinnings

Split a job map into steps s with a type t(s) in {intelligence, judgement}. An autopilot is viable for s when Pr[model correct on s] is high and correctness is verifiable at a cost below the labour it replaces: c_verify(s) + c_error(s) × Pr[error] <= c_labour(s). Recorded judgement shifts steps over time, since each logged decision is training and evaluation data. On pricing, outcome pricing transfers performance risk to the vendor, which is credible only when the vendor's error cost is bounded and audited.

## SOTA synthesis

Current practice in AI-native services companies, as the article describes it, starts where work is already outsourced, because the buyer already pays for an outcome and has a budget line for it. Trust is built through evidence attached to each output, stated confidence, a clear hand-off to a human, and an audit trail. The article itself says that judgement-heavy work starts as a copilot that records decisions, then moves toward autopilot as the record grows.

## Contested and open questions

The six-to-one ratio of services to software spend is unsourced and contested. "Autopilot first" is not a general rule; it fails where quality cannot be verified or errors are costly. Whether recorded judgement converts to automatable intelligence at useful rates is an empirical question per domain. Whether buyers accept outcome pricing from a young vendor is a sales question PFCT cannot settle from a repository.

## Implications for design

`prompts/innovation.md` carries the autopilot lens. `prompts/research.md` question 3 records who does each job today, the outsourced share and its labour cost. `prompts/product.md` adds outcome pricing as a business model option and an autopilot or copilot decision per capability with its trust requirements. `prompts/foundation.md` asks whether the target settled for a copilot where an autopilot was possible.

## Gaps and next research

No independent source yet tests the thesis; a later pass should find academic or analyst work on outcome-priced AI services and their failure rates. Not checked: labour cost data per domain, which runs must research themselves. Open: how a run verifies autopilot quality before launch, beyond the evidence and audit requirements already specified.
