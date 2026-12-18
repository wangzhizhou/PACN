# PACN MVP Cross-Specification Review

- Document ID: PACN-MVP-CROSS-SPEC-REVIEW
- Version: 0.1.0
- Status: **Draft — review evidence, not owner acceptance**
- Date: 2026-12-18
- Review baseline: Node v0.1.13; Capability v0.1.8; Task v0.1.22; Common Error Model v0.1.4; Security v0.1.0; Scheduling v0.1.0; Execution v0.1.0; Communication v0.1.0; Artifact v0.1.0; Conformance Harness v0.1.0.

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
- Status: **Open**
- Evidence: Conformance Harness v0.1.0 lists only Node, Capability, Task and Common Error Model profiles; it does not yet define a full MVP profile containing Security, Scheduling, Execution, Communication and Artifact.
- Required action: Add a pinned full-contract MVP profile and make its exact specification versions explicit.

### CS-004 — Wire binding and authentication representation are intentionally unresolved

- Severity: Blocking for independent wire interoperability; not a semantic authority conflict
- Status: **Open — MVP Protocol Profile work**
- Evidence: Communication v0.1.0 intentionally leaves serialization, transport, cryptographic algorithms and endpoint binding to a profile. Security v0.1.0 leaves credential encoding and cryptographic details to a profile.
- Required action: Select one interoperable message encoding, transport/security binding, principal/Node identity binding, error envelope, endpoint convention and compatibility negotiation behavior. These choices must preserve Security and Communication semantics.

### CS-005 — Artifact interoperability bounds are profile-level decisions

- Severity: Blocking for independent Artifact interoperability
- Status: **Open — MVP Protocol Profile work**
- Evidence: Artifact v0.1.0 requires finite size, concurrency, duration and retention bounds, but the exact values, digest suite, transfer identity and interrupted-transfer policy are profile-selected.
- Required action: Pin digest algorithm, byte limits, concurrent transfer limits, duration, retention classes, upload completion/idempotency and recovery behavior.

### CS-006 — Scheduling and Execution profile values are not yet pinned

- Severity: Blocking for reproducible MVP interoperability
- Status: **Open — MVP Protocol Profile work**
- Evidence: Scheduling v0.1.0 defines deterministic selection and bounded admission but leaves configured limits and selected optional behavior to the profile. Execution v0.1.0 defines enforceable launch semantics but does not prescribe a portable Executor catalogue or concrete host isolation level.
- Required action: Pin the MVP scheduling policy/limits, minimum Executor set, parameter contracts, resource units and required isolation declaration. Platform-specific enforcement remains implementation-specific but cannot be silently downgraded.

### CS-007 — Human-readable semantic vectors are not executable fixtures

- Severity: Blocking for a conformance claim; not a blocker to completing protocol design
- Status: **Open — Conformance baseline work**
- Evidence: The matrix currently provides requirement-to-scenario/vector references only. The Conformance Harness explicitly rejects treating human-readable vectors as executed tests.
- Required action: Define a versioned MVP fixture manifest and convert all profile MUST requirements, including safety-critical failure/recovery cases, into machine-executable fixtures. Missing fixtures must remain incomplete, not pass.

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

**MVP Protocol Profile v0.1.0 now exists as a candidate Draft. Not yet ready for MVP Protocol Design Acceptance.**\n\nThe remaining work is to remove wire-schema and operational-profile ambiguity, build the machine-readable fixture manifest design, and complete a final independent-implementer walkthrough.

The semantic authority model is coherent enough to stop adding new general-purpose specifications. Remaining work is profile selection, conformance packaging and one final consistency pass. No separate registry, monitoring, message-broker, distributed-database or general filesystem specification is justified by the reviewed MVP workflow.

This review is Draft evidence only. It does not accept any specification or authorize runtime, device, network or infrastructure changes.
