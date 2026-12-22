# TRIZ: trends of evolution: Research archive (docs/research + findings register)

**Provenance:** reconstructed 2026-12-22

This applies the framework now to a pool recorded earlier, and the original order of discovery is not known.

## Method

Place each archive function on the usual progressions (manual to self-directed, open loop to closed loop, macro to micro, trimming) and take the next stage as a candidate. The functions are: finding sources in use, handling exceptions, converting pages, propagating staleness, noticing change at the live URL and proving passage integrity.

## Process

I listed the archive's functions from the research gate and RESEARCH.md section 4, set each against the four trends, and checked the registry fields and exception counts that show the current stage. The stage assigned to each function is my judgment.

## Analysis

Use tracking is manual: `used_in` is empty on all 482 rows, so the next stage is a generated unused report (trimming the field's job into text that already cites ids). Exceptions are a static list: the gate accepts any of six `archive_exception` types with no end date, and four rows carry one (three scrape_markdown, one stub_page). The next stage is a dated, self-reminding exception. Conversion is untraced: no registry key records the tool that made `sources/md/`, so the next stage is versioned, reproducible conversion. Staleness stops at the source row: the next stage closes the loop to plan items that cite it, which the plans gate already reads by literal `src-` id. Change detection is absent: the sha proves our copy is unchanged, not that the live page is. A passage diff against a fresh fetch closes that loop. Integrity is per file and per quote; the macro to micro trend suggests a hash tree over passages, but verbatim quote checks already work at passage grain.

## Options considered

Weighed: the Merkle tree over passages (rejected, no failure it would catch), drift detection by conditional GET headers alone (cheaper, but tells nothing about the quoted text), and jumping straight to scheduled self-directed refresh (deferred to the autopilot lens; the kit has no scheduler).

## Considerations

Three of the six trend moves add metadata that someone has to fill. The converter row must accept unknown for existing rows, or it invites invented versions. Retry dates are only useful if a past date produces visible output. Drift detection needs network access, which the offline gate does not have.

## Outcomes

| Candidate | Verdict |
|---|---|
| Unused-source report: registered sources no note or claim cites | kept |
| Access exceptions carry a retry date and the gate warns once it passes | kept |
| Converter name and version recorded per markdown conversion so reconversion is reproducible | kept |
| Stale-source flags propagate to the plan items whose claims depend on them | kept |
| Quote-drift detector: re-fetch each live URL and diff passages against the archived markdown | assumption: re-fetch the 29 sources once and measure the share whose quoted passages changed |
| Merkle tree over passages of each source | rejected because verbatim quote checks already pin passages and no failure it would catch exists |

The five that survived move a function one stage using data the kit already holds. Drift stays an assumption because nobody has measured how often quoted passages change at these URLs; the planned probe uses the original 29 sources. The Merkle tree lost because it refines a grain the gate already checks.

## Discussion

This lens found the only row about provenance of the conversion itself, shared with the morphological lens. Its weakness is that "next stage" is not the same as "worth building": the tree rejection shows the trend can point past the need. Not in the pool: the macro to micro move on claims, giving each finding a locator so a drift on one passage marks one claim rather than the whole source.

## Diagram

```mermaid
flowchart LR
  A["use tracking: manual, empty used_in"] -->|next| A2["generated unused report"]
  B["exceptions: open ended"] -->|next| B2["retry date that warns"]
  C["conversion: untraced"] -->|next| C2["converter name and version"]
  D["staleness: stops at source"] -->|next| D2["flags reach plan items"]
  E["change detection: none"] -->|next| E2["passage drift diff"]
  F["integrity: file and quote"] -->|next| F2["Merkle tree, rejected"]
```
