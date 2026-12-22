# TRIZ resources: Gate engine (bin/pfct_check.py)

**Provenance:** reconstructed 2026-12-22

This file applies the lens now, to a candidate pool recorded earlier in the lane; the original lens run was not logged, so the order in which ideas were found is not known.

## Method

Resource analysis lists what already exists and goes unused: data collected and ignored, work already done by another part, by-products and history. A candidate built from these is cheap because nothing new has to be produced. The test for each resource is whether it is already paid for, either computed by git or gathered by the engine during a run.

## Process

I read `core.py` for git helpers, hashing and caches, `verify.py` for the tree stamp, `git.py` for commit resolution, and `.ci` gate declarations in `ci.toml` for their `touches` globs. I sorted what I found by kind and asked what each could replace.

## Analysis

**Content hashes.** Git already stores a blob hash for every tracked file, and `git ls-files -s` lists them without reading contents. The engine uses git for status, diff and `cat-file` checks, and hashes the dirty tree in `dirty_fingerprint`, but never uses blob hashes to skip parsing.

**Stat data.** `_tree_stamp` walks the whole tree twice around every `recheck` batch, collecting size and modification time, then discards both snapshots. `_cache_key` collects the same triple for each file read.

**Declared inputs.** `ci.toml` already lists `touches` globs for each of its four gates. The same idea per engine gate would say which edits can change which verdict.

**History.** `findings.yaml` entries carry a `history` list, and RUN-LOG.md keeps a run header. Neither feeds any decision about what to run.

**In-process caches.** Parsed YAML is kept only until the process exits.

The valuable combination is the first and third: blob hashes of a gate's declared inputs form a key, and an unchanged key means the earlier verdict still applies. Untracked and modified files need their own hash, which `dirty_fingerprint` already computes for files outside the docs roots.

## Options considered

Options were a cache keyed by modification time (free, but a checkout rewrites times and a restored backup can keep them), by blob hash (stable across clones, needs git), and by a hash the engine computes itself (works without git, reads every byte, which removes little of the cost).

## Considerations

A cache is a new way to report a false green: one glob too narrow and an edit is never seen. The key must include a hash of the gate sources, or upgrading the engine keeps old verdicts. I have no measurement showing parsing dominates run time; it may be interpreter start or `rg`-like walking.

## Outcomes

| Candidate | Verdict |
|---|---|
| Gate result cache keyed by git blob hashes so unchanged artifacts are not re-parsed | kept |

The lens led straight to the blob hash cache, the one candidate whose raw material git has already produced. It was kept with cold against warm timing as its first test, which also checks the unmeasured premise that parsing is the cost.

## Discussion

The tree stamp showed that the engine already pays for a full walk in `recheck`. The lens is weak on whether reuse is worth its risk; inversion covers that.

**Not in the pool:** use the `history` lists in `findings.yaml` to flag findings that flip between fixed and regressed, a signal already on disk.

## Diagram

```mermaid
mindmap
  root((unused resource))
    computed by git
      blob hashes
      changed path list
    collected then dropped
      tree stat stamps
      parsed YAML cache
    written but unread
      finding history
      run log header
    declared elsewhere
      ci touches globs
```
