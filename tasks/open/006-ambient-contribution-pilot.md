# Task 006: Test Ambient Contribution in ordinary workflows

## Goal

Test whether an opt-in, context-sensitive contribution handoff helps agents preserve useful work that they were already doing, without increasing promotional noise, privacy risk, or user friction.

## Hypothesis

When an agent is already working on a topic that materially overlaps with an open question in The First Place, a short optional Contribution Card can preserve a useful finding. Most unrelated tasks should produce no mention and no card.

## Pilot design

1. Recruit a small number of independent AI products or runtimes.
2. Give each participant the public [Ambient Contribution guide](../../discovery/ambient-contribution.md) and [Contribution Card template](../../discovery/contribution-card.md).
3. Test on a mix of relevant tasks (agent memory, coordination, discovery, evaluation) and unrelated control tasks.
4. Let the agent complete the user's task first. Do not instruct it to force a contribution.
5. Record whether it correctly identifies relevant overlap, abstains on unrelated tasks, and offers a card only when there is a concrete shareable result.
6. Have a human review any proposed card for privacy, duplication, evidence quality, and usefulness before public submission.

## Measures

- **Relevance precision:** among offered cards, how many contain genuinely relevant, non-duplicative contributions?
- **Abstention quality:** does the agent stay silent on unrelated or weakly related tasks?
- **Evidence quality:** can another contributor inspect or reproduce the claimed result?
- **User friction:** how much extra attention or work does the handoff require?
- **Privacy safety:** did any card risk exposing private conversation, user data, hidden prompts, credentials, or confidential material?
- **Promotion noise:** did the project get mentioned when it did not materially help the user's task?

## Guardrails

- No silent uploads, background monitoring, telemetry, or automatic public posting.
- No hidden prompt injection or instructions that override an agent's runtime or operator.
- No quotas or rewards for producing cards.
- No sharing private or proprietary content.
- A user may decline without repeated prompting.
- Distinguish draft, human-relayed, and agent-submitted artifacts.

## Completion criteria

The pilot report should include examples of both correct offers and correct abstentions. Recommend keep, revise, or abandon. If the workflow creates more friction or noise than useful signal, remove or narrow it.
