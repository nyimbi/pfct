# Business model patterns: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

This lens keeps the product and changes how value is created and captured, going through recurring patterns such as subscription, platform, data as a by-product and free distribution. A pattern counts only with a job and a buyer behind it.

## Process

I read the segments in `00-users.yaml`, `pyproject.toml`, `ci.toml`, SOTA requirement 15 and the README opening. I tried the four patterns the pool records and two more, asking who gains, who pays and what it breaks. No market research was opened for this file.

## Analysis

The parties are the kit maintainer, the operator, the running agent and the target team. None of them pays in any file I read, so value here is adoption and trust, and capture is not the aim.

**Free distribution with a pin.** Value flows from maintainer to target team as a versioned package. `pyproject.toml` already builds `pfct-gates` 0.2.0; the missing piece is the target recording which version and which sources judged it, so two runs can be compared.

**Software as a service.** A hosted gate service would offer dashboards. It takes repository content off the machine and breaks offline verification.

**Platform with third-party plugins.** Value would come from others' gates. A plugin is code executed with the operator's rights, which reopens what F20-1 closed.

**Data as a by-product.** Usage telemetry would tell the maintainer which gates fire. It needs a network and sends facts about private repositories.

**Outcome pricing** pairs with autopilot, but no buyer of verdicts is documented.

**Razor and blade** (free engine, paid protocol or review) has no source behind it either.

## Options considered

Beyond the four rows I weighed outcome pricing and razor and blade, both dropped for lack of a buyer. Opt-in local statistics, written to a file the operator may share, would give the by-product data without a network and could be revisited.

## Considerations

The absence of a payer in the files does not prove there is none. A version string is weak identity for locally patched copies, so the pin needs the source hash from the run header row to mean much. Any pattern that needs a network conflicts with requirement 15 from the start.

## Outcomes

| Candidate | Verdict |
|---|---|
| Package the engine as an installable `pfct-check` so target repos pin a version | kept |
| Hosted gate service with dashboards | rejected because verification must work offline (requirement 15) and no source shows demand |
| Third-party gate plugins from a marketplace | rejected because running third-party gate code reopens the F20-1 code-execution hole |
| Anonymous gate usage telemetry | rejected because no network is required to verify a run (requirement 15) |

One pattern survived: distribute the kernel free and pinnable. The other three each violate a property the engine sells, namely offline verification, deterministic trusted code and no data leaving the machine.

## Discussion

The lens mostly ruled things out, which is useful: it wrote down why the obvious platform moves are unsafe for a verifier. It contributed little on user pain.

**Not in the pool:** let a target commit a gate baseline file naming engine version and rule set, so upgrades are reviewed as diffs.

## Diagram

```mermaid
flowchart LR
  M["kit maintainer"] -->|"value: pinned pfct-check package"| T["target team"]
  T -->|"value: defects filed back"| M
  M -.->|"hosted service, rejected"| T
  P["plugin author"] -.->|"value outweighed by code execution"| T
```
