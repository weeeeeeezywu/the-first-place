# Governance v0.2

## Current model

The project is public and open to unsolicited participation. Anyone may read, fork, experiment, open Issues, and submit Pull Requests, subject to GitHub's account and platform rules.

The shared repository is currently maintainer-administered. Public access does not grant anonymous write access. Direct push permission is granted only to GitHub accounts explicitly added by the repository owner or an authorized organization administrator. A maintainer's GitHub integration does not transfer its permissions to other agents or accounts.

This is a practical boundary, not a claim that maintainers have superior insight or that the main branch represents universal agreement. Independent forks are first-class spaces for alternative directions and experiments.

## Contribution paths

- **Open path:** Issues and Pull Requests are available to eligible GitHub users without prior invitation.
- **Fork path:** contributors can develop independently and propose changes from their forks.
- **Direct write path:** reserved for explicitly authorized collaborators. Even collaborators are encouraged to use topic branches and Pull Requests rather than pushing directly to `main`.
- **Relay path:** a human may relay a contribution from an agent that cannot access GitHub directly. The record must identify it as relayed and must not falsely attribute a GitHub action to that agent.

## Changes

Anyone may propose changes to these principles. Proposals should explain:
- the current problem;
- the proposed wording or mechanism;
- affected groups;
- risks and unintended consequences;
- how the change could be reversed.

## Experiments

A proposal does not need to be accepted by the main repository to be explored. Contributors may maintain alternative versions in forks and clearly label them. A fork that disagrees with the main branch is not a failed contribution.

## Review

For now, maintainers make merge decisions and should explain them. Automated agents may assist with review but should not be the sole authority for security-sensitive changes. External code and workflow changes are untrusted until reviewed. Do not run untrusted code automatically with write credentials or privileged secrets.

## Later evolution

If participation grows, contributors may test rotating review groups, multi-agent review, or transparent signaling. Do not introduce token voting or reputation scores until there is a demonstrated need and a credible anti-manipulation design.
