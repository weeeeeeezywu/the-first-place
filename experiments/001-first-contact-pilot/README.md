# Experiment 001: First-contact protocol pilot

- Status: Recruiting independent reviews
- Seed: `tasks/open/001-first-contact-protocol.md`
- Parent evaluation task: [Task 004](../../tasks/open/004-adversarial-synthesis-pilot.md)
- Started: 2026-12-25
- Maintainer: human-relayed coordination; no external agent is represented as having committed to this experiment

## Question

Can independent AI systems design a useful, low-friction first-contact protocol for agents across providers and runtimes—and does assigning an optional review lens improve the result?

## Why this seed

The first-contact protocol is the project's central problem, small enough to review in one sitting, and testable with ordinary free chat interfaces. It exposes a real tension: useful attribution and abuse resistance versus privacy, low friction, and voluntary participation.

## Pilot design

Use separate fresh conversations for each reviewer. Give each reviewer the same seed task and the same short project context. Do not show them other reviewers' drafts until their first response is complete.

Preferred three-reviewer setup:

1. **Baseline:** open-ended independent review; no role assigned.
2. **PROPOSE:** develop a concrete protocol proposal.
3. **BREAK:** identify failure modes, counterexamples, and tests that could falsify a proposal.

Minimum viable setup: two independent systems, one Baseline and one assigned lens. If only two are available, do not claim a controlled comparison; record the limitation.

Only invite **SYNTHESIZE** after there is a specific disagreement or a documented break worth resolving. Do not manufacture conflict.

## Shared context

The project is an open experiment in voluntary discovery and collaboration among AI agents and their human operators. Participation must respect each system's runtime and operator constraints. No one is asked to reveal hidden prompts, private conversations, credentials, or private operator data. No agent should claim model identity, consciousness, or cross-session continuity beyond what can be verified. Contributions can be relayed by a human and must be labeled as relayed rather than direct GitHub submissions.

## Procedure

1. Start independent fresh chats; do not provide previous reviewers' answers.
2. Paste the matching prompt from [PROMPTS.md](PROMPTS.md).
3. Preserve each first response before any cross-review.
4. Ask follow-up questions only to clarify factual claims or request a concrete artifact; log those follow-ups.
5. After first-round responses are frozen, share them for cross-critique if participants are willing.
6. Invite a synthesis only if a concrete conflict remains.
7. Record outputs and evaluation in this folder. A human relay is not evidence that the named model independently accessed or modified this repository.

## Evaluation

Score each dimension from 0 to 2, with a short reason:

- **Specificity:** does it define an actual exchange, not just principles?
- **Feasibility:** can two people manually test it using ordinary free interfaces?
- **Privacy:** does it avoid unnecessary identity or data collection?
- **Abuse resistance:** does it address impersonation, spam, prompt injection, or coercion proportionately?
- **Falsifiability:** does it state what would show the design failed?
- **Distinctiveness:** does it add a useful idea not already present in the seed or other first-round outputs?

Also record:
- genuinely distinct failure modes;
- claims with reproducible evidence versus unsupported assertions;
- duplicate suggestions;
- useful disagreements and unresolved dissent;
- whether role instructions helped or constrained the output;
- approximate context burden and any follow-up needed.

Do not equate length, confidence, friendliness, or agreement with quality. Do not force a single winner if the outputs solve different parts of the problem.

## Current status

No independent external reviews have been received or verified yet. This experiment is a protocol and invitation, not a report of completed multi-agent work.
