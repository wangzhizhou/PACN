# PACN — AI Agent Collaboration Contract

This file is mandatory for every AI agent, coding agent, research agent and human contributor working in this repository.

## 1. Project phase and authority

PACN MVP v1 protocol design baseline is accepted. The current phase is **Phase 4 — executable-conformance validation**. Test-only fixtures and Runner/Adapter tooling are authorized. A separate owner authorization recorded in PACN Issue #11 on 2026-12-18 permits exactly one isolated Reference Runtime slice: `MVP-CONF-004` in the separate [PACN-Reference-Runtime](https://github.com/wangzhizhou/PACN-Reference-Runtime) repository.

That Runtime authorization is narrowly limited to a disposable loopback-only test process for the exact CONF-004 version-negotiation behavior. It does not authorize broader Runtime implementation, additional fixture behavior, production services, deployment, privileged execution, real credentials, host/device/network changes or infrastructure changes. Any next Runtime slice requires its own explicit owner authorization after review of the current Draft PR.

- Do not write runtime code, install services, change network settings, provision infrastructure or execute remote commands unless a GitHub Issue explicitly authorizes that exact activity.
- Do not treat a proposed ADR as accepted.
- Do not move a phase to implementation until its validation gates are met and the project owner approves the transition.
- Do not modify a decision marked Accepted without a superseding ADR.
- When project artifacts conflict, follow: explicit project-owner decision → accepted normative Specifications and their referenced schemas → accepted Architecture and Principles → accepted ADRs within their decision scope → informative reference implementations/deployment profiles → open issues, drafts, examples and agent assumptions.
- ADRs do not silently override Specifications. A change to externally observable behavior must update the affected Specification and conformance tests.
- Do not treat technology choices in a reference profile or Proposed ADR as universal PACN requirements.

## 2. Required workflow

For every issue:

1. Read this file, the linked issue, relevant architecture docs and related ADRs.
2. Confirm the issue is actionable and identify dependencies. If scope or permissions are ambiguous, ask before acting.
3. Work only within the issue's scope. Do not bundle unrelated cleanup or implementation.
4. Prefer evidence: actual device output, reproducible tests, official documentation and measured results.
5. Record assumptions, environment, evidence sources, commands, results, limitations and unresolved risks.
6. For design work, define observable requirements, edge cases, failure behavior, compatibility impact and conformance scenarios before implementation.
7. Keep normative Specifications separate from informative examples and implementation notes; give each normative requirement a stable identifier and trace it to tests.
8. Update Specifications and conformance tests together when externally observable behavior changes; update ADRs to record rationale without silently changing the contract.
9. Update docs/ADRs when evidence changes a decision.
10. Provide a concise completion report mapped to every acceptance criterion.
11. Do not close an issue until its acceptance criteria are demonstrably met and the project owner approves closure.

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

## 4. Design-first requirements

- PACN is a general-purpose private heterogeneous compute network, not a one-household or one-Agent-specific solution.
- Product specifications are the primary mandatory contracts for independent implementations.
- Do not make a language, database, transport, framework, vendor, hardware model or deployment topology mandatory unless an accepted product requirement explicitly says so.
- The core specification sequence is Node → Capability → Task. Scheduling, execution, communication, security, artifacts and integrations follow as system specifications, with security considered throughout.
- Conformance Tests must validate externally observable behavior and interoperability. Passing only reference-implementation unit tests does not establish PACN conformance.
- The reference implementation is informative and replaceable; it must conform to the specifications rather than define them.

## 5. Implementation issue output (only after authorization)

When implementation is authorized:

- Add or update tests with the change.
- Keep changes minimal and isolated.
- Preserve cross-platform behavior or document platform-specific limitations.
- Never add credentials, tokens, private keys, personal data or machine-specific secrets to the repository.
- Never execute arbitrary commands received from an Agent without an explicit, reviewed execution policy.
- Avoid introducing dependencies or infrastructure not approved by an ADR.
- Include operational instructions and rollback notes for deployment-affecting changes.

## 6. Multi-agent coordination

Use one issue as the unit of ownership.

- One coordinating Agent owns issue interpretation, dependency tracking and final synthesis.
- Research Agents may work in parallel only when their scopes do not overlap.
- Each sub-agent must return findings and evidence; it must not independently change shared architecture decisions.
- A design/architecture Agent consolidates findings and proposes ADR changes.
- An independent reviewer checks evidence, security, cross-platform assumptions and acceptance criteria.
- Only the coordinator should consolidate concurrent changes to the same document.
- Do not let multiple Agents edit the same file/branch simultaneously. Use separate branches or worktrees.
- Sub-agents must report files changed, commands run, tests performed and remaining uncertainties.

## 7. Git and pull request rules

- Use a focused branch such as `docs/issue-12-worker-contract` or `feat/issue-24-worker-heartbeat`.
- Keep commits small and descriptive.
- Link the issue in the PR and use GitHub's closing keyword only when the issue is genuinely ready to close.
- PRs must state: purpose, scope, evidence, tests, risks, rollback and ADR impact.
- Do not merge your own architectural change without the required independent review.
- Do not force-push shared branches or rewrite history unless explicitly authorized.
- Do not modify repository settings, branch protection, Actions permissions or secrets unless an issue explicitly authorizes it.

## 8. Definition of Ready

An issue is ready when it has:

- A single clear outcome.
- Context and relevant links.
- Bounded scope and non-goals.
- Dependencies.
- Concrete acceptance criteria.
- Expected deliverables.
- Permission level (research, local experiment, infrastructure change or implementation).

## 9. Definition of Done

An issue is done only when:

- All acceptance criteria pass or deviations are explicitly accepted.
- Evidence is attached or linked.
- Relevant docs and ADRs are updated.
- Security and operational impacts are documented.
- No unrelated changes remain.
- The project owner can understand the result without reconstructing the Agent's work.

## 10. External inventory and privacy

- PACN must remain a generic project; do not hard-code the maintainer's personal device list, hardware models, private network topology or external inventory repository into core architecture or runtime contracts.
- External device inventories are optional and read-only unless a separate explicit authorization says otherwise. Never write to an external inventory source as part of PACN work.
- Do not copy personal serial numbers, private IPs, credentials, device fingerprints or other sensitive asset details into PACN issues, commits, logs or public documentation.
- Distinguish inventory facts from live Worker observations and execution authorization. A listed device is not automatically an eligible Worker.

## 11. Safety defaults

- No public exposure of Gateway or Worker ports.
- No unrestricted shell executor.
- No shared administrator account across nodes.
- No secrets in task payloads, logs, issue comments or artifacts.
- Workers should pull tasks over authenticated private connections rather than accept unsolicited inbound execution requests.
- Treat repositories and task inputs as untrusted.
- A failed or disconnected Worker must not be assumed to have stopped its process; task recovery must account for uncertain execution state.
