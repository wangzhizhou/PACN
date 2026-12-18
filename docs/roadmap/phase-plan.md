# PACN Design-First Roadmap

- Baseline date: 2026-12-18
- Design Foundation: v1.0 Accepted
- MVP target: v1; scope and protocol baseline owner-accepted on 2026-12-18
- Runtime implementation: **not authorized**
- Current stage: all nine contracts and MVP Protocol Profile v0.1.0 are accepted as the MVP v1 baseline. Phase 4 executable-conformance tooling is in progress; L2/L3 and implementation conformance are not claimed.

## Delivery principles

- Specifications define portable semantics; the MVP Protocol Profile selects one interoperable binding without rewriting those semantics.
- Prefer the smallest reliable contract that closes the MVP workflow. Add no new subsystem specification without a demonstrated gap.
- Requirement/vector reference coverage is traceability only, not executable coverage or conformance.
- Phase transitions require review evidence and explicit owner acceptance.
- Runtime code, device/network changes, service installation and technical spikes require separate explicit authorization.

## Phase 0 — Design Foundation (Accepted)

Product positioning, implementation independence, specification authority, conformance-based interoperability and the Node → Capability → Task sequence are accepted. This acceptance does not accept Draft specifications or authorize implementation.

## Phase 1 — Core Specifications (Draft review)

| Contract | Version | Status | Requirements |
|---|---:|---|---:|
| Node | 0.1.13 | Accepted | 106 |
| Capability | 0.1.8 | Accepted | 98 |
| Task | 0.1.22 | Accepted | 168 |
| Common Error Model | 0.1.4 | Accepted | 22 |
| **Total** | | | **394** |

Exit gate:
- Node, Capability, Task and Common Error Model have no unresolved authority or lifecycle ambiguity blocking independent implementations.
- Identity, freshness, claims/leases, retry/reconciliation and error precedence are mutually consistent.
- Owner accepts the exact versions.

## Phase 2 — Minimal MVP System Specifications (initial Drafts complete)

Only five system contracts are required:

| Contract | Version | Status | Requirements |
|---|---:|---|---:|
| Security | 0.1.0 | Accepted | 24 |
| Scheduling | 0.1.0 | Accepted | 28 |
| Execution | 0.1.0 | Accepted | 32 |
| Communication | 0.1.0 | Accepted | 26 |
| Artifact | 0.1.0 | Accepted | 40 |
| **Total** | | | **150** |

Exit gate:
- Security, Scheduling, Execution, Communication and Artifact authority boundaries are explicit.
- Security launch authorization, Claim Authority, stale Worker recovery, delivery uncertainty, Artifact integrity and input preflight are consistent.
- Common Error Model mappings preserve shared categories and domain-specific detail.
- Owner accepts the exact versions.

## Phase 3 — MVP Protocol Profile and cross-specification review (Accepted)

Current artifacts:
- [MVP Protocol Profile v0.1.0](../specifications/mvp-protocol-profile.md) — candidate HTTPS/mTLS + JSON control-message binding, streamed Artifact content, finite limits, FIFO scheduling and two minimal Executors.
- [Machine-readable wire schema](../schemas/mvp-protocol-v1.schema.json) — envelope, references, operation payloads, errors and transfer headers.
- [MVP Cross-Specification Review](../reviews/mvp-cross-specification-review.md) — authority review and acceptance entry criteria.
- [MVP Protocol Design Readiness Assessment](../reviews/mvp-protocol-design-readiness-assessment.md) — ready for owner acceptance review; L2/L3 not awarded.
- [Artifact Specification v0.1.0](../specifications/artifact-specification.md) and [Communication Specification v0.1.0](../specifications/communication-specification.md).

Exit gate — **MVP Protocol Design Acceptance** (passed by explicit owner decision on 2026-12-18):
- All nine contracts and the Common Error Model are pinned to exact versions.
- Every profile-level transport, authentication, identifier, operation, error, deadline, retry, Artifact, Scheduling and Execution value is deterministic.
- Cross-spec review has no unresolved blocking authority conflict.
- Machine-readable operation schemas match profile prose.
- A machine-readable fixture plan maps every requirement in the profile to scenarios, vectors and planned fixture files.
- Safety-critical expected outcomes and residual limitations are explicit.
- Owner explicitly accepted the exact profile and specification set; see the readiness assessment acceptance record.

This gate accepts protocol design only. It does not prove implementation conformance or authorize PACN runtime changes.

## Phase 4 — Executable Conformance (In Progress)

Following owner acceptance, materialize the fixture plan as versioned machine-readable fixtures. Test-only Runner/Adapter and fixture implementation are explicitly authorized.

Minimum outputs:
- Fixture package manifest pinning exact Specification and profile versions.
- Fixtures for every profile MUST requirement, including launch authorization, revocation, stale claim, duplicate/replay, uncertain delivery, Artifact integrity, preflight and partial-failure recovery.
- Language-neutral test adapter and deterministic runner.
- Requirement → scenario → vector → fixture → execution result traceability.
- Reports with pass, fail, unsupported, error and incomplete outcomes; not-run is never pass.

Exit gate:
- Every profile MUST requirement has at least one executed fixture or an explicitly owner-approved exclusion.
- No unsupported or unexecuted mandatory behavior is counted as pass.

## Phase 5 — Reference Deployment Profile and Interoperability Validation

Define one small reproducible deployment profile. Technology choices such as a particular overlay network, language, database, container runtime or process supervisor remain implementation/profile-specific unless required by the accepted protocol profile.

Validate:
- One logical Control Plane and at least two Workers.
- One client and the allowlisted MVP Executors.
- Task submission, deterministic placement, Claim/Lease, Execution, Artifact return and status retrieval.
- Mandatory failure injection and recovery.
- At least two independently developed implementations tested in both Control Plane/Worker directions.

Exit gate:
- Cross-implementation workflow and mandatory failure tests pass.
- Security limitations, operational burden, unsupported cases and residual risks are documented.

## Phase 6 — MVP Release Decision

Release consideration requires accepted contracts/profile, executable conformance evidence, two independent implementations, interoperability and failure-injection results, repeatable operations documentation and explicit owner acceptance of residual risks.

MVP does not imply production high availability, federation, arbitrary workload support, exactly-once side effects or universal external-resource fencing.

## Deferred beyond MVP

- Federation and cross-domain delegation.
- Multiple active Control Planes and consensus.
- Predictive/ML scheduling and complex fairness.
- General shell/script execution.
- Distributed filesystem, CPU/RAM aggregation, live migration and GPU memory pooling.
- Cross-resource transactions and universal external resource fencing.
- Public marketplace, billing and enterprise multi-tenancy.
- Deep framework-specific Agent integrations.

These require separate product justification and design review; they are not implicit commitments.

## Current traceability baseline

As of 2026-12-18:
- 544 normative requirements.
- 303 specification conformance scenarios.
- 379 human-readable semantic vectors.
- All 544 requirements have at least one scenario and vector reference in the current matrix.

These are document-reference counts only. All 303 specification scenarios now map to requirements; the fixture plan contains 320 planned fixtures and zero executable fixtures. The vectors are not machine-executable tests; no implementation conformance or interoperability result is claimed.

## Authorization rule

The owner has authorized Phase 4 test-only fixtures, Runner/Adapter and conformance tooling. This does not authorize PACN runtime implementation, privileged fixture execution, production services, deployment, host/device/network changes or infrastructure work; those remain separately gated.
