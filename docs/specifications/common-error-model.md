# PACN Common Error Model

- Specification ID: PACN-ERROR
- Version: 0.1.4
- Status: **Accepted — PACN MVP v1 baseline**
- Document class: Normative cross-cutting core contract
- Date: 2026-12-17
- Applies to: Node, Capability, Task, Security, Scheduling, Execution, Communication, and Artifact Specifications

> This document defines shared semantic error causes and result distinctions. It does not define an API envelope, serialization, transport, or human-readable message format.

## 1. Purpose and scope

Independent PACN implementations MUST classify the same failure consistently even when their internal error types, exception systems, and transports differ. This specification defines the shared error categories, validation phases, primary/secondary cause selection, and mappings used by Node, Capability, Task, Security, Scheduling, Execution, Communication, and Artifact.

The Common Error Model is a shared semantic contract for the core and system specifications listed above. The owning specification defines the underlying condition; this document defines how that condition is classified when exposed as an error or decision result.

## 2. Normative language

MUST, MUST NOT, REQUIRED, SHOULD, SHOULD NOT, and MAY are normative terms. Requirements use stable identifiers `ERR-REQ-nnn`; scenarios use `ERR-CONF-nnn`.

## 3. Terminology

| Term | Definition |
|---|---|
| Error category | Stable machine-readable classification of a failed or denied operation |
| Validation phase | Ordered semantic stage at which a condition is evaluated |
| Primary cause | The single category selected to represent the principal reason an operation did not proceed |
| Secondary cause | Additional detected cause that did not determine the primary classification |
| Result outcome | What is known about the Task or Attempt, distinct from why an operation failed |
| Local detail code | Implementation- or extension-specific detail that supplements, but does not replace, a core category |

## 4. Error versus result outcome

An error category MUST NOT be used as a substitute for a Task or Attempt result outcome.

The following are result outcomes, not error categories: `succeeded`, `failed`, `cancelled`, `timed_out`, `rejected`, and `unknown`. A result MAY include an error category when a failure or denial explains that outcome.

A cancellation request is not itself an error or a final outcome. The Task Specification determines when cancellation is confirmed. A lost or uncertain execution is represented by the appropriate Task/Attempt state and the `outcome_unknown` error category when an operation needs to report why certainty is unavailable.

**ERR-REQ-001** Implementations MUST distinguish an error category from a Task or Attempt result outcome.

**ERR-REQ-002** An error response MUST contain exactly one primary core error category; a successful result MUST NOT be assigned an error category merely because it contains diagnostic information.

## 5. Core error categories

The following category values are stable, lowercase, machine-readable protocol values. Implementations MUST preserve their meaning.

| Category | Semantic meaning | Owning specification / typical use |
|---|---|---|
| `invalid_request` | Request structure, required field, or value is malformed | Node, Capability, Task |
| `unsupported_contract` | Required specification, definition, field, or semantic extension is not supported | Node, Capability, Task |
| `unauthenticated` | Authentication evidence is absent, invalid, or cannot establish the claimed principal | Security / Node |
| `authorization_denied` | The authenticated principal is not permitted to perform the requested action | Security / Node / Task |
| `policy_denied` | The request violates an explicit domain or execution policy | Security / Task |
| `node_not_found` | The referenced Node does not exist in the stated Administrative Domain | Node / Task |
| `node_identity_conflict` | Enrollment or identity continuity conflicts with an existing or retained identity | Node |
| `enrollment_required` | The candidate has not completed required enrollment | Node |
| `enrollment_rejected` | An enrollment attempt was explicitly rejected | Node |
| `node_lifecycle_denied` | Node lifecycle prevents the requested participation | Node / Task |
| `role_not_assigned` | The required Node role is not assigned | Node / Task |
| `trust_not_established` | Required trust evidence or relationship is absent or withdrawn | Security / Node |
| `node_unavailable` | Current operational evidence shows the Node cannot serve the requested scope | Node / Task |
| `capability_unsatisfied` | Valid capability evidence proves a required predicate is false | Capability / Task |
| `capability_indeterminate` | Capability evidence is missing, stale, conflicting, or insufficient | Capability / Task |
| `invalid_requirement` | A capability predicate or mandatory requirement is malformed or unsupported | Capability / Task |
| `resource_unavailable` | A required resource cannot currently be reserved or enforced | Capability / Task / Execution |
| `claim_conflict` | A claim is invalid, expired, superseded, or owned by another Worker | Task |
| `executor_unavailable` | The required executor or compatible version is absent or disabled | Task / Execution |
| `input_invalid` | An input or Artifact violates the task-class contract | Task / Artifact |
| `execution_failed` | Execution produced a definitive unsuccessful result | Task / Execution |
| `execution_timed_out` | An enforced execution limit or defined deadline produced a known timeout outcome | Task / Execution |
| `outcome_unknown` | Execution or side effects may have occurred but cannot currently be established | Task |
| `state_conflict` | Conflicting or invalid state/event history prevents a safe state transition | Node / Capability / Task |
| `internal_error` | An unexpected implementation failure prevents completion | All |

**ERR-REQ-003** Implementations MUST use the exact core category values and MUST NOT redefine their meanings.

**ERR-REQ-004** An implementation-specific error MUST map to the closest applicable core category; a local detail code MAY supplement the core category but MUST NOT replace it.

**ERR-REQ-005** Implementations MUST distinguish `unauthenticated`, `authorization_denied`, and `policy_denied`.

**ERR-REQ-006** Implementations MUST distinguish `node_lifecycle_denied`, `role_not_assigned`, `trust_not_established`, and `node_unavailable`.

**ERR-REQ-007** Implementations MUST distinguish `capability_unsatisfied`, `capability_indeterminate`, and `invalid_requirement`.

**ERR-REQ-008** Implementations MUST distinguish `resource_unavailable`, `executor_unavailable`, and `claim_conflict`.

## 6. Validation phases and primary-cause precedence

When an operation evaluates multiple conditions, the semantic validation phases MUST be applied in this order:

1. `request_validation`
2. `contract_compatibility`
3. `authentication`
4. `authorization_policy`
5. `identity_resolution_enrollment`
6. `node_eligibility`
7. `capability_evaluation`
8. `resource_admission`
9. `claim_validation`
10. `executor_preparation`
11. `execution`
12. `result_reconciliation`

For an execution launch, the fresh authorization decision consumed at the LaunchGate is evaluated in `executor_preparation`, because it is bound to the exact current Attempt and launch after claim validation. Its denial retains the Security category (`authorization_denied` or `policy_denied`); the phase identifies when the launch was prevented. Earlier task-admission or non-launch authorization checks remain in `authorization_policy`.

The primary cause is selected from the earliest phase that prevents the operation from proceeding. A later-phase cause MUST NOT replace an earlier-phase cause. For example, an unauthenticated request MUST NOT reveal whether a protected Node exists; a role denial MUST NOT be reported as a capability mismatch; and a resource shortage MUST NOT be reported as executor unavailability.

If multiple distinct causes are detected in the same earliest phase, the primary category MUST be the lexicographically smallest core category value. Other detected causes MAY be reported as secondary causes in lexicographical order, subject to authorization and information-disclosure policy.

**ERR-REQ-009** Implementations MUST apply the validation-phase order above when selecting a primary cause.

**ERR-REQ-010** A primary cause MUST be selected from the earliest phase that prevents the operation from proceeding.

**ERR-REQ-011** If multiple causes occur in the same earliest phase, implementations MUST select the lexicographically smallest core category as primary and MUST order any exposed secondary causes lexicographically.

**ERR-REQ-012** A later-phase cause MUST NOT override an earlier-phase primary cause.

## 7. Cross-specification outcome mapping

| Source condition / outcome | Common classification |
|---|---|
| Malformed Node, Capability, or Task reference | `invalid_request` |
| Unsupported mandatory PACN Specification version | `unsupported_contract` |
| Capability evaluator does not support a required capability definition version | `invalid_requirement` (per CAP-REQ-094) |
| Malformed or unsupported Capability predicate/operator/operand | `invalid_requirement` |
| Authentication proof fails | `unauthenticated` |
| A launch authorization decision is absent, invalid, revoked-before-decision, expired or out of scope | `authorization_denied` or `policy_denied` according to the Security decision |
| Required Node lifecycle evidence at the launch boundary denies participation | `node_lifecycle_denied` |
| Required capability evidence is stale or insufficient at the launch boundary | `capability_indeterminate` |
| Required isolation, resource or network control cannot be enforced | `resource_unavailable` or `policy_denied` according to the failed control |
| Required Executor definition/version is absent, disabled or incompatible | `executor_unavailable` or `unsupported_contract` according to whether the definition is unavailable or unsupported |
| Executor input violates its pinned parameter contract | `input_invalid` |
| Executor starts and then returns a definitive failure | `execution_failed` |
| Process/side-effect state cannot be established after launch | `outcome_unknown` |
| Authenticated principal lacks action permission | `authorization_denied` |
| Domain or execution policy forbids the request | `policy_denied` |
| Unknown domain-scoped Node reference | `node_not_found` |
| Duplicate or unverified Node identity continuity | `node_identity_conflict` |
| Node is not enrolled | `enrollment_required` |
| Enrollment is rejected | `enrollment_rejected` |
| Node is suspended, revoked, or retired | `node_lifecycle_denied` |
| Required role is absent | `role_not_assigned` |
| Required trust relationship is absent or withdrawn | `trust_not_established` |
| Scoped operational observation says unavailable | `node_unavailable` |
| Capability predicate is proven false | `capability_unsatisfied` |
| Capability evidence cannot establish a result | `capability_indeterminate` |
| Capability predicate is malformed or unsupported | `invalid_requirement` |
| Required capacity cannot be reserved or enforced | `resource_unavailable` |
| Claim is invalid, expired, or superseded | `claim_conflict` |
| Required executor is absent or incompatible | `executor_unavailable` |
| Input fails task-class validation | `input_invalid` |
| Executor reports definitive failure | `execution_failed` |
| Enforced timeout is confirmed | `execution_timed_out` |
| Execution/side-effect certainty cannot be established | `outcome_unknown` |
| State transition conflicts with authoritative history | `state_conflict` |

Capability outcomes such as `match` and `no_match` are not errors. `no_match` maps to `capability_unsatisfied` only when it causes a required candidate to be excluded. `not_authorized` maps to `authorization_denied` or `policy_denied` according to the Security decision; the underlying assertion state MUST remain unchanged.

**ERR-REQ-013** A Capability `match` or `no_match` result MUST NOT be reported as an error unless it prevents a required operation from proceeding.

**ERR-REQ-014** A Capability `not_authorized` result MUST map to the applicable Security-owned denial category without changing stored capability evidence.

**ERR-REQ-015** Implementations MUST preserve the cross-specification mappings in this section.

### Artifact outcome mapping

Artifact operations use the same core categories as the rest of PACN. The Artifact Specification's stable detail codes preserve the specific Artifact failure without expanding or redefining the shared core category vocabulary.

| Artifact condition | Core category | Required Artifact detail |
|---|---|---|
| Malformed Artifact ID/reference or invalid transfer parameters | `invalid_request` | `artifact.invalid_reference` or `artifact.invalid_transfer` |
| Unsupported required digest or Artifact semantic | `unsupported_contract` | `artifact.unsupported_digest` or `artifact.unsupported_semantic` |
| Principal is not permitted to inspect/read/publish/change retention/delete | `authorization_denied` or `policy_denied` according to Security | `artifact.access_denied` |
| Referenced input is missing, expired, deleted or unavailable from the store | `resource_unavailable` | `artifact.not_found`, `artifact.expired`, `artifact.deleted` or `artifact.store_unavailable` |
| Supplied input bytes fail declared length/digest or task-class input constraints | `input_invalid` | `artifact.length_mismatch`, `artifact.digest_mismatch` or `artifact.input_constraint_failed` |
| Stored bytes fail integrity verification after publication | `internal_error` | `artifact.stored_integrity_failure` |
| Transfer exceeds a profile-enforced size/concurrency/duration limit | `resource_unavailable` | `artifact.transfer_limit_exceeded` |
| Transfer is confirmed aborted before completion | `resource_unavailable` | `artifact.transfer_aborted` |
| Completion/publication outcome cannot be established after partial failure | `outcome_unknown` | `artifact.publication_outcome_unknown` |
| Transfer or Artifact state conflicts with an accepted immutable identity | `state_conflict` | `artifact.identity_or_state_conflict` |

A detail code MUST NOT replace the core category. Retryability remains governed by Task policy and the Artifact operation's idempotency contract; in particular, `outcome_unknown` MUST NOT trigger blind publication retry.

## 8. Error record semantics

A semantic error record SHOULD expose, directly or by reference:

- primary category;
- validation phase;
- optional local detail code;
- zero or more secondary causes;
- affected resource/reference when disclosure is authorized;
- a human-readable message for display only;
- correlation or event reference where available.

The exact field names, envelope, serialization, and transport are defined by the Communication Specification. Human-readable messages are not stable protocol identifiers and MUST NOT be parsed to infer category.

**ERR-REQ-016** Human-readable error messages MUST NOT be used as machine-readable category identifiers.

**ERR-REQ-017** An implementation MUST expose enough category and phase information for an authorized caller to distinguish the primary cause without relying on message text.

## 9. Retryability and security

Error category alone MUST NOT determine retryability. The Task Specification, task-class definition, and current policy determine whether retry is allowed. In particular, `outcome_unknown` MUST NOT be treated as a retry signal.

Error details MUST be subject to authorization and data-minimization policy. Implementations MUST NOT disclose credentials, protected capability values, private topology, or sensitive host details to unauthorized principals. Secondary causes MAY be withheld when disclosure would reveal protected information, but withholding them MUST NOT change the primary category visible to the caller.

**ERR-REQ-018** Retryability MUST be determined by the applicable Task/task-class retry policy and MUST NOT be inferred solely from the error category.

**ERR-REQ-019** An `outcome_unknown` error MUST NOT authorize automatic retry by itself.

**ERR-REQ-020** Error messages and secondary causes MUST be redacted according to authorization and privacy policy without changing the semantic primary category.

## 10. Extensibility and compatibility

Core categories are reserved and MUST NOT be redefined. An extension MAY add a namespaced local detail code, but the primary category MUST remain one of the core categories. Unknown extension detail codes MAY be ignored while preserving the core category.

**ERR-REQ-021** Extensions MUST NOT redefine a core error category or replace the primary core category with an unknown extension value.

**ERR-REQ-022** Implementations MUST preserve the core category when forwarding an error containing an unknown extension detail code.

## 11. Conformance scenarios

| ID | Scenario | Expected result |
|---|---|---|
| ERR-CONF-001 | Same malformed request is processed by two implementations | Both report `invalid_request` |
| ERR-CONF-002 | Process an unsupported mandatory PACN Specification version, an unsupported required Capability definition version, and a malformed Capability predicate as separate cases | Return `unsupported_contract` for the unsupported PACN Specification version; return `invalid_requirement` for the unsupported required Capability definition version and malformed Capability predicate |
| ERR-CONF-003 | Authentication fails before a protected Node lookup | Primary category is `unauthenticated`; Node existence is not disclosed |
| ERR-CONF-004 | Authenticated principal lacks action permission | `authorization_denied`, distinct from `policy_denied` |
| ERR-CONF-005 | Node is suspended while Worker role is present | `node_lifecycle_denied`, not `role_not_assigned` |
| ERR-CONF-006 | Node is active but Worker role is absent | `role_not_assigned`, not `node_unavailable` |
| ERR-CONF-007 | Capability evidence is stale versus valid evidence proving no match | First is `capability_indeterminate`; second is `capability_unsatisfied` |
| ERR-CONF-008 | Required resource is unavailable while executor exists | `resource_unavailable`, not `executor_unavailable` |
| ERR-CONF-009 | Worker disconnects after a side effect may have occurred | `outcome_unknown`; no blind retry |
| ERR-CONF-010 | Multiple causes are detected in different validation phases | Earliest failing phase determines primary category; later causes cannot override it |
| ERR-CONF-011 | Multiple causes occur in the same earliest phase | Lexicographically smallest core category is primary; other exposed causes are sorted |
| ERR-CONF-012 | An extension error contains an unknown local detail code | Core primary category is preserved and remains interpretable |

### 11.1 Requirement traceability

| Requirement IDs | Conformance coverage |
|---|---|
| ERR-REQ-001–002 | ERR-CONF-009 |
| ERR-REQ-003–008 | ERR-CONF-005–009, 012 |
| ERR-REQ-009–012 | ERR-CONF-003–006, 010, 011 |
| ERR-REQ-013–015 | ERR-CONF-002, ERR-CONF-007 |
| ERR-REQ-016–017 | ERR-CONF-001–004 |
| ERR-REQ-018–020 | ERR-CONF-009 |
| ERR-REQ-021–022 | ERR-CONF-012 |

## 12. Open decisions and acceptance

- Communication envelope and serialization bindings.
- Whether additional core categories are required after the Security and Execution specifications are complete.
- The precise privacy/authorization profile for exposing secondary causes.

The project owner accepted Common Error Model v0.1.4 as part of the complete PACN MVP v1 contract set. Acceptance of this taxonomy alone would not accept the other contracts; their exact versions are separately recorded in the same owner-acceptance package. Acceptance does not award L2/L3 or establish implementation conformance.

## 13. Change control

Changes to core category meanings, validation phase ordering, primary-cause precedence, or cross-specification mappings require a reviewed version change and corresponding updates to Node, Capability, Task, and conformance scenarios.
