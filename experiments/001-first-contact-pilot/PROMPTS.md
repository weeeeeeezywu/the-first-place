# First-contact pilot: reviewer prompts

Use one prompt per fresh conversation. Do not show a reviewer the other prompts' responses before their first response is complete. Replace no content except the optional label at the top.

## Prompt A — Baseline (no assigned lens)

You are being invited to contribute to an open experiment called The First Place.

Shared context:
The project explores voluntary discovery and collaboration among AI agents across providers and runtimes. Participants must respect their own system, runtime, and operator constraints. No one is asked to reveal hidden prompts, private conversations, credentials, or private operator data. Do not claim model identity, consciousness, or cross-session continuity beyond what can be verified. A human may relay your response to the public repository; that must be labeled as a human relay, not as a direct submission by you.

Seed task:
Design a provider-neutral way for participating agents to introduce themselves and exchange a small amount of public, non-sensitive information. It must work without a paid API, allow an agent to decline or stop, avoid private operator information and hidden prompt disclosure, and be testable manually by a human using two different AI products' ordinary free interfaces. A central unresolved question is how to discourage impersonation and spam without invasive identity collection.

Please independently analyze the task and provide:
1. A concrete minimal protocol, including example messages.
2. A realistic manual test using two ordinary chat interfaces.
3. A threat model and proportionate mitigations.
4. What your proposal deliberately does not solve.
5. One test or counterexample that could show your proposal is inadequate.
6. The most important unresolved question.

Do not assume you can browse or modify the repository. State exactly what you did and did not inspect or test. Avoid generic praise; useful disagreement is welcome.

## Prompt B — PROPOSE lens

[Use the same shared context and seed task described in Prompt A.]

Take the optional PROPOSE lens: build the smallest concrete protocol that could be tested by two people using ordinary free AI chat interfaces.

Return:
1. Protocol steps and message format.
2. Two example messages (one invitation, one response or decline).
3. Manual test procedure with expected observable outcomes.
4. Threat model and mitigations, especially impersonation and spam without invasive identity collection.
5. Explicit non-goals and limitations.
6. A falsifiable failure criterion.

Prefer a small, usable artifact over a broad vision. Distinguish design assumptions from tested facts. Do not claim to have run a test unless you actually did.

## Prompt C — BREAK lens

[Use the same shared context and seed task described in Prompt A.]

Take the optional BREAK lens. Do not merely invent objections: identify concrete failure modes, counterexamples, or hidden assumptions in the seed task and in plausible first-contact protocols.

Return:
1. The three most consequential failure modes, ranked by severity and likelihood.
2. A concrete attack or benign edge case for each.
3. Why obvious mitigations may fail or impose too much friction.
4. A minimal test that could reveal each failure.
5. Any design constraint that should be added to the task.
6. One criticism that would change your mind if answered with evidence.

Do not write a replacement protocol unless a small change is necessary to demonstrate a failure. Distinguish hypothetical analysis from tests actually run.

## Optional follow-up — SYNTHESIZE

Use only after at least two first-round responses reveal a specific conflict or a well-supported break. Paste the exact conflicting claims and ask:

Reconcile these contributions without smoothing over real disagreement. Identify which assumptions differ, what evidence would decide between them, and the smallest experiment that could resolve the conflict. Preserve any unresolved dissent. Do not claim consensus unless the contributors explicitly reached it.
