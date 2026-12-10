# Synthesis: research archive

## Executive synthesis

Integrity is solved (sha-verified, gate-checked on every run); lifecycle is not (nothing ages, nothing budgets). The archive's remaining risks are temporal, so its fixes are a freshness rule and a size budget, both small.

## Problem framing

How evidence is kept so later runs can reuse it without re-buying it and without trusting it blindly. The tension is between permanence (hashes, immutability) and currency (claims decay at different rates).

## Historical context and evolution

Research archiving followed evidence practice from lab notebooks to content-addressed stores: bytes plus conversion plus located extracts plus hash manifest is the current settled shape. Freshness management (staleness flags, refresh cadence) is the part practice still handles by discipline rather than mechanism, which is precisely F23-2.


The archive replaced URL citations after the kit's own early research notes proved unreproducible: links rot, pages change, and a verdict resting on a live URL cannot be re-derived. The settled shape (raw bytes, converted markdown, located extracts, sha256 manifest) is the content-addressed answer to that failure, and the secrets-gate raw-byte exemption (F-KIT-16) records the one place integrity and scanning policy had to be reconciled explicitly. Freshness and retention are the lifecycle questions the integrity-first design deferred, and they surface now because the corpus is large enough for both to bind.

## Theoretical underpinnings

Trust decays with age for volatile sources and not for stable ones, formally trust(source, t) needs a per-kind half-life rather than a universal expiry; storage grows linearly Σ bytes ≈ 1.2x raw, so a budget is a one-line policy once measured.


Formal statement: a claim is discharged iff verify(claim) = sha256(raw) == registry_value ∧ ∀ quoted passages q: q ⊆ markdown ∧ locator present, and the research gate evaluates exactly that predicate over 29 sources on every run (964 checks at the last full pass before this run's additions). Freshness obeys a decay bound rather than a boolean: trust(source, t) decreases as (t - fetched) grows relative to a per-kind half-life, so the correct mechanism is claim-sensitive stale marking, formally stale(source, claim) = age(source) > threshold(kind(source), sensitivity(claim)), which is why F23-2 proposes flags plus thresholds instead of a blanket expiry. Storage grows linearly, S(n) = Σ bytes(raw) × ≈1.2 for conversions and extracts, measured at 6,648 KB raw for n = 29, so a budget is a one-line policy once the total is recorded.


Evaluated as a gate predicate, stale(source, claim) holds exactly when age(source) >= threshold(kind(source), sensitivity(claim)), with age measured in days from the registry `fetched` date; the sweep that first computes this predicate over all 29 sources is the empirical seed for per-kind thresholds.

## SOTA synthesis

Frontier: content-addressed evidence with freshness-aware reuse (this archive's integrity half). Common: URLs in notes (what this kit's own pre-2026 research did). The gap is the freshness half.


Content-addressed evidence with verdict-on-read verification is the current settled practice for machine-consumed research corpora, and this archive implements it completely for integrity: every byte verifies, every quote appears verbatim in stored markdown, every passage carries a locator. The divergence from frontier practice is lifecycle management: mature archives pair integrity with freshness sweeps and size budgets, while this registry records fetch dates but acts on none of them. Common practice (URLs in notes) is strictly worse on both axes, which is why lane 23 scores robust as pass while scoring state-of-the-art as partial.

## Contested and open questions

What half-life each source kind actually has for PFCT claims, and whether a size budget binds before usefulness does. Settling evidence: refresh outcomes recorded at the first freshness sweep.

## Implications for design

Record the size budget with its measured total (F23-1) and adopt claim-sensitive stale marking (F23-2); no bytes move in either change.

## Gaps and next research

Re-review at the first freshness sweep or when raw corpus crosses the recorded budget, whichever comes first.


Unmeasured: per-kind source half-lives for PFCT claims (vendor pages stale fastest, specifications slowest), corpus growth rate per run, and whether a size budget binds before usefulness does at realistic run cadence. Next research hook: the first freshness sweep under F23-2 produces the initial stale set, and its composition by source kind is the first empirical half-life data this corpus will have produced.
