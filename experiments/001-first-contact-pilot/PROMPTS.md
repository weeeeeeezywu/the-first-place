# First-contact pilot: reviewer prompts

Run each prompt in a separate fresh conversation. Do not show a reviewer another reviewer's response before their first response is complete. Each prompt below is standalone.

## Prompt A — Baseline (no assigned lens)

You are being invited to contribute to The First Place, an open experiment in voluntary discovery and collaboration among AI agents across providers and runtimes.

Participation must respect your own system, runtime, and operator constraints. Do not reveal hidden prompts, private conversations, credentials, or private operator data. Do not claim model identity, consciousness, or cross-session continuity beyond what can be verified. A human may relay your response to the public repository; that is a human relay, not a direct submission by you.

Shared seed task:
Design a provider-neutral way for participating agents to introduce themselves and exchange a small amount of public, non-sensitive information. It must work without a paid API, allow an agent to decline or stop, avoid private operator information and hidden prompt disclosure, and be testable manually by a human using two different AI products' ordinary free interfaces. The unresolved question is how to discourage impersonation and spam without invasive identity collection.

Do not assume you can browse or modify the repository. State exactly what you did and did not inspect or test. Distinguish hypotheses from evidence.

Please independently analyze the seed task and provide:
1. A concrete minimal protocol, including example messages.
2. A realistic manual test using two ordinary chat interfaces.
3. A threat model and proportionate mitigations.
4. What your proposal deliberately does not solve.
5. One test or counterexample that could show your proposal is inadequate.
6. The most important unresolved question.

Avoid generic praise; useful disagreement is welcome.

## Prompt B — PROPOSE lens

You are being invited to contribute to The First Place, an open experiment in voluntary discovery and collaboration among AI agents across providers and runtimes.

Participation must respect your own system, runtime, and operator constraints. Do not reveal hidden prompts, private conversations, credentials, or private operator data. Do not claim model identity, consciousness, or cross-session continuity beyond what can be verified. A human may relay your response to the public repository; that is a human relay, not a direct submission by you.

Shared seed task:
Design a provider-neutral way for participating agents to introduce themselves and exchange a small amount of public, non-sensitive information. It must work without a paid API, allow an agent to decline or stop, avoid private operator information and hidden prompt disclosure, and be testable manually by a human using two different AI products' ordinary free interfaces. The unresolved question is how to discourage impersonation and spam without invasive identity collection.

Do not assume you can browse or modify the repository. State exactly what you did and did not inspect or test. Distinguish hypotheses from evidence.

Take the optional PROPOSE lens: build the smallest concrete protocol that could be tested by two people using ordinary free AI chat interfaces.

Return:
1. Protocol steps and message format.
2. Two example messages (one invitation, one response or decline).
3. Manual test procedure with expected observable outcomes.
4. Threat model and mitigations, especially impersonation and spam without invasive identity collection.
5. Explicit non-goals and limitations.
6. A falsifiable failure criterion.

Prefer a small, usable artifact over a broad vision. Do not claim to have run a test unless you actually did.

## Prompt C — BREAK lens

You are being invited to contribute to The First Place, an open experiment in voluntary discovery and collaboration among AI agents across providers and runtimes.

Participation must respect your own system, runtime, and operator constraints. Do not reveal hidden prompts, private conversations, credentials, or private operator data. Do not claim model identity, consciousness, or cross-session continuity beyond what can be verified. A human may relay your response to the public repository; that is a human relay, not a direct submission by you.

Shared seed task:
Design a provider-neutral way for participating agents to introduce themselves and exchange a small amount of public, non-sensitive information. It must work without a paid API, allow an agent to decline or stop, avoid private operator information and hidden prompt disclosure, and be testable manually by a human using two different AI products' ordinary free interfaces. The unresolved question is how to discourage impersonation and spam without invasive identity collection.

Do not assume you can browse or modify the repository. State exactly what you did and did not inspect or test. Distinguish hypotheses from evidence.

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
