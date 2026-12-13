<!-- pfct-deep-research:start -->
## Deep research: PFCT protocol (global)

When the user asks for deep research, or to research/investigate a topic, market, technology, or option set thoroughly, the PFCT protocol governs — not generic research workflows (which otherwise use `research_notes/` + `reports/` layouts; those do not apply here).

1. Resolve the PFCT kit root: `$PFCT_KIT` if set, else resolve the `pfct-deep-research` skill's real path (`~/.config/opencode/skill/pfct-deep-research`, symlinked by `scripts/install.sh`) and take the kit root two levels above `skills/pfct-deep-research/`. Read `$PFCT_KIT/DEEP-RESEARCH.md` and `$PFCT_KIT/RESEARCH.md` in full before searching. The `pfct-deep-research` skill carries the operationalised workflow; load it when available.
2. Follow the nine stages: framed sub-questions written before searching, credibility-scored sources, every used source archived (raw + markdown + located extracts + sha256 + INDEX + registry), claims in the target repo's `docs/research/findings.yaml`, an audit-trail `README.md` and an 8-section `SYNTHESIS.md` per topic under `docs/research/<topic>/` in the current git repository (or `./docs/research/` outside one), a stage-9 depth review, and the kit's `research` gate (`pfct-check --root <target> research`, or `python3 $PFCT_KIT/bin/pfct_check.py --root <target> research`) before reporting done.
3. Quick factual lookups are not deep research: answer those directly without the protocol.
<!-- pfct-deep-research:end -->
