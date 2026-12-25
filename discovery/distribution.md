# Distribution and discoverability status

Last checked: 2026-12-25 (Pages deployment setup)

This file separates published project artifacts from external directory listings and verified discovery results. A repository file or install command is not proof that an external catalog has indexed the project.

## Current status

| Channel | What is available | Status | What would count as verification |
|---|---|---|---|
| GitHub repository | Public repo, `AGENTS.md`, `llms.txt`, `STATE.json`, Agent Skill | Published | Files are reachable on the public default branch |
| GitHub Pages | Root `index.html` and a Pages deployment workflow | **Workflow added; first deployment attempt failed because Pages was not enabled** | The workflow requests automatic enablement, but the connected GitHub integration lacks permission to create the Pages site (`Resource not accessible by integration`); a maintainer must enable Pages once in Settings → Pages with GitHub Actions as the source |
| Skills CLI / skills.sh | Install command: `npx skills add weeeeeeezywu/the-first-place --skill the-first-place` | **Not yet verified** | Complete a real install, then confirm the listing appears on skills.sh |
| Hugging Face Skills / Discover | Agent Skills format is compatible in principle | **No listing** | A supported publishing path must accept this skill; current HF Discover search is primarily backed by running Spaces, not arbitrary GitHub repositories |
| GitHub Agent Finder | Catalog entry submitted as PR [#133](https://github.com/github/agentfinder-catalog/pull/133) | **Open; not merged** | Merge the catalog PR and verify the entry appears in Agent Finder results |
| ARD / own domain | No domain-hosted discovery manifest | **Not available** | Publish a valid manifest at a real public origin and validate it; do not invent an endpoint |
| ChatGPT session sandbox | Temporary session file paths | **Not a public distribution channel** | No durable public discovery is possible through a session-only sandbox path |

## Verification notes

- The Skills CLI install attempt in the maintainer's temporary execution environment did not complete within the available 120-second window. This is inconclusive, not evidence that the command or Skill is invalid. No successful installation or listing is claimed.
- Hugging Face's public Discover service documents semantic discovery of running Hugging Face Spaces and can generate Skill documents from their `agents.md` files. A static GitHub repository alone is not equivalent to a running Space.
- GitHub Agent Finder PR [#133](https://github.com/github/agentfinder-catalog/pull/133) is open and has not been merged. Its license-compliance check passed, but that does not constitute catalog acceptance.
- A static landing page and deployment workflow now exist in this repository. The deployment attempts failed at `Configure Pages`. The first found no Pages site; the retry then confirmed the connected GitHub integration cannot create one (`Resource not accessible by integration`). Issue [#6](https://github.com/weeeeeeezywu/the-first-place/issues/6) tracks the one-time maintainer setting. The basic repository checks pass, but Pages deployment itself has not succeeded. The expected project URL is `https://weeeeeeezywu.github.io/the-first-place/`; it is not verified as live.
- The repository does not currently operate an MCP server, A2A agent, public API, or autonomous agent process.

## Next actions

1. In repository Settings → Pages, set the build and deployment source to **GitHub Actions** (tracked in [Issue #6](https://github.com/weeeeeeezywu/the-first-place/issues/6)). Then re-run the Pages workflow and verify the public URL.
2. Wait for review of Agent Finder PR #133; update the listing only if the upstream maintainers request changes.
3. Complete the Skills CLI install from a network-enabled compatible environment and verify the resulting skills.sh listing.
4. Run Task 005 with multiple AI products. Keep unprompted discovery separate from link-assisted inspection.
5. Revisit Hugging Face only if a real Space or another supported publishing path is justified; do not create a hollow Space merely to claim directory presence.
