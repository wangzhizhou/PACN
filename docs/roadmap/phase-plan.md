# PACN Design-First Roadmap

- Baseline date: 2026-12-18
- Design Foundation: v1.0 Accepted
- MVP target: v1 (scope document proposed; owner acceptance pending)
- Current work: Phase 2 minimum system-contract drafts in review; explicit owner acceptance pending
- Runtime implementation: **not authorized**

## Delivery principles

- PACN is a general-purpose private heterogeneous compute network.
- Design artifacts and normative Specifications are the primary product outputs; implementations validate them.
- Specifications define contracts independently of language, database, transport and deployment choices.
- Conformance tests validate externally observable behavior and interoperability, not merely internal unit tests.
- Prefer the smallest reliable contract that closes the MVP workflow. Add complexity only when a concrete interoperability or safety requirement demands it.
- Security, trust, privacy and failure semantics are cross-cutting concerns.
- Phase transitions require evidence and explicit project-owner approval.

## Phase 0 — Design Foundation (Accepted)

Product positioning, implementation independence, specification authority, conformance-based interoperability and the Node → Capability → Task sequence are accepted.

Exit status: **Accepted**. This does not accept Draft specifications or ADRs and does not authorize runtime implementation.

## Specification readiness governance

The readiness levels and acceptance rules are defined in [Specification Readiness and Acceptance](../governance/specification-readiness-and-acceptance.md). The current evidence-based review is [Core Specification Readiness Assessment](../reviews/core-specification-readiness-assessment.md).

Current disposition:
- Node, Capability, Task, Common Error Model, Security, Scheduling, Execution, and Communication remain Draft; none has been formally awarded L1/L2 readiness or accepted as stable implementation authority.
- Owner acceptance remains pending for every exact contract version.
- Requirement-to-vector reference coverage is a traceability measure only; it is not scenario-quality coverage, executable fixture coverage, implementation conformance, or interoperability.
- Current documented baseline: 504 normative requirements, 290 specification conformance scenarios, and 328 human-readable semantic vectors. These counts are subject to the coverage matrix and do not establish test execution.
- Continue targeted scenario/vector quality review and cross-specification audits; do not inflate counts or rewrite already-objective scenarios.
- No Runtime, Runner, Adapter, or infrastructure implementation is authorized by this readiness process.

## Phase 1 — Core Specifications (in review)

Current baseline:

| Contract | Version | Status | Requirements | Scenarios |
|---|---:|---|---:|---:|
| Node | 0.1.13 | Draft | 106 | 58 |
| Capability | 0.1.8 | Draft | 98 | 55 |
| Task | 0.1.22 | Draft | 168 | 117 |
| Common Error Model | 0.1.3 | Draft | 22 | 12 |
| Security | 0.1.0 | Draft | 24 | 12 |
| Scheduling | 0.1.0 | Draft | 28 | 12 |
| Execution | 0.1.0 | Draft | 32 | 14 |
| Communication | 0.1.0 | Draft | 26 | 10 |
| **Total** | | | **504** | **290** |

The semantic vector package currently contains 328 human-readable vectors. These figures describe traceability and review artifacts, not executable test coverage or conformance results.

Work:
1. Apply the readiness governance and review record for each exact Specification version.
2. Audit the existing 224 scenarios for objective setup, inputs, ordering, expected observable outcomes, and failure behavior.
3. Audit high-risk vectors for identity/revocation, capability freshness/matching, Task races/claims/recovery, error precedence, and cross-contract authority.
4. Close only concrete semantic gaps; preserve bounded implementation freedom and avoid adding requirements for count growth.
5. Review Node, Capability, Task and Common Error Model as a coherent contract set, then record each L1/L2 disposition with evidence.
6. Obtain explicit owner acceptance of each exact core contract before treating it as stable implementation authority.

Exit gate:
- No unresolved ambiguity blocks independent implementations.
- Safety-critical lifecycle, authorization boundaries, freshness and error semantics are consistent.
- Requirements and scenarios have objective verification definitions.
- Owner explicitly accepts each contract.

## Phase 2 — Minimal MVP System Specifications

Follow [MVP v1 Scope & Acceptance Criteria](mvp-v1-scope-and-acceptance.md).

Create only the five contracts required to close the MVP workflow:

1. Security — initial Draft v0.1.0 exists; review principal types, credentials, authentication, authorization, revocation and audit essentials.
2. Scheduling — initial Draft v0.1.0 now exists; review eligibility, deterministic candidate selection, admission limits and Claim/Lease handoff.
3. Execution — initial Draft v0.1.0 exists; review allowlisted Executors, validation, workspace/process lifecycle, limits and recovery evidence.
4. Communication — initial Draft v0.1.0 now exists; review message identity, authenticated sender/audience binding, correlation, idempotency, ordering, timeout uncertainty, version compatibility, integrity and replay.
5. Artifact — initial Draft v0.1.0 now exists; review immutable identity, references, integrity, operation-scoped access, bounded transfer, Task Attempt binding, retention, deletion and partial-failure recovery.

Keep observability requirements small and embedded in the relevant contracts. Agent integration remains a thin generic client boundary. Do not create separate large subsystems unless a demonstrated MVP requirement needs them.

Exit gate:
- Each normative requirement has an objective verification method.
- Cross-contract ownership and failure behavior are explicit.
- No critical security blocker remains unresolved.
- Owner accepts the required MVP contracts.

## Phase 3 — Executable Conformance

Turn MVP requirements and safety-critical scenarios into machine-executable fixtures.

Minimum outputs:
- Versioned profile/fixture manifest.
- Language-neutral fixture semantics and an adapter boundary.
- Runner behavior and reproducible reports.
- Requirement → scenario → fixture → result traceability.
- Distinct pass, fail, unsupported, setup-invalid and execution-error outcomes; not-run is never pass.

Exit gate:
- All MVP MUST requirements are executable or explicitly blocked with owner-approved rationale.
- The runner tests externally observable behavior and does not depend on one implementation's internals.

## Phase 4 — Reference Profile and Interoperability Validation

After the contracts and conformance baseline are accepted, define one small reproducible deployment profile. Choices such as Tailscale, Python/FastAPI, SQLite, polling, containers or a particular host remain profile-specific and non-normative.

Validate the smallest useful vertical slice:
- One logical Control Plane and at least two Workers.
- One client and a small allowlisted test Executor catalogue.
- Task submission, deterministic placement, Claim/Lease, execution, Artifact return and status retrieval.
- Mandatory failure injection and recovery behavior.
- At least two independently developed implementations, tested in both Control Plane/Worker directions for the common profile.

Exit gate:
- Interoperability and failure tests pass against the accepted contracts.
- Security limitations, operational burden and unsupported cases are documented.
- A separate owner go/no-go authorizes any implementation or infrastructure work.

## Phase 5 — MVP Release Decision

Release consideration requires the MVP Definition of Done in the scope document: accepted contracts, executable conformance, two independent implementations, cross-implementation workflow, failure-injection evidence, repeatable operations documentation and explicit residual-risk disclosure.

MVP does not imply production high availability, federation, arbitrary workload support, exactly-once side effects or universal external-resource fencing.

## Deferred beyond MVP

- Federation and cross-domain delegation.
- Multiple active Control Planes and consensus.
- Predictive/ML scheduling and complex fairness policies.
- General shell/script execution.
- Distributed filesystem, CPU/RAM aggregation, live migration and GPU memory pooling.
- Cross-resource transactions and universal resource fencing.
- Public marketplace, billing and enterprise multi-tenancy.
- Deep framework-specific Agent integrations.

These items require separate product justification and design review; they are not implicit follow-on commitments.

## Issue sequencing

- #1 Design Foundation — closed/accepted.
- #2 Node inventory — deployment-specific optional evidence; not a blocker for generic core contracts.
- #3 Private network validation — reference-profile research; not a product transport mandate.
- #4 Threat model — cross-cutting security input; must be reconciled with the Security and Execution contracts.
- #5 Core specifications — current core-contract review and acceptance work.
- #6 Control-plane/storage validation — defer until the generic contracts identify concrete profile requirements.
- #7 Agent integration — optional generic client boundary; framework-specific research is not an MVP blocker.
- #8 Technical spike — blocked until Phases 1–4 have evidence and separate explicit owner approval.
- #9 Duplicate technical-spike issue — closed as duplicate of #8.
- #10 Minimal MVP system specifications — five required contracts only; depends on #4 and #5.
- #11 Executable conformance and interoperability baseline — depends on accepted core/system contracts and the MVP profile.

## Change and authorization rule

A phase is not complete because documents exist. It requires review evidence, explicit owner acceptance, conformance criteria and recorded residual risks. Runtime code, service installation, device/network changes and technical spikes require separate explicit authorization.
