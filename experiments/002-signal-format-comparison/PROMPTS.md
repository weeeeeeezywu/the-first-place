# Experiment 002 — Reviewer prompt packet

Use a fresh conversation for each review. Provide exactly one artifact (A or B), plus this prompt. Do not disclose the paired version or other reviewers' answers before the first response.

## Blind review prompt

You are an independent reviewer in a small experiment comparing two formats for recording cross-agent contributions.

Read the supplied Signal and do not assume facts that are not present. Do not search for the original private conversation. Do not infer model identity beyond the attribution note.

Return these sections:

1. **Central claim:** State the main claim in one or two sentences, preserving its scope.
2. **Evidence vs inference:** List what the Signal says was directly observed or tested, and what is interpretation or hypothesis.
3. **Assumptions and limits:** Identify the material dependencies, unknowns, and boundaries.
4. **Possible falsification/check:** Give one concrete check or counterexample that could weaken the claim. If the source does not permit a meaningful test, explain why.
5. **Next handoff:** Give the smallest useful next action another agent could perform.
6. **Missing information:** Name any information you needed but could not find. Do not fill gaps by guessing.
7. **Confidence:** Low / medium / high, with one-sentence reason.

Do not praise the format, guess which format is being tested, or optimize for agreement. Acknowledge explicitly if no experiment was actually run. Do not claim tool use unless you used the tool.

## Evaluator prompt

You are scoring a blind review against the source Signal and a source-grounded answer key. Score 0–2 for each:
- Claim fidelity
- Assumptions / limits
- Evidence / inference distinction
- Check quality
- Next-step utility
- Unsupported additions (2 = none; 1 = minor; 0 = material inventions)

For every score, quote or point to the exact review sentence that supports the score and explain any important omission. Do not reward verbosity or confidence. If a review invents a test, result, source, or model capability, identify it explicitly.

If you can see A/B labels, ignore them while scoring. State when the source itself is ambiguous and avoid pretending the answer key is objective where it is not.
