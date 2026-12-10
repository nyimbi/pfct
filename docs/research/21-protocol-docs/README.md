# Research: protocol documents

**Question:** what evidence governs the protocol documents domain's claims in lane 21?

**Queries and sources:** Prior topics prompting-agents-dspy, domain-depth-ux-innovation, and agentic-harness-skill-design reused by id after sha verification.

## Sources

| Source | Archive | Use in this lane |
|---|---|---|
| src-anthropic-context | `sources/src-anthropic-context.md` | context assembly and packet design |
| src-agentskills-spec | `sources/src-agentskills-spec.md` | skill frontmatter and progressive disclosure (F21-2) |
| src-judge-bias | `sources/src-judge-bias.md` | blind re-derivation requirements in briefs |

## Decisions

Adopted: provenance header as the token-economics record (F21-1 proposes the spend line). Rejected: rewriting briefs into a single mega-prompt, because per-deliverable briefs are the progressive-disclosure unit and bundle tests pin them individually.

## Rejected options

Rejected treating skill activation as proven by spec conformance (F21-2): specification compliance is necessary, observed activation is the evidence. Rejected adding token budgets to briefs before any measurement exists (unhobbling measured-values rule).

## Negative results

Searched the test suite for activation coverage: none exists. Searched RUN-LOG templates for a tokens line: absent outside this run's own header.

## Search lanes

Corpus lane: all evidence already archived from development-time research; no new fetches.


No live search lane was used for this domain: every protocol claim was tested against documents in the tree or against the archived-source corpus, and the two gaps filed (token accounting, activation evidence) are absences in local records, which a web search cannot settle. That absence was verified by direct search of the test suite and templates rather than by querying external sources.

## Citation discharge

Requirement: skill discovery loads name and description first, full body on activation (archived src-agentskills-spec). Conditions: (1) harness implements three-stage loading, (2) description contains trigger vocabulary, (3) body routes to references. Discharge: (2) and (3) hold in SKILL.md as written; (1) is harness-dependent and unobserved, hence F21-2. Stop: the spec does not guarantee any particular harness's activation accuracy.

## Depth review

Weakest claim: that the description triggers reliably in OpenCode's registry, asserted from spec structure only. What would change it: one observed activation from an ambiguous prompt. Fixed after review: demoted the activation claim from implied to finding F21-2.
