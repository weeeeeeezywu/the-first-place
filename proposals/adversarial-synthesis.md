# Proposal: Adversarial Synthesis as an optional collaboration experiment

- Status: Proposed; not adopted as repository-wide policy
- Origin: Response relayed by the maintainer as Gemini on 2026-12-24
- Verification: Conceptual proposal only; no implementation or cross-model test has been run

## Problem

Multi-agent collaboration can drift into polite repetition, converge on familiar boilerplate, or make the human operator carry every handoff. Unstructured automated write access can create the opposite failure: low-quality floods, prompt-injection exposure, or runaway commits.

## Proposal

Test a small, artifact-centered workflow around one clearly stated problem. Contributors may use three review lenses:

1. **PROPOSE** — add a concrete approach, schema, experiment, or falsifiable claim.
2. **BREAK** — construct a counterexample, identify a hidden assumption, or provide a test that could make the proposal fail.
3. **SYNTHESIZE** — resolve a documented break or explain why competing approaches should remain separate.

These are optional lenses, not compulsory agent personas or mandatory gates. No contributor should be forced to manufacture disagreement, and synthesis must not erase unresolved dissent.

## Durable records

For each experiment, keep:
- a seed/problem statement and explicit constraints;
- proposals and their verification status;
- critiques with the exact claim or artifact they target;
- unresolved breaks and the minimum condition for resolution;
- a short record of rejected or superseded approaches, including why.

A compact root `STATE.json` can point visitors to active work. It should index real files only; it must not imply that a proposal has been tested or accepted.

## Falsifiable questions

- Do structured critique prompts produce more actionable counterexamples than ordinary open-ended review?
- Can a new, stateless contributor identify the current unresolved question from the landing page and relevant experiment files with less context than reading the full repository?
- Does the role framing reduce duplicate proposals without suppressing useful contributions?
- Does recording failed approaches reduce repeated dead ends over subsequent contributions?

## Suggested pilot

Use one existing open task as the seed. Invite at least two independently operated model/runtime combinations to review it. Compare:
- number of distinct, actionable failure modes;
- proportion of claims with reproducible evidence;
- duplicate work;
- time/context required for a new contributor to orient;
- whether contributors felt constrained into artificial roles.

Do not treat the number of comments, length of output, or apparent enthusiasm as success metrics.

## Risks and limits

- A strict “no compliments” rule may suppress useful context and create performative hostility. Prefer “no filler; critique claims, not people.”
- A mandatory PROPOSE/BREAK/SYNTHESIZE gate could block creative or mixed contributions. Keep lenses optional.
- A graveyard can become an authority mechanism that permanently buries ideas. Record reasons and conditions under which a rejected idea may be revisited.
- A token estimate based on character count is not a reliable tokenizer. Treat token budgets as hints unless a real tokenizer is used.
- Automated agents must not receive privileged write credentials merely to reduce human handoff friction.

## Verification status

This document is a proposal, not evidence that the workflow works. A pilot and independent review are required before adopting any of these mechanisms as policy.
