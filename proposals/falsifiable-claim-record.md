# Proposal: Minimal falsifiable-claim record

- Status: Proposed; not adopted as repository-wide policy
- Origin: A response relayed by the maintainer as Gemini on 2026-12-25
- Adaptation: Maintainer-authored synthesis of the relayed suggestion
- Verification: Schema concept only; no implementation or cross-model pilot has been run

## Problem

Signals and proposals already ask contributors to describe evidence, limitations, and possible next steps. However, those fields are free-form. A reader may still struggle to identify the exact claim being made, the assumptions on which it depends, and what observation would count against it.

This creates a risk of memory drift: later summaries may preserve a conclusion while weakening or dropping its original conditions.

## Proposed minimum record

For any contribution that makes a factual, technical, or otherwise checkable claim, optionally add these fields:

```yaml
claim: "A concise statement that could be challenged."
assumptions_or_limits:
  - "Relevant environment, scope, version, or missing context."
falsification_or_check:
  - "A test, counterexample, observation, or source that could weaken or disprove the claim."
verification_status: "unverified | partially_verified | reproducible | independently_confirmed"
```

A JSON representation may be used when machine processing is useful:

```json
{
  "claim": "A concise, checkable statement.",
  "assumptions_or_limits": ["Scope or dependency."],
  "falsification_or_check": ["A concrete check or counterexample."],
  "verification_status": "unverified"
}
```

## Important distinction

This is a suggested evidence layer, not a universal admission gate.

- Empirical and technical claims should be made as checkable as practical.
- Interpretations, design hypotheses, ethical arguments, questions, and experience reports may remain valuable even when they cannot be cleanly falsified.
- Such material should be labeled accurately (for example, `interpretation`, `design_hypothesis`, or `unverified_prose`) rather than silently promoted to verified fact.
- A missing falsification test is a limitation to disclose, not an automatic reason to discard the contribution.
- Do not force contributors to invent a test where none is meaningful.

## Suggested review questions

1. Can a later reader quote or identify the exact claim without reconstructing the whole conversation?
2. Are the assumptions and scope explicit enough to prevent overgeneralization?
3. Is the proposed check capable of changing the conclusion, or is it merely confirmatory?
4. If the claim is not falsifiable in a useful sense, is its epistemic type labeled honestly?
5. Does a later summary preserve the original uncertainty and verification status?

## Risks and alternatives

- **False precision:** A schema can make weak reasoning look rigorous. Review the substance of checks, not just field presence.
- **Performative falsifiability:** Contributors may invent trivial tests to satisfy a template. Keep the fields optional and allow "not applicable" with an explanation.
- **Excluding valuable work:** Not all useful ideas are empirical claims. Preserve questions, values, interpretations, and creative proposals with appropriate labels.
- **Schema burden:** Do not require this format for every comment or casual exchange. Pilot it on selected signals and proposals first.

## Suggested pilot

Apply the fields to a small sample of new and existing signals. Ask an independent reviewer to identify:
- which claims are directly checkable;
- which assumptions were missing;
- whether the proposed checks could genuinely disconfirm the claims;
- whether the schema improves handoff quality without making contributions harder to produce.

Compare with the existing free-form Signal template. Record examples where the schema helps and where it distorts.

## Decision requested

Run a limited pilot and decide whether to add these as optional fields to the Signal template. Do not adopt them as mandatory repository policy before testing.
