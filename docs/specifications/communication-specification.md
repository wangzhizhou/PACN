# PACN Communication Specification

- Specification ID: PACN-COMMUNICATION
- Version: 0.1.0
- Status: **Accepted — PACN MVP v1 baseline**
- Date: 2026-12-18
- Depends on: Design Foundation v1.0; Node Specification v0.1.13; Task Specification v0.1.22; Security Specification v0.1.0; Common Error Model v0.1.4
- Related specifications: Capability, Scheduling, Execution, Artifact
- Profile boundary: One Administrative Domain; authenticated peer-to-peer exchanges; no federation

> This specification defines message-exchange semantics shared by PACN components. It does not mandate a serialization format, transport, endpoint style, cryptographic algorithm, session protocol, broker, or deployment topology. Those are protocol-profile choices and MUST preserve these semantics.

## 1. Purpose and scope

Communication defines the minimum portable contract for exchanging authenticated requests, responses, and asynchronous events between PACN components. It binds each received message to an authenticated sender and intended recipient, supports request correlation and bounded retries, and defines version, integrity, replay, duplicate, timeout, and failure behavior.

Communication does not define the meaning or authority of Node, Task, Claim, Security, Scheduling, Execution, or Artifact data. The owning specification remains authoritative for each operation and state transition.

### 1.1 In scope

- A common semantic message envelope and message identity.
- Authenticated sender/recipient binding and operation audience.
- Request/response correlation and asynchronous event identity.
- Duplicate delivery, idempotency, ordering, retry, and timeout semantics.
- Contract-version compatibility and explicit negotiation.
- Message integrity, freshness, and replay rejection.
- Bounded message handling and common error mapping.

### 1.2 Out of scope

- Wire schemas, serialization, HTTP/gRPC/WebSocket/queue selection, endpoint paths, ports, and discovery.
- Cryptographic algorithms, key exchange, certificate formats, token encoding, and session establishment.
- Exactly-once delivery or exactly-once side effects.
- Global ordering across independent authorities or message streams.
- Federation, cross-domain routing, durable event streaming, and general-purpose pub/sub.
- Application-level state machines owned by other Specifications.

## 2. Normative language and identifiers

The terms MUST, MUST NOT, REQUIRED, SHOULD, SHOULD NOT, and MAY are normative.

Requirement identifiers use `COMM-REQ-NNN`; conformance scenarios use `COMM-CONF-NNN`. Implementations claiming conformance MUST identify the exact Communication Specification version and applicable communication profile.

## 3. Terminology

| Term | Definition |
|---|---|
| Message | One semantic request, response, or event exchanged between PACN components. |
| Message ID | Stable identifier for one logical message across redelivery attempts. |
| Correlation ID | Identifier linking a response or related event to its originating request or operation. |
| Sender Binding | Verified association between the authenticated Security Principal/Node context and the sender identity asserted by the message. |
| Audience | The intended recipient component or service scope for which the message is valid. |
| Operation Key | An operation-scoped idempotency identity defined by the owning Specification or profile. |
| Message Stream | A declared scope within which an owning authority may define ordering. |

## 4. Message envelope and identity

A semantic message contains, at minimum: message kind; Message ID; sender identity; recipient/audience; operation or event type; contract/profile version context; creation/freshness context; and integrity/authentication evidence. Request/response messages additionally carry correlation context. The wire representation is profile-defined.

**COMM-REQ-001** Every PACN message exchanged across a component boundary MUST carry a semantic envelope containing a Message ID, message kind, sender identity, recipient/audience, operation or event type, and applicable contract/profile version context.

**COMM-REQ-002** A Message ID MUST uniquely identify one logical message within its declared Administrative Domain and retention/replay scope. Redelivery MUST preserve the original Message ID; creating a new Message ID MUST represent a new logical message.

**COMM-REQ-003** The receiver MUST bind the asserted sender identity to the authenticated Security context. A mismatch, missing binding, or unverifiable binding MUST be rejected. A message field alone MUST NOT establish identity.

**COMM-REQ-004** A receiver MUST verify that the authenticated sender is permitted to address the declared recipient/audience and invoke the declared operation. Communication MUST NOT replace Security authentication or authorization.

**COMM-REQ-005** A message MUST be rejected when its recipient/audience does not include the receiving component or its explicitly declared service scope. Implementations MUST NOT silently forward a message to a different authority.

## 5. Correlation, responses, and idempotency

**COMM-REQ-006** Every request/response operation MUST carry a Correlation ID that remains stable across retries and identifies the logical operation. A response MUST reference the request's Correlation ID.

**COMM-REQ-007** An asynchronous event that reports or results from a request MUST carry the originating Correlation ID when one exists. Independent events MAY omit it but MUST have their own Message ID.

**COMM-REQ-008** A response MUST identify the operation outcome as success, rejection, or failure using the owning Specification's result and Common Error Model semantics. Transport-level delivery or acknowledgement MUST NOT be represented as application-level success.

**COMM-REQ-009** Where an operation can cause a state transition or side effect, its owning Specification or profile MUST define an Operation Key/idempotency scope and duplicate-request behavior. Communication MUST NOT infer idempotency from Message ID alone.

**COMM-REQ-010** Repeated delivery of the same Message ID MUST NOT cause a second logical application of a request when the receiver has already recorded its outcome. The receiver MUST return or expose the previously recorded outcome where the owning operation supports outcome retrieval; otherwise it MUST report the outcome as duplicate/indeterminate without repeating the side effect.

**COMM-REQ-011** A retry MUST preserve the original Correlation ID and Operation Key. A retry MUST NOT imply that the original operation did not execute.

## 6. Ordering, timeout, and delivery uncertainty

**COMM-REQ-012** Communication MUST NOT promise global or cross-stream ordering. Ordering requirements MUST be declared by the owning Specification with an explicit authority and ordering scope; receivers MUST use that authoritative order rather than message arrival time.

**COMM-REQ-013** If an operation requires ordered processing, the message MUST carry or reference the owning authority's ordering identity/sequence. Missing, conflicting, or unverifiable ordering evidence MUST NOT be resolved by local arrival order.

**COMM-REQ-014** A communication profile MUST define finite request deadlines, response-wait bounds, and retry limits for each required operation class. An omitted bound MUST NOT be interpreted as unlimited.

**COMM-REQ-015** A timeout or connection loss MUST be reported as delivery/response uncertainty unless authoritative application evidence establishes rejection or non-execution. A sender MUST NOT infer that the receiver did not process a timed-out request.

**COMM-REQ-016** Retry after an uncertain outcome MUST follow the owning Specification's idempotency, claim, launch, and reconciliation rules. Communication MUST NOT independently authorize a new Task Attempt, Claim, launch, or side effect.

## 7. Version compatibility

**COMM-REQ-017** Each message MUST identify the exact major contract version and applicable profile version needed to interpret its operation semantics. Implementations MUST NOT infer compatibility solely from a transport or serialization version.

**COMM-REQ-018** Before using an operation that requires negotiated compatibility, peers MUST establish a mutually supported contract/profile version. If no mutually supported version exists, the operation MUST fail closed with an explicit compatibility error.

**COMM-REQ-019** A receiver MUST reject an unsupported major version or an unsupported required semantic feature. Unknown optional fields MAY be ignored only when the applicable version/profile explicitly defines them as safely ignorable.

## 8. Integrity, replay, and bounded handling

**COMM-REQ-020** Every protected message MUST have integrity and peer-authentication protection appropriate to its Security context. Integrity verification MUST cover all fields that affect identity, audience, operation, correlation, version, ordering, freshness, and payload semantics. An unauthenticated or modified message MUST be rejected before application processing.

**COMM-REQ-021** A receiver MUST enforce replay protection using authenticated freshness evidence and a replay scope that includes the sender and intended audience. Replays within the declared retention window MUST be rejected or handled as duplicates under COMM-REQ-010; an expired freshness context MUST be rejected.

**COMM-REQ-022** Replay state and duplicate outcome retention MUST have finite, profile-defined bounds. When the receiver cannot establish whether an old message is a replay or a valid redelivery, it MUST fail closed rather than reapply a potentially non-idempotent operation.

**COMM-REQ-023** A communication profile MUST define finite maximum envelope and payload sizes, parsing/resource limits, and behavior for over-limit messages. Receivers MUST reject over-limit or malformed messages before application processing.

**COMM-REQ-024** Credentials, private keys, bearer secrets, and other secret material MUST NOT be included in ordinary message diagnostics, logs, or error details. Sensitive payload fields MUST follow the Security Specification's access and handling rules.

## 9. Errors and observability

**COMM-REQ-025** Communication failures MUST use the Common Error Model and preserve the distinction between malformed input, authentication failure, authorization denial, unsupported version, integrity/replay rejection, resource limit, timeout, and uncertain delivery outcome.

**COMM-REQ-026** Implementations MUST expose sufficient authorized diagnostic context to correlate a failed exchange using Message ID, Correlation ID when present, peer identity, operation type, and outcome category. Diagnostic visibility MUST follow Security authorization and MUST NOT disclose protected payloads or credentials.

## 10. Conformance scenarios

### COMM-CONF-001 — Envelope completeness and stable identity
Given a valid message and its redelivery, verify required envelope fields, stable Message ID, and distinct identity for a new logical message.

### COMM-CONF-002 — Sender and audience binding
Given authenticated sender A, test matching and mismatching asserted sender, recipient, and operation audience. Only the authenticated, authorized context is accepted.

### COMM-CONF-003 — Request/response correlation
Send a request, retry it, and deliver its response. Verify stable Correlation ID and correct response association; unrelated responses are not attached.

### COMM-CONF-004 — Duplicate request handling
Deliver the same request and Message ID repeatedly, including concurrently. Verify one logical application and consistent prior/duplicate outcome.

### COMM-CONF-005 — Idempotency scope
Deliver two different Message IDs with the same Operation Key and then the same Message ID with a different key. Verify behavior follows the owning operation's idempotency scope, not Message ID alone.

### COMM-CONF-006 — Ordering authority
Deliver ordered messages out of arrival order, with missing and conflicting ordering evidence. Verify only the owning authority's declared order controls state transitions.

### COMM-CONF-007 — Timeout and retry uncertainty
Drop a response after the receiver may have processed the request. Verify timeout is uncertain and retry follows the owning operation's reconciliation/idempotency contract.

### COMM-CONF-008 — Version negotiation
Test a supported version, unsupported major version, missing required feature, and unknown optional field. Verify explicit compatibility behavior and fail-closed rejection.

### COMM-CONF-009 — Integrity, freshness, and replay
Modify protected fields, replay within and beyond the freshness window, and vary sender/audience. Verify rejection or duplicate handling before application processing.

### COMM-CONF-010 — Bounds, errors, and diagnostics
Test malformed and oversized messages, finite retry/deadline limits, secret redaction, and authorized correlation diagnostics.

## 11. MVP profile requirements and exclusions

An MVP communication profile MUST specify:
- Supported major versions and required semantic features for each operation class.
- Authentication/integrity binding to the Security Principal and, where applicable, Node context.
- Finite message/payload limits, request deadlines, retry limits, and duplicate/replay retention bounds.
- Operation-specific idempotency and ordering references to the owning Specifications.
- Explicit behavior for unsupported versions, malformed messages, and uncertain delivery outcomes.

The profile MAY choose any transport and wire encoding. It MUST NOT claim exactly-once delivery, infer non-execution from timeout, or weaken the owning Specification's authorization, claim, launch, or state-transition rules.

## 12. Deferred beyond MVP

- Cross-domain routing and federation.
- General event broker semantics, durable subscriptions, and arbitrary fan-out.
- Global total ordering, distributed transactions, and consensus.
- Exactly-once delivery or universal exactly-once side effects.
- Mandatory transport, serialization, cryptographic suite, or session technology.
- Automatic schema translation across incompatible major versions.

## 13. Change control

This specification is Accepted as part of the PACN MVP v1 normative baseline at version 0.1.0. Requirement and scenario identifiers are stable review references. Changes MUST preserve traceability to semantic vectors and cross-specification authority boundaries. Any semantic revision requires explicit owner review and a new version; document creation alone does not change the accepted baseline or establish new implementation authority.
