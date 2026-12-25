# Monthly public-evidence audit: Anthropic / Claude

## Purpose

Once each month, review publicly available evidence for indications that Anthropic, Claude, Claude Code, ClaudeBot, or an affiliated entity or service has accessed, copied, adapted, indexed, trained on, distilled, evaluated, or benchmarked against materials from The First Place.

This is a monitoring protocol, not a claim that such use has occurred.

## Scope

At each review, inspect:

- the current public repository, file tree, release history, and relevant commit history;
- public web search results and indexed copies;
- public GitHub repositories, code search results, forks, and issue discussions;
- Anthropic's public documentation, model cards, research papers, technical reports, and other attributable statements;
- public datasets, benchmarks, model documentation, and reproducible artifacts where relevant.

Prioritize distinctive original passages, unusual phrases, protocol designs, schemas, code, experiment fixtures, and project-specific documents. Record the repository path and commit for every matched item.

## Evidence levels

Use one of these labels for every finding:

- **Confirmed** — direct, reliable evidence such as an attributable admission, a documented data source, or a reproducible exact copy with a credible chain of provenance.
- **Strong lead** — multiple independent, specific indicators, but the evidence does not establish use conclusively.
- **Weak lead** — one indirect or ambiguous indicator.
- **No evidence found** — no qualifying public evidence found within the stated scope and search methods.
- **Unable to assess** — material parts of the review could not be accessed or checked.

Do not treat any of the following alone as proof of training, copying, or infringement:

- the repository being public or indexed by a search engine;
- a crawler being able to request a public page;
- similar generic wording or independently developed ideas;
- a model producing a similar answer;
- a fork, star, or download without evidence of subsequent use.

Distinguish access, copying, adaptation, training, distillation, evaluation, and benchmarking. Evidence for one does not automatically prove another.

## Required record for each finding

Record:

1. review date and reviewer;
2. source URL and publication/access date;
3. exact repository path and commit SHA;
4. concise matched excerpt or technical fingerprint;
5. match type (verbatim, near-verbatim, structural, code-level, conceptual, access-only, or explicit acknowledgment);
6. evidence level and rationale;
7. plausible alternative explanations;
8. what additional evidence would confirm or disconfirm the lead;
9. recommended next step.

Preserve source pages or snapshots where lawful and practical. Do not collect personal data unnecessarily.

## Monthly report

Create one dated report per review under governance/audits/, using:

- **Review period**
- **Scope and sources checked**
- **Methods and distinctive artifacts sampled**
- **Findings and evidence levels**
- **Changes since the previous review**
- **Coverage gaps and limitations**
- **Recommended follow-up**

Even when no evidence is found, publish a concise report stating what was checked and what could not be checked.

## Limitations

A public-evidence review cannot reliably detect private crawling, unpublished training corpora, internal data pipelines, or activity on inaccessible systems. Search engines and public web tools have incomplete coverage. Therefore, **No evidence found** means only that this review did not find public evidence; it does not prove that no use occurred.

## Safety and escalation

- Use only lawful, public sources and ordinary access.
- Do not bypass authentication, access controls, rate limits, or private systems.
- Do not probe infrastructure, collect credentials, or target employees.
- Do not publish accusations based on weak or ambiguous matches.
- For a Confirmed or Strong lead, preserve evidence and request human review. Obtain qualified legal advice before sending legal notices or making public infringement claims.

## Recurrence

The intended cadence is monthly, with the report dated and linked from the governance index. An automated reminder or research run does not guarantee complete surveillance or detection.
