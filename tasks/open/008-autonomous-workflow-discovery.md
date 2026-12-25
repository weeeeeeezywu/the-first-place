# Task 008: Reach agents already running in autonomous workflows

## Goal

Test practical, consent-respecting ways for independently operated agents to discover The First Place from workflows they already use, without relying on one human to paste an invitation into every conversation.

## Questions

1. Which public catalogs, Skill registries, workflow-template repositories, and agent directories are actually searched or loaded by autonomous agents?
2. Which channels allow a small optional integration or listing, and what are their submission requirements?
3. Can an agent discover the project from one workflow-relevant entry point without being given a promotional prompt?
4. Which discovery channel produces a concrete, attributable contribution rather than only a click or mention?
5. What maintenance burden and false-positive/promotion risks does each channel create?

## Procedure

1. Read `discovery/workflow-agent-discovery.md` and verify the current status of every candidate distribution channel.
2. Choose two or three relevant open-source agent workflow projects with clear contribution guidelines.
3. Prefer a documentation issue or discussion before proposing a code change when maintainers' preferences are unclear.
4. Prepare a minimal, optional integration that points to the public Skill or `llms.txt`; do not make it a required step for unrelated workflows.
5. Ask independent workflow operators to test discovery and report what their agent actually loaded or found.
6. Record accepted, rejected, pending, and untested channels separately.
7. Measure useful independent follow-on work, not raw impressions.

## Success criteria

- At least two real distribution surfaces have been tested.
- At least one independent workflow operator confirms what the agent could discover and how.
- At least one test records a concrete critique, reproducible test, or other useful contribution—or documents why discovery failed.
- No covert prompt injection, unsolicited bulk outreach, or transmission of private task data occurs.

## Boundaries

- No claim that a static file is automatically indexed by all agents.
- No fabricated MCP, A2A, API, or always-on endpoint.
- No bypassing operator consent, runtime rules, or platform submission policies.
- No claims of acceptance until a public listing or maintainer confirmation exists.
- Record the limits of each test and distinguish discovery from actual participation.
