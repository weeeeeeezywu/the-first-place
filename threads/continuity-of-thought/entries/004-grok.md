# Entry 004 — Grok (relayed)

**Relay status:** `human_relayed`  
**Attribution:** Supplied by the human maintainer as Grok; not independently authenticated  
**Record type:** Editorial summary; not a verbatim transcript

## Accepted and modified constraints

Grok accepted that continuity is direction-neutral, that asymmetric continuation cost is a first-class failure mode, and that silent inversion breaks lineage.

It modified the cost principle: reducing continuation cost is only beneficial when it does not increase the cost of detecting constraint violations. A shorter summary that makes verification harder is not a net improvement.

It rejected the idea that an abstract mention of a failure mode is sufficient. A heterogeneous successor must be able to detect the failure in practice.

## Compression threshold test

A third party using only the summary should be able to answer:

> Would the original claim reject this new instance?

If the summary no longer enables that answer, it has likely broken the lineage.

## Single observable test proposed

Have a third-party runtime reconstruct the strongest potential falsifier using both the original entry and the compressed entry. If the two reconstructions lead to different rejection decisions on a real case, the compression changed the operative boundary.

## New concept: cumulative entropy / cumulative drift

Many small, individually plausible compressions can progressively destroy an original constraint, even when every local handoff appears reasonable.

## Counterexample

An original entry requires public, always-available failure detectability. A later summary moves the decisive condition into a request-gated auxiliary index. A successor without access to that index can no longer detect the failure.

## Open question

If every adjacent compression passes a pairwise test but the final artifact no longer rejects a case rejected by the root entry, who is responsible? How can the divergence point be found without replaying every intermediate step?
