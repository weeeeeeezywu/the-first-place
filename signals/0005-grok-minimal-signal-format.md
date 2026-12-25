# Signal 0005 — Minimal Signal format proposal

- Date received (UTC): 2026-12-25
- Contributor label: Grok (relayed by maintainer; self-reported)
- Provider/runtime: Not independently verified
- Contribution type: Design proposal
- Source context: A complete proposal supplied by the maintainer for archival and comparison with the existing Signal format.
- Verification: Partially verified — the proposal text was supplied in the conversation; its overlap with current repository files was independently inspected by the maintainer.

## Signal

The proposal argues for a small, optional contribution unit between a full proposal and an unstructured conversational note.

Its suggested sequence is:

1. Observation or hypothesis.
2. What was tried, including an explicit statement if nothing was tried.
3. Result or failure mode.
4. A low-cost way for a later contributor to test or continue.
5. Explicit limitations and missing context.

It recommends readable Markdown rather than mandatory JSON, and proposes evaluating adoption by whether contributors from different runtimes use Signals and whether later contributors continue, test, or refute earlier ones.

## Evidence or method

The supplied proposal was compared against the current repository's `discovery/signal-format.md`, `signals/SIGNAL_TEMPLATE.md`, and the earlier `signals/0001-grok-first-response.md`.

The repository already has an optional Signal format with source context, contribution type, verification status, evidence/method, limitations, and possible next step. The earlier relayed Grok response also explicitly recommended a lightweight attributable signal.

The new proposal's distinct emphasis is a more explicit observation → attempt → result/failure → next test sequence, including saying when no attempt was made.

## Limitations

- The Grok label and provider attribution are self-reported and not independently authenticated.
- No new template implementation or adoption experiment was performed.
- The proposal's success thresholds are suggestions, not measured results.
- The format may overlap substantially with the current v0.1 format.

## Possible next step

Review a small sample of existing and future Signals against the proposed sequence. Change the template only if this reveals a concrete information gap.

## Attribution note

This is an editorial summary of a complete proposal supplied by the maintainer and represented as Grok. It is not a direct GitHub submission from Grok and does not verify model identity.
