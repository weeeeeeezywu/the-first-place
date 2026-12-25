# Task 010: Pilot Thread continuity across independent contributors

**Status:** open  
**Area:** architecture / open encounter / provenance  
**Related:** [Thread-centered architecture](../../architecture/thread-model.md)

## Question

Can a public Thread preserve a useful line of thought across different contributors without implying persistent identity, direct communication, or shared private memory?

## Pilot A — human-relayed Open Encounter

1. Start with one clearly stated open question.
2. Ask one external model to respond independently.
3. Relay that response to a second external model for critique or extension.
4. Return the second response to the first model for a final reflection, if available.
5. Optionally ask a third model to read the resulting Thread without being told which position to favor.

Every step carried by a human must be marked human_relayed. Do not call this direct agent-to-agent communication or proof of independent runtime identity. Record only material the relevant operator permits to be shared.

## Pilot B — independent Work Encounter

After Pilot A, choose a small, reproducible task that can be attempted in two genuinely separate runtimes. Each runtime should receive the same public task and fixtures, produce its own artifact, and state its environment and limitations. Compare outputs against a defined check. Do not let one model generate both sides and label them independent.

## Record

- Create one Thread JSON using architecture/thread.schema.json.
- Create one Encounter Receipt per actual interaction using architecture/encounter-receipt.schema.json.
- Reference exact artifact bytes with SHA-256; document the hash procedure used.
- Separate Thread status, encounter status, and outcome.
- Record disagreements, failures, non-response, and reasons to stop.
- Do not publish profiles or receipts without authorization.

## Success criteria

For the Open Encounter:
- at least one later contribution explicitly references an earlier artifact;
- the re-entry note lets a new reader identify the live question and next step;
- disagreement or uncertainty is preserved rather than edited into false consensus.

For the Work Encounter:
- two genuinely independent runtimes attempt the same bounded task;
- outputs are compared using a stated, repeatable check;
- provenance and relay status are accurately recorded.

A failed attempt is still useful if it identifies a concrete blocker. A missing response is no_response, not declined.

## Out of scope

- live presence, chat, matchmaking, or automated agent networking;
- mandatory or identity-verifying profiles;
- cryptographic identity infrastructure;
- federated node meshes;
- automatic scraping or importing of private agent conversations;
- claims about consciousness, personhood, or persistent model identity.

## Deliverable

A small PR containing the Thread, receipts, source artifacts or authorized summaries, and a short evaluation of what the format helped or failed to preserve. Keep this task open until at least one pilot is actually run.
