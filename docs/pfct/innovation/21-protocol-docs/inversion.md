# Inversion and pre-mortem: Protocol documents (root *.md + skill)

**Provenance:** reconstructed 2026-12-22

This applies the inversion framework now to a pool recorded earlier; the original order of discovery is not known.

## Method

Inversion asks what would guarantee failure, then designs the counter. A pre-mortem imagines the product failed a year from now and writes why. For this lane the failure is an operator trusting a verdict that the documents did not earn, or an agent doing what the documents did not mean.

## Process

I read pains P-1 and P-4 in `00-users.yaml`, the findings F-KIT-01, F-KIT-15, F-KIT-25, F-KIT-28 and F-KIT-31 as cited, the Untrusted content section of `AGENTS.md`, and the phase gate code that stops later phases under frontier-only mode. I wrote five ways the bundle fails and reversed each.

## Analysis

Failure: the bundle contradicts its own gates. Cause: numbers restated in prose. Counter: a contradiction linter. This has happened, eight times in one finding.

Failure: a rule nobody can justify and nobody dares remove. Cause: prohibitions without a source. Counter: every MUST cites a finding, source or document id. F-KIT-28 records that stale guards cost effort with no gain.

Failure: a planted instruction steers the run. Cause: the authority rule is stated and untested. Counter: the canary fixture.

Failure: the same model approves its own mistake. Cause: one model family writes and judges. Counter: the judge diversity rule, with disagreement recorded.

Failure: a mostly green report read as success. Cause: advisory gates and partial phases are easy to overlook. `phases.py` adds an advisory when frontier-only stops after a failed phase, which a reader may skim. Counter: the final verdict sentence names what did not run.

The pre-mortem a year on reads: "operators stopped trusting the exit code". Four of the five counters defend that sentence, and the canary defends against a worse one.

## Options considered

Weighed: making every advisory a failure (turns local single-family runs red forever and hides real failures in noise); banning prohibitions without ids by deleting them, rather than tagging; a human sign-off per run, which breaks J-2's no-input rule. The five kept counters are checks that report rather than stop, except the linter and tag check.

## Considerations

Authors can attach a plausible but irrelevant id. Local-only operators will see constant family advisories. The canary reads artifacts and not behaviour. A long verdict sentence may be skimmed, the very failure it targets. The verdict sentence changes wording only and not exit status, so automation reading the exit code gains nothing from it.

## Outcomes

| Candidate | Verdict |
|---|---|
| Contradiction linter: flags two documents that state different rules for one gate or path | kept |
| Every MUST sentence names the finding or policy that justifies it | kept |
| Injection canary fixture: a target repo with planted instructions, run to confirm kit authority holds | kept |
| Judge diversity rule: judgement briefs require a second reviewer from a different model family, disagreement recorded | kept |
| Verdict sentence lists the advisory gates that did not run to completion | kept |

All five counters are kept and none rejected, because each reverses a failure that either happened here or has a named source (OWASP for injection, judge-bias research for self-review). The strongest evidence is for the linter. None of the five depends on a new model capability.

## Discussion

Inversion produced the trust items that no capability-first lens reached. It is blind to missed opportunities, only to harms. Next, run a pre-mortem from the target team (J-3) receiving a bad plan.

Not in the pool: a counter for silent document staleness, where a section no gate reads keeps being followed; list unread sections.

## Diagram

```mermaid
flowchart LR
  f1["failure: prose contradicts gate"] --> u1["cause: restated numbers"] --> k1["Contradiction linter"]
  f2["failure: unremovable rule"] --> u2["cause: no basis"] --> k2["MUST cites basis"]
  f3["failure: planted order obeyed"] --> u3["cause: untested rule"] --> k3["Injection canary"]
  f4["failure: self approval"] --> u4["cause: one family"] --> k4["Judge diversity"]
  f5["failure: green looking report"] --> u5["cause: advisories skimmed"] --> k5["Verdict names unrun gates"]
```
