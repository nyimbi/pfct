# Domain depth: users, UI/UX, innovation, and reporting

**Question:** how deep should per-domain analysis go beyond defect-finding: full-file analysis, UI/UX quality, user/job/pain research, systematic innovation, and reporting systems?

**Queries run (2026-12-10):** "TRIZ theory inventive problem solving software innovation contradictions framework"; "jobs to be done JTBD user research pain points Kano model innovation framework"; "WCAG 2.2 Nielsen usability heuristics internationalization UX audit checklist"; "dashboard reporting system design best practices scheduled distribution composition".

## Findings

**Innovation needs a method that starts from a formulated contradiction.** TRIZ (Altshuller's Theory of Inventive Problem Solving) treats design problems as contradictions to be resolved, not trade-offs to be balanced: state parameter A improving while parameter B worsens, apply one of 40 inventive principles (or the contradiction matrix), and aim at the Ideal Final Result. PFCT's innovation analysis requires exactly that form, grounded in a named pain from `00-users.yaml`, with Kano classification (basic / performance / excitement) so an attraction feature is never sold as table stakes, and ERRC (eliminate/reduce/raise/create) stated for market moves.

**Jobs are progress statements; pains need evidence.** JTBD practice (outcome-driven, reportable as "when X, I want Y, so I can Z") pairs naturally with Kano for prioritization. `USERS.md` adapts this to repository evidence only: segments from the authorization model and production distributions, jobs tied to real entry points, pains capped by evidence strength. Invented personas are the failure mode the evidence field exists to block.

**UX audit is heuristic evaluation plus WCAG 2.2 AA, with severity.** Current practice (Nielsen's 10 heuristics evaluated by multiple evaluators with severity ratings; WCAG 2.2 AA adding nine criteria over 2.1, now ISO/IEC 40500:2025) maps directly onto PFCT's per-domain UI/UX table: task flow per job, state matrix, contrast/focus/target-size/motion/semantics, plus internationalization (externalized strings, locales, RTL, formats) and CSS token consistency as first-class rows. Lane 19 remains the platform rendered census; domain lanes apply the same lens per segment and job.

**Reporting is a system, not a page.** Reporting-system design treats composition (what is shown, to whom, in what hierarchy), editing (filters, parameters, preview, versioning), scheduling (cron/queue triggers, timezones, failure handling), and distribution (delivery channel, access control, audit) as separate concerns with separate failure modes. PFCT assesses both senses: target-platform reporting surfaces inside each domain's UI/UX analysis, and the run's own report under the RUNBOOK Report quality bar (verdict-led composition, read-back editing, recorded scheduling, single-entry distribution) with Phase 7 gates.

**Full-file coverage is a completeness property, not a sampling preference.** The file-by-file disposition table (`files_in_scope:` reconciled against table rows by the gate) makes "every source file read and analyzed" mechanically checkable. Dispositions (correct / optimize / improve / enhance / no change) force a per-file engineering judgement instead of a domain-level wave at the hardest files.

## Sources

All sources archived per `RESEARCH.md` section 4 under `docs/research/sources/` (raw bytes, converted markdown, located extract, sha256 in `sources.yaml`); fetched 2026-12-10. Claims ledger: `docs/research/findings.yaml`.

| Source | URL | Kind | Credibility | Archive (extract) | Supports |
|---|---|---|---|---|---|
| TRIZ Framework (Umbrex summary of Altshuller) | umbrex.com/resources/frameworks/problem-solving-frameworks/triz/ | press | 0.55 | `sources/src-triz-umbrex.md` | contradictions, 40 principles, Ideal Final Result (the Springer chapter was abstract-only at fetch and is not cited) |
| Jobs to Be Done in UX Research (User Interviews field guide) | userinterviews.com/ux-research-field-guide-chapter/jobs-to-be-done-jtbd-framework | review | 0.65 | `sources/src-jtbd.md` | outcome-driven job statements, JTBD research method |
| WCAG 2.2 Recommendation | w3.org/TR/WCAG22/ | regulator | 0.90 | `sources/src-wcag22.md` | testable AA success criteria (ISO/IEC 40500:2025) |
| 10 Usability Heuristics (Nielsen Norman Group) | nngroup.com/articles/ten-usability-heuristics/ | review | 0.70 | `sources/src-nng-heuristics.md` | evaluative heuristic vocabulary for expert review |
| UX Audit Checklist 2026 (Nielsen + WCAG 2.2 + severity) | elgrith.com/blog/ux-audit-checklist-2026 | press | 0.55 | `sources/src-ux-audit.md` | audit protocol shape: heuristics with severity, WCAG criteria |
| System Design: Reporting and BI System | algoroq.io/system-design/design-reporting-system | press | 0.45 | `sources/src-reporting-system.md` | scheduler, delivery channels, composition as separate subsystems |

## Limitations

Practitioner sources dominate the UX/reporting rows, now backed by the W3C and NNGroup primaries archived alongside them. TRIZ principle selection remains judgement recorded in the lane, not a mechanically verifiable step; the gate checks that a framework was named and a pain cited, not that the resolution is optimal. The DataCamp dashboard tutorial cited in an earlier draft was bot-blocked (403) at fetch and was dropped rather than cited unarchived.
