# Independent review: data visualisation (ui-ux-viz)

Date: 2026-12-12. Reviewer: separate agent session (hostile spot-check; read-only, no files edited by the reviewer). Method: 13 synthesis claims per topic checked against archived extracts and converted markdown; all F-VIZ ids resolved in `docs/research/findings.yaml`; all 62 quoted passages across the three topics' extracts verified verbatim (whitespace-normalized) in stored markdown. Zero fabricated quotes.

Verdict: **sound with repairs**. Core ordering (T1-T5), black-box accessibility, and the bar proportionality invariant survive in the markdown; several numbers and both-originals claims did not.

## Defects found and repairs applied

1. Trial count misstated (70 per type; actual 70 total, 10 charts, N=50 per chart) — corrected in q1 notes, synthesis, and F-VIZ-Q1-01's neighbourhood text.
2. Error measure misstated (log-ratio invented) — replaced with the paper's absolute percentage-point log2 measure in q1 Theory and synthesis.
3. "Both originals" overstatement for angle/area: T6/T7 were replication-added conditions; the original angle experiment used a different task format the replication itself calls difficult to compare — all claims scoped (exec summary, history, README Decisions, F-VIZ-Q1-01/04 statements).
4. Saturation/hue in the replicated ordering uncited — removed from the replicated ordering, labelled imported background.
5. Invented 1.25:1 worked instance — deleted; no numeric instance claimed beyond the ordering.
6. Lie-factor gloss confused (ratio vs difference; invented >= 1.5 threshold) — restated as ratio distortion 1.8 with equality only at zero baseline.
7. Zero-baseline rule traced to a catalogue page that never states it — F-VIZ-Q2-01 amended to cite the q2 invariant derivation as author mathematics.
8. Colour-never-alone had no finding and the WCAG markdown conversion had dropped 1.4.1/1.4.11 entirely — conversion regenerated with pandoc from the unchanged raw HTML (sha256 over raw unchanged), Passages 3-4 added to the WCAG extract, new finding F-VIZ-Q3-04 registered.
9. Dual-axis refusal hardened in prompts/design.md beyond its unresolved evidence label — prompt now marks it refused-by-construction pending primary evidence.
10. Strength labels ("established") outran the registry (`reported`) — synthesis labels downgraded to supported/derived to match.
11. Analytical "tables welcome" was author composition presented as derived — labelled as composition from Q1 evidence.

## Residual caveats (unchanged by repairs)

Truncation/dual-axis reader-harm magnitudes remain unmeasured (F-VIZ-Q2-04 unresolved); Cleveland-McGill and Mackinlay primaries remain unfetched. The repaired text says both plainly.
