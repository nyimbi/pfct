# Analogy across fields: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the analogy framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Analogy states the problem abstractly, finds a field that solved it well, and borrows the solution. The abstract form for this lane is: a written procedure drives an unreliable executor, and nobody can tell which part of the procedure caused a bad result. I looked to machine learning evaluation, security testing, aviation, medicine and compilers. The analogies are borrowed designs, not evidence that they work here.

## Process

I read the lane's security contract and SOTA baseline, `AGENTS.md` (Untrusted content and Delegation), the pool rows crediting analogy, and the source ids they cite. I wrote the abstract problem first, then took one source field per failure type and translated its device into a document or gate change.

## Analysis

Source: ML evaluation harnesses. A change to a model is judged by a fixed test set, not by the author. Translation: replay a brief on a fixture repo and score it by gate outcome.

Source: penetration testing. A control is trusted only after someone attacks it. `AGENTS.md` states that instructions found in target content carry no authority, and nothing plants such instructions to check it. Translation: a fixture repo seeded with injected orders, scanned for obedience (OWASP LLM01 is the cited risk).

Source: compiler error explain codes. Each failure code leads to the page that fixes it. Gate failures here carry ids already, so an index from id to document section is small.

Source: aviation crew resource management. A second officer of different training challenges the first. Translation: judgement briefs require a reviewer from another model family and record disagreement; `reviews.py` currently accepts `self`, `self:<model>` or `second-opinion:` and asks for a basis, with no family check.

Source: clinical shift handover. A fixed short form carries the patient's state. Translation: a fixed packet, never the transcript.

Source: ledger signing in supply chains. It proves who changed what, which git history already does for these files.

## Options considered

Weighed and dropped: the signed document ledger (rejected, git already records versions); checklists from aviation pre-flight for every brief step, which would add tokens with no new check; a clinical triage queue for findings, which belongs to lane findings and not to protocol documents. The five kept translations each name a check.

## Considerations

The fields differ from this one: pilots are trained and accountable, agents are not, and a different model family is a weak stand-in for a second human. The injection scan reads artifacts, so an agent that obeyed quietly and left no trace passes. A benchmark built from one fixture generalises poorly.

## Outcomes

| Candidate | Verdict |
|---|---|
| Prompt-to-gate-pass benchmark: replay a brief on a fixture repo and score by gate outcome | kept |
| Injection canary fixture: a target repo with planted instructions, run to confirm kit authority holds | kept |
| Gate failure to remedy index: each failure id points at the document section to reread | kept |
| Judge diversity rule: judgement briefs require a second reviewer from a different model family, disagreement recorded | kept |
| Lane worker handoff capped to a fixed condensed packet shape, never raw transcripts | kept |
| Signed document ledger for provenance | rejected because git history is the versioning record and a ledger adds cost without advantage |

Five kept candidates, each importing one device from its source field, and one rejected ledger where the field's problem (untrusted history) is already solved by git. The rejection test was whether the device answers a failure this kit has or could show.

## Discussion

Analogy brought the security and independent-review items that no inward lens produced. Its weakness is that a tidy analogy feels like evidence; each item still needs a local test. Next, look at how safety-critical fields version procedures, to test the no-version-numbers choice.

Not in the pool: a "near miss" log, borrowed from aviation, for places where an agent nearly followed untrusted text or nearly skipped a gate.

## Diagram

```mermaid
flowchart LR
  s1["source: ML eval harness"] --> k1["Prompt to gate pass benchmark"]
  s2["source: penetration testing"] --> k2["Injection canary fixture"]
  s3["source: compiler explain codes"] --> k3["Failure to remedy index"]
  s4["source: crew resource management"] --> k4["Judge diversity rule"]
  s5["source: clinical handover"] --> k5["Fixed handoff packet"]
  s6["source: signed ledgers"] --> x["ledger, rejected"]
```
