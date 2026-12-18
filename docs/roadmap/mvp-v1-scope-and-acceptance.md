# PACN MVP v1 — Scope and Acceptance Criteria

- Document ID: PACN-MVP-SCOPE
- Version: 0.1.0
- Status: **Proposed baseline — pending owner acceptance**
- Date: 2026-12-18
- Authority: subordinate to the accepted Design Foundation and normative Specifications

## 1. MVP outcome

PACN MVP v1 demonstrates that independently implemented components can securely exchange and execute a small, bounded class of tasks across heterogeneous Workers in one administrative domain.

**Success definition:** one client submits an authorized task; one Control Plane selects an eligible Worker; the Worker claims and executes an allowlisted Executor; the result is returned as a verifiable Artifact reference; failures and uncertain outcomes are handled without silently duplicating side effects; and a second independent implementation can interoperate using only the published contracts.

MVP proves the protocol and the smallest useful end-to-end workflow. It is not a production-scale cluster manager.

## 2. Scope boundary

### In scope

- One administrative domain and one logical Control Plane.
- Multiple independently enrolled Nodes; at least two Workers in the validation deployment.
- Node identity, enrollment, lifecycle, roles and revocation.
- Namespaced capability reporting, freshness and deterministic requirement matching.
- Task submission, inspection, cancellation, attempts, claims/leases, results and explicit uncertain outcomes.
- Deterministic capability-filter scheduling; no optimization or learning algorithm.
- Explicit client/Agent, service and Node principals; authentication, authorization, credential lifecycle and audit essentials.
- A small allowlisted Executor catalogue with validated parameters and bounded resource use.
- Authenticated, versioned message exchange with integrity and replay/duplicate handling.
- Artifact references, integrity verification, access control and bounded transfer.
- Worker disconnect/restart recovery, stale-attempt rejection and safe reconciliation.
- Machine-executable conformance fixtures and a runner/adaptation boundary.
- Cross-implementation interoperability testing.
- Minimal operational status, structured events and reproducible deployment documentation.

### Explicitly out of scope

- Multiple administrative domains, federation and delegated cross-domain execution.
- Multiple active Control Planes, consensus or high availability.
- Global/distributed scheduling, predictive or ML-based placement, complex priority/fairness policy.
- Arbitrary shell, unrestricted scripts, privileged host operations or general remote desktop control.
- General-purpose container orchestration or a Kubernetes replacement.
- Distributed filesystem, CPU/RAM aggregation, live process migration or GPU memory pooling.
- Exactly-once execution claims for arbitrary side effects.
- Cross-resource distributed transactions or universal external-resource fencing.
- Public multi-tenant marketplace, billing and enterprise policy administration.
- Deep in-process integration with any particular Agent framework. Clients use a generic contract; adapters are optional.
- Mandatory use of a particular language, database, transport, serialization, OS, network overlay or container runtime.

## 3. Minimal end-to-end workflow

1. An administrator enrolls a Node and assigns its roles and policy.
2. A Worker authenticates, reports current capabilities and periodically refreshes observations.
3. An authorized client submits a task with a declared task class, bounded parameters, capability requirements and side-effect/retry semantics.
4. The Control Plane authenticates and authorizes the request, validates it, and records the Task.
5. The Scheduler filters eligible Workers using fresh capability evidence and deterministic rules.
6. The selected Worker obtains a Claim/Lease from the authoritative Control Plane.
7. Immediately before execution, the Worker verifies the Claim is current and locally enforces the approved Executor policy and resource limits.
8. The Worker executes in a bounded workspace, reports progress and publishes output as an Artifact with integrity metadata.
9. The client retrieves task state, logs permitted by policy, and result references.
10. On cancellation, disconnect, expiry or restart, the system reconciles the Attempt. It rejects stale results and does not blindly retry an operation whose side-effect outcome is unknown.

## 4. Required system contracts

The existing Node, Capability, Task and Common Error Model contracts remain the semantic foundation. MVP adds only the system contracts needed to close the workflow:

| Contract | Minimum normative content | MVP exit evidence |
|---|---|---|
| Security | Principal types; enrollment and credential binding; authentication; action/resource-scoped authorization; revocation; least privilege; audit | Positive and negative authorization vectors; revoked credentials cannot regain access |
| Scheduling | Eligibility inputs; deterministic candidate filtering/selection; concurrency/admission limits; Claim Authority; lease integration; retry eligibility | Same inputs produce defined outcomes; no claim overlap for one Attempt |
| Execution | Executor identity/catalogue; parameter validation; workspace and process lifecycle; resource limits; containment evidence; restart/quarantine behavior | Only allowlisted tasks run; unsupported isolation is rejected, not silently downgraded |
| Communication | Message envelope; identity binding; version negotiation; request correlation; integrity; replay/duplicate handling; timeout/error semantics | Two implementations exchange the same contract messages and handle duplicates consistently |
| Artifact | Artifact identity/reference; content integrity; access control; bounded transfer; retention and unavailable-store behavior | Input/output round-trip verifies integrity and denies unauthorized access |

Observability is deliberately kept small and embedded in these contracts: stable correlation identifiers, essential lifecycle/security events, timestamps, outcome and error classification. A separate observability platform is not required.

Agent integration is a thin client boundary, not a separate orchestration system or mandatory framework-specific specification for MVP.

## 5. Safety and recovery requirements

MVP must preserve these invariants:

- Capability claims and network membership never grant execution authority.
- Node identity remains an independent participation and authorization boundary.
- A Node role does not prove OS-level isolation between processes on the same host.
- Claim/Lease authority and expiry semantics remain those defined by the Task contract; Grace Period never extends execution authority.
- Lease expiry, cancellation request or network loss does not prove a process stopped or a side effect did not occur.
- A stale Worker/Attempt cannot publish an authoritative result after a newer generation supersedes it.
- If execution completion is uncertain, the Task remains explicitly uncertain until reconciled. Retry is allowed only when the declared idempotency/side-effect contract makes it safe.
- Without resource-level fencing enforced by the external resource, PACN MUST NOT claim that an internal Claim Generation fences that resource. Use idempotency, conditional operations, reconciliation or manual review where appropriate.
- If the required isolation or authorization evidence is unavailable, fail closed.

## 6. Minimal Executor catalogue

The first validation profile should include only deterministic, non-sensitive test Executors, for example:

- pacn:executor/self-test — reports Worker identity and a bounded health result.
- pacn:executor/test-suite — runs a packaged, allowlisted conformance test bundle.
- pacn:executor/file-transform — performs a narrowly defined transformation on explicitly supplied input artifacts.

These are candidate MVP profile entries, not universal required Executor names. No generic shell or arbitrary command-string Executor is included. Each Executor must declare parameter schema, input/output contract, side effects, resource limits, isolation requirement and retry safety.

## 7. Conformance and interoperability

Human-readable semantic vectors are design review material; they are not executable test results.

MVP conformance requires:

- A versioned manifest identifying the Specifications, profiles and fixtures under test.
- Machine-readable fixtures for every MVP MUST requirement and every safety-critical SHOULD that is promoted to a gate.
- A runner/adaptation interface that tests externally observable behavior without requiring a particular implementation language or internal architecture.
- Distinct outcomes: pass, fail, unsupported, invalid test setup and execution error. Not-run is never pass.
- Traceability from Requirement ID → Scenario ID → Fixture ID → execution report.
- Reproducible reports identifying implementation, contract versions, fixture set and test environment.
- At least two independently developed implementations. At minimum, test Control Plane A with Worker B and Control Plane B with Worker A for the agreed common profile. Shared libraries or copied runtime logic do not count as independent implementations.

MVP conformance does not mean every optional feature or every possible platform is supported. Implementations declare the same required MVP profile before interoperability results are compared.

## 8. Mandatory failure-injection cases

1. Worker exits before Claim.
2. Worker exits after Claim but before Executor start.
3. Worker disconnects while execution may be running.
4. Worker completes but disconnects before result publication.
5. Lease renewal races with expiry, revocation or supersession.
6. Old Worker reconnects after a newer Attempt generation is active.
7. Duplicate task submission and duplicate message delivery.
8. Client or Worker credential is revoked.
9. Artifact store is unavailable during input fetch or output publication.
10. Control Plane restarts during queued, claimed and completed task states.
11. Required capability evidence is missing, stale or contradictory.
12. Executor exceeds a declared resource/output limit or cannot enforce its required isolation.

For every case, the expected state, authority, retry decision and externally observable result must be specified and tested.

## 9. Delivery gates

| Gate | Deliverable | Exit criteria |
|---|---|---|
| G0 — Scope baseline | This document and aligned roadmap/issues | Owner accepts MVP boundary and non-goals |
| G1 — Core contract review | Node, Capability, Task, Common Error Model | Cross-spec authority review closed; exact versions included in the MVP Protocol Design Acceptance package; owner accepts or requests versioned revisions |
| G2 — Minimal system contracts | Security, Scheduling, Execution, Communication, Artifact and MVP Protocol Profile | Normative requirements, failure behavior, profile bindings, wire schemas and fixture plan reviewed; no unresolved profile-level Blocker/Major finding; owner accepts or requests versioned revisions |
| G3 — Executable conformance | Fixtures, runner contract, reports | MVP MUST requirements executable; test outcomes and traceability reliable |
| G4 — Reference profile | Deployment profile and threat/risk review | One reproducible profile meets contracts; technology choices remain non-normative |
| G5 — Interoperable vertical slice | Two independent implementations | Required workflow and failure-injection suite pass cross-implementation |
| G6 — MVP release decision | Evidence pack and limitations | Owner reviews residual risks, supported profile, operational burden and explicitly accepts release scope |

A gate is not passed by document creation alone. Owner acceptance is explicit. Runtime implementation and infrastructure changes remain separately authorized work.

## 10. MVP Definition of Done

MVP v1 is ready for release consideration only when:

- All required contracts are accepted and versioned.
- Every MVP MUST requirement maps to a fixture and an execution result.
- The common profile is implemented by at least two independent implementations.
- Cross-implementation task submission, scheduling, execution, artifact retrieval and error handling work.
- All mandatory failure-injection cases produce the specified safe behavior.
- Unauthorized actions are denied; revocation and stale-attempt handling are demonstrated.
- No arbitrary shell or unbounded executor is exposed.
- Deployment, upgrade, backup/restore, recovery and cleanup procedures are documented and repeatable.
- Known limitations and residual risks are published; no unsupported guarantee (exactly-once, universal fencing, high availability or cross-domain trust) is claimed.

## 11. Current baseline and next work

As of 2026-12-18, the repository has Draft Node v0.1.13, Capability v0.1.8, Task v0.1.22, Security v0.1.0, Scheduling v0.1.0, Execution v0.1.0, Communication v0.1.0, Artifact v0.1.0 and Common Error Model v0.1.4 contracts, plus MVP Protocol Profile v0.1.0 Draft; 544 normative requirements, 303 specification conformance scenarios and 379 human-readable semantic vectors are represented in the current documentation baseline. All five required MVP system specifications now have initial Drafts. All 544 normative requirements have at least one human-readable semantic vector; these vectors are not yet machine-executable fixtures. These are traceability/review counts, not executable test coverage or conformance results.

The documentation package is ready to enter MVP Protocol Design Acceptance review. The consolidated evidence is in [MVP Protocol Design Readiness Assessment](../reviews/mvp-protocol-design-readiness-assessment.md), with the exact contract set, [MVP Protocol Profile](../specifications/mvp-protocol-profile.md), [wire schema](../schemas/mvp-protocol-v1.schema.json), [cross-specification review](../reviews/mvp-cross-specification-review.md) and [machine-readable fixture plan](../conformance/mvp-v1-fixture-plan.json).

Next work:

1. Owner reviews and accepts the exact G1/G2 contract and profile versions, or requests specific versioned revisions.
2. Complete the L2 scenario-quality audit for all 303 specification scenarios; do not infer L2 from reference coverage.
3. Materialize the 316 planned fixture files and execute all 536 MUST/MUST NOT requirements under the Phase 4 conformance work.
4. Validate two independent implementations against the same profile and run cross-implementation failure/recovery tests in the later interoperability phase.

No additional general-purpose specification is planned unless the owner review identifies a concrete normative gap. Do not begin runtime implementation, install services, change devices/network settings or run a technical spike under this scope document alone.

Do not begin runtime implementation, install services, change devices/network settings or run a technical spike under this scope document alone.
