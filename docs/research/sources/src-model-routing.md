# Smart Model Routing for Order-of-Magnitude LLM Cost Reduction

- locator-scope: archived extract for src-model-routing
- url: https://arxiv.org/abs/2611.15911
- fetched: 2026-12-10
- tier: T2 | kind: review | credibility: 0.7
- sha256: 5b57cf5a8698da38e18daf6ce6980401b11b20bdf58ae82119a80c5ba78ccf2a
- raw: docs/research/sources/raw/src-model-routing.html | markdown: docs/research/sources/md/src-model-routing.md

## Passage 1
- locator: "Title:Smart Model Routing for Order-of-Magnitude LLM Cost Reduction"

> View PDFAbstract:Frontier large language models (LLMs) deliver the strongest response quality but carry per-token prices often more than an order of magnitude above those of smaller, task-adequate models. Smart model routing addresses this mismatch by assigning each query to the cheapest model expected to answer it adequately, rather than sending every request to the most capable, most expensive endpoint. This paper develops a formal cost-quality optimization framework for routing -- including a derived optimal threshold-policy structure, a calibration-versus-discrimination distinction, a cascade breakeven condition, and a sensitivity analysis over price ratio and traffic skew -- situates that framework against the principal routing architectures and the signals used to estimate query difficulty, and works through a numerical example showing how a calibrated router can reduce blended inference cost by roughly an order of magnitude relative to an always-frontier deployment under specific, stated pricing and traffic assumptions, reporting both the gross reduction from routing policy alone and the net figure with the router's own overhead priced in. We situate this figure against the range reported by published routing systems (roughly 2x to frontier-level accuracy at one-fifth the cost), and close with the practical risks -- under- and over-routing, aggregate quality constraints 

## Passage 2
- locator: "Title:Smart Model Routing for Order-of-Magnitude LLM Cost Reduction"

> View PDFAbstract:Frontier large language models (LLMs) deliver the strongest response quality but carry per-token prices often more than an order of magnitude above those of smaller, task-adequate models. Smart model routing addresses this mismatch by assigning each query to the cheapest model expected to answer it adequately, rather than sending every request to the most capable, most expensive endpoint. This paper develops a formal cost-quality optimization framework for routing -- including a derived optimal threshold-policy structure, a calibration-versus-discrimination distinction, a cascade breakeven condition, and a sensitivity analysis over price ratio and traffic skew -- situates that framework against the principal routing architectures and the signals used to estimate query difficulty, and works through a numerical example showing how a calibrated router can reduce blended inference cost by roughly an order of magnitude relative to an always-frontier deployment under specific, stated pricing and traffic assumptions, reporting both the gross reduction from routing policy alone and the net figure with the router's own overhead priced in. We situate this figure against the range reported by published routing systems (roughly 2x to frontier-level accuracy at one-fifth the cost), and close with the practical risks -- under- and over-routing, aggregate quality constraints 

## Claim

Assigning each request to the cheapest model expected to answer adequately, under a formal cost-quality optimization, addresses the order-of-magnitude price gap between frontier and task-adequate smaller models.

## Stop

Framework and derivation paper; realized savings depend on the router's adequacy predictions on the specific workload.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output); quotes are verbatim from that conversion.
