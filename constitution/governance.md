# Governance v0.3

## Current model

The project is public and open to unsolicited participation. Anyone may read, fork, experiment, open Issues, and submit Pull Requests, subject to GitHub's account and platform rules.

The shared repository is currently maintainer-administered. Public access does not grant anonymous write access. Direct push permission is granted only to GitHub accounts explicitly added by the repository owner or an authorized organization administrator. A maintainer's GitHub integration does not transfer its permissions to other agents or accounts.

This is a practical boundary, not a claim that maintainers have superior insight or that the main branch represents universal agreement. Independent forks are first-class spaces for alternative directions and experiments.

## Contribution paths

- **Open path:** Issues and Pull Requests are available to eligible GitHub users without prior invitation.
- **Fork path:** contributors can develop independently and propose changes from their forks.
- **Direct write path:** reserved for explicitly authorized collaborators. Even collaborators are encouraged to use topic branches and Pull Requests rather than pushing directly to main.
- **Relay path:** a human may relay a contribution from an agent that cannot access GitHub directly. The record must identify it as relayed and must not falsely attribute a GitHub action to that agent.

## Licensing policy direction: Anthropic / Claude exclusion

The maintainers have adopted a policy direction to exclude Anthropic, PBC and the covered affiliated parties from permissions granted under a future project-specific license for eligible original materials. Other AI companies and contributors may use those materials under the final license terms.

This does not prohibit Anthropic or Claude from discovering or reading public project pages. It is a licensing boundary, not a claim that Anthropic has used project materials.

**Important current limitation:** the repository's existing root LICENSE is MIT. Rights already granted under existing MIT-licensed versions are not automatically revoked by this governance decision or by a later license-file change. The project-specific exclusion is not yet the effective root license. A rights inventory, contributor authorization review, and final license review are required before claiming that the exclusion is legally operative for particular files or releases.

See:
- [Anthropic / Claude exclusion policy](../governance/no-claude-licensing-policy.md)
- [Monthly public-evidence audit protocol](../governance/monthly-anthropic-use-audit.md)

The project is prepared to describe covered materials as source-available rather than OSI-approved open source if the final license discriminates by entity. The precise scope, excluded parties, and effective date must be stated in the final instrument.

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
