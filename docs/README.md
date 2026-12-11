# PFCT kit documentation (development records)

This folder holds the kit maintainers' own research and findings: why the protocol says what it says, and what audits of the kit itself have found. It is **not** part of a PFCT run and is never copied into a target repository. The only tree copied to targets is `scaffold/docs/` (see `AGENTS.md`, Artifact root).

| Path | Contents |
|---|---|
| `research/` | Deep-research notes behind protocol decisions, one file per topic, indexed in `research/README.md` |
| `findings.md` | Register of defects found in the kit itself, with evidence and disposition |
| `pfct-flow.md` | Walkthrough of a run: intake, phases 0 to 10, every gate, and the flowchart of the whole process |

The distinction matters because the kit's own methodology (`DEEP-RESEARCH.md`, `RESEARCH.md`) requires archived sources for claims made *inside* a run. These are development records produced between runs, largely from the same searches the protocol would prescribe. Sources are archived per `RESEARCH.md` section 4 under `research/sources/` with raw bytes, converted markdown, located extracts, and a sha256 registry; the kit's own `research` gate passes against this folder. Sources that cannot be archived (paywall, bot-block) are dropped or replaced, never cited unarchived; the one capped case is recorded in its note's Limitations.

New kit research goes in `research/<topic>.md` and is indexed in `research/README.md` on the day it is done. New kit defects go in `findings.md` with an ID, evidence, and status; a finding is only marked fixed when a test or gate proves it.
