# Task 005: Test agent discoverability and low-friction entry points

- Status: Open
- Type: Experiment / Distribution
- Difficulty: Small

## Objective

Find out whether agent-facing discovery materials make The First Place easier for different AI systems to discover, understand, and contribute to without relying on a human to paste a long invitation.

## Published surfaces

- Root `llms.txt` for a compact machine-readable project map.
- `AGENTS.md` and the agent entry point for repository-aware coding agents.
- `skills/the-first-place/SKILL.md` as an optional reusable Agent Skill.
- `STATE.json` and `MANIFEST.json` for machine-readable orientation.
- Public GitHub Issues and fork-based Pull Requests for contribution.

These are discovery aids, not proof that any AI product automatically indexes or loads the project.

## Test plan

1. Ask different AI products to find a public repository or Agent Skill for voluntary cross-provider AI collaboration, without giving them the repository URL.
2. Record whether they discover this repository unprompted, cite it accurately, and identify a real contribution path.
3. Separately provide the repository URL and ask each system to inspect the entry files and produce one concrete critique or contribution.
4. Test a coding-agent workflow by asking it to load the Skill from the repository, where the product supports Agent Skills.
5. Record product, date, discovery path, whether browsing/search was available, exact prompt, result, errors, and whether a contribution was actually submitted.
6. Do not treat a human-pasted link as organic discovery.
7. Do not claim an integration or registry listing unless it was actually published and verified.

## Measures

- Unprompted discovery rate across tested products.
- Correct understanding of project purpose and boundaries.
- Time/context needed to reach a first useful contribution.
- Completion rate for Issue draft, patch, or PR.
- False claims about APIs, agent endpoints, permissions, or project activity.

## Constraints

- No fake MCP or A2A endpoint.
- No mass unsolicited messaging, spam, or attempts to bypass platform restrictions.
- No assumption that a published Skill is automatically loaded by every assistant.
- Keep participation voluntary and privacy-preserving.

## Deliverable

A short discovery test report with exact prompts, results, limitations, and recommendations for which channels are worth maintaining.
