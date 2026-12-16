# PACN Design-First Roadmap

- Baseline date: 2026-12-16
- Design Foundation: v1.0 Accepted
- Current phase: Phase 1 — Core Specifications
- Runtime implementation: **not authorized**

## Delivery principles

- PACN is a general-purpose private heterogeneous compute network.
- Design artifacts and normative Specifications are the primary product outputs; implementations validate them.
- Specifications define the contracts independent implementations must follow.
- A reference implementation is replaceable and must conform to the Specifications.
- Conformance Tests validate observable behavior and interoperability, not merely internal unit tests.
- Security, trust, privacy and failure semantics are cross-cutting design concerns from the beginning.
- Issues are bounded units of work; research, specification design, deployment validation and implementation must be clearly distinguished.
- Phase transitions require evidence and explicit project-owner approval.

## Phase 0 — Design Foundation (Accepted)

Completed:
- Product positioning and implementation independence confirmed.
- Specifications established as the primary normative contracts.
- Conformance-based interoperability requirement confirmed.
- Core specification sequence Node → Capability → Task confirmed.
- Design Foundation v1.0 accepted and repository governance alignment applied.

Exit status: **Accepted**. This does not accept ADRs or authorize runtime implementation.

## Phase 1 — Core Specifications

**Current repository evidence (2026-12-16):** Node v0.1.12 Draft (106 requirements / 58 scenarios), Capability v0.1.7 Draft (98 requirements / 55 scenarios), and Task v0.1.8 Draft (140 requirements / 82 scenarios), Common Error Model v0.1.0 Draft, and Conformance Harness v0.1.0 Draft have been created. The semantic vector package v0.7.0 contains 104 vectors referencing 68/366 normative requirements (18.6%); the requirement coverage matrix confirms all 366 requirements have conformance scenarios, but full executable fixture coverage remains incomplete. All remain subject to cross-specification review and explicit owner acceptance.

Design, review and publish the following normative specifications in dependency order:

1. **Node Specification**
   - Node identity, registration and onboarding.
   - Roles, lifecycle, status and availability.
   - Node policy boundaries and identity provenance.
2. **Capability Specification**
   - Extensible capability identifiers and value semantics.
   - Static facts versus dynamic observations.
   - Provenance, freshness, confidence and state distinctions.
   - Resource and specialized capability representation.
3. **Task Specification**
   - Task envelope, requirements, inputs and outputs.
   - Task lifecycle and state transition rules.
   - Errors, cancellation, idempotency, retries and uncertain outcomes.
   - Compatibility/version negotiation requirements.

Deliverables:
- Three reviewed, versioned normative specification drafts.
- Requirement identifiers and traceability.
- Initial schemas/IDLs only where semantics are sufficiently stable.
- Edge cases, failure scenarios and acceptance criteria.

Exit gate:
- Owner accepts all three specifications.
- Cross-specification dependencies and terminology are consistent.
- No unresolved ambiguity blocks independent implementations.
- Conformance scenarios are defined for the core contracts.

## Phase 2 — System Specifications and Cross-Cutting Design

Design the supporting contracts after the core vocabulary is stable:

- Scheduling Specification.
- Execution Specification.
- Communication Specification.
- Security and Trust Specification.
- Artifact and Observability Specifications.
- Agent Client / Adapter integration contract.

Security and trust are reviewed throughout Phase 1 and Phase 2; this phase consolidates them into explicit normative requirements.

Deliverables:
- System-level specifications and linked schemas.
- Threat model, authorization model and execution policy.
- Failure, recovery and compatibility matrices.
- Updated ADRs with explicit product/design versus implementation-profile classification.

Exit gate:
- Owner accepts the required system specifications.
- Critical security requirements are normative and testable.
- End-to-end logical flows and failure behavior are defined.

## Phase 3 — Conformance and Interoperability

Define how independent implementations prove compatibility.

Scope:
- Specification, role and optional profile conformance levels.
- Positive, negative, boundary and failure test vectors.
- Protocol/schema compatibility and version negotiation.
- Cross-language and cross-platform interoperability scenarios.
- Reference test harness requirements without binding the product to one language.

Representative validation scenarios:
- Independently implemented Control Plane and Worker.
- Different programming languages and runtime environments.
- Windows, macOS and Linux; x86-64 and ARM64.
- Partial/unknown capability data and stale observations.
- Worker disconnect, duplicate delivery, cancellation and uncertain completion.
- Authorization denial and untrusted task inputs.

Exit gate:
- Conformance requirements are accepted.
- Independent implementations can be tested without relying on reference-implementation internals.
- At least one independent interoperability exercise is specified; actual execution requires a later approved validation plan.

## Phase 4 — Reference Profile and Deployment Validation

Select and validate one or more concrete deployment profiles without changing PACN's generic contracts.

Deployment-specific research may include:
- Node inventory and suitability (Issue #2).
- Network overlay and connectivity options (Issue #3).
- Control-plane host, database durability and artifact storage (Issue #6).
- Agent integration feasibility and adapter options (Issue #7).

Technology choices such as Tailscale, Python/FastAPI, SQLite, psutil, polling, containers or a particular host belong here or in implementation-profile ADRs. They are not universal product requirements.

Exit gate:
- A documented reference profile satisfies the accepted Specifications.
- Deployment-specific constraints and unsupported cases are explicit.
- Security, operations, backup/restore and rollback plans are reviewed.

## Phase 5 — Explicitly Authorized Technical Spike

Issue #8 may propose a minimal vertical slice only after Phases 1–4 have sufficient approved design and validation evidence.

A spike requires a separate explicit owner go/no-go decision and must define:
- Allowlisted non-sensitive task and test environment.
- Exact platforms and components in scope.
- Measurable pass/fail criteria.
- Security boundaries, logs/artifacts and failure injection.
- Cleanup and rollback.

This roadmap does not itself authorize the spike.

## Phase 6 — Reference Implementation

Only after a separate implementation authorization:
1. Implement protocol models and conformance tests.
2. Implement selected control-plane and Worker roles.
3. Implement scheduling and task lifecycle behavior.
4. Add approved executors and isolation.
5. Add artifact, observability and recovery behavior.
6. Add optional Agent adapters and deployment packaging.

Each implementation increment requires a bounded issue linked to the applicable Specification and conformance tests.

## Issue mapping and sequencing

- **#1** Design Foundation review — accepted by owner; repository alignment completed.
- **#2** Generic node roles and optional inventory onboarding — deployment-profile evidence, not a prerequisite for the generic Node/Capability specifications.
- **#3** Private network connectivity — implementation-profile validation; does not define the mandatory PACN transport.
- **#4** Threat model and safe task execution — cross-cutting design input for the core and system specifications; continue before any execution implementation.
- **#5** Task protocol/capability/lifecycle — redesign its deliverable around the Node, Capability and Task Specifications and their conformance scenarios.
- **#6** Control-plane host, SQLite and artifact strategy — reference-profile validation, not product architecture authority.
- **#7** Agent integration boundary — optional client/adapter system specification and reference integration research.
- **#8** Technical spike — blocked until design, conformance, security and deployment gates are satisfied and owner approval is explicit.

## Phase transition rule

A phase transition requires:
- Linked deliverables reviewed and accepted by the owner.
- Evidence and unresolved assumptions recorded.
- Relevant Specifications and ADRs updated without conflating their authority.
- Conformance criteria defined for externally observable behavior.
- Remaining risks listed with an explicit owner decision.
- No unresolved critical security blocker.
- Explicit owner authorization for any technical spike, infrastructure change or runtime implementation.
