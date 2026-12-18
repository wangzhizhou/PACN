# PACN MVP Cross-Specification Review

- Document ID: PACN-MVP-CROSS-SPEC-REVIEW
- Version: 0.1.1
- Status: **Draft — review evidence, not owner acceptance**
- Date: 2026-12-18
- Review baseline: Node v0.1.13; Capability v0.1.8; Task v0.1.22; Common Error Model v0.1.4; Security v0.1.0; Scheduling v0.1.0; Execution v0.1.0; Communication v0.1.0; Artifact v0.1.0; Conformance Harness v0.1.4.

## 1. Review objective

Determine whether the nine protocol contracts define a coherent, authority-safe MVP workflow and identify the remaining decisions that must be fixed by an MVP Protocol Profile before the protocol design can enter owner acceptance.

This is a documentation-level semantic review. It does not claim executable conformance, cryptographic validation, implementation interoperability or production readiness.

## 2. Reviewed workflow

The review followed the complete minimum path:

1. Node enrollment, identity, roles, lifecycle and operational evidence.
2. Capability assertion, freshness and matching.
3. Authorized Task submission and idempotency.
4. Deterministic Scheduling and bounded admission.
5. Task Claim Authority handoff and lease lifecycle.
6. Security authorization and revocation ordering.
7. Execution LaunchGate, isolation enforcement and process evidence.
8. Communication identity, correlation, replay, duplicate and timeout semantics.
9. Artifact input verification, output publication, integrity, access and retention.
10. Task result acceptance and uncertain-outcome reconciliation.

## 3. Authority-boundary findings

| Concern | Authoritative specification | Review conclusion |
|---|---|---|
| Node identity, NodeRef, lifecycle, role assignment and operational status | Node | Capability, Task, Security and Scheduling consume Node facts; they do not redefine Node identity or lifecycle. |
| Capability vocabulary, provenance, freshness and matching | Capability | Capability evidence does not grant trust, authorization, resource reservation or execution permission. |
| Task/Attempt state, claims, leases, retries, cancellation and reconciliation | Task | Task remains the lifecycle and Attempt authority; Scheduler and Artifact do not create authoritative Task outcomes. |
| Principal taxonomy, credentials, authorization, revocation and audit | Security | PrincipalRef remains distinct from NodeRef; authorization is action/resource/scope/audience-specific. |
| Candidate selection and Claim Authority handoff | Scheduling | Scheduling selects a Worker and designates the Claim Authority; it does not mint or independently supersede claims. |
| Executor definition, LaunchGate, isolation and process evidence | Execution | Launch requires current claim, Node evidence, Security decision and enforceable controls; loss of contact is not proof of process termination. |
| Message identity, audience binding, correlation, duplicate/replay and delivery uncertainty | Communication | Communication transports semantics and does not become application-state authority or infer exactly-once behavior. |
| Immutable content identity, reference, integrity, transfer and retention | Artifact | Artifact owns content availability and metadata; Task owns Attempt authority and result acceptance; references do not grant access. |
| Shared error category and primary-cause semantics | Common Error Model | Error categories remain separate from Task outcomes; Artifact detail codes supplement, not replace, core categories. |

No authority inversion was found in the reviewed MVP vertical slice. The separation of Node and Principal identity, Scheduling and Claim Authority, Security and Execution launch decisions, and Task and Artifact result authority is internally consistent.

## 4. Findings and disposition

### CS-001 — Artifact failures lacked an explicit shared error mapping

- Severity: Major
- Status: **Closed in this Draft**
- Evidence: Artifact v0.1.0 now maps Artifact conditions to Common Error Model core categories and stable Artifact detail codes. Common Error Model v0.1.4 contains the mapping.
- Resolution: authorization_denied / policy_denied, input_invalid, resource_unavailable, outcome_unknown, state_conflict, unsupported_contract, and internal_error are used without introducing competing core categories. Detail codes preserve Artifact-specific distinctions.

### CS-002 — Required Artifact input verification was not explicit at the launch boundary

- Severity: Major
- Status: **Closed in this Draft**
- Evidence: ART-REQ-040 and ART-CONF-013 require every required input Artifact to be resolved, authorized and integrity-verified before Executor initiation.
- Resolution: Missing, expired, deleted, inaccessible, unavailable or integrity-invalid inputs prevent launch and produce a pre-execution outcome. No substitute content is permitted.

### CS-003 — The Conformance Harness profile catalogue predates the required system specifications

- Severity: Major
- Status: **Closed in this Draft**
- Evidence: Conformance Harness v0.1.4 defines `pacn:mvp-protocol-v1` and points to the exact nine-contract version set in MVP Protocol Profile v0.1.0.
- Resolution: The full profile is registered without changing the semantics of the individual contracts.

### CS-004 — Wire binding and authentication representation were intentionally unresolved

- Severity: Blocking for independent wire interoperability
- Status: **Closed by MVP Protocol Profile v0.1.0**
- Evidence: The profile pins one external HTTPS/TLS 1.3 mTLS API origin and Service Principal, public discovery metadata, HTTP/1.1, UTF-8 JSON, envelope/reference schemas, X.509 SAN/EKU identity binding, P-256 CSR enrollment, per-request credential status checks, no 0-RTT, direct-message-only behavior, error envelope and exact profile negotiation.
- Resolution: The generic Security and Communication Specifications remain transport-independent; the named profile supplies one concrete binding without changing their authority semantics.

### CS-005 — Artifact interoperability bounds were profile-level decisions

- Severity: Blocking for independent Artifact interoperability
- Status: **Closed by MVP Protocol Profile v0.1.0**
- Evidence: The profile pins SHA-256, UUIDv7 Artifact/Transfer IDs, 1 GiB maximum size, two concurrent transfers per Worker, 30-minute duration, no byte-range resume, status-based recovery, durable completion semantics and explicit input/output retention floors.
- Resolution: Completion, duplicate transfer, interrupted upload, unknown outcome, integrity verification and expiry behavior have deterministic profile-level outcomes.

### CS-006 — Scheduling and Execution profile values were not pinned

- Severity: Blocking for reproducible MVP interoperability
- Status: **Closed by MVP Protocol Profile v0.1.0**
- Evidence: The profile pins strict FIFO/no head skipping, poll-order-independent selection, canonical NodeRef byte tie-break, exact CPU/memory Capability IDs and freshness, queue/active limits, idempotent Worker polling, 30-second assignment expiry, Claim acceptance/read/renewal, 60-second Claim validity, 20-second renewal target, generation fencing and zero grace. It also pins Worker Attempt event ordering, cancellation control, append-only reconciliation, two immutable Executor/task-class pairs, fixed resource budgets, parameter/input/output contracts and required isolation controls.
- Resolution: Platform-specific enforcement remains implementation-specific, but a Worker unable to enforce a required control must reject before launch.

### CS-007 — Human-readable semantic vectors are not executable fixtures

- Severity: Conformance-phase prerequisite; not a design-acceptance blocker
- Status: **Closed for design acceptance; execution deferred to Phase 4**
- Evidence: The machine-readable MVP fixture plan v0.1.0 maps all 544 requirements (536 MUST/MUST NOT, 8 optional) to 303 specification scenarios, 379 semantic vectors and 320 planned fixture files, including 17 profile-level scenarios. It records zero executable fixtures.
- Resolution: The design now has a complete fixture plan. Phase 4 must materialize and execute the fixtures; no conformance claim is made before that work.

## 5. Cross-specification invariants confirmed

The following invariants are consistent across the reviewed contracts:

- A Node is an independent participation and authorization boundary; Service/Agent Principal identity is separately defined by Security.
- Gateway (pacn:gateway) and Relay (pacn:relay) remain distinct stable Node roles; neither role grants authority by itself.
- Capability assertions and network membership never grant authorization or execution rights.
- Exactly one Claim Authority is designated for each Attempt; Scheduling cannot create competing claims.
- A valid Security launch decision is single-use and bound to one exact LaunchRef.
- Lease expiry, cancellation, Worker disconnection, Node revocation or timeout does not prove a process or external side effect has stopped.
- Message delivery, acknowledgement and timeout do not prove application success or non-execution.
- Artifact identity is immutable; a locator or reference is not authorization.
- A stale Attempt cannot publish an authoritative Task result.
- A required Artifact input is verified before launch; unavailable or invalid input prevents Executor initiation.
- Task remains authoritative for retry, reconciliation and final result state.
- Common Error Model categories do not replace Task/Attempt outcomes; retryability is determined by Task policy.

## 6. Required MVP Protocol Profile decisions

The profile must resolve, without changing generic normative authority:

1. Exact contract versions and required/optional profile features.
2. Message wire encoding, transport, endpoint shape and maximum message bounds.
3. Authenticated principal and Node identity representation, credential lifecycle and peer verification.
4. Message ID, Correlation ID, Operation Key, transfer identity and timestamp representation.
5. Error envelope fields and HTTP/transport-to-Common-Error mapping.
6. Replay retention, request deadlines, response bounds and retry limits by operation class.
7. Artifact digest algorithm, size/concurrency/duration bounds, transfer completion/recovery and retention values.
8. Scheduling queue policy, admission limits, tie-break behavior and Claim Authority designation.
9. Minimum Executor catalogue, parameter schemas, resource units and isolation requirements.
10. Profile negotiation and exact behavior for unsupported mandatory semantics.

A profile decision may select a technology or numeric bound, but it MUST NOT redefine a generic Specification's authority or weaken a normative MUST.

## 7. Entry criteria for MVP Protocol Design Acceptance

The protocol design may enter owner acceptance when all of the following are true:

- All nine core/system contracts and the Common Error Model have explicit versioned Drafts and synchronized indexes.
- CS-001 and CS-002 remain closed; no unresolved cross-specification authority conflict blocks the vertical slice.
- CS-003 through CS-006 are resolved in the MVP Protocol Profile, with every selected value justified and testable.
- The Conformance Harness identifies the full MVP profile and exact contract versions.
- A machine-readable fixture manifest design maps each profile MUST requirement to one or more fixtures; safety-critical launch, stale-claim, replay, input-integrity, Artifact publication and recovery cases have concrete expected outcomes.
- Requirement/scenario/vector/fixture traceability is internally consistent. Human-readable vectors are never counted as executed fixtures.
- Residual risks, profile exclusions and unsupported guarantees are explicit.
- The owner is presented with one consolidated acceptance package and explicitly accepts it.

Actual execution of the fixtures, two independent implementations, pairwise interoperability, deployment repeatability and release evidence remain later implementation/validation gates. They are not to be falsely claimed by design acceptance.

## 8. Current conclusion

**Ready to enter MVP Protocol Design Acceptance review. Not yet owner-accepted; L2 and L3 are not awarded.**

The profile, wire schema and fixture plan now form one pinned review package. The readiness disposition is recorded in [MVP Protocol Design Readiness Assessment](mvp-protocol-design-readiness-assessment.md). The remaining action is owner review of the exact version set and explicit acceptance or requested revisions.

The semantic authority model and selected MVP profile are coherent enough to stop adding new general-purpose specifications. The design package is ready for owner acceptance; remaining work is the owner decision, L2 scenario-quality audit and Phase 4 executable conformance. No separate registry, monitoring, message-broker, distributed-database or general filesystem specification is justified by the reviewed MVP workflow.

This review is Draft evidence only. It does not accept any specification or authorize runtime, device, network or infrastructure changes.


## Owner acceptance update — 2026-12-18

The project owner subsequently accepted the exact nine-contract set and `pacn:mvp-protocol-v1/0.1.0` as the PACN MVP v1 design baseline. The acceptance record and exact commit are maintained in [MVP Protocol Design Readiness Assessment](mvp-protocol-design-readiness-assessment.md). This review remains historical cross-specification evidence; owner acceptance does not award L2/L3 or establish implementation conformance. Phase 4 test-only fixtures and Runner/Adapter tooling are authorized; PACN runtime implementation and infrastructure changes remain unauthorized.
