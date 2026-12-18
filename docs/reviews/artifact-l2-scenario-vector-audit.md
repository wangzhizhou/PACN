# Artifact Specification L2 Scenario and Vector Review

- Audit ID: PACN-ARTIFACT-L2-REVIEW
- Date: 2026-12-19
- Specification: Artifact v0.1.0 (accepted baseline)
- Scope: 13 Artifact scenarios and 40 Artifact semantic vectors
- Status: **Individual review complete; one Major profile-boundary finding proposed; no L2 award**

## 1. Scenario dispositions

| Scenario | Disposition | Review result |
|---|---|---|
| ART-CONF-001 | Ready | Domain-scoped identity, immutable bytes and publication metadata are observable. |
| ART-CONF-002 | Ready with error assertion refinement | Exact bytes, digest algorithm/value and declared length are independently testable. Fixture should assert the Common Error Model's exact input_invalid detail codes. |
| ART-CONF-003 | Ready | Reference possession and locator knowledge do not grant metadata/content access. |
| ART-CONF-004 | Ready with authority-specific fixtures | Each Artifact operation has its own Security authorization and revocation check; audit evidence must come from the Security authority. |
| ART-CONF-005 | Clarified in Profile 0.1.1 Draft | Exact size, per-Worker concurrency, and transfer-duration reference/equality boundaries are now specified. |
| ART-CONF-006 | Ready | Interrupted transfers, aborted state, duplicate completion and replacement identities are distinguishable. |
| ART-CONF-007 | Clarified in Profile 0.1.1 Draft | ArtifactReservation, completed transfer, published ArtifactRef and Task-Authority accepted output are separate. |
| ART-CONF-008 | Ready | Task input snapshot binds immutable identity/version; locator changes do not retarget bytes and expiry yields explicit unavailability. |
| ART-CONF-009 | Ready | Retention authority, expiry, logical deletion and tombstone behavior are distinguishable. |
| ART-CONF-010 | Ready with reconciliation evidence refinement | Byte-store and metadata-store partial failures cannot be reported as completed; the Artifact Authority owns reconciliation. |
| ART-CONF-011 | Ready | Arbitrary external locator does not trigger implicit URL fetch. |
| ART-CONF-012 | Ready with error/privacy assertions | Category/detail mapping and non-disclosure must be tested separately for each failure class. |
| ART-CONF-013 | Ready | Required inputs are preflighted at LaunchGate; any unavailable/invalid input prevents process initiation. |

## 2. Vector dispositions

All 40 ART vectors were individually checked against their linked Requirement and Scenario.

| Vector range | Result | Notes |
|---|---|---|
| ART-V-001–006 | Ready | Identity, immutable content, metadata, digest, length and locator independence are testable. |
| ART-V-007–013 | Ready | Provenance, metadata minimization, reference authorization and unavailable outcomes are separated. |
| ART-V-014–019 | Ready | Operation-specific permission, publisher/consumer binding, revocation and audit evidence are represented. |
| ART-V-020–026 | Clarified in Profile 0.1.1 Draft | Size/concurrency/duration and transfer admission now have explicit boundaries; interruption and external fetch behavior are deterministic. |
| ART-V-027–031 | Clarified in Profile 0.1.1 Draft | Task Authority remains authoritative for accepted output; Artifact existence does not prove Task success or exactly-once side effects. |
| ART-V-032–036 | Ready | Retention, expiry, authorized changes, deletion and identity tombstones are testable. |
| ART-V-037–040 | Ready with explicit authority/evidence assertions | Store outage, partial persistence, error mapping and LaunchGate preflight preserve Artifact/Task/Execution authority boundaries. |

## 3. Confirmed Major finding

### ART-L2-001 — Transfer limits lacked deterministic boundary semantics

The accepted Profile declared a 1 GiB maximum size, two concurrent transfers per Worker Node, and a 30-minute transfer duration. However, it did not define the active-transfer counting interval, the duration reference instant, equality behavior at the duration deadline, or the exact concurrency release condition. ART-V-020 and ART-V-021 referred to boundaries generically, while MVP-CONF-007 covered only the size limit.

**Proposed Profile 0.1.1 binding:**
- Size is inclusive at exactly 1,073,741,824 bytes; one byte over is rejected before body acceptance.
- Concurrency counts active upload/download transfers per authenticated Worker NodeRef from accepted initiation until durable completion or confirmed abort. Two are admitted; the third is rejected. Unknown state does not release a slot.
- Duration begins at the Artifact Authority's accepted initiation instant. Completion must be durably committed strictly before start + 30 minutes; equality is expired and aborts the transfer.
- Size, concurrency and duration failures use the Common Error Model's resource_unavailable category and Artifact transfer detail, with profile HTTP statuses 413, 429 and 408 respectively.

The candidate case matrix contains exact boundary cases, including before/equal/after the 30-minute deadline. These are draft test definitions, not executed fixtures.

## 4. F-005 Artifact/Task authority boundary

The accepted Artifact schema returned an ArtifactRef from artifact.create while the transfer was only initiated. That allowed the wire shape to blur reservation with a published, resolvable Artifact.

**Proposed Profile 0.1.1 correction:**
- artifact.create returns ArtifactReservation, not ArtifactRef.
- Upload completion and Artifact publication are separate.
- The Artifact Authority checks Attempt eligibility before publishing an output ArtifactRef.
- The Task Authority separately validates the exact Task/Attempt/Worker/Claim generation and atomically accepts or rejects output references.
- Only Task-Authority-accepted references appear as authoritative Task outputs. An orphaned immutable Artifact may remain stored but cannot satisfy Task success.

The candidate schema introduces ArtifactReservation and changes ArtifactCreateResponse accordingly. The accepted 0.1.0 schema remains unchanged.

## 5. Requirement acceptance criteria delta

The following Mandatory Requirements need explicit machine-test predicates in the Artifact case package:

- ART-REQ-020 / ART-REQ-021: exact inclusive size boundary, concurrent transfer count, slot release and transfer duration.
- ART-REQ-022 / ART-REQ-023 / ART-REQ-024 / ART-REQ-025: transfer-state and completion idempotency at the durable commit boundary.
- ART-REQ-027 / ART-REQ-028 / ART-REQ-029: publication provenance, stale Attempt rejection and Task Authority acceptance.
- ART-REQ-037 / ART-REQ-038 / ART-REQ-039: failure/reconciliation state and exact core category/detail.
- ART-REQ-040: LaunchGate input preflight and positive evidence of no process start.

The draft case matrix is docs/conformance/mvp-v1-profile-0.1.1-case-matrix.json. It is explicitly non-executable until converted to the accepted harness fixture format.

## 6. Exit state

- [x] 13/13 Artifact scenarios individually reviewed.
- [x] 40/40 Artifact vectors individually reviewed.
- [x] F-005 reservation/publication/Task acceptance boundary clarified in Profile and candidate schema.
- [x] Transfer size/concurrency/duration boundary clarification proposed.
- [ ] Profile 0.1.1 accepted.
- [ ] Candidate cases converted to executable fixtures and validated by the harness.
- [ ] All linked Mandatory Requirement acceptance records completed.
- [ ] Formal protocol implementation exercised.

This is a completed Artifact review batch, not a full L2 award for the nine-specification set.
