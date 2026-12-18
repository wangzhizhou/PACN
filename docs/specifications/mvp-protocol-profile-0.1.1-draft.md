# PACN MVP Protocol Profile

- Profile ID: pacn:mvp-protocol-v1
- Version: 0.1.1
- Status: **Proposed — Draft clarification revision; not accepted**
- Date: 2026-12-19
- Supersedes for review only: `pacn:mvp-protocol-v1/0.1.0` (the accepted 0.1.0 baseline remains unchanged until 0.1.1 is explicitly accepted)
- Scope: One Administrative Domain, one logical Control Plane and Security Authority, multiple independently enrolled Nodes and Workers.
- Authority: Subordinate to the listed normative Specifications. This profile selects interoperable bindings and finite values; it MUST NOT redefine their semantic authority.

## 1. Purpose

This profile selects one deliberately small, interoperable PACN v1 protocol configuration. It turns the generic Node, Capability, Task, Security, Scheduling, Execution, Communication, Artifact and Common Error Model contracts into one concrete implementation target without prescribing a programming language, database, host OS, source layout or deployment vendor.

The profile is intentionally conservative:
- direct authenticated HTTPS exchanges; no message broker or mandatory relay;
- JSON control messages; streamed binary Artifact content;
- one logical authority for Task state, Security decisions and Scheduling;
- FIFO scheduling with no optional priority extension;
- a small, deterministic Executor catalogue;
- finite limits and explicit failure behavior.

## 2. Pinned contract set

A conforming implementation MUST implement the following exact versions for this profile:

| Contract | Required version |
|---|---:|
| Node | 0.1.13 |
| Capability | 0.1.8 |
| Task | 0.1.22 |
| Common Error Model | 0.1.4 |
| Security | 0.1.0 |
| Scheduling | 0.1.0 |
| Execution | 0.1.0 |
| Communication | 0.1.0 |
| Artifact | 0.1.0 |

A profile implementation MUST NOT silently substitute another version. A future patch/minor contract version requires a new profile revision or an explicitly published compatible profile declaration. A major contract change requires a new profile major version.

### 2.1 Exact discovery matching; no implicit negotiation

The MVP v1 profile does not define multi-version negotiation or a version-selection request. `GET /.well-known/pacn` returns one exact server profile declaration and its complete nine-contract version set. Discovery is an unauthenticated metadata read over TLS server authentication; it is not proof that the client supports the declaration.

Before sending any protected request, a client MUST compare the discovered `profile_id`, `profile_version`, and all nine contract versions against one locally supported profile declaration. The comparison is exact equality for the profile ID and exact version equality for every contract. A missing, extra, unknown, or mismatched required version MUST cause the client to stop before sending a protected request. The client MUST NOT downgrade, infer compatibility from major/minor similarity, substitute another contract version, or retry against an unadvertised profile.

Every protected request MUST repeat the exact profile ID/version and the exact versions relevant to its operation in the envelope. The receiver MUST validate this compatibility context before authentication-dependent application processing and MUST reject a mismatch as `unsupported_contract`, phase `contract_compatibility`, HTTP 415. A successful discovery response does not waive this per-request check. Supporting multiple profiles or selecting among them requires a separately versioned profile revision; it is not implicit in this profile.

## 3. Domain and authority topology

- Exactly one Administrative Domain is in scope.
- There is one logical Control Plane, one logical Task Authority, one logical Security Authority and one logical Scheduling Authority. They MAY be hosted by one process or multiple services.
- The Task Authority is the Claim Authority for each Attempt in this profile. Each Attempt has exactly one Claim Authority.
- There are zero or more Workers; at least two Workers SHOULD be used for interoperability validation.
- A Node MAY have multiple independently assigned roles. The core identifiers remain exactly: pacn:control-plane, pacn:worker, pacn:storage-endpoint, pacn:gateway and pacn:relay.
- Gateway and Relay remain distinct. Neither is required for this profile. Protected application messages MUST NOT be forwarded or rewritten by an intermediary. A deployment that uses a Relay for transport requires a separately reviewed profile revision that preserves original sender authentication and audience binding.
- Federation, cross-domain delegation, multiple active Control Planes and consensus are out of scope. Secret injection and arbitrary credential retrieval are also out of scope; the two pinned Task classes accept no secret parameters.

## 4. Transport and wire encoding

### 4.1 Transport

- Protected control and Artifact operations MUST use HTTPS over TLS 1.3.
- Mutual TLS (mTLS) is REQUIRED for every protected request.
- TLS 1.3 early data / 0-RTT MUST be disabled.
- The mandatory TLS cipher suite is TLS_AES_128_GCM_SHA256. TLS_CHACHA20_POLY1305_SHA256 MAY also be supported.
- The mandatory certificate public-key type is ECDSA P-256. Certificate signatures MUST use SHA-256 or stronger.
- TLS server identity MUST be verified against the configured PACN service endpoint. Insecure certificate validation bypasses are prohibited.
- HTTP/1.1 is the mandatory baseline. HTTP/2 MAY be supported when it preserves the same request, response, authentication and streaming semantics.
- The profile uses synchronous request/response control messages only; it does not use server-push events, a message broker, WebSocket, gRPC, QUIC or an application-level message signature. Task progress/completion is retrieved through task.read polling. Direct mTLS protects the complete request/response exchange. Protected messages are not relayed in this profile.

### 4.2 JSON control messages

- Control request and response bodies MUST use UTF-8 JSON conforming to RFC 8259 and the profile's field definitions.
- JSON object member names use lower_snake_case.
- JSON numbers MUST be exact integers within the declared range. Decimal quantities MUST use a decimal string plus an explicit semantic type; binary floating-point conversion MUST NOT change a value.
- Unknown fields are rejected unless the owning contract/profile explicitly marks them as safely ignorable optional extensions.
- A control JSON document MUST NOT exceed 1 MiB. The envelope metadata fields other than payload MUST NOT exceed 64 KiB; payload is bounded by the overall 1 MiB document limit. Artifact bytes are streamed separately.
- A receiver MUST reject malformed, over-limit or unsupported required fields before application processing. The receiver MUST evaluate freshness as `receiver_evaluation_instant < expires_at`; equality is expired. It MUST reject an expired message before duplicate/idempotency lookup or application processing.

### 4.3 Semantic envelope

Every protected control request MUST contain:

| Field | Type | Meaning |
|---|---|---|
| message_id | UUIDv7 string | Stable logical Message ID |
| message_kind | string | request or response; MVP profile does not use event messages |
| sender | PrincipalRef object | Authenticated acting principal |
| audience | Audience object | principal_ref recipient PrincipalRef and operation_scope exact operation identifier |
| operation | string | Exact profile operation identifier |
| profile | object | profile_id and profile_version |
| contract_versions | object | Exact versions relevant to this operation |
| created_at | RFC 3339 UTC timestamp | Message creation instant |
| expires_at | RFC 3339 UTC timestamp | Finite message validity bound |
| correlation_id | UUIDv7 string | Required for request/response and correlated events |
| operation_key | UUIDv7 string | Required for state-changing operations; equals Task idempotency_key for task.submit |
| ordering | object or null | Authority identity, ordering scope and sequence when the owning contract requires it |
| payload | object | Operation-specific semantic content |

A successful control response MUST use message_kind=response, a new Message ID, the same Correlation ID, the same Operation Key when present, the same operation identifier, the server Service Principal as sender, and the original request sender as audience.principal_ref. Successful control responses use HTTP 200; Task acceptance/rejection and Artifact transfer state are represented in the response payload, not inferred from HTTP status. A transport-level HTTP success MUST NOT be treated as application-level success.

### 4.4 Reference encoding

The following reference objects are used consistently:

- PrincipalRef: object with administrative_domain_id, principal_type and principal_id.
- NodeRef: object with administrative_domain_id and node_id.
- TaskRef: object with administrative_domain_id and task_id.
- ArtifactRef: object with administrative_domain_id and artifact_id plus the immutable content metadata required by Artifact.
- Audience: object with principal_ref (the recipient PrincipalRef) and operation_scope (the exact operation identifier). For a request, principal_ref is the receiving Service Principal; for a response, it is the original request sender.
- IDs are opaque strings unless a specific identifier rule below applies. Implementations MUST compare opaque identifiers exactly and MUST NOT normalize case or Unicode.

The principal_type values for the two required Security principals are agent and service. A request audience MUST identify a Service Principal; a response audience MUST identify the original request sender PrincipalRef. Administrative Domain IDs, Principal IDs, Node IDs, Task IDs, Attempt IDs, LaunchRefs, Message IDs, Correlation IDs, Operation Keys, Artifact IDs and Transfer IDs MUST use UUIDv7 lowercase canonical text. NodeRef and PrincipalRef MUST remain separate even when one Worker process is associated with both.

### 4.5 Time and ordering

- Timestamps MUST be RFC 3339 UTC instants with an explicit Z suffix and up to nine fractional decimal digits. Local-time timestamps and timezone-less values are invalid.
- Sequence values MUST be integers in the inclusive range 0 through 9,007,199,254,740,991 so every JSON implementation can represent them exactly. A sequence MUST NOT wrap; a new authority ordering scope MUST be established before exhaustion.
- Authority-issued sequence/order identities, not wall-clock timestamps or message arrival order, determine state and revocation ordering.
- A receiver MUST reject an expired message. Clock uncertainty that prevents safe validity evaluation MUST fail closed for protected operations.



### 4.6 Canonical NodeRef ordering

Where this profile requires a deterministic NodeRef tie-break, implementations MUST compare canonical UUIDv7 octets, not JSON text, display strings, locale collation, or serialized object bytes. Parse each canonical lowercase UUID string into its 16 UUID octets in network order (the first hexadecimal pair is octet 0; hyphens are separators and are not bytes). Compare NodeRefs as the tuple `(administrative_domain_id_octets, node_id_octets)`: compare the 16 administrative-domain octets lexicographically as unsigned bytes; if equal, compare the 16 node-ID octets the same way. The first differing octet determines order; if all octets are equal, the NodeRefs are equal. This comparator is independent of host endianness and JSON member order.

## 5. Authentication and authorization binding

- The Security Authority issues X.509 client certificates to Agent and Service Principals. A Node is not itself a Principal; a Worker process certificate carries separate PrincipalRef and NodeRef SAN values.
- The API server certificate MUST have the serverAuth extended key usage; client and bootstrap certificates MUST have the clientAuth extended key usage. The API server certificate MUST contain exactly one Service PrincipalRef URI SAN. Each normal client certificate MUST contain exactly one URI SAN identifying its PrincipalRef using: urn:pacn:principal:<domain-id>:<principal-type>:<principal-id>. A Worker certificate MUST contain exactly one additional NodeRef URI SAN using: urn:pacn:node:<domain-id>:<node-id>. A bootstrap enrollment certificate contains the pre-provisioned Service PrincipalRef URI SAN plus one URI SAN of the form urn:pacn:enrollment:<domain-id>:<enrollment-id>; it is valid only for the node.enroll operation. The node.enroll envelope sender MUST equal that Service PrincipalRef, and the enrollment record MUST bind the PrincipalRef, EnrollmentRef and pending NodeRef. A certificate without a NodeRef MUST NOT be treated as a Worker Node identity. A Worker Node's approved role set MUST include pacn:worker; roles MUST NOT be inferred from its PrincipalRef or advertised capabilities. The Security Authority MUST derive the issued certificate SANs from the pre-provisioned enrollment record; client-supplied CSR SANs MUST NOT override them.
- The API origin and trust anchors are provisioned out of band. Clients MUST validate the TLS hostname, certificate chain, serverAuth EKU and API Service PrincipalRef SAN; the API MUST validate client certificate chain, clientAuth EKU, SAN binding, validity and current revocation/status. Trust-on-first-use is not permitted.
- Each URI component is UTF-8 percent-encoded according to RFC 3986. Decoding occurs exactly once. Invalid or ambiguous encodings are rejected.
- An administrator MUST provision a Pending Node and a single-use enrollment credential out of band before first enrollment. The bootstrap credential MUST be an mTLS client certificate for the pre-provisioned Service PrincipalRef, bound to one enrollment ID and domain, with a maximum validity of 15 minutes; it MUST be consumed once and MUST NOT authorize any operation other than node.enroll. The successful response's service_principal_ref MUST equal the authenticated envelope sender. The node.enroll request MUST include a PKCS#10 CSR generated locally by the Node using ECDSA P-256 with SHA-256; the private key MUST NOT leave the Node. Successful enrollment binds the assigned NodeRef to a Service Principal and returns a Security Authority-signed leaf client certificate plus an issuer-ordered intermediate chain (which may be empty when the issuing CA is the configured trust anchor). certificate_fingerprint_sha256 is SHA-256 over the DER-encoded leaf certificate; certificate_not_before and certificate_not_after match the leaf validity interval. The Security Authority MUST issue the normal certificate for the same Service PrincipalRef with the PrincipalRef and NodeRef SANs derived from the approved enrollment record. Agent Principals are provisioned by an authorized administrator and receive their own certificates. Normal client certificate validity MUST NOT exceed 30 days. Renewal, rotation, invalidation and revocation are performed by authorized Security Authority administrative operations outside this profile's agent/Worker wire-operation set; their effects MUST be authoritative on every subsequent protected request.
- The receiving service MUST validate that the presented normal certificate fingerprint is currently active for the mapped PrincipalRef on every protected request. For the bootstrap enrollment certificate, it MUST validate that the EnrollmentRef is pending, unexpired and unused; that certificate is accepted only for node.enroll. If current credential status cannot be established, the request fails closed. A previously established TLS connection MUST NOT bypass per-request credential-status and authorization checks.
- mTLS authentication establishes the acting PrincipalRef only. It does not establish Node lifecycle eligibility, role assignment, task authorization or permission to access an Artifact.
- Every protected operation MUST be authorized for its exact operation/resource/scope/audience before the receiving authority performs it. The receiving authority MUST consult current Security Authority policy/credential state and record the decision; this check may be performed inline or through an internal Security Authority call and does not require a separate security.authorize wire message for every poll/read/report. The security.authorize wire operation returns an explicit decision record for cross-authority use, especially Executor launch. Node role, capability claims and network reachability are never authorization substitutes.
- Authorization decisions in this profile MUST have a maximum validity of 30 seconds from issuance. At the Execution LaunchGate, the Worker MUST directly call security.launch.consume over mTLS at the discovered API origin to validate and atomically consume the single-use decision for the exact LaunchRef and complete launch context. The consume request MUST bind DecisionRef, LaunchRef, TaskRef, Attempt ID, Worker NodeRef, Executor ID/version, Task class version and effective scope. If the Security Authority is unavailable or consumption is uncertain, launch fails closed. A previously consumed decision MUST NOT authorize a second process start.
- Raw long-lived credentials MUST NOT appear in Task payloads, command arguments, message diagnostics or Artifacts.
- Security audit events MUST be retained for at least 30 days. Authorized export MAY be performed as UTF-8 JSON Lines; export is disabled to ordinary principals and is not a prerequisite for an authorization decision.



### 5.1 Enrollment retry linearization and one-time credential use

For `node.enroll`, the TLS handshake MUST first validate the client certificate chain, clientAuth EKU and parseable identity SAN binding; a handshake failure terminates the connection before HTTP and produces no PACN ErrorResponse. After the HTTP request is received, the receiver MUST apply request validation (including size, JSON shape, required fields and freshness) and then contract compatibility in the Common Error Model order. It MUST then authenticate the certificate's mapped Service PrincipalRef and verify certificate validity and current revocation/status before authorization or idempotency lookup. The current-status check MUST occur on every delivery, including retries; an idempotency record MUST NOT bypass a currently revoked, expired, invalid, or wrong-audience certificate.

After those checks, the Node Authority MUST serialize processing by `(authenticated Service PrincipalRef, operation=node.enroll, Operation Key)`. It MUST look up the idempotency record before requiring the EnrollmentRef to remain unused:

1. If a record exists and the typed semantic request content is identical, return the previously recorded response without re-consuming the bootstrap EnrollmentRef or issuing another certificate.
2. If a record exists but the semantic request differs, reject with `state_conflict`, phase `identity_resolution_enrollment`, HTTP 409; do not change enrollment state.
3. If no record exists, verify that the EnrollmentRef is pending, unexpired and unused, that it is bound to the authenticated Service PrincipalRef/domain/NodeRef, and that the requested Node remains Pending. Then atomically consume the EnrollmentRef, bind the approved CSR/roles to the Node, issue the result, and persist the idempotency outcome. A failed or uncertain transaction MUST NOT leave the credential consumed without a recoverable operation record or issue a second certificate on retry.

Semantic equality is evaluated over the validated typed `node.enroll` payload, not JSON member order, whitespace, envelope Message ID, Correlation ID, timestamps, or transport metadata. The CSR is compared by its decoded PKCS#10 DER octets; `requested_roles` is compared as a set; all other defined payload fields, including `enrollment_id`, `node_ref` and `display_name` when present, participate in equality. A retry whose original envelope has expired is rejected by the freshness rule before this lookup; it is not an idempotent replay exception. Reuse of a consumed EnrollmentRef with a different Operation Key and no matching idempotency record is rejected as `enrollment_rejected`, phase `identity_resolution_enrollment`, HTTP 403.

## 6. HTTP endpoint and error binding

The PACN service base path is /pacn/v1. The configured service base URL is obtained out of band or from the authenticated discovery document.

The discovery endpoint is GET /.well-known/pacn over TLS 1.3 with server authentication; client mTLS is not required because the response contains only public protocol metadata. It returns the exact profile, contract versions, server Service PrincipalRef and relative endpoint paths defined by DiscoveryResponse. The configured service origin is supplied out of band. The returned service_principal_ref is the single API Service PrincipalRef for all profile operations and MUST exactly match the TLS server certificate's PrincipalRef SAN. Discovery MUST NOT disclose credentials, private topology or protected inventory.

All JSON control operations use POST /pacn/v1/messages with one semantic request envelope. This avoids requiring request bodies on HTTP GET and gives all operations one correlation, version and error contract. The envelope operation field selects the operation. Artifact byte streaming is the only exception:

| Operation | Method and path | Body |
|---|---|---|
| Any JSON control operation | POST /pacn/v1/messages | JSON semantic envelope |
| Upload Artifact bytes | PUT /pacn/v1/artifacts/{artifact_id}/content | application/octet-stream |
| Download Artifact bytes | GET /pacn/v1/artifacts/{artifact_id}/content | application/octet-stream response |

The upload/download requests MUST include PACN-Profile, PACN-Operation, PACN-Transfer-ID, PACN-Correlation-ID and Content-Type headers; Content-Type is application/octet-stream. Upload additionally requires Content-Length and PACN-Digest; a download response MUST include Content-Length and PACN-Digest. A successful upload response is a JSON ArtifactUploadResponse containing the completed ArtifactRef and Transfer ID; a successful download response is the raw Artifact bytes. Header names are case-insensitive; header values are compared according to their declared syntax. PACN-Profile is exactly pacn:mvp-protocol-v1/0.1.1. PACN-Transfer-ID and PACN-Correlation-ID are canonical UUIDv7 strings. PACN-Digest is sha-256:<64 lowercase hexadecimal digits>. The PACN-Operation header is exactly artifact.content.upload or artifact.content.download. The upload/download request headers are defined by TransferRequestHeaders; successful download response headers are defined by DownloadResponseHeaders; the successful upload JSON body is defined by ArtifactUploadResponse. These requests use the same mTLS authentication, Security authorization, freshness, size and audit rules as control messages. Transfer state is queried using the artifact.transfer.read control operation.

Each operation uses the semantic request envelope and the exact payload fields defined by its owning Specification. The JSON envelope operation field MUST use these exact control identifiers: node.enroll, node.read, capability.publish, node.status.publish, task.submit, task.read, task.cancel.request, task.worker.poll, task.claim.accept, task.claim.renew, task.claim.read, task.attempt.report, task.reconciliation.record, security.authorize, security.launch.consume, artifact.create, artifact.read, artifact.transfer.read, artifact.retention.change and artifact.delete. The binary-transfer PACN-Operation header uses artifact.content.upload or artifact.content.download. Operation identifiers are stable lower_snake_case segments separated by a dot.

Errors use a JSON object with:
- category: one Common Error Model core category;
- phase: the Common Error Model validation phase;
- detail_code: optional owning-specification detail code;
- correlation_id: when available;
- message: human-readable text, never parsed as a machine identifier;
- secondary_causes: optional ordered objects containing category, phase and optional detail_code, redacted according to Security;
- affected_resource: optional resource_type/resource_ref object, only when disclosure is authorized;
- event_reference: optional stable event reference.

The Security authorization action values used by this profile are node.enroll, node.read, capability.publish, node.status.publish, task.submit, task.read, task.cancel, task.worker.poll, task.claim.accept, task.claim.renew, task.claim.read, task.attempt.report, task.reconcile, artifact.create, artifact.read, artifact.content.upload, artifact.content.download, artifact.delete, artifact.retention.change and executor.launch. The profile uses the exact scope strings corresponding to these action names, with artifact.publish used for Artifact output publication. The SecurityAuthorize payload acting_principal MUST equal the authenticated envelope sender; a supplied originating_principal MUST be independently authorized and MUST NOT be inferred. A Security decision MUST bind the exact action, resource reference, scope and intended acting service audience. For Executor launch, this decision audience is the Worker Service PrincipalRef; the security.launch.consume envelope itself is addressed to the single discovered API Service PrincipalRef.

The HTTP status mapping is mandatory:

| HTTP status | Common Error Model category / condition |
|---:|---|
| 400 | invalid_request, input_invalid, invalid_requirement |
| 401 | unauthenticated |
| 403 | authorization_denied, policy_denied, enrollment_required, enrollment_rejected, node_lifecycle_denied, role_not_assigned, trust_not_established |
| 404 | node_not_found; resource_unavailable only when detail_code identifies a deliberately non-disclosing missing/hidden resource |
| 408 | resource_unavailable with detail_code artifact.transfer_limit_exceeded when the transfer duration expires |
| 409 | node_identity_conflict, claim_conflict, state_conflict |
| 413 | resource_unavailable with detail_code artifact.transfer_limit_exceeded or communication.message_size_limit |
| 415 | unsupported_contract |
| 422 | capability_unsatisfied |
| 429 | resource_unavailable with detail_code admission.limit or artifact.transfer_limit_exceeded |
| 500 | internal_error |
| 503 | node_unavailable, capability_indeterminate, executor_unavailable; resource_unavailable with detail_code service.unavailable or communication.replay_state_unavailable |

execution_failed, execution_timed_out and outcome_unknown are Task result categories for an accepted Task and MUST be represented in the Task result/TaskReadResponse, not converted into a transport failure. For resource_unavailable, the HTTP status and detail_code together identify the applicable mapping. A connection timeout with no response remains delivery uncertainty and MUST NOT be interpreted as non-execution.



### 6.1 Envelope validation and error binding

| Condition | Common Error Model category | Phase | Detail code | HTTP |
|---|---|---|---|---:|
| Malformed JSON, missing required envelope field, invalid field type/value, or invalid timestamp syntax | `invalid_request` | `request_validation` | `communication.malformed_envelope` | 400 |
| Message evaluated at or after `expires_at` | `invalid_request` | `request_validation` | `communication.message_expired` | 400 |
| Control JSON document exceeds 1 MiB, or non-payload envelope metadata exceeds 64 KiB | `resource_unavailable` | `request_validation` | `communication.message_size_limit` | 413 |
| Unsupported profile version, required Contract version, or unknown required semantic field/feature | `unsupported_contract` | `contract_compatibility` | `communication.unsupported_contract` | 415 |
| Same Message ID reused with different semantic content | `state_conflict` | `request_validation` | `communication.message_id_conflict` | 409 |
| Fresh message whose replay state cannot be read or established safely | `resource_unavailable` | `request_validation` | `communication.replay_state_unavailable` | 503 |
| TLS handshake or record integrity/peer-authentication failure | `unauthenticated` | `authentication` | `communication.transport_integrity_failure` | No HTTP response; terminate connection |

A repeated Message ID with identical semantic content inside the freshness window MUST return/expose the previously recorded outcome and MUST NOT apply the operation again; it is not an error response. Semantic equality excludes transport-only metadata but includes the full typed message semantics. A Message ID reused with different semantic content MUST be rejected as shown above. A fresh request whose replay state is missing or unavailable MUST fail closed as shown above. TLS integrity or peer-authentication failure occurs before an authenticated HTTP request exists: the connection is terminated, no PACN ErrorResponse is sent, and no application handler is invoked. The receiver MUST enforce byte-size limits before fully parsing or dispatching the document. It MUST NOT invoke an operation handler for any rejected row. A control-message size rejection MUST use `communication.message_size_limit` and MUST NOT use the Artifact transfer detail `artifact.transfer_limit_exceeded`. An expired message MUST NOT be accepted merely because its Message ID or Operation Key has a recorded outcome. The HTTP response body for application-level errors MUST conform to `ErrorResponse`, including required `category`, `phase` and human-readable `message`; detail codes supplement but never replace the core category.

## 7. Communication and retry bounds

- Maximum message validity: 5 minutes.
- Duplicate Message ID and replay outcome retention: at least 24 hours.
- A message outside its freshness window MUST be rejected. If replay/duplicate status cannot be determined safely, fail closed.
- Control-operation response wait: 30 seconds unless the operation table below declares a longer bound.
- Control operations MUST use the same Message ID on redelivery, the same Correlation ID across retries, and the same Operation Key for one logical operation.
- Maximum automatic transport retries: 2 retries after the initial attempt, with delays of 250 ms and 1 second. Retry is permitted only where the owning Task/Security/Artifact semantics permit it. outcome_unknown MUST NOT itself authorize retry.
- Task submission retries MUST reuse the same submitter-scoped idempotency key and semantic request. For task.submit, the envelope Operation Key and payload idempotency_key MUST be the same UUIDv7 value. For task.worker.poll, the Operation Key MUST equal poll_id. task.claim.accept and task.claim.renew require stable Operation Keys across retries. For task.attempt.report, the Operation Key MUST equal event_id; for task.reconciliation.record, it MUST equal record_id; for security.launch.consume, it MUST equal LaunchRef. task.claim.read, task.read, node.read, artifact.read and artifact.transfer.read are read operations and do not use Operation Keys. Task idempotency records MUST be retained for at least 24 hours.
- State-changing operations MUST return the previously recorded outcome for a duplicate Operation Key or report explicit uncertainty/conflict; they MUST NOT apply the operation twice.
- No global message ordering is assumed. Task, Node, Security and Scheduling authority sequences remain authoritative.

## 8. Artifact binding

- Artifact IDs and Transfer IDs MUST use UUIDv7 lowercase canonical text.
- Content digest algorithm: SHA-256. The wire value is sha-256:<64 lowercase hexadecimal digits>.
- Artifact bytes use application/octet-stream and are streamed separately from the JSON control envelope.
- Content-Length and PACN-Digest are mandatory. The Content-Type is application/octet-stream. The declared digest and exact byte length MUST be verified before publication and on download.
- Maximum Artifact size: 1 GiB (1,073,741,824 bytes), inclusive.
- Maximum concurrent Artifact transfers: 2 per Worker Node.
- Maximum duration for one transfer: 30 minutes, measured from the Artifact Authority's accepted transfer-initiation instant.
- Resumable byte-range transfer is disabled in this profile. A transfer interrupted before completion is aborted. The sender queries transfer state before deciding whether a new transfer is safe.
- The artifact.create response returns the Artifact ID, Transfer ID and relative upload path. The PUT response marks the Artifact complete only after exact length, digest and durable-commit verification; it returns the published ArtifactRef. The artifact.read response returns metadata and a newly issued download Transfer ID. Transfer IDs are idempotency identities. Repeated status/completion requests for the same Transfer ID return the same effective transfer state. A completed transfer MUST NOT create a second Artifact or alter its bytes.
- An upload with uncertain completion MUST be reconciled by querying its Transfer ID. If the transfer is completed, the sender MUST use the existing ArtifactRef. If it is confirmed aborted, a retry MUST use a new Transfer ID and Artifact ID. If its state remains unknown, the sender MUST stop and MUST NOT create a replacement Artifact or repeat publication.
- TaskSubmit input ArtifactRefs MUST have retention_class=task-input. Task input Artifacts MUST have an expiry at least 24 hours after the Task acceptance instant. The Task Authority MUST reject a submission before acceptance if any required input's declared expiry is earlier; Artifact retention is not silently extended at admission. An input Artifact referenced by a nonterminal Task MUST remain available until that Task is terminal, even if its declared expiry has passed. Task output ArtifactRefs MUST have retention_class=task-output and MUST be bound to the exact TaskRef and Attempt ID. Task output Artifacts MUST be retained for at least 7 days after publication. A profile implementation MAY retain longer. Authorized retention changes MUST NOT shorten an active Task input commitment or the 7-day output floor. The exact retention_class and expires_at instant MUST be disclosed in every ArtifactRef returned to authorized callers.
- artifact.delete MUST be rejected while now is earlier than expires_at or while any nonterminal Task references the Artifact. After expiry and release of all active Task references, deletion makes the Artifact logically unavailable; physical erasure is not guaranteed.
- Required inputs are preflighted at the LaunchGate. Missing, expired, deleted, unauthorized, unavailable or corrupt input prevents Executor initiation.



### 8.1 Artifact publication versus authoritative Task output

Artifact reservation, byte-transfer completion, Artifact publication, and Task acceptance of an output are distinct events and MUST be observable as distinct states. `artifact.create` returns an ArtifactReservation only; it MUST NOT return a resolvable ArtifactRef or establish publication. Successful content upload establishes only the transfer outcome until the Artifact Authority verifies exact length, digest, durable commit and current Task/Attempt eligibility. Artifact publication still MUST NOT by itself establish that the Artifact is an accepted Task output or that the Task/Attempt succeeded.

For a `task-output` Artifact, the Artifact service MUST bind immutable metadata to the exact TaskRef and Attempt ID. Before publishing an output as a normal resolvable ArtifactRef, it MUST establish that the referenced Attempt generation is currently eligible under the Task Authority's authoritative state, or keep the object staged/quarantined and unavailable as a published output. The Artifact service MUST NOT independently decide Task or Attempt authority.

After publication, the Worker MUST submit the output reference through the Task Authority's normal Attempt-result path. The Task Authority MUST independently validate the exact TaskRef, Attempt ID, Worker NodeRef, ClaimRef and current claim generation, and MUST atomically record whether each output reference is accepted for that Attempt. Only references accepted by the Task Authority are authoritative Task outputs. A stale, expired, superseded, cancelled, or otherwise ineligible Attempt MUST NOT have its output accepted; a superseded claim/generation is rejected as `claim_conflict` in `claim_validation` (HTTP 409), while a current claim attempting an invalid Task state transition is rejected as `state_conflict` in `result_reconciliation` (HTTP 409).

An immutable Artifact object that was validly published before its Attempt became superseded MAY remain stored under its own Artifact identity, subject to Security and retention policy, but it is orphaned/non-authoritative: it MUST NOT appear in the Task's accepted output set, MUST NOT satisfy a required output, and MUST NOT cause the Task to become succeeded. `TaskReadResponse` and any Task result MUST expose only Task-Authority-accepted output references as authoritative outputs. Artifact existence or readability MUST NOT imply Task acceptance.



### 8.2 Transfer limit boundary semantics

The maximum Artifact size is inclusive: a declared length of exactly 1,073,741,824 bytes is admissible; a larger declared length MUST be rejected before the request body is accepted as a transfer. The error is `resource_unavailable`, phase `resource_admission`, detail code `artifact.transfer_limit_exceeded`, HTTP 413.

The concurrent-transfer limit is counted per authenticated Worker NodeRef across its active upload and download transfers. A transfer becomes active when the Artifact Authority accepts its initiation and remains active until the Authority records it completed or aborted. With two active transfers, a third initiation MUST be rejected before a Transfer ID is admitted; the error is `resource_unavailable`, phase `resource_admission`, detail code `artifact.transfer_limit_exceeded`, HTTP 429. A completed or confirmed-aborted transfer releases its slot; an unknown transfer state does not release the slot.

The duration clock starts at the Artifact Authority's accepted transfer-initiation instant. The transfer MUST reach its durable completed state strictly before `transfer_started_at + 30 minutes`; the interval is half-open and equality is expired. If the durable completion commit has not occurred before that instant, the Authority MUST abort the transfer and MUST NOT publish a completed Artifact. The duration-limit response is `resource_unavailable`, phase `resource_admission`, detail code `artifact.transfer_limit_exceeded`, HTTP 408. The sender MUST query the Transfer ID after an uncertain response and MUST NOT create a replacement until the prior state is confirmed aborted.

## 9. Worker assignment, Claim and Attempt protocol

The Task Authority is the Claim Authority in this profile and coordinates the Scheduling Authority. Workers communicate directly with the Task Authority; no message broker or push channel is used.

### 9.1 Worker polling and assignment

- An idle Worker calls task.worker.poll with a fresh UUIDv7 poll_id, its authenticated Worker NodeRef and wait_timeout_ms from 0 through 20,000. The envelope Operation Key MUST equal poll_id. The Worker MUST durably persist poll_id and the exact request before transmission; a lost response MUST be retried with the same Message ID, Correlation ID and Operation Key.
- The Task Authority returns at most one assignment, a cancellation/control instruction for the supplied active Attempt, or neither. It MUST NOT return both an assignment and a control instruction in one response.
- An idle Worker MUST NOT have more than one unaccepted assignment. A Worker with an active or uncertain Attempt MUST include that Attempt in active_attempt and MUST NOT receive a new assignment.
- An assignment contains assignment_id, TaskRef, Attempt ID, attempt sequence, assignment expiry, exact task-class and Executor references/versions, requirements, Artifact inputs, resource budget, side-effect declaration, retry policy and deadline.
- Assignment validity is 30 seconds from assignment creation. A Worker MUST accept it before assignment_expires_at; otherwise it is stale and MUST be rejected.
- The response always sets next_poll_after_ms=1,000; the field is used when assignment=null and control=null. The Worker MAY use a long poll up to 20 seconds. A poll_id is single-use for one semantic request; an identical retry returns the recorded assignment/control/empty result, while a different request with the same poll_id is a conflict. Poll results are retained for at least 24 hours.
- A control instruction in this profile is cancellation only. The Worker MUST report cancellation as complete only after positive process-stop evidence; otherwise it reports lost/unknown with side-effect certainty.
- For every Worker-originated operation, envelope.sender MUST equal the certificate PrincipalRef SAN and every payload worker_node_ref MUST equal the certificate NodeRef SAN. For capability.publish and node.status.publish, the payload node_ref MUST equal the certificate NodeRef SAN. For task.worker.poll, the assigned Worker NodeRef MUST also match exactly.

### 9.2 Claim acceptance and renewal

- The Worker MUST call task.claim.accept for the exact assignment_id, TaskRef, Attempt ID, attempt sequence and Worker NodeRef before preparing or launching an Executor.
- The Claim Authority issues one ClaimRef with generation 1, claim_started_at and claim_expires_at = claim_started_at + 60 seconds.
- Claim validity is the half-open interval [claim_started_at, claim_expires_at). Equality with expiry is expired.
- The Worker MUST renew every 20 seconds using task.claim.renew. An accepted renewal preserves ClaimRef and claim_started_at, increments claim_generation by exactly 1 and sets claim_expires_at to the authority acceptance instant plus 60 seconds.
- A renewal MUST be accepted only before the current expiry. Grace period is zero. A renewal that does not strictly extend expiry is rejected.
- A retry of claim.accept or claim.renew MUST use the same Message ID, Correlation ID and Operation Key. A lost renewal response is reconciled with task.claim.read; the Worker MUST NOT assume the lease was extended.
- task.claim.read returns the authoritative current claim state, generation and interval. A superseded/expired generation MUST NOT regain authority.
- Claim expiry, Worker disconnection or Node revocation does not prove the Executor stopped and does not release the per-Worker execution slot while a process may still run.

### 9.3 Attempt event reporting

- The Worker reports each accepted Attempt event through task.attempt.report. The first Worker event_sequence is 1; subsequent values are contiguous and strictly increasing for that Attempt, including across restart/reconnect. Before process start, the Worker MUST durably persist the Task/Attempt/Claim context, current claim generation, next event sequence and the immutable event ID/payload before transmission. After restart it MUST resume the same event identity and sequence; if that state cannot be recovered, it MUST NOT request another assignment and MUST report the prior Attempt as lost/unknown when it can prove the binding.
- Each report has a stable event_id. The envelope Operation Key MUST equal event_id. Redelivery with the same event_id and identical semantic content is idempotent; reuse with different content or sequence is a conflict.
- Every event binds TaskRef, Attempt ID, Worker NodeRef, ClaimRef, current claim_generation, exact TaskClassRef and Executor ID/version. A stale/superseded generation MUST NOT commit authoritative Attempt/Task state.
- Allowed event_type values are preparing, running, succeeded, failed, cancelled, timed_out, rejected and lost. The report includes observed_at, process_state, execution_started, side_effect_certainty and evidence references.
- preparing means the Executor has not started. running requires positive process-start evidence. succeeded/failed/cancelled/timed_out require process-exit evidence and the task-class result contract. rejected is valid only with proof of no start and side_effect_certainty=none_known. lost represents unknown process state and MUST NOT be reported as stopped or not-started.
- A succeeded identity-transform Attempt MUST include exactly one accepted task-output ArtifactRef; a succeeded self-test Attempt MUST include no Artifact output. Non-success Attempt events MUST include no accepted outputs. A Task MUST NOT become succeeded until required outputs are accepted.
- The Task Authority buffers out-of-order Worker events and MUST NOT apply an event while a preceding Attempt-local sequence is missing. If the gap remains unresolved when the Claim expires, the Attempt becomes lost/unknown and requires reconciliation; no terminal outcome is inferred. It assigns the separate Task-level event sequence and returns the accepted Attempt state and Task state. Worker event sequence and Task Authority sequence MUST NOT be conflated.
- The Worker MUST NOT emit more than one authoritative terminal event for an Attempt.

### 9.4 Reconciliation

- A lost Attempt remains historically lost. It is not rewritten by reconciliation.
- An authorized administrator/reconciliation authority submits task.reconciliation.record with a unique record_id, exact Task/Attempt/Worker/claim-generation binding, reconciliation_authority equal to the authenticated envelope sender, reason, outcome, side-effect certainty, evidence references and expected_head_record_id. The Task Authority supplies decision_time and record_sequence.
- The Task Authority assigns a strictly increasing record_sequence beginning at 1 and decision_time, and serializes the append-only reconciliation chain. A first record has expected_head_record_id=null; each later record MUST name the current effective head. task.read exposes the effective reconciliation chain in ascending record_sequence order and the effective head; Attempt records are returned in ascending attempt_sequence order.
- The envelope Operation Key MUST equal record_id. Duplicate identical records return the recorded result; stale-head, branched or conflicting records are rejected.
- Outcomes are confirmed_succeeded, confirmed_failed, confirmed_cancelled, confirmed_timed_out, confirmed_not_started and unresolved. Insufficient/conflicting evidence MUST produce unresolved and leave the Task unknown or manual_review.
- A Task MAY return to queued only when an accepted confirmed_not_started record establishes safe retry and the pinned retry policy permits it. The profile never automatically retries an uncertain outcome.

## 10. Scheduling and Task bounds

- Queue order is strict FIFO by the Task Authority's Queue Sequence.
- Priority extensions are disabled.
- The profile does not skip an unplaceable queue head; later Tasks remain queued until the head becomes placeable, is rejected, is cancelled or expires.
- Candidate selection first applies the mandatory Node lifecycle, role, capability, authorization and resource eligibility predicates. Every candidate has administrator preference rank 0 in this profile; no local or learned preference is permitted. Canonical NodeRef byte ordering is therefore the deterministic final tie-break.
- Every Worker MUST publish two host-measured runtime Capability observations at least every 15 seconds: pacn:resource.cpu.available_millicores v1.0.0 (integer millicores) and pacn:resource.memory.available_bytes v1.0.0 (integer bytes). Both use information_class=runtime_observation, state=supported, source.category=host_measured and scope=execution. Their revisions MUST increase monotonically per Node/capability. Each observation MUST have max_age_ms=30,000; an earlier valid_until shortens that interval. Equality at max_age_ms remains fresh as defined by Capability.
- TaskSubmit carries an empty requirements array; the Task Authority derives exactly two predicates for the assignment: greater_than_or_equal against the selected Task class's CPU and memory budget, with scope=execution and max_age_ms=30,000. The TaskAssignment returns those two predicates. A Worker is eligible only when its Node lifecycle is active, its pacn:worker role is assigned, execution-scope Node status is online, its credential/trust is active, it has no active or uncertain Attempt, it implements both pinned Executors, and both resource observations are supported, fresh and at least the required values. degraded, unknown, unavailable or maintenance status; missing/stale/unknown/unavailable/insufficient observations; or an active/uncertain Attempt exclude the Worker.
- Resource observations are eligibility evidence, not reservations. The Task Authority MUST re-evaluate them at assignment and Claim acceptance; the Worker MUST enforce the fixed local budget at launch and reject before start if actual resources are insufficient.
- Worker status MUST be refreshed at least every 15 seconds and MUST be considered stale 45 seconds after the last authoritative observation. The reported JSON status values are unknown, online, degraded, unavailable and maintenance; they map one-to-one to the Node Specification's corresponding status terms. Worker execution availability uses scope execution. Unavailable, maintenance, unknown or stale status excludes the Worker for execution. Degraded status excludes the Worker from execution eligibility in this profile.
- Maximum queued Tasks per Administrative Domain: 1,000.
- Maximum active Attempts per Administrative Domain: 64.
- Maximum concurrently active Attempts per Worker Node: 1.
- Maximum Attempts per Task, including the initial Attempt: 3.
- Every Task uses max_attempts=3, retryable_categories=[execution_failed, execution_timed_out, executor_unavailable] and retry_uncertain=false. The Task Authority retries only after authoritative evidence establishes the prior process stopped and the result is definitive; a rejected-before-start Attempt may be reassigned. A lost/unknown outcome is never automatically retried.
- Claim validity duration: 60 seconds; renewal target: every 20 seconds; grace period: zero. The Task Authority's authoritative ordering decides expiry/renewal races.
- The Task Authority is the Claim Authority for every Attempt in this profile. No second or competing Claim Authority is permitted.
- Task idempotency records MUST be retained for at least 24 hours.

### 7.1 Task submission idempotency expiry

The guaranteed Task submission idempotency retention period is at least 24 hours from the admission authority's linearization point that first binds an accepted Operation Key to a semantic request and TaskRef. A submission rejected before acceptance MUST NOT reserve the key. While the binding is retained, an identical semantic request under the same `(Administrative Domain ID, submitter PrincipalRef, idempotency key)` scope MUST return the same TaskRef and identify reused acceptance; a different semantic request MUST be rejected as `state_conflict`, phase `request_validation`, HTTP 409. The comparison rules in TASK-REQ-152 and the atomic first-binding rule in TASK-REQ-153 apply.

The 24-hour value is a minimum guarantee, not a promise that records are deleted at exactly 24 hours. An authority MAY retain a binding longer; while it remains retained, the same idempotency behavior continues. Once the record has expired and been removed, the protocol provides no deduplication guarantee for that key. A client MUST NOT automatically retry an uncertain `task.submit` after the 24-hour guaranteed window. It MUST treat the original outcome as unresolved and require an explicit submitter decision before creating a new logical Task; any new logical submission MUST use a new Operation Key. Reusing an expired key when its binding is no longer retained is not a retry guarantee and MAY be treated as a new submission.
- These bounds do not turn observed CPU/memory into reservations and do not allow a claim expiry or disconnect to free a Worker slot while a prior process may still be running.

## 11. Task classes and Execution profile

The profile defines two immutable task classes:

| Task class | Executor | Fixed resource budget | Input/output contract | Parameters |
|---|---|---|---|---|
| pacn:task.self-test | pacn:executor.self-test | 250 millicores; 67,108,864 bytes memory; 10,000 ms; 65,536 output bytes | No Artifact input; returns a bounded structured result and no external side effects | Empty object |
| pacn:task.identity-transform | pacn:executor.identity-transform | 1,000 millicores; 536,870,912 bytes memory; 60,000 ms; 1,073,741,824 output bytes | Exactly one input Artifact; returns one byte-identical output Artifact no larger than the input; no external side effects | Empty object |

Both task classes use exact version 1.0.0 in this profile, and both Executor definitions use exact version 1.0.0. Every Worker admitted to this profile MUST implement both Executors. Resource budgets are fixed by class and MUST NOT be overridden by submitters. TaskSubmit.requirements is empty; the Task Authority derives the two CPU/memory predicates for scheduling. They MUST reject unknown parameters. self-test is bounded to 250 millicores, 64 MiB memory, 10 seconds and 64 KiB result output. identity-transform is bounded to 1,000 millicores, 512 MiB memory, 60 seconds and 1 GiB output; its output length MUST equal its input length and MUST NOT exceed the input bytes. The Task Authority MUST reject a request exceeding the selected class limits. The identity-transform class MUST reject zero or multiple inputs. The node.enroll operation is valid only with the one-time enrollment certificate and matching pending enrollment record. Successful enrollment activates only the pre-provisioned NodeRef and roles approved by the administrator; it does not grant additional roles. Both classes MUST declare retry-safe behavior only while the Task/Artifact idempotency contract can establish that a repeated attempt cannot create an ambiguous authoritative output. TaskSubmit and TaskAssignment MUST carry the exact profile retry policy: three maximum Attempts, the three listed retryable categories and retry_uncertain=false.

## 12. Execution profile

The minimum Executor catalogue contains:

| Executor ID | Required behavior | Side effects |
|---|---|---|
| pacn:executor.self-test | Return a bounded deterministic health/result record for the assigned Worker and profile support | None |
| pacn:executor.identity-transform | Read exactly one required input Artifact and publish one byte-identical output Artifact | No external side effects |

- Arbitrary shell, unrestricted script execution and privileged host operations are not supported.
- Every Executor definition and parameter schema is immutable and version-pinned for a Task.
- Every Worker MUST enforce a non-privileged execution identity, isolated workspace, process-tree tracking, CPU/memory/time/output bounds and no network egress for these two Executors.
- The identity-transform Executor MUST NOT read or write outside its assigned workspace and declared Artifact input/output boundary.
- Maximum identity-transform execution time: 60 seconds; memory: 512 MiB; CPU: 1 vCPU; output: no more than the input size and never above the Artifact maximum.
- If the host cannot enforce a required isolation or resource control, it MUST reject the Task before launch. Silent downgrade is prohibited.
- The profile defines observable enforcement requirements, not a mandatory OS, container runtime or sandbox product. If a Worker cannot enforce any required control, it rejects the Task before Executor initiation.

## 13. Compatibility and unsupported behavior

- Every request identifies pacn:mvp-protocol-v1 and its exact version, plus the exact Specification versions relevant to the operation.
- A peer MUST reject an unsupported profile major version, required contract version or mandatory semantic feature with unsupported_contract.
- Unknown required fields or semantics MUST be rejected. Only explicitly declared optional extensions may be ignored.
- Profile negotiation MUST complete before a protected operation is accepted.
- Implementations MUST advertise unsupported optional extensions; absence of an extension is not a failure unless the Task or profile marks it required.

## 14. Exclusions and residual limitations

This profile does not provide:
- standardized administrative APIs for principal provisioning, certificate renewal/revocation, policy updates or Node lifecycle changes; these remain authorized Security/Node Authority administrative operations outside the Worker/client wire-operation set;
- federation, cross-domain trust or delegated cross-domain execution;
- multiple active Control Planes, consensus or high availability;
- message broker delivery guarantees or global ordering;
- exactly-once execution or universal external-resource fencing;
- arbitrary shell/script execution, unrestricted network access or privileged host operations;
- resumable Artifact transfers, distributed filesystem semantics or guaranteed physical erasure;
- mandatory Gateway/Relay forwarding;
- a particular programming language, database, OS, container runtime or deployment vendor.

A successful conformance result for this profile does not establish production availability or security beyond the declared single-domain threat boundary.

## 15. Profile conformance scenarios

These scenarios validate bindings selected by this profile. They supplement the owning Specification scenarios and do not replace them.

### MVP-CONF-001 — mTLS principal and Node identity binding

Present valid certificates for an Agent Principal, a Service Principal and a Worker Service Principal with a separate NodeRef SAN. A mismatched SAN, unknown PrincipalRef, unexpected NodeRef or invalid certificate MUST be rejected; PrincipalRef MUST NOT be inferred from NodeRef or vice versa.

### MVP-CONF-002 — Single-use bootstrap enrollment

Use a valid bootstrap Service Principal certificate and a locally generated P-256 CSR for its Pending Node, then replay it, use it after expiry, or present it for another operation. The first valid request returns a certificate whose SANs derive from the approved enrollment record and whose validity does not exceed 30 days. Deliver the same still-fresh request concurrently and sequentially with the same Operation Key and semantically identical payload after the EnrollmentRef is consumed: every delivery returns the one recorded response and creates exactly one certificate/enrollment binding. Revoke or expire the bootstrap certificate before retry: reject before idempotency lookup. Reuse the key with different CSR/payload: `state_conflict`/409. Reuse the consumed EnrollmentRef with a different key: `enrollment_rejected`/403. An expired message is rejected before idempotency lookup.
### MVP-CONF-003 — JSON envelope and message bounds

Submit a valid envelope, malformed JSON, an unknown required field, an oversized control document, metadata above 64 KiB, and messages evaluated exactly at and after `expires_at`. Only a valid, bounded, unexpired envelope reaches application processing. Assert the exact category/phase/detail/HTTP mapping in Section 6.1: malformed input 400/`invalid_request`; expiry equality 400/`invalid_request`; size excess 413/`resource_unavailable`; unsupported required semantics 415/`unsupported_contract`.
### MVP-CONF-004 — Discovery and exact version matching

Fetch `GET /.well-known/pacn` over TLS server authentication and compare its single advertised profile ID/version and all nine Contract versions against the client's locally supported declaration. The exact match proceeds; any missing, extra, unsupported or mismatched required version stops the client before a protected request. Confirm no downgrade or inferred compatibility. Send a protected request with mismatched version context and assert 415/`unsupported_contract` before application handling. There is no separate version-selection operation.
### MVP-CONF-005 — Duplicate request and Operation Key

Redeliver the same Message ID and Operation Key, retry with the same Correlation ID, and reuse an Operation Key with different semantic content. The same operation returns its recorded outcome; conflicting content is rejected; no state transition is applied twice.

### MVP-CONF-006 — Credential revocation and authority outage

Revoke a credential through an authorized Security Authority administrative operation while a TLS connection remains open, then submit another protected operation; repeat while Security credential status cannot be established. The next protected operation is denied or fails closed; an established connection or cached status does not restore validity.

### MVP-CONF-007 — Artifact integrity and transfer bounds

Upload bytes with matching and mismatching SHA-256 digest/length; test exact 1 GiB and one byte over; initiate two concurrent transfers for one Worker NodeRef and reject a third; release a slot only after completion or confirmed abort; and test transfer completion immediately before, exactly at, and immediately after the 30-minute deadline measured from the accepted initiation instant. Only matching content within all bounds is published. Assert exact error category, phase, detail code and HTTP status for each limit.

### MVP-CONF-008 — Interrupted Artifact transfer

Interrupt an upload before completion, query its Transfer ID, and retry after confirmed abort. The old transfer remains aborted; a retry uses a new Transfer ID and Artifact ID. If the old transfer is completed, its existing ArtifactRef is returned; if state remains unknown, no replacement is created.

### MVP-CONF-009 — FIFO scheduling and deterministic candidate choice

Queue multiple Tasks with different Queue Sequences, disable priority, create an unplaceable queue head, and provide otherwise equivalent Workers with distinct NodeRefs. Queue order remains FIFO with no head skipping; candidate selection uses the Section 4.6 unsigned-octet tuple comparator. Include NodeRefs differing first in administrative_domain_id and then in node_id, UUIDs whose textual and bytewise order could be confused by a host-endian implementation, and equal NodeRefs. Independent implementations MUST select the same candidate; admission limits are never exceeded.
### MVP-CONF-010 — Executor allowlist and isolation

Submit both pinned task classes to a Worker with enforceable controls, then submit an unknown Executor or run where a required control cannot be enforced. Only the two profile Executors may launch; unsupported or unenforceable work is rejected before launch. Enforcement evidence MUST be collected by a trusted test controller outside the protocol Adapter from the actual OS/process/network enforcement boundary (or the fixture must prove pre-launch rejection). Adapter self-report, fixture constants, mocked kernel responses or implementation-authored claims are not evidence.
### MVP-CONF-011 — Capability and status freshness

Evaluate the exact CPU/memory Capability IDs with values below, equal to and above each Task class budget; test observations at, below and above the 30-second maximum age and Node status at, below and above the 45-second stale threshold. Boundary equality follows the Capability rule; missing, stale, unknown or insufficient evidence cannot establish eligibility.

### MVP-CONF-012 — Security audit retention

Generate credential, authorization, revocation, Artifact access and deletion events. An independently authenticated administrative test principal retrieves records through the authorized audit administration interface and verifies attribution, ordering, secret minimization and retention of at least 30 days; an ordinary principal is denied. Evidence MUST be read from the authoritative audit store or its independently controlled export, not synthesized by the protocol Adapter or implementation under test.
### MVP-CONF-013 — Artifact preflight and authoritative result

Make a required input missing, expired, unauthorized or corrupt immediately before launch, and separately exercise a task-output Artifact through staging, byte completion, Artifact publication, and Task Authority result acceptance. Test both a generation superseded before Artifact publication and a generation superseded after Artifact publication but before Task result acceptance. Assert separately: object/transfer state; Artifact publication state; Task Authority accepted-output set; Task terminal state. An orphaned immutable Artifact MAY remain stored but MUST NOT appear as an accepted Task output or satisfy Task success. The first input case prevents Executor initiation; stale Attempt output is rejected/quarantined or remains non-authoritative.
### MVP-CONF-014 — Discovery metadata and server identity

Call GET /.well-known/pacn without a client certificate over TLS 1.3 with server authentication. Verify that the returned Service PrincipalRef matches the server certificate SAN, the profile and contract versions match the pinned set, and endpoint paths are the defined relative paths. The endpoint returns no credential, private topology or protected inventory data. An unsupported or mismatched profile declaration is rejected before any protected operation.

### MVP-CONF-015 — Worker assignment and Claim lifecycle

Poll for an assignment, lose the response and retry with the same poll_id, accept it once, retry the same claim acceptance after a lost response, renew at the 20-second target, renew at the exact expiry boundary, and submit an old generation after renewal. One ClaimRef is issued; duplicate acceptance returns the same claim; renewal strictly extends the half-open validity interval and increments generation; equality with expiry is expired; stale generations cannot launch or commit authoritative events.

### MVP-CONF-016 — Attempt event ordering and reconciliation chain

Submit contiguous Worker event sequences, redeliver an identical event, reuse an event ID with different content, submit a stale-claim event, then append reconciliation records with correct, stale and branching expected heads. Identical redelivery is idempotent; conflicting IDs/sequences and stale generations are rejected; reconciliation remains one append-only chain; unresolved evidence never becomes a confirmed outcome or automatic retry.

### MVP-CONF-017 — Worker polling and cancellation control

Poll as an idle Worker, then with an active Attempt, with a cancellation pending, and with an unresolved/lost Attempt. An idle Worker receives at most one assignment; an active Worker receives no new assignment; assignment and control are never returned together; cancellation is delivered only to the matching active Attempt; the Worker reports cancelled only after process-stop evidence, otherwise the Task remains unknown/lost.

## 16. Design acceptance readiness checklist

- [x] All nine contract versions and their dependencies are pinned in one profile.
- [x] Wire encoding, transport, authentication, identity binding, endpoint conventions and error mappings are defined.
- [x] Operation request/response schemas and binary-transfer headers are machine-readable.
- [x] Every finite limit, retry, retention and ordering choice has a deterministic profile scenario.
- [x] Task, Scheduling, Security, Execution, Communication and Artifact authority boundaries remain unchanged.
- [x] Required Artifact preflight, publication uncertainty and stale-Attempt behavior have explicit outcomes and planned fixtures.
- [x] The machine-readable fixture plan maps all 536 MUST/MUST NOT requirements; planned fixtures are not reported as executed.
- [x] Residual risks, exclusions and unsupported guarantees are explicit.
- [x] Owner accepted the exact contract/profile set on 2026-12-18; see the readiness assessment acceptance record.
- [ ] L2 scenario-quality audit and L3 implementation/interoperability evidence remain later gates.

This checklist establishes readiness to enter owner design acceptance review. It does not claim L2/L3 or authorize runtime implementation, infrastructure changes or technical spikes.

## 17. Profile binding artifacts

The normative JSON wire schema for the common envelope, references, error object, MVP operation payloads and binary-transfer headers is published at [mvp-protocol-v1-0.1.1.schema.json](../schemas/mvp-protocol-v1-0.1.1.schema.json). The schema is the normative field/type binding for this profile's JSON envelope and operation payloads. If schema and prose appear inconsistent, the pinned Specification semantics and this profile's normative semantic prose take precedence; the schema MUST be corrected before the profile is accepted.


## 18. Revision status and compatibility

This document is a proposed clarification revision of the accepted `pacn:mvp-protocol-v1/0.1.0`. It is not accepted and MUST NOT be advertised or implemented as the active profile until explicit owner acceptance. The accepted 0.1.0 profile and schema remain unchanged. The candidate retains the same nine Contract versions and intended application semantics; it makes previously underspecified comparison, error, retry and authority boundaries deterministic. If review determines that any clarification changes rather than constrains the accepted semantics, the change MUST be treated as a separately versioned semantic revision rather than silently backported.
