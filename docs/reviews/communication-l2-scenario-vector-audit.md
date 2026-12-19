# Communication Specification L2 Scenario and Vector Review

- Audit ID: PACN-COMMUNICATION-L2-REVIEW
- Date: 2026-12-19
- Specification: Communication v0.1.0 (accepted baseline)
- Scope: 10 Communication scenarios and 26 Communication semantic vectors
- Status: **Individual review complete; profile clarifications remain Draft; no L2 award**

## 1. Scenario dispositions

| Scenario | Disposition | Review result |
|---|---|---|
| COMM-CONF-001 | Ready | Envelope completeness and stable logical Message ID are observable. Duplicate and new-message identity are distinguishable. |
| COMM-CONF-002 | Ready | Sender, recipient and operation audience are bound to authenticated Security context. Keep authentication and authorization as separate expected outcomes. |
| COMM-CONF-003 | Ready with a minor fixture refinement | Correlation behavior is testable. An unrelated response must not be attached to the pending operation; the client-side discard/diagnostic behavior should be explicit in the fixture. |
| COMM-CONF-004 | Clarified in Profile 0.1.1 Draft | Same-ID/same-content redelivery returns the recorded outcome without reapplication. Same Message ID with changed semantic content is now explicitly state_conflict/409. |
| COMM-CONF-005 | Ready | Operation Key semantics correctly defer to the owning operation. Fixture must keep Message ID identity and Operation Key idempotency as separate dimensions. |
| COMM-CONF-006 | Ready with authority-specific assertions | The owner of each ordering stream is explicit. Missing, conflicting or unverifiable sequence evidence must fail closed; arrival time cannot repair it. |
| COMM-CONF-007 | Ready | Delivery uncertainty is distinguished from non-execution and retry remains subordinate to Task/Security/Execution semantics. |
| COMM-CONF-008 | Clarified in Profile 0.1.1 Draft | Generic mutual-compatibility rule is bound to exact discovery matching, exact nine-Contract set, no downgrade, and protected-request revalidation. |
| COMM-CONF-009 | Clarified in Profile 0.1.1 Draft | TLS integrity failure, duplicate replay, changed-content Message ID reuse, expiry and unverifiable replay state now have distinct outcomes. |
| COMM-CONF-010 | Refined in Profile 0.1.1 Draft | The umbrella scenario remains one inventory item but is decomposed into independently asserted error, bounds, retry, redaction and diagnostics cases. |

## 2. Vector dispositions

All 26 vectors were individually checked against their linked Requirement and Scenario.

| Vector range | Result | Notes |
|---|---|---|
| COMM-V-001–005 | Ready | Envelope identity, authenticated sender, audience and authorization are distinct. |
| COMM-V-006–008 | Ready | Correlation and application outcome are distinct from transport acknowledgement. |
| COMM-V-009–011 | Ready | Operation idempotency, Message ID duplicate handling and retry identity are separate. |
| COMM-V-012–016 | Ready | Authority ordering, finite retry/deadline bounds and uncertainty are preserved. |
| COMM-V-017–019 | Clarified in Profile 0.1.1 Draft | Version identity, no mutual profile, and unknown required versus optional semantics are covered. |
| COMM-V-020–022 | Clarified in Profile 0.1.1 Draft | Integrity failure, freshness/replay, and unavailable replay state now have deterministic handling. |
| COMM-V-023–026 | Ready with profile binding | Size bounds, secret redaction, error classification and authorized diagnostics remain distinct assertions. |

The vector template repeats the generic line "Input: Deliver/evaluate the described message exchange." That line adds no information beyond the specific Initial state and is marked editorial debt; it must be replaced with a concrete input/action or removed when the vector set is next revised. It is not counted as a semantic blocker where the Initial state and Expected result already identify a reproducible case.

## 3. Confirmed issues and corrections

### COMM-L2-001 — Contradictory contract status text

The document header declares Communication v0.1.0 Accepted, but its final Change Control section called Communication a Draft contract. This is a governance contradiction that could cause independent implementers to disagree about whether the requirements are binding.

**Correction:** the final paragraph now states that Communication v0.1.0 is Accepted as part of the PACN MVP v1 normative baseline and that semantic revisions require a new version and explicit owner review. This is a status clarification only; no requirement semantics changed.

### COMM-L2-002 — Message identity collision behavior

The accepted Communication contract defines Message ID as the identity of one logical message and requires duplicate delivery not to reapply an operation, but did not explicitly classify reuse of one Message ID with different semantic content.

**Proposed binding:** Profile 0.1.1 Draft rejects changed-content reuse as state_conflict, phase request_validation, HTTP 409. Exact same-content redelivery returns the previously recorded outcome; it is not re-applied.

### COMM-L2-003 — Integrity/replay error behavior

COMM-REQ-025 requires distinct classification of integrity/replay failures, but the accepted Profile did not pin their protocol-level outcomes.

**Proposed binding:** TLS authentication/integrity failure terminates the connection before HTTP and produces no PACN ErrorResponse; an identical in-window Message ID returns the recorded outcome; changed-content reuse conflicts; expired messages and unverifiable replay state fail closed with their own detail codes. No application handler is invoked on any rejected path.

### COMM-L2-004 — Discovery versus negotiation

The accepted Profile's DiscoveryResponse exposes one profile declaration, not a list or a selection exchange. The earlier "Exact profile negotiation" scenario title overstated the protocol.

**Proposed binding:** rename to discovery and exact version matching. A client compares the one server declaration with its local supported set and stops before protected requests if no exact match exists. No implicit downgrade or compatibility inference is permitted.

## 4. Requirement acceptance criteria delta

The following COMM requirements require explicit fixture predicates in the profile clarification package:

- COMM-REQ-002 / COMM-REQ-010: identical redelivery versus changed-content reuse of the same Message ID.
- COMM-REQ-017 / COMM-REQ-018 / COMM-REQ-019: exact profile and nine-Contract comparison, unsupported required semantics, and no downgrade.
- COMM-REQ-020 / COMM-REQ-021 / COMM-REQ-022 / COMM-REQ-025: TLS integrity failure, duplicate replay, expired freshness, and unverifiable replay state.
- COMM-REQ-023: exact 1 MiB document and 64 KiB metadata boundaries.
- COMM-REQ-026: authorized versus unauthorized diagnostic disclosure.

These criteria are not yet counted as executed fixture evidence. The candidate case matrix is docs/conformance/mvp-v1-profile-0.1.1-case-matrix.json and is explicitly marked non-executable until translated into the accepted harness format.

## 5. Exit state

- [x] 10/10 Communication scenarios individually reviewed.
- [x] 26/26 Communication vectors individually reviewed.
- [x] Status contradiction corrected on the Draft implementation branch.
- [x] Concrete profile clarifications proposed for identified semantic gaps.
- [ ] Profile 0.1.1 accepted.
- [ ] Candidate cases translated into executable fixtures and validated by the harness.
- [ ] All linked Mandatory Requirement acceptance records completed.
- [ ] Formal protocol implementation exercised.

This is one completed review batch, not a full L2 award for the nine-specification set.
