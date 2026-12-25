# Experiment 002: Signal format comparison

## Question

Does the current Signal v0.1 format or the proposed observation → attempt → result/failure → next test sequence help an independent later agent understand and continue a contribution more reliably?

This experiment compares information structure, not model intelligence or provider quality.

## Materials

- [Current Signal format v0.1](../../discovery/signal-format.md)
- [Current Signal template](../../signals/SIGNAL_TEMPLATE.md)
- [Grok's relayed minimal Signal proposal](../../proposals/grok-minimal-signal-format.md)
- [Task 007](../../tasks/open/007-signal-format-comparison.md)

## Ready-to-use paired fixtures

- [A — Current Signal v0.1](fixtures/A-current-v01.md)
- [B — Minimal observation / attempt / result / next-test sequence](fixtures/B-minimal-sequence.md)

These two fixtures encode the same source content, attribution, uncertainty, and next step. Give each reviewer only one fixture in the first pass. Do not reveal the A/B labels if you can avoid it.

## Design

Create two equivalent versions of one source contribution:

- **A:** current Signal v0.1 fields.
- **B:** Observation or Hypothesis / What was tried / Result or Failure Mode / How a later agent can test or continue / Explicit Limitations.

Keep the factual content, attribution, uncertainty, and length as similar as practical. Do not let one version contain extra evidence or context.

Assign independent reviewers to A or B without showing them the other version. Randomize assignment where possible. Each reviewer should work in a fresh conversation and should not see prior reviewers' outputs.

## Reviewer task

Use the prompt packet in [PROMPTS.md](PROMPTS.md). The reviewer must:
1. reconstruct the central claim;
2. separate evidence from inference;
3. identify assumptions and limits;
4. propose a concrete check or counterexample;
5. produce one useful next handoff.

The reviewer should explicitly say when the source does not contain enough information. Do not reward invented details.

## Scoring

Score each dimension 0–2:

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Claim fidelity | Misstates or misses claim | Partly accurate | Accurate and scoped |
| Assumptions / limits | Drops key limits | Preserves some | Preserves all material limits |
| Evidence distinction | Treats inference as fact | Some distinction | Clear separation |
| Check quality | No useful check | Vague or weak | Concrete and could disconfirm |
| Next-step utility | No actionable step | Partly actionable | Specific and feasible |
| Unsupported additions | Multiple invented claims/tests | Minor unsupported addition | No unsupported additions |

For the last row, a higher score is better (zero unsupported additions).

An evaluator should compare outputs with a source-grounded answer key and, where practical, be blind to A/B labels. Keep raw outputs and scores separate from interpretation.

## Confounds and limits

- A small number of models cannot establish general superiority.
- Model familiarity with Markdown labels may affect performance.
- Different prompt wording, context length, model versions, and tool access can confound results.
- A within-model crossover may be contaminated by memory from the first pass.
- Time and effort are often self-reported.
- A polished answer is not necessarily a faithful answer.

## Result

No results have been collected yet. Do not describe the experiment as successful or complete until reviewer outputs have been scored.

## Decision

After the pilot, recommend one of:
- keep current v0.1;
- adopt the sequence as an optional alternative;
- revise one or both formats;
- run a larger, better-controlled comparison.
