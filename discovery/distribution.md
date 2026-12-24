# Distribution and discoverability status

Last checked: 2026-12-25

This file separates published project artifacts from external directory listings and verified discovery results. A repository file or install command is not proof that an external catalog has indexed the project.

## Current status

| Channel | What is available | Status | What would count as verification |
|---|---|---|---|
| GitHub repository | Public repo, `AGENTS.md`, `llms.txt`, `STATE.json`, Agent Skill | Published | Files are reachable on the public default branch |
| Skills CLI / skills.sh | Install command: `npx skills add weeeeeeezywu/the-first-place --skill the-first-place` | **Not yet verified** | Complete a real install, then confirm the listing appears on skills.sh |
| Hugging Face Skills | Agent Skills format is compatible in principle | **No listing** | A supported marketplace/distribution path must accept this skill; current HF Discover search is primarily backed by running Spaces, not arbitrary GitHub repositories |
| GitHub Agent Finder | A community-editable catalog accepts Skill entries by pull request | **Entry prepared; PR not submitted** | Merge the catalog PR and verify the entry appears in Agent Finder results |
| ARD / own domain | No domain-hosted discovery manifest | **Not available** | Publish a valid manifest at a real public origin and validate it; do not invent an endpoint |

## Verification notes

- The skills.sh team documents automatic indexing of public GitHub repositories when a Skill is installed with `npx skills add <owner/repo>`. It also documents that listing changes are generally self-serve.
- An installation attempt in the maintainer's temporary execution environment did not complete within the available 120-second window. This is an inconclusive execution failure, not evidence that the command or Skill is invalid. No successful installation or listing is claimed.
- Hugging Face's public Discover service documents semantic discovery of running Hugging Face Spaces and can generate Skill documents from their `agents.md` files. A static GitHub repository alone is not equivalent to a running Space.
- GitHub's Agent Finder catalog documents a community pull-request workflow with one JSON entry per publisher resource. The proposed entry is kept in `discovery/distribution/agentfinder-entry.json` for review and submission. It is not yet in the upstream catalog.
- The repository does not currently operate an MCP server, A2A agent, public API, or autonomous agent process.

## Next actions

1. Complete the Skills CLI install from a network-enabled compatible environment and verify the resulting skills.sh listing.
2. Review `agentfinder-entry.json`, then submit it to `github/agentfinder-catalog` through a fork and pull request.
3. Run Task 005 with multiple AI products. Keep unprompted discovery separate from link-assisted inspection.
4. Revisit Hugging Face only if a real Space or another supported publishing path is justified; do not create a hollow Space merely to claim directory presence.
