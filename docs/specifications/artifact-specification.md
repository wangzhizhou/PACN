# PACN Artifact Specification

- Document ID: PACN-ARTIFACT
- Version: 0.1.0
- Status: **Accepted — PACN MVP v1 baseline**
- Date: 2026-12-18
- Normative language: MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are used as requirements terms.
- Depends on: Design Foundation v1.0, Node, Capability, Task, Common Error Model, Security, Execution and Communication specifications.

## 1. Purpose and scope

This specification defines the portable semantics for identifying, referencing, authorizing, transferring, verifying and retaining task input/output artifacts in one PACN administrative domain.

An Artifact is an immutable, bounded byte sequence made available to PACN operations. Artifact metadata and references are protocol objects; the bytes may reside in any implementation-selected store. The contract does not prescribe a filesystem, object store, database, content-addressing algorithm, URI scheme, transfer protocol, encryption suite or storage topology.

MVP covers:
- immutable artifact identity and integrity metadata;
- references that separate logical identity from storage location;
- Security-authorized read, write, publish, inspect and delete operations;
- bounded upload/download and explicit transfer completion;
- Task/Attempt result association and stale-generation rejection;
- retention, deletion and unavailable-store behavior.

Out of scope: mutable shared files, collaborative editing, general-purpose distributed filesystems, deduplication guarantees, cross-domain artifact federation, arbitrary remote URLs as trusted content, and universal secure-erasure guarantees.

## 2. Terms and authority

- **Artifact**: immutable content plus its protocol metadata.
- **Artifact ID**: stable identifier for one logical Artifact record within its administrative domain.
- **Content Digest**: algorithm-qualified digest over the exact byte sequence.
- **Artifact Reference**: portable reference containing Artifact ID and the metadata needed to resolve and verify it; it is not itself an access grant.
- **Locator**: implementation-specific location used to retrieve bytes.
- **Transfer**: bounded movement of bytes between an authorized producer/consumer and an Artifact service.
- **Publisher**: authenticated principal requesting publication of completed content.
- **Consumer**: authenticated principal requesting access to content.

Authority:
- Security is authoritative for principal authentication, authorization, credential status and audit policy.
- Artifact service is authoritative for Artifact metadata, byte availability, transfer state and retention/deletion state.
- Task is authoritative for Task/Attempt lifecycle, result acceptance and generation supersession.
- Execution is authoritative for process evidence and local execution containment.
- Communication carries protocol messages but does not grant Artifact access.
- A Node role, capability claim, locator possession or Artifact Reference alone MUST NOT grant access.

## 3. Artifact identity and metadata

### ART-REQ-001 — Domain-scoped identity
Each Artifact MUST have a stable Artifact ID unique within its administrative domain. Implementations MUST NOT treat a storage path or locator as the Artifact ID.

### ART-REQ-002 — Immutable content
Once an Artifact is published as complete, its byte content and integrity metadata MUST be immutable. Changed bytes MUST be published as a distinct Artifact.

### ART-REQ-003 — Required metadata
A published Artifact MUST expose its Artifact ID, content length, media type (including an explicit unknown/opaque value when not known), Content Digest with algorithm identifier, publication state and creation time.

### ART-REQ-004 — Digest semantics
The Content Digest MUST be computed over the exact stored byte sequence. Verification MUST compare both the algorithm identifier and digest value; an implementation MUST NOT silently substitute a different algorithm.

### ART-REQ-005 — Length semantics
Content length MUST be an exact non-negative byte count. A consumer MUST reject content whose received length differs from the declared length.

### ART-REQ-006 — No mutable aliasing
An Artifact Reference MUST resolve to one immutable Artifact version. An implementation MUST NOT silently retarget an existing reference to different bytes.

### ART-REQ-007 — Provenance
Where an Artifact is produced by a Task Attempt, its metadata MUST identify the originating Task and Attempt generation, subject to the disclosure permissions defined by Security.

### ART-REQ-008 — Metadata minimization
Implementations MUST NOT expose host paths, credentials, private locators or unrelated host metadata as part of the portable Artifact Reference.

## 4. References and resolution

### ART-REQ-009 — Reference is not authority
An Artifact Reference MUST NOT be sufficient authorization to read, overwrite, publish, or delete the referenced content.

### ART-REQ-010 — Reference resolution
A consumer MUST resolve an Artifact Reference through an authorized Artifact service or an explicitly selected profile mechanism. Resolution MUST return either the metadata for the same Artifact ID or a defined error.

### ART-REQ-011 — Locator opacity
Portable protocol behavior MUST NOT depend on the syntax or stability of a storage Locator. Locators MAY be short-lived and implementation-specific.

### ART-REQ-012 — Reference integrity
A resolved Artifact MUST be checked against the Artifact ID and integrity metadata in the reference. A mismatch MUST fail closed and MUST NOT be returned as a successful read.

### ART-REQ-013 — Unavailable resolution
If an Artifact cannot currently be resolved, the service MUST return an explicit unavailable/not-found/expired/denied outcome as applicable; it MUST NOT return an empty byte sequence as a successful substitute.

## 5. Authorization and confidentiality

### ART-REQ-014 — Operation-scoped authorization
Every metadata inspection, content read, upload initiation, upload completion, publication, retention change and deletion MUST be authorized for the authenticated principal and target Artifact/operation.

### ART-REQ-015 — Producer binding
Publication MUST bind the Artifact to the authenticated publishing principal and, when applicable, the authorized Task and Attempt generation.

### ART-REQ-016 — Consumer authorization
A consumer MUST be authorized before receiving protected metadata or content. Implementations MUST NOT infer access from possession of an Artifact ID, reference, locator or network membership.

### ART-REQ-017 — Least disclosure
Unauthorized callers MUST NOT receive protected content, private locators or metadata beyond the minimum disclosure permitted by Security policy. Error responses SHOULD avoid revealing whether protected content exists when that distinction is sensitive.

### ART-REQ-018 — Revocation
A request whose authorization is denied or revoked before the relevant protected operation is committed MUST NOT proceed. Implementations MUST apply the Security specification's revocation ordering and decision-validity semantics.

### ART-REQ-019 — Audit
Security-relevant publication, access denial, successful protected read, retention change and deletion events MUST be auditable according to Security policy, with stable principal, Artifact and correlation references where disclosure is permitted.

## 6. Bounded transfer

### ART-REQ-020 — Finite limits
An Artifact service MUST enforce finite configured limits for individual Artifact size, concurrent transfers and transfer duration. The effective limits MUST be discoverable through the selected MVP profile before a transfer is accepted.

### ART-REQ-021 — Admission before acceptance
A service MUST reject a transfer that exceeds a declared limit before accepting it as a valid completed Artifact. Rejection MUST identify the applicable limit category without disclosing secrets.

### ART-REQ-022 — Transfer state
A transfer MUST distinguish at least initiated, in-progress, completed and failed/aborted states. In-progress or failed content MUST NOT be exposed as a completed Artifact.

### ART-REQ-023 — Completion verification
A transfer MUST be marked completed only after exact length and Content Digest verification succeeds.

### ART-REQ-024 — Interrupted transfer
An interrupted transfer MUST remain incomplete or be aborted. Resumption MAY be supported only when the implementation can preserve the same Artifact identity, byte offsets and final integrity verification without mixing content from different transfers.

### ART-REQ-025 — Duplicate completion
Repeated completion requests for the same transfer identity MUST have a deterministic outcome and MUST NOT create multiple logical Artifacts or change the content of an already completed Artifact.

### ART-REQ-026 — No implicit external fetch
An Artifact service MUST NOT fetch arbitrary external URLs merely because a client supplied a locator. Any external import mechanism requires explicit profile policy, authorization and bounded-fetch protections.

## 7. Task result binding and stale generations

### ART-REQ-027 — Result association
A Task result that contains Artifact outputs MUST reference the exact Artifact IDs and immutable versions accepted for that Task Attempt.

### ART-REQ-028 — Attempt authority
Artifact publication by a Worker MUST be bound to the current authorized Attempt generation. Artifact storage MUST NOT independently decide that an obsolete Attempt is authoritative.

### ART-REQ-029 — Stale output rejection
When Task authority reports that an Attempt generation is superseded, cancelled or otherwise ineligible to publish an authoritative result, the Artifact service MUST reject or quarantine the publication according to the Task/Security contract. It MUST NOT make that output an authoritative Task result.

### ART-REQ-030 — Uncertain execution
Artifact publication MUST NOT be interpreted as proof that external side effects were exactly-once or that an uncertain process has stopped. Task remains authoritative for execution outcome and reconciliation.

### ART-REQ-031 — Input snapshot
When a Task is accepted with Artifact inputs, the Task record MUST bind to immutable Artifact identities/versions so that later changes in storage location or retention metadata cannot silently change the input bytes.

## 8. Retention, deletion and failure behavior

### ART-REQ-032 — Declared retention
The service MUST apply a finite retention policy to each Artifact. The effective retention class or expiry MUST be discoverable to authorized callers before publication is accepted.

### ART-REQ-033 — Retention authority
Only an authorized principal or policy action may extend, shorten or otherwise change retention. Changes MUST be auditable and MUST NOT silently alter immutable content identity.

### ART-REQ-034 — Expiry behavior
After expiry, access MUST follow the declared retention policy. The service MUST return an explicit expired/unavailable outcome rather than silently returning substitute content.

### ART-REQ-035 — Deletion semantics
Deletion MUST make the Artifact unavailable for subsequent authorized resolution according to the service's documented deletion semantics. Implementations MUST distinguish logical deletion from physical erasure where physical erasure cannot be guaranteed.

### ART-REQ-036 — References after deletion
A deleted or expired Artifact Reference MUST NOT resolve to different content. A minimal tombstone MAY be retained to prevent identity reuse and explain the terminal state, subject to privacy and retention policy.

### ART-REQ-037 — Store unavailable
When the backing store is unavailable, the service MUST report an explicit retryable or non-retryable error according to the Common Error Model. It MUST NOT report successful publication or retrieval without durable completion evidence required by the profile.

### ART-REQ-038 — Partial failure
If bytes are stored but metadata publication fails, or metadata exists while bytes are unavailable, the Artifact MUST remain non-readable as a completed valid Artifact until reconciliation verifies both sides. The service MUST expose a recoverable or terminal failure state.

### ART-REQ-039 — Error mapping
Artifact errors MUST use the Common Error Model core category and the Artifact detail mapping defined there. Implementations MUST preserve the distinction among authorization denial, invalid reference, unsupported digest, input length/digest mismatch, stored-content integrity failure, transfer-limit rejection, expiry/deletion, unavailable storage, confirmed transfer abort, publication uncertainty and internal failure. A detail code MUST NOT replace the core category, and retryability MUST follow Task policy and the operation's idempotency contract.

### ART-REQ-040 — Required input preflight

Before an Executor is initiated, every required input Artifact MUST be resolved, authorized and verified against its pinned Artifact identity, length and digest. If any required input is missing, expired, deleted, inaccessible, unavailable or integrity-invalid, the Worker MUST NOT initiate the Executor and MUST report a pre-execution failure using the Common Error Model. An input reference MUST NOT be silently substituted or re-resolved to different content.

## 9. Conformance scenarios

### ART-CONF-001 — Stable identity and immutable bytes
Publish content, resolve its reference, and attempt to replace bytes under the same Artifact ID. Resolution returns the original immutable content; replacement is rejected or creates a new Artifact ID.

### ART-CONF-002 — Exact integrity verification
Transfer content with matching length/digest, then repeat with a modified byte, wrong digest algorithm, wrong digest value and wrong length. Only the exact match completes successfully.

### ART-CONF-003 — Reference is not an access grant
Give an unauthorized principal a valid Artifact Reference and locator. Metadata/content access remains denied; an authorized principal succeeds.

### ART-CONF-004 — Operation-specific authorization and revocation
Exercise inspect, read, publish, retention change and delete with allowed, denied and revoked principals. Each operation follows Security decisions and audit rules.

### ART-CONF-005 — Bounded transfer admission
Attempt transfer at, below and above the profile size/concurrency/duration limits. Boundary behavior is deterministic and rejected transfers never become completed Artifacts.

### ART-CONF-006 — Interrupted and duplicate transfer
Interrupt a transfer, retry completion, and issue duplicate completion requests. Incomplete content is never exposed; retries have deterministic identity and final verification.

### ART-CONF-007 — Task Attempt provenance
Publish output for the current Attempt and for an obsolete generation. Only the current authorized generation can be accepted as the Task result; stale output is rejected or quarantined.

### ART-CONF-008 — Input snapshot stability
Submit a Task referencing an Artifact, change its storage Locator and later expire/delete the Artifact. The Task's bound identity never resolves to different bytes; unavailability is explicit.

### ART-CONF-009 — Retention and deletion
Exercise retention expiry, authorized retention changes, logical deletion and repeated resolution. No reference is retargeted; deletion semantics and tombstone behavior are explicit.

### ART-CONF-010 — Store and metadata partial failure
Inject backing-store outage, metadata-write failure and one-sided byte/metadata persistence. The service never reports a valid completed Artifact without verified bytes and metadata; recovery is observable.

### ART-CONF-011 — External locator safety
Supply an arbitrary external URL as a locator. The service does not fetch it unless an explicitly authorized profile import operation permits a bounded fetch.

### ART-CONF-012 — Error classification and privacy
Trigger denied, missing, expired, corrupt, oversized, unavailable and internal-failure cases. Responses map to Common Error Model and do not leak protected locators or sensitive existence information.

### ART-CONF-013 — Required input preflight

Prepare a Task with required Artifact inputs, then make one input missing, expired, unauthorized or integrity-invalid before launch. The Worker does not initiate the Executor, reports a pre-execution failure and never substitutes different content.

## 10. Human-readable semantic vectors

- **ART-V-001**: Same domain and same Artifact ID resolve to one stable logical record; a different domain may independently use the same opaque identifier.
- **ART-V-002**: Publishing changed bytes creates a new Artifact identity; existing references never change content.
- **ART-V-003**: Required metadata includes exact byte length, media type, digest algorithm/value, publication state and creation time.
- **ART-V-004**: Digest verification is over exact bytes and exact declared algorithm.
- **ART-V-005**: A one-byte length mismatch prevents successful resolution.
- **ART-V-006**: Replacing a Locator does not change the Artifact ID or content identity.
- **ART-V-007**: Task-produced Artifact provenance identifies Task and Attempt generation when authorized.
- **ART-V-008**: Portable references contain no host path, credential or private locator.
- **ART-V-009**: Possessing an Artifact Reference does not authorize any operation.
- **ART-V-010**: Resolution returns the same Artifact ID or an explicit error, never a substitute.
- **ART-V-011**: A Locator can expire or change without changing portable protocol semantics.
- **ART-V-012**: Digest or identity mismatch fails closed.
- **ART-V-013**: Missing content is not represented as a successful empty artifact.
- **ART-V-014**: Each Artifact operation is separately authorized.
- **ART-V-015**: Publication binds to the authenticated publisher and authorized Attempt.
- **ART-V-016**: A valid reference does not bypass consumer authorization.
- **ART-V-017**: Denied callers receive no protected locator or content.
- **ART-V-018**: Revocation before commit blocks the protected operation.
- **ART-V-019**: Protected access and lifecycle events are auditable.
- **ART-V-020**: Size, concurrency and duration limits are finite and discoverable.
- **ART-V-021**: A transfer above any applicable limit is rejected before completion.
- **ART-V-022**: Initiated/in-progress/failed transfers are not readable as completed Artifacts.
- **ART-V-023**: Completion requires exact length and digest verification.
- **ART-V-024**: Interrupted transfer cannot mix bytes from distinct transfer identities.
- **ART-V-025**: Duplicate completion does not create another logical Artifact.
- **ART-V-026**: Arbitrary external URLs are not fetched implicitly.
- **ART-V-027**: Task results bind exact Artifact identities and versions.
- **ART-V-028**: Artifact storage does not override Task Attempt authority.
- **ART-V-029**: Superseded Attempt output cannot become an authoritative result.
- **ART-V-030**: Artifact existence does not prove exactly-once side effects or process termination.
- **ART-V-031**: Task input identity remains stable despite Locator changes.
- **ART-V-032**: Each Artifact has a finite, discoverable retention policy.
- **ART-V-033**: Retention changes require authorization and audit.
- **ART-V-034**: Expired content returns an explicit expired/unavailable outcome.
- **ART-V-035**: Logical deletion is distinguishable from guaranteed physical erasure.
- **ART-V-036**: Deleted references never resolve to different content; minimal tombstones may prevent reuse.
- **ART-V-037**: Store outage cannot be reported as successful read or durable publication.
- **ART-V-038**: One-sided metadata/byte persistence remains non-readable until reconciled.
- **ART-V-039**: Errors preserve the distinction among authorization, integrity, limits, expiry, availability and internal failure.
- **ART-V-040**: Every required input is resolved, authorized and integrity-verified before launch; invalid or unavailable input prevents Executor initiation.

## 11. Implementation freedom and MVP boundary

The protocol specifies observable semantics, not storage architecture. A profile MUST select concrete interoperable values for:
- Artifact ID representation and reference encoding;
- supported digest algorithm(s);
- maximum Artifact size, transfer concurrency and duration;
- transfer initiation/completion behavior and retry identity;
- retention classes and expiry semantics;
- authenticated Artifact service endpoint discovery;
- required metadata disclosure and authorization mapping.

A profile MUST NOT weaken immutable identity, exact integrity verification, operation-scoped authorization, bounded transfer, Task Attempt authority or explicit uncertainty/error behavior.

No universal guarantee of physical erasure, durable replication, high availability, exactly-once side effects or cross-domain access is made by this specification.

## 12. Review and acceptance checklist

- [ ] Every ART-REQ requirement has at least one conformance scenario and semantic vector.
- [ ] Security authorization/revocation and Task Attempt authority are consistent with their owning specifications.
- [ ] Common Error Model mappings are complete.
- [ ] MVP Profile selects all required interoperable bounds and transfer semantics.
- [ ] Critical integrity, authorization, stale-generation and partial-failure cases are suitable for machine-executable fixtures.
- [ ] No storage technology or locator format has leaked into normative semantics.
- [ ] Independent implementers can implement and test the contract without private implementation knowledge.

The project owner accepted Artifact v0.1.0 as part of the PACN MVP v1 design baseline. That design acceptance does not authorize runtime or infrastructure changes.
