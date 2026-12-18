# PACN Specifications

This directory contains the normative protocol contracts for independent PACN implementations.

**Current status:** Design Foundation v1.0 is Accepted. Node, Capability, Task and the shared Common Error Model remain Draft and are not yet accepted. Security, Scheduling, Execution, Communication, and Artifact now have initial Draft contracts; they are not accepted implementation authority. The MVP v1 boundary is proposed in [MVP v1 Scope & Acceptance Criteria](../roadmap/mvp-v1-scope-and-acceptance.md).

## Core specifications

| Specification | Version | Status | Responsibility |
|---|---:|---|---|
| [Node](node-specification.md) | 0.1.13 | Draft | Domain-scoped identity, enrollment, roles, lifecycle, operational status and participation boundary |
| [Capability](capability-specification.md) | 0.1.8 | Draft | Namespaced capability vocabulary, typed values, provenance, freshness, state and matching semantics |
| [Task](task-specification.md) | 0.1.22 | Draft | Task submission, requirements, attempts, claims/leases, lifecycle, retry, cancellation, errors and results |
| [Common Error Model](common-error-model.md) | 0.1.4 | Draft | Shared error categories, validation phases, and primary/secondary cause semantics |

## Required MVP system specifications

| Specification | Version | Status | Responsibility |
|---|---:|---|---|
| [Security](security-specification.md) | 0.1.0 | Draft | Principal taxonomy, authentication, credentials, authorization decisions, revocation and audit |
| [Scheduling](scheduling-specification.md) | 0.1.0 | Draft | Domain-local eligibility, deterministic placement, bounded admission and Claim Authority handoff |
| [Execution](execution-specification.md) | 0.1.0 | Draft | Executor catalogue, validation, launch gate, isolation, resource enforcement and process evidence |
| [Communication](communication-specification.md) | 0.1.0 | Draft | Message envelope, authenticated identity/audience binding, correlation, compatibility, integrity, replay and duplicate semantics |
| [Artifact](artifact-specification.md) | 0.1.0 | Draft | Immutable identity, references, integrity, authorization, bounded transfer, Task result binding and retention |

Security and Execution drafts establish only the minimum semantic contracts needed to close the Task launch boundary. They do not define wire formats, cryptographic suites, platform-specific sandbox implementations or a runtime deployment. Observability requirements remain deliberately minimal and are embedded in the relevant contracts. Agent integration is a generic client boundary, not a required framework-specific system contract.

## MVP interoperability profile

| Profile | Version | Status | Responsibility |
|---|---:|---|---|
| [MVP Protocol Profile](mvp-protocol-profile.md) | 0.1.0 | Draft | Pinned nine-contract interoperable binding for HTTPS/mTLS, JSON control messages, Artifact transfer, deterministic scheduling and minimum Executors |
| [Cross-Specification Review](../reviews/mvp-cross-specification-review.md) | 0.1.0 | Draft | Authority-boundary review, profile blockers and protocol design acceptance entry criteria |

The machine-readable binding is [mvp-protocol-v1.schema.json](../schemas/mvp-protocol-v1.schema.json); the [MVP v1 fixture plan](../conformance/mvp-v1-fixture-plan.json) maps all normative requirements to planned fixture files.

[MVP Protocol Design Readiness Assessment](../reviews/mvp-protocol-design-readiness-assessment.md) — ready for owner acceptance review; L2/L3 not awarded.

## Conformance specifications

| Specification | Version | Status | Responsibility |
|---|---:|---|---|
| [Conformance Harness](../conformance/conformance-harness-specification.md) | 0.1.4 | Draft | Fixture packaging, test adapter, runner behavior, coverage and reporting |
| [Requirement Coverage Matrix](../conformance/requirement-coverage-matrix.md) | 0.1.43 | Draft | Requirement-to-scenario/vector coverage and implementation test gaps |

[Core semantic conformance vectors v1.33.0](../conformance/core-semantic-test-vectors.md) currently contains 379 human-readable cases. These are not machine-executable fixtures and do not establish implementation conformance.

## Dependency and authority

Design Foundation v1.0 (Accepted)
→ Node / Capability / Task / Common Error Model
→ Security / Scheduling / Execution / Communication / Artifact
→ Executable Conformance
→ Independent Interoperability

The sequence expresses semantic dependencies. Security review is cross-cutting. Specifications define portable behavior; architecture and deployment profiles must not override them.

## Contract boundaries

- Node defines domain-scoped Node identity, assigned roles, administrative lifecycle and scoped operational observations.
- Capability defines identifiers, value semantics, provenance, freshness and matching outcomes. Capability claims never grant authority.
- Task defines logical task identity, submission semantics, attempts, claims/leases, state transitions, retry safety, cancellation, errors and results.
- Security defines principal taxonomy, authentication, credential lifecycle and authorization decisions.
- Scheduling defines candidate selection and ranking. Capability match and Node eligibility are inputs, not scheduling algorithms.
- Execution defines executor catalogues, isolation and enforcement mechanisms. Task contracts declare requirements and observable outcomes.
- Communication binds messages to authenticated peers and operation audiences, and defines correlation, compatibility, integrity, replay, duplicate, timeout and delivery-uncertainty semantics without changing application authority.
- Artifact defines immutable artifact identity, references, integrity, operation-scoped access, bounded transfer, Task result binding, retention and deletion semantics.

## Implementation independence

No specification requires a programming language, database, serialization format, transport, API framework, operating system, container runtime or deployment topology. Any future machine-readable schema or protocol binding is subordinate to normative semantics.

Independent implementations must demonstrate conformance through externally observable behavior and interoperability tests. Passing private unit tests of one reference implementation is insufficient.

## Active adversarial review

[Claim, Worker Recovery, and External Resource Fencing Review](../reviews/claim-recovery-and-external-fencing-review.md) records cross-domain authority, partition recovery and downstream resource-fencing gaps. These are handled within the relevant future system contracts; they do not silently expand the MVP into federation or universal external fencing.

## Review and acceptance

- Draft requirements are proposals until explicitly accepted by the project owner.
- Acceptance of an individual design decision does not accept an entire specification.
- A specification is not stable implementation authority while unresolved ambiguity blocks independent implementations.
- Requirement and scenario IDs are stable review references; revisions must preserve traceability.
- Runtime implementation, device/network changes and technical spikes require separate authorization.
