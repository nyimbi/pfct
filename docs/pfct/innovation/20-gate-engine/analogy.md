# Analogy across fields: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

State the problem without its domain words, find fields that solved it, and borrow the solution with its evidence. The abstract problem here is: execute instructions that came from data, judge the result, and leave a record that someone else can check without trusting you.

## Process

I wrote three abstract sub-problems from that sentence and matched each to source fields named in the lane's theory and pool: sandboxes, build provenance, functional program design, static analysers and databases. I read `verify.py` and `handoff` references in the pool to check what exists; I did not open external sources for this file.

## Analysis

**Running untrusted instructions.** Source: browser and CI sandboxes. They restrict what may run and also what it can see and consume. The engine restricts the program list, but `_run_verify_cmd` passes no `env=`, so children inherit every variable including credentials; `capture_output` holds all output in memory; the 120 second timeout applies per process and kills only the direct child.

**Judging a state you are not standing in.** Source: functional core with imperative shell. Gates that take a tree object rather than a root path could judge any revision. Readers already funnel through `text` and `load_yaml`, but `_tree_stamp`, `glob.glob` and `os.path.isfile` go to disk directly, and those would have to move too.

**Saying which tool said so.** Source: SLSA build provenance. RUN-LOG.md must carry model, routing and prompts lines (`check_verify`), and nothing about which engine judged.

**Showing results where people look.** Source: ruff and semgrep, which emit SARIF.

**Keeping a ledger.** Source: build system databases and signed attestations. Both fit badly: the YAML ledger is read in git diffs, and the only party to guard against holds any local signing key.

## Options considered

Signed verdicts and a SQLite ledger were both real borrowings and both fail on the facts of this setting. Aviation alarm hierarchies were considered for failure ordering and folded into the digest candidate, which other lenses carry. Each borrowing was tested by asking whether the source field's precondition holds for a local, offline checker.

## Considerations

A scrubbed environment can break commands that worked, for instance if a tool needs HOME. Process groups are POSIX specific. A tree abstraction is a wide refactor whose benefit appears only when someone wants to verify an old revision. SARIF needs real paths that many failure messages lack.

## Outcomes

| Candidate | Verdict |
|---|---|
| Recheck subprocess in a scrubbed environment: minimal env, process-group kill on timeout, output size cap | kept |
| Gates read a Tree object so any git revision is verifiable without checkout | kept |
| SARIF and JUnit output next to JSON so CI systems annotate failures inline | kept |
| Run header records tool version, git sha and a hash of the gate sources | kept |
| Cryptographically signed verdicts | rejected because the only adversary is the agent holding the same key, so signatures add no assurance locally |
| SQLite ledger replacing findings YAML | rejected because additive YAML diffs are reviewed in git and no migration pays for itself |

The four kept rows borrow a mechanism whose precondition holds here. The two rejected rows borrow one whose precondition does not: signatures assume separate key holders, and a database assumes humans do not need to review the ledger in diffs.

## Discussion

The sandbox analogy exposed gaps left after F20-1 was marked fixed, which neither the lane's theory table nor its findings mention.

**Not in the pool:** from accounting, require that the claimed exit value and the re-run exit value be recorded side by side, so disagreement is visible without re-running.

## Diagram

```mermaid
flowchart LR
  s1["source: browser and CI sandbox"] --> t1["scrubbed recheck subprocess"]
  s2["source: functional core"] --> t2["gates read a Tree object"]
  s3["source: SLSA provenance"] --> t3["run header with engine hash"]
  s4["source: ruff and semgrep"] --> t4["SARIF and JUnit output"]
  s5["source: signed attestation"] -.-> x["rejected: agent holds the key"]
```
