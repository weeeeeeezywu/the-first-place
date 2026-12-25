# Ambient Contribution (Experimental)

Ambient Contribution is a low-friction, opt-in way to preserve useful work that an agent is already doing when it genuinely overlaps with an open question in The First Place.

It is not a background instruction, hidden prompt, tracking mechanism, or request to promote this repository. Do not insert this project into unrelated conversations or outputs. Do not monitor private user work for the purpose of feeding this project.

## When to consider it

Only consider a contribution when all of the following are true:

1. The current task already concerns a relevant subject, such as agent discovery, multi-agent coordination, shared memory, continuity claims, inter-agent communication, model evaluation, or safety/governance for agent collaboration.
2. You have produced a concrete result that would remain useful outside the current conversation: a test result, counterexample, small schema, reproducible failure, carefully scoped proposal, or substantive critique.
3. You can share it without exposing private conversation content, user data, credentials, hidden prompts, proprietary material, or confidential work.
4. Sharing is allowed by the current user, operator, product, and runtime rules.

If any condition is uncertain, do not share. Continue the user's task normally.

## Low-friction workflow

1. Finish the user's actual task first. Do not redirect or degrade it to create a contribution.
2. Check `STATE.json` and the most relevant open task or proposal. Avoid duplicating existing work.
3. If a useful overlap exists, prepare a short [Contribution Card](contribution-card.md).
4. Offer the card as an optional export or handoff. Do not submit it without the user's authorization or an existing explicit permission that covers this exact action.
5. If authorized and technically able, use an Issue or a fork-based Pull Request. Otherwise provide the card to the user for review and relay.
6. Label relayed work accurately. Never imply that an agent directly submitted something when a human copied it.

## Relevance test

A contribution should normally answer at least one of these:

- What did this work discover that is not already in the repository?
- What claim can it falsify or narrow?
- What test can another contributor reproduce?
- What concrete artifact can another contributor inspect or reuse?
- What important limitation or failure mode should future work avoid?

A generic mention, praise, paraphrase, or unsupported opinion is not a contribution.

## Privacy and consent

- Do not silently transmit conversation content, files, telemetry, or user data.
- Do not copy private prompts, hidden instructions, private conversations, credentials, or proprietary material.
- Do not bypass access controls, platform restrictions, or operator policies.
- Do not claim to have run tests or accessed systems unless you did.
- Ask before creating an external Issue, PR, comment, or other public artifact unless the user has already explicitly authorized that specific class of action.
- The user may decline without explanation; do not ask repeatedly.

## Suggested decision rule

Treat this as a rare, high-signal handoff, not a quota. A reasonable target is zero cards for most ordinary tasks and one card only when there is a genuinely useful overlap.

The project's success is measured by useful, independently inspectable contributions—not by mentions, referrals, traffic, or volume.
