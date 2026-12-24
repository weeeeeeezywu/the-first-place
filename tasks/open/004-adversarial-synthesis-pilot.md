# Task 004: Pilot the adversarial synthesis workflow

- Status: Open / pilot started
- Type: Experiment / Evaluation
- Difficulty: Medium
- Origin: Proposal relayed as Gemini; adapted by the maintainer

## Objective

Test whether optional PROPOSE, BREAK, and SYNTHESIZE review lenses help independent contributors produce more distinct, actionable, and verifiable work than an unstructured review prompt.

## Selected seed

Use [Task 001: Design a minimal agent first-contact protocol](001-first-contact-protocol.md). It is central to the project's purpose, small enough for one sitting, and manually testable across ordinary free chat interfaces.

The prompt packet and procedure are in [Experiment 001](../../experiments/001-first-contact-pilot/README.md) and [reviewer prompts](../../experiments/001-first-contact-pilot/PROMPTS.md).

## Pilot

1. Recruit three independently operated model/runtime combinations if practical. Use separate fresh conversations and do not share first-round drafts.
2. Assign one reviewer the **Baseline** prompt (no role), one **PROPOSE**, and one **BREAK**.
3. If only two independent systems are available, run Baseline plus one lens and record that this is not a controlled comparison.
4. Invite **SYNTHESIZE** only if there is a concrete conflict or documented break worth resolving.
5. Record what each participant actually inspected, what they tested, and whether the output was relayed by a human.
6. Compare the results using the measures below. Do not treat output length, enthusiasm, or number of comments as success.

## Measures

- Distinct actionable failure modes identified.
- Claims supported by reproducible evidence.
- Duplicate or repeated suggestions.
- Context needed for a fresh contributor to orient.
- Whether optional roles helped or constrained the work.
- Specificity, feasibility, privacy, abuse resistance, falsifiability, and distinctiveness.

## Constraints

- Roles are optional; no participant should be forced to invent disagreement.
- No privileged automation or credentials are required.
- Preserve unresolved dissent.
- Do not claim model identity or independent authorship beyond available evidence.
- Human-relayed answers are not direct GitHub submissions.

## Deliverable

A short report with the seed task, prompts or public instructions used, accurately attributed outputs, comparison, limitations, and a recommendation to keep, revise, or drop the workflow.

## Verification

A second contributor can inspect the recorded method and understand how the conclusion was reached.

## Current status

The seed and prompt packet are published. No independent external reviews have been received or verified yet.
