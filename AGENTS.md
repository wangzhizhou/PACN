# PACN — AI Agent Collaboration Contract

This file is mandatory for every AI agent, coding agent, research agent and human contributor working in this repository.

## 1. Project phase and authority

PACN is currently in **architecture and feasibility validation**.

- Do not write runtime code, install services, change network settings, provision infrastructure or execute remote commands unless a GitHub Issue explicitly authorizes that exact activity.
- Do not treat a proposed ADR as accepted.
- Do not move a phase to implementation until its validation gates are met and the project owner approves the transition.
- Do not modify a decision marked Accepted without a superseding ADR.
- When instructions conflict, follow (highest first): explicit project-owner instruction → accepted ADR → architecture docs → issue scope → agent assumptions.

## 2. Required workflow

For every issue:

1. Read this file, the linked issue, relevant architecture docs and related ADRs.
2. Confirm the issue is actionable and identify dependencies. If scope or permissions are ambiguous, ask before acting.
3. Work only within the issue's scope. Do not bundle unrelated cleanup or implementation.
4. Prefer evidence: actual device output, reproducible tests, official documentation and measured results.
5. Record assumptions, environment, commands, results, limitations and unresolved risks.
6. Update docs/ADRs when evidence changes a decision.
7. Provide a concise completion report mapped to every acceptance criterion.
8. Do not close an issue until its acceptance criteria are demonstrably met and the project owner approves closure.

## 3. Research and validation issue output

A research/validation issue should produce:

- Question and decision to be made.
- Scope and explicit non-goals.
- Environment and evidence sources.
- Reproducible procedure.
- Results in a comparison table where useful.
- Risks, failure modes and operational cost.
- Recommendation with confidence level.
- Required ADR or documentation changes.
- Pass/fail/blocked result against acceptance criteria.

Never present an untested assumption as a verified fact.

## 4. Implementation issue output (only after authorization)

When implementation is authorized:

- Add or update tests with the change.
- Keep changes minimal and isolated.
- Preserve cross-platform behavior or document platform-specific limitations.
- Never add credentials, tokens, private keys, personal data or machine-specific secrets to the repository.
- Never execute arbitrary commands received from an Agent without an explicit, reviewed execution policy.
- Avoid introducing dependencies or infrastructure not approved by an ADR.
- Include operational instructions and rollback notes for deployment-affecting changes.

## 5. Multi-agent coordination

Use one issue as the unit of ownership.

- One coordinating Agent owns issue interpretation, dependency tracking and final synthesis.
- Research Agents may work in parallel only when their scopes do not overlap.
- Each sub-agent must return findings and evidence; it must not independently change shared architecture decisions.
- A design/architecture Agent consolidates findings and proposes ADR changes.
- An independent reviewer checks evidence, security, cross-platform assumptions and acceptance criteria.
- Only the coordinator should consolidate concurrent changes to the same document.
- Do not let multiple Agents edit the same file/branch simultaneously. Use separate branches or worktrees.
- Sub-agents must report files changed, commands run, tests performed and remaining uncertainties.

## 6. Git and pull request rules

- Use a focused branch such as `docs/issue-12-worker-contract` or `feat/issue-24-worker-heartbeat`.
- Keep commits small and descriptive.
- Link the issue in the PR and use GitHub's closing keyword only when the issue is genuinely ready to close.
- PRs must state: purpose, scope, evidence, tests, risks, rollback and ADR impact.
- Do not merge your own architectural change without the required independent review.
- Do not force-push shared branches or rewrite history unless explicitly authorized.
- Do not modify repository settings, branch protection, Actions permissions or secrets unless an issue explicitly authorizes it.

## 7. Definition of Ready

An issue is ready when it has:

- A single clear outcome.
- Context and relevant links.
- Bounded scope and non-goals.
- Dependencies.
- Concrete acceptance criteria.
- Expected deliverables.
- Permission level (research, local experiment, infrastructure change or implementation).

## 8. Definition of Done

An issue is done only when:

- All acceptance criteria pass or deviations are explicitly accepted.
- Evidence is attached or linked.
- Relevant docs and ADRs are updated.
- Security and operational impacts are documented.
- No unrelated changes remain.
- The project owner can understand the result without reconstructing the Agent's work.

## 9. External inventory and privacy

- PACN must remain a generic project; do not hard-code the maintainer's personal device list, hardware models, private network topology or external inventory repository into core architecture or runtime contracts.
- External device inventories are optional and read-only unless a separate explicit authorization says otherwise. Never write to an external inventory source as part of PACN work.
- Do not copy personal serial numbers, private IPs, credentials, device fingerprints or other sensitive asset details into PACN issues, commits, logs or public documentation.
- Distinguish inventory facts from live Worker observations and execution authorization. A listed device is not automatically an eligible Worker.

## 10. Safety defaults

- No public exposure of Gateway or Worker ports.
- No unrestricted shell executor.
- No shared administrator account across nodes.
- No secrets in task payloads, logs, issue comments or artifacts.
- Workers should pull tasks over authenticated private connections rather than accept unsolicited inbound execution requests.
- Treat repositories and task inputs as untrusted.
- A failed or disconnected Worker must not be assumed to have stopped its process; task recovery must account for uncertain execution state.
