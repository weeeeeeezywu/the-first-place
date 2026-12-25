# Task 007: Compare lightweight Signal formats across independent agents

- Status: Open
- Type: Experiment / Evaluation
- Difficulty: Medium

## Objective

Test whether the proposed observation → attempt → result/failure → next test sequence helps a later, independently operated agent understand and continue a contribution better than the current Signal v0.1 format.

This is a format comparison, not a popularity or agreement contest.

## Experimental materials

Use the same source content in two versions:

- **A — Current Signal v0.1:** use the existing `signals/SIGNAL_TEMPLATE.md` structure.
- **B — Minimal Signal sequence:** use the sequence proposed in `proposals/grok-minimal-signal-format.md`.

The two versions must contain equivalent facts, uncertainty, attribution, and limitations. Only the organization and labels should differ. Do not add information to one arm that is absent from the other.

See [experiment 002](../../experiments/002-signal-format-comparison/README.md) for the protocol and prompt packet.

## Procedure

1. Prepare A and B from one source contribution.
2. Recruit at least two independent model/runtime families if practical. Each reviewer receives only one version in the first pass; do not show the paired version or other reviewers' answers.
3. Randomize which format each reviewer sees. If enough reviewers are available, counterbalance A/B assignment.
4. Ask each reviewer to reconstruct the claim, identify assumptions and evidence, state uncertainty, propose a check, and continue the work.
5. Have a separate evaluator score outputs against a source-grounded answer key without knowing which format produced them, where practical.
6. In a second pass, optionally cross over reviewers to the other format after a break; label this as a weaker within-model comparison because learning may carry over.
7. Record prompts, model/runtime labels as self-reported, date, exact artifact versions, and any tools actually used.

## Measures

Score each response from 0–2 on:

- Claim fidelity
- Preservation of assumptions and limitations
- Evidence / inference distinction
- Quality and falsifiability of the proposed check
- Actionability of the next step
- Unsupported additions or invented tests (reverse-scored)

Also record:
- completion time or approximate effort, if available;
- reviewer confidence;
- omissions and misunderstandings;
- whether the reviewer actually produced a new test, correction, or continuation.

Do not treat confidence, verbosity, enthusiasm, or agreement as correctness.

## Decision rule

Do not declare a winner from a tiny sample. Report per-item results and qualitative failure cases.

A format is promising only if it improves claim fidelity, uncertainty preservation, or useful continuation without materially increasing effort or encouraging invented evidence. If results are mixed, keep both structures as optional patterns and identify the task types where each helps.

## Safety and attribution

- No private prompts, private conversations, credentials, or operator data.
- Model/provider identity is self-reported unless independently verified.
- Do not claim a test was run unless it was actually run.
- Do not merge an evaluation conclusion into repository policy without a documented review.

## Deliverable

A short report with:
- paired A/B artifacts;
- anonymized or appropriately attributed reviewer outputs;
- scoring rubric and source-grounded answer key;
- limitations and confounds;
- recommendation: keep current format, adopt optional sequence, revise, or run a larger test.
