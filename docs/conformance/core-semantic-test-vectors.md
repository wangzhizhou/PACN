# PACN Core Semantic Conformance Vectors

- Document ID: PACN-CORE-VECTORS
- Version: 1.26.0
- Status: **Draft — review fixtures, not an accepted conformance suite**
- Date: 2026-12-17
- Applies to: Node v0.1.13, Capability v0.1.8, Task v0.1.22, Security v0.1.0, Execution v0.1.0, Common Error Model v0.1.3

## 1. Purpose and execution model

These language-neutral vectors translate selected normative rules into exact semantic input/expected-outcome pairs. They are intended to be implemented independently in different languages and runtimes.

The notation describes semantic values, not a PACN wire format. Implementations MAY encode the same values using different schemas and transports. A future Conformance Specification will define machine-readable fixture packaging, harness exchange, and version negotiation.

All timestamps are UTC instants. Freshness evaluation receives the stated decision reference instant; it MUST NOT sample a local clock. Event sequence values are scoped as stated in the relevant vector; wall-clock timestamps are diagnostic and MUST NOT replace sequence ordering.

Each vector identifies the principal normative requirements it exercises. Passing this initial vector set is not full PACN conformance.

## 2. Shared identifier vectors

The same identifier grammar applies to Node roles, capability identifiers, task classes, and executor identifiers.

| Vector | Identifier | Expected | Requirements |
|---|---|---|---|
| ID-001 | `pacn:worker` | Valid | NODE-REQ-095 |
| ID-002 | `pacn:compute.cpu.arch` | Valid | CAP-REQ-070 |
| ID-003 | `com.vendor:compute.cuda` | Valid if namespace authority is controlled/delegated | CAP-REQ-070; TASK-REQ-098 |
| ID-004 | `Com.vendor:compute.cuda` | Invalid: uppercase | NODE-REQ-095; CAP-REQ-070; TASK-REQ-098 |
| ID-005 | `com.vendor-:compute.cuda` | Invalid: reverse-domain label ends with hyphen | NODE-REQ-095; CAP-REQ-070; TASK-REQ-098 |
| ID-006 | `com..vendor:compute.cuda` | Invalid: empty namespace label | NODE-REQ-095; CAP-REQ-070; TASK-REQ-098 |
| ID-007 | `com.vendor:2cuda` | Invalid: local segment does not begin with a lowercase letter | NODE-REQ-095; CAP-REQ-070; TASK-REQ-098 |
| ID-008 | `com.vendor:compute.cuda_` | Invalid: local segment ends with underscore | NODE-REQ-095; CAP-REQ-070; TASK-REQ-098 |
| ID-009 | `com.vendor:compute.cuda` followed by whitespace | Invalid: whitespace | NODE-REQ-095; CAP-REQ-070; TASK-REQ-098 |
| ID-010 | Any otherwise-valid identifier longer than 255 ASCII bytes | Invalid: length limit | NODE-REQ-095; CAP-REQ-070; TASK-REQ-098 |

## 3. Node identity, lifecycle, and role vectors

| Vector | Input / event sequence | Expected | Requirements |
|---|---|---|---|
| NODE-V-001 | Same enrolled Node restarts with valid identity continuity | Same Node ID remains; restart does not create a new Node | NODE-REQ-001, 005, 033 |
| NODE-V-002 | Two domains each contain the same opaque bare Node ID | References remain distinct when paired with their administrative domain | NODE-REQ-008 |
| NODE-V-003 | A discovered or inventory-imported candidate attempts to receive task authority without enrollment/authorization | Discovery/inventory alone grants no execution authority | NODE-REQ-010, 012, 017–021 |
| NODE-V-004 | Node is Active and Online but lacks Worker role or task authorization | It is not eligible to execute; Online is not authorization | NODE-REQ-040, 045–048 |
| NODE-V-005 | Node reports Worker scope Online and Storage scope Unavailable | Worker observation does not imply Storage availability, or vice versa | NODE-REQ-041, 080–082 |
| NODE-V-006 | Node is suspended while a Task may already be running | New assignment/launch is blocked; existing execution is not falsely reported stopped | NODE-REQ-028, 029 |
| NODE-V-007 | A retired Node ID is presented for enrollment by a replacement participant | ID reuse is rejected; replacement requires a new Node ID | NODE-REQ-003, 032, 085 |
| NODE-V-008 | Two logical Nodes share one physical host but have independent enrollment and policy boundaries | They remain separate Node identities and authorization boundaries | NODE-REQ-076–079 |
| NODE-V-009 | One Node is assigned Gateway and Relay | Both roles remain separate exact identifiers and require separate assignment/authorization | NODE-REQ-045–048, 087 |
| NODE-V-010 | Two domains use the same bare Node ID in a portable reference | NodeRefs remain distinct because the Administrative Domain IDs differ | NODE-REQ-096–099 |
| NODE-V-011 | Lifecycle revision 3 arrives before revision 2 | Revision 3 is buffered until the missing predecessor is resolved | NODE-REQ-101 |
| NODE-V-012 | Role removal revision 8 is accepted, then delayed assignment revision 7 arrives | Role remains removed; stale assignment cannot restore it | NODE-REQ-102 |
| NODE-V-013 | Same role revision/event ID is reused with different content | state_conflict is surfaced | NODE-REQ-102, 106 |
| NODE-V-014 | Status sequence 3 arrives before sequence 2 from the same source/scope | Sequence 3 is buffered; stale status cannot roll back current state | NODE-REQ-103, 106 |
| NODE-V-015 | Two status sources disagree with no precedence rule | Effective status is Unknown for that scope | NODE-REQ-104 |
| NODE-V-016 | Node is suspended/reactivated but only pre-transition Online status exists | Old lifecycle-revision observation is insufficient; fresh status is required | NODE-REQ-105 |

## 4. Additional Node identity, admission, and privacy vectors

The following vectors expand requirement coverage with explicit initial state, input, fixed evaluation context, expected result, normative requirement IDs, and corresponding specification conformance scenarios. They remain human-readable semantic vectors, not machine-executable fixtures.

### NODE-V-017

- Requirements: NODE-REQ-002
- Conformance scenarios: NODE-CONF-001
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: A registered Node exists with an opaque Node ID.
- Input: A consumer attempts to infer hardware model, owner, address, OS, role, or permission from the ID.
- Expected result: Reject all such inference; the ID is used only as an opaque identity token.

### NODE-V-018

- Requirements: NODE-REQ-004
- Conformance scenarios: NODE-CONF-001
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: One logical Node is represented by a host, two process instances, a changing endpoint, and rotated credentials.
- Input: All representations refer to the same enrolled logical participant.
- Expected result: Retain one Node identity; asset, process, endpoint, and credentials remain separate concepts.

### NODE-V-019

- Requirements: NODE-REQ-005
- Conformance scenarios: NODE-CONF-001, NODE-CONF-017
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: An enrolled Node restarts, changes IP address, upgrades its OS, and rotates credentials in separate events.
- Input: Identity continuity is independently proven for each event.
- Expected result: No event alone creates a new Node ID; preserve the existing logical identity.

### NODE-V-020

- Requirements: NODE-REQ-006
- Conformance scenarios: NODE-CONF-001
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: A returning participant presents a known display label and endpoint but cannot prove continuity with the retained Node credentials.
- Input: Identity evidence is insufficient; a similarly named candidate also exists.
- Expected result: Mark continuity unverified; do not merge, reactivate, or overwrite either identity.

### NODE-V-021

- Requirements: NODE-REQ-007
- Conformance scenarios: NODE-CONF-005
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: Two distinct active or retained Node records in one Administrative Domain propose the same Node ID.
- Input: Domain-local uniqueness check runs before either record is accepted.
- Expected result: Reject the conflicting registration; retained/revoked identities continue reserving the ID.

### NODE-V-022

- Requirements: NODE-REQ-009
- Conformance scenarios: NODE-CONF-005
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: Two independent implementations use different identifier-generation algorithms and textual encodings for otherwise valid opaque Node IDs.
- Input: Both satisfy stability, uniqueness, opacity, and scope rules.
- Expected result: Both are conformant; no specific algorithm, encoding, or issuing authority is required.

### NODE-V-023

- Requirements: NODE-REQ-011
- Conformance scenarios: NODE-CONF-001
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: A Node is admitted through an administrator-approved enrollment flow.
- Input: Fixed audit context: 2026-01-01T00:00:00Z; enrollment method and administrative action category are known.
- Expected result: Retain provenance sufficient to explain admission, including method/action category and time.

### NODE-V-024

- Requirements: NODE-REQ-012
- Conformance scenarios: NODE-CONF-001, NODE-CONF-003, NODE-CONF-033
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: An inventory adapter imports an asset record containing a serial-like identifier and hostname.
- Input: No enrollment or authenticated identity proof exists.
- Expected result: Keep the record as inventory/candidate data; do not create or authenticate a Node ID from it.

### NODE-V-025

- Requirements: NODE-REQ-013, NODE-REQ-014
- Conformance scenarios: NODE-CONF-016
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: A Node record contains administrator-assigned lifecycle/role fields plus self-reported hostname, MAC address, serial number, and device fingerprint.
- Input: The same values are submitted by an untrusted metadata source.
- Expected result: Preserve authority/provenance distinctions; none of the network or hardware attributes becomes stable Node identity.

### NODE-V-026

- Requirements: NODE-REQ-015, NODE-REQ-016
- Conformance scenarios: NODE-CONF-016
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: An ordinary client requests a Node representation for a routine task-selection view.
- Input: The implementation has private inventory and network-topology data that are irrelevant to the request.
- Expected result: Return the Node representation without requiring or disclosing irrelevant personal inventory, sensitive hardware identifiers, or private topology.

### NODE-V-027

- Requirements: NODE-REQ-017, NODE-REQ-018, NODE-REQ-019, NODE-REQ-020
- Conformance scenarios: NODE-CONF-002
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: A candidate is discoverable, present in inventory, reachable on a private network, and registered, but has not passed trust and action authorization checks.
- Input: Request attempts task execution, artifact access, Node administration, and policy modification.
- Expected result: None of discovery, inventory, reachability, private-network membership, or registration grants authority; each protected action remains denied absent its own authorization.

### NODE-V-028

- Requirements: NODE-REQ-021
- Conformance scenarios: NODE-CONF-002
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: A principal is marked generally trusted but requests several actions across different resources and scopes.
- Input: Only one action/resource pair has an explicit allow decision.
- Expected result: Evaluate authorization per requested action and resource/scope; do not treat a generic trusted flag as unrestricted authority.

### NODE-V-029

- Requirements: NODE-REQ-022, NODE-REQ-023, NODE-REQ-024, NODE-REQ-025
- Conformance scenarios: NODE-CONF-002, NODE-CONF-007
- Fixed evaluation context: 2026-01-01T00:00:00Z; no local clock sampling is permitted.
- Initial state: An enrollment is rejected or suspended; a credential for Node A is presented for Node B; an administrator then withdraws Node A trust while Node A is offline; the old credential is later replayed.
- Input: The control plane can act without contacting the Node; credential-to-identity binding is explicit.
- Expected result: Support reject/suspend; reject cross-Node credential substitution; allow offline invalidation; revoked Node A cannot regain Active status by reconnecting with the old credential.

## 5. Node lifecycle, operational status, and role vectors

### NODE-V-030

- Requirements: NODE-REQ-026, NODE-REQ-027
- Conformance scenarios: NODE-CONF-008
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: Node lifecycle is Active at revision 4.
- Input: A transition request attempts Active → Retired and includes an actor/policy reference.
- Expected result: Enforce only permitted transitions; accept a valid transition only when attributable to an authorized actor or documented automated policy.

### NODE-V-031

- Requirements: NODE-REQ-028, NODE-REQ-029
- Conformance scenarios: NODE-CONF-008
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A Node has one running Attempt and is Active.
- Input: An authorized transition changes lifecycle to Suspended, Revoked, or Retired.
- Expected result: Block new assignments/launches immediately; do not claim that the existing process or side effects have stopped.

### NODE-V-032

- Requirements: NODE-REQ-030, NODE-REQ-031, NODE-REQ-032
- Conformance scenarios: NODE-CONF-008
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A Node has lifecycle history and is currently Suspended; another Node ID is Revoked or Retired.
- Input: Requests attempt reactivation with and without fresh authorization/trust validation.
- Expected result: Preserve transition history; allow Suspended reactivation only after authorized action and required revalidation; never reactivate Revoked/Retired IDs.

### NODE-V-033

- Requirements: NODE-REQ-033, NODE-REQ-034, NODE-REQ-035
- Conformance scenarios: NODE-CONF-006
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A previously enrolled Node returns after outage, reinstall, or agent replacement.
- Input: Cases include proven continuity, missing prior credentials, and only a matching display name/hostname/address.
- Expected result: Resume the old identity only with proven continuity and eligible lifecycle; otherwise require recovery/re-enrollment; descriptive attributes alone never prove identity.

### NODE-V-034

- Requirements: NODE-REQ-036, NODE-REQ-037
- Conformance scenarios: NODE-CONF-009
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A Node is administratively Active with a previously observed Online status.
- Input: Heartbeat observations stop arriving while an Attempt may still be running.
- Expected result: Represent operational status independently; heartbeat absence does not prove Node/process termination or change lifecycle.

### NODE-V-035

- Requirements: NODE-REQ-038, NODE-REQ-039
- Conformance scenarios: NODE-CONF-009
- Fixed evaluation context: decision instant `2026-01-01T00:00:30.001Z`; configured heartbeat freshness threshold is `30000 ms`; no local clock sampling is permitted.
- Initial state: The Node is administratively Active. Its last valid Online observation for the requested scope was recorded at `2026-01-01T00:00:00.000Z`.
- Input: No newer valid observation is received before the decision instant; the configured freshness threshold has been exceeded by 1 ms.
- Expected result: Report operational status `Unknown` for the affected scope; retain administrative lifecycle `Active`; do not infer `Unavailable` or process termination from heartbeat absence.

### NODE-V-036

- Requirements: NODE-REQ-042
- Conformance scenarios: NODE-CONF-009
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A deployment profile defines its own heartbeat freshness threshold.
- Input: Two implementations use different configured thresholds and the same explicit observation/decision instants.
- Expected result: Both may conform; no universal heartbeat expiry duration is imposed by the Node Specification.

### NODE-V-037

- Requirements: NODE-REQ-043, NODE-REQ-044
- Conformance scenarios: NODE-CONF-009
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A Node is administratively Active with Worker role assigned.
- Input: A transient communication failure occurs, followed by an explicit administrative disablement.
- Expected result: Status changes do not silently mutate lifecycle or roles; expose transient communication failure distinctly from explicit disablement.

### NODE-V-038

- Requirements: NODE-REQ-046, NODE-REQ-047
- Conformance scenarios: NODE-CONF-004, NODE-CONF-010
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A Node is Online but has no assigned Worker role and self-reports that role plus several capabilities.
- Input: No administrative authority or independent capability evidence accompanies the report.
- Expected result: Ignore self-assigned role authority; role assignment requires authority and does not establish capability evidence.

### NODE-V-039

- Requirements: NODE-REQ-048, NODE-REQ-049
- Conformance scenarios: NODE-CONF-004
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A Node has Worker role or Storage Endpoint role.
- Input: The submitter requests arbitrary task execution using only the role assignment as evidence.
- Expected result: Deny execution absent task-class, executor, resource-limit, and principal authorization; Storage Endpoint role never implies execution permission.

### NODE-V-040

- Requirements: NODE-REQ-050, NODE-REQ-051, NODE-REQ-052
- Conformance scenarios: NODE-CONF-004
- Fixed evaluation context: 2026-01-01T00:00:00Z; event order is determined by the specified contract sequence, never by local wall-clock sampling.
- Initial state: A deployment uses an extension Client role and a separate capability vocabulary.
- Input: The administrator removes/suspends Client role while retaining Node identity and capability assertions.
- Expected result: Client role grants no Node-administration/policy authority; individual roles can be removed without deleting Node; role identifiers/meaning remain distinct from capability identifiers.

## 6. Remaining Node cross-boundary, compatibility, security, and audit vectors

### NODE-V-041

- Requirements: NODE-REQ-053, NODE-REQ-054, NODE-REQ-055, NODE-REQ-056, NODE-REQ-057, NODE-REQ-077, NODE-REQ-078, NODE-REQ-079
- Conformance scenarios: NODE-CONF-019, NODE-CONF-020, NODE-CONF-025, NODE-CONF-032
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: A physical host contains multiple logical Nodes, multiple processes share one Node identity, and an optional inventory provider may be absent.
- Input: Compare same-Node multi-service, independently enrolled co-resident Nodes, an attempt by one Node to use another Node's authority, a service needing its own principal, and operation without inventory.
- Expected result: Do not assume one device equals one Node or require asset identifiers in portable identity. Preserve independent Node policy boundaries; co-residence never transfers one Node's authority to another. Model service principals in Security rather than inventing Nodes; inventory is optional and never authenticates runtime identity; PACN core operation remains possible without inventory.

### NODE-V-042

- Requirements: NODE-REQ-058, NODE-REQ-059, NODE-REQ-060, NODE-REQ-061, NODE-REQ-062, NODE-REQ-063
- Conformance scenarios: NODE-CONF-015, NODE-CONF-026, NODE-CONF-034
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: Two implementations declare supported Node contract versions and optional metadata; one peer lacks a required semantic.
- Input: Negotiate declared versions, then test matching software version strings with incompatible semantics, additive optional metadata, unknown mandatory fields, and unsupported required behavior.
- Expected result: Declare supported contract versions; never infer compatibility from software version strings. Ignore additive optional metadata only when required semantics/security are unchanged. Explicitly reject unsupported mandatory semantics or incompatible versions with a compatibility outcome distinct from unavailability or authorization denial; never silently downgrade.

### NODE-V-043

- Requirements: NODE-REQ-064, NODE-REQ-065, NODE-REQ-066, NODE-REQ-067, NODE-REQ-100
- Conformance scenarios: NODE-CONF-016, NODE-CONF-028, NODE-CONF-052
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: Node requests can fail during authentication, lifecycle, role, trust, action authorization, or scoped availability checks.
- Input: Inject each failure separately and inspect Common Error Model category, phase, and response details.
- Expected result: Never disclose credentials, private keys, sensitive inventory, or unnecessary topology. Authentication failure cannot produce enrollment/authorization success. Unknown Node, stale status, and missing trust fail closed. Lifecycle denial, missing role, trust failure, authentication failure, authorization denial, and scoped unavailability remain distinguishable.

### NODE-V-044

- Requirements: NODE-REQ-068, NODE-REQ-069
- Conformance scenarios: NODE-CONF-024
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: A Node has an active credential and an authorized rotation process.
- Input: Rotate credentials, verify the new credential, replay the invalidated credential, and attempt unauthorized disclosure/use.
- Expected result: Protect credentials against unauthorized disclosure/use; support invalidation in every conforming implementation and support rotation as a recommended capability. Invalidated credentials cannot authenticate the Node.

### NODE-V-045

- Requirements: NODE-REQ-070, NODE-REQ-071, NODE-REQ-072
- Conformance scenarios: NODE-CONF-024, NODE-CONF-029
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: A portable Node record and administrative view contain identity, metadata, private addresses, serials, hardware fingerprints, inventory, and credentials.
- Input: An authorized administrator requests necessary fields; an ordinary principal requests the portable identity contract.
- Expected result: Disclose identity and administrative metadata only to authorized principals; minimize collection/publication to declared function needs. Private addresses, serials, fingerprints, personal inventory, and credentials are not required portable Node fields.

### NODE-V-046

- Requirements: NODE-REQ-073, NODE-REQ-074
- Conformance scenarios: NODE-CONF-024, NODE-CONF-029
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: Enrollment, role assignment/removal, suspension, revocation, and retirement events occur under an audit retention policy.
- Input: Inspect audit records, including secret-bearing input attempts and records after the configured retention boundary.
- Expected result: All listed changes are auditable. Audit records contain no secrets and follow an explicit retention policy.

### NODE-V-047

- Requirements: NODE-REQ-075
- Conformance scenarios: NODE-CONF-024, NODE-CONF-030
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: A Node advertises Worker role, a capability, hostname, and inventory attribute that it does not possess or is not assigned.
- Input: A scheduler evaluates eligibility using only self-advertised claims.
- Expected result: No advertised role, capability, hostname, or inventory attribute grants identity, role assignment, trust, or authorization.

### NODE-V-048

- Requirements: NODE-REQ-080, NODE-REQ-081, NODE-REQ-082
- Conformance scenarios: NODE-CONF-009, NODE-CONF-021, NODE-CONF-039
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: One Node has separate observations for Control Plane, Worker, and Storage Endpoint scopes.
- Input: Control Plane responds; Worker status is Online but Worker role assignment is absent; Storage Endpoint is Unavailable. A consumer requests global/scoped status and attempts Worker assignment.
- Expected result: Each observation identifies Node and role/service/interaction scope. One responsive function cannot make the whole Node globally Online. An Online observation does not grant Worker eligibility when role or policy denies assignment. Any aggregate is explicitly derived and cannot replace underlying scoped observations.

### NODE-V-049

- Requirements: NODE-REQ-083, NODE-REQ-084
- Conformance scenarios: NODE-CONF-022, NODE-CONF-023
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: A client/Agent principal submits a Task; a service principal and a Node identity have separate credentials.
- Input: Present client or service credentials as proof of Node identity, then repeat with an explicit separately authorized identity binding.
- Expected result: Client and service principals remain distinct from Node identity. Their credentials do not prove Node identity without a separately authorized binding; task submission alone never makes a client a Node.

### NODE-V-050

- Requirements: NODE-REQ-085, NODE-REQ-086, NODE-REQ-087
- Conformance scenarios: NODE-CONF-011, NODE-CONF-018, NODE-CONF-035, NODE-CONF-036, NODE-CONF-037, NODE-CONF-038, NODE-CONF-047
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: A Node is retired/revoked and personal inventory may be deleted; the domain supports core and extension roles.
- Input: Attempt Node ID reuse; present unknown role, extension inside reserved pacn namespace, valid namespaced extension, malformed role identifier syntax, and all five core identifiers with localized display labels.
- Expected result: Retain a minimal non-sensitive tombstone preventing ID reuse. Extensions use namespaces outside reserved pacn and a controlling/delegated profile; unknown roles confer no authority; malformed identifiers are rejected without normalization. Preserve exact core identifiers; display labels are not protocol identifiers; Gateway and Relay remain distinct.

### NODE-V-051

- Requirements: NODE-REQ-088, NODE-REQ-089, NODE-REQ-090, NODE-REQ-091, NODE-REQ-092, NODE-REQ-093, NODE-REQ-094
- Conformance scenarios: NODE-CONF-025, NODE-CONF-031, NODE-CONF-040, NODE-CONF-041, NODE-CONF-042, NODE-CONF-043, NODE-CONF-044, NODE-CONF-045, NODE-CONF-046
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: Capability assertions and Task records reference Nodes, submitters, Workers, and executors across domains; a Worker may change lifecycle during an Attempt.
- Input: Submit a Task as a client principal; assign a Worker; publish capability assertions; suspend Worker while an Attempt may be running; evaluate readiness and cross-domain references.
- Expected result: Portable Node references preserve domain ID and Node ID. Capability publication cannot mutate Node identity, roles, lifecycle, trust, or authorization; assertions from ineligible lifecycle states cannot establish current Worker eligibility. Submitter is a Security-defined principal; Worker uses NodeRef; executor remains distinct. Preserve separate lifecycle, role, scoped status, capability, and task-authorization decisions. Suspension/revocation/retirement blocks new Attempts but does not prove existing Attempt or side effects stopped.

### NODE-V-052

- Requirements: NODE-REQ-097, NODE-REQ-098, NODE-REQ-099
- Conformance scenarios: NODE-CONF-031, NODE-CONF-048, NODE-CONF-049, NODE-CONF-050, NODE-CONF-051
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: Two domains each contain the same bare Node ID and portable references are exchanged among components.
- Input: Submit complete NodeRef, incomplete reference without Administrative Domain ID, and bare Node ID inside explicit local context and as exported reference.
- Expected result: Portable NodeRef requires both Administrative Domain ID and Node ID; compare both. Same bare IDs in different domains are distinct. Bare Node ID is usable only in unambiguous local domain context and cannot be persisted, forwarded, or exchanged as a portable reference.

### NODE-V-053

- Requirements: NODE-REQ-106
- Conformance scenarios: NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-056, NODE-CONF-057, NODE-CONF-058
- Fixed evaluation context: 2026-01-01T00:00:00Z; protocol/event ordering uses contract-defined revisions and sequences, never local wall-clock arrival time.
- Initial state: A lifecycle, role, or status event ID/revision has already been accepted.
- Input: Replay the same event ID/revision with different semantic content, including a delayed conflicting event with later wall-clock receive time.
- Expected result: Surface state_conflict. Neither arrival order nor wall-clock time may silently select authoritative state.

## 7. Capability matching and freshness vectors

The following additional vectors cover the remaining Capability requirements. Unless a vector says otherwise, the assertion is valid, supported, in scope, authorized for inspection, and has the required definition version.

### CAP-V-034

- Requirements: CAP-REQ-001, CAP-REQ-003, CAP-REQ-004, CAP-REQ-005, CAP-REQ-006, CAP-REQ-007, CAP-REQ-030, CAP-REQ-082
- Conformance scenarios: CAP-CONF-001, CAP-CONF-009, CAP-CONF-032, CAP-CONF-033, CAP-CONF-034, CAP-CONF-035, CAP-CONF-036
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: A Node has imported inventory facts, administrator policy, and self-reported runtime observations.
- Input: Publish a partial capability view to an authorized audience and an unauthorized audience; include an imported record that has not been authenticated.
- Expected result: Keep inventory facts, runtime observations, and policy decisions distinct. Imported data remains labeled with provenance and is not promoted to authenticated observation. Self-reported evidence is not administrator policy. Empty/partial publication is allowed; unrelated sensitive inventory/topology is not required or disclosed. Capability assertions cannot establish trust, role, authorization, or execution permission. Assertion information class is only inventory_fact or runtime_observation.

### CAP-V-035

- Requirements: CAP-REQ-008, CAP-REQ-009, CAP-REQ-010, CAP-REQ-011, CAP-REQ-012, CAP-REQ-013, CAP-REQ-014, CAP-REQ-077, CAP-REQ-088
- Conformance scenarios: CAP-CONF-003, CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031, CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: Two independent implementations consume a core capability and an extension capability definition.
- Input: Use localized display names, unknown identifiers, a base-namespace invention, a delegated extension namespace, and a definition whose value type/unit/operator semantics are fully specified versus omitted.
- Expected result: Identifiers are fully qualified, stable, case-sensitive, and independent of display names. Only the PACN authority defines pacn namespace meanings; extensions require a versioned controlled/delegated profile. Preserve unknown identifiers safely but never interpret them as known capability/permission. Definitions publish type, domain, units, comparison semantics, and information class; no equivalence is inferred from similar labels. Independent evaluators have sufficient normative semantics to evaluate without private implementation knowledge.

### CAP-V-036

- Requirements: CAP-REQ-017, CAP-REQ-018, CAP-REQ-020, CAP-REQ-021
- Conformance scenarios: CAP-CONF-006
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: A capability definition specifies temporal, version, and structured-value semantics.
- Input: Compare UTC instants across implementations; compare opaque version tokens under a declared scheme; test missing versus zero/false/empty/null; evaluate a structured object with an unspecified member.
- Expected result: Instants are unambiguous and comparable; version ordering follows only the declared scheme, never assumed lexical ordering. Missing remains distinct from explicit zero, false, empty set, or null where encoding supports it. Structured members without defined matching semantics are not guessed.

### CAP-V-037

- Requirements: CAP-REQ-022, CAP-REQ-023, CAP-REQ-024, CAP-REQ-025, CAP-REQ-026, CAP-REQ-027, CAP-REQ-028, CAP-REQ-029, CAP-REQ-075, CAP-REQ-084
- Conformance scenarios: CAP-CONF-009, CAP-CONF-015, CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031, CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: A dynamic capability observation has observed_at, received_at, stored_at, source, scope, and a freshness rule.
- Input: Use a stale observation, a future-dated observation, and a resource value that changed after scheduling but before launch; also provide confidence metadata with no declared probability semantics.
- Expected result: Observation time is distinct from receive/store/sync time. Freshness uses observation time and deterministic max-age/expiry boundaries; future-dated or stale evidence is indeterminate for fresh decisions. Scope is explicit and cannot be broadened without a definition. Dynamic placement evidence is revalidated by Worker/execution authority before launch unless equivalent reservation is defined. Confidence is not authorization, trust, or probability unless explicitly defined.

### CAP-V-038

- Requirements: CAP-REQ-033, CAP-REQ-034, CAP-REQ-035, CAP-REQ-063, CAP-REQ-064, CAP-REQ-071, CAP-REQ-078, CAP-REQ-079, CAP-REQ-080
- Conformance scenarios: CAP-CONF-002, CAP-CONF-011, CAP-CONF-012, CAP-CONF-013, CAP-CONF-014, CAP-CONF-017, CAP-CONF-023, CAP-CONF-026, CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031, CAP-CONF-032, CAP-CONF-033, CAP-CONF-034, CAP-CONF-035, CAP-CONF-036
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: Capability assertions can originate from inventory import, administrator, subject, or a derivation process.
- Input: Test not_authorized visibility, invalid assertions, unsupported/unavailable/unknown states, a role/hardware label used to infer support, and a derived assertion referencing source assertions.
- Expected result: Not-authorized remains distinguishable from unsupported/unavailable to authorized decision-makers without leaking protected details. Invalid assertions never count as positive evidence. Support is not inferred from role/model/OS/labels absent explicit definition. Authority/provenance is explicit; publication cannot grant authority. Supported assertions require valid values; other states cannot fabricate values. Shared provenance categories are preserved. Derived assertions identify source assertions and derivation definition/version sufficiently for authorized audit.

### CAP-V-039

- Requirements: CAP-REQ-036, CAP-REQ-037, CAP-REQ-038, CAP-REQ-039, CAP-REQ-074
- Conformance scenarios: CAP-CONF-007, CAP-CONF-008, CAP-CONF-009, CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: A capability snapshot revision 10 is complete for a declared subject/scope; revision 11 is a partial update.
- Input: Revision 11 omits an assertion present in revision 10; later an explicit withdrawal and an expiry event occur. Also test a complete snapshot whose replacement subset is not specified.
- Expected result: Snapshot identifies subject and revision/observation time. Consumers distinguish complete snapshot from partial update. Omission in partial update is not withdrawal. Withdrawal requires explicit event or defined expiry. Complete snapshot replacement scope must be explicit; consumers do not infer that it replaces all assertions or a guessed subset.

### CAP-V-040

- Requirements: CAP-REQ-042, CAP-REQ-043, CAP-REQ-044, CAP-REQ-072, CAP-REQ-073
- Conformance scenarios: CAP-CONF-007, CAP-CONF-008, CAP-CONF-009, CAP-CONF-016, CAP-CONF-021, CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: A subject/capability/version/scope has accepted assertion revision 8 and the Node lifecycle is Active.
- Input: Deliver delayed revision 7, conflicting assertions from sources without authority precedence, then suspend/revoke the Node and expire/withdraw one assertion.
- Expected result: Older delayed updates cannot overwrite newer assertions. Conflicts use only explicit authority rules; absent precedence result is indeterminate and conflict remains observable to authorized decision-makers. Suspended/revoked/retired Node assertions are not current eligible Worker evidence; historical data may remain for audit. Withdrawal/expiry does not delete Node identity or change lifecycle. Each assertion has unambiguous ordering within its full assertion key.

### CAP-V-041

- Requirements: CAP-REQ-045, CAP-REQ-046, CAP-REQ-047, CAP-REQ-049, CAP-REQ-050, CAP-REQ-051, CAP-REQ-052
- Conformance scenarios: CAP-CONF-010
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: A Task requirement refers to a typed capability predicate with canonical units and declared semantics.
- Input: Evaluate match, no_match, and indeterminate evidence; attempt implicit numeric coercion; authorize execution based only on capability match; change volatile evidence immediately before launch.
- Expected result: Requirement identifies capability ID and supported typed predicate. Indeterminate never matches. Numeric comparison uses canonical units/domain. Matching includes state, freshness, provenance, and scope. Capability match grants no execution/resource/credential authorization. Worker revalidates volatile requirements immediately before execution and rejects or reports explicit unsatisfied outcome if no longer true. Candidate exclusion reason distinguishes no_match, indeterminate, not_authorized, invalid_requirement, and separate Node/Task policy decisions subject to disclosure policy.

### CAP-V-042

- Requirements: CAP-REQ-053, CAP-REQ-054, CAP-REQ-055, CAP-REQ-056, CAP-REQ-057, CAP-REQ-058, CAP-REQ-059
- Conformance scenarios: CAP-CONF-018, CAP-CONF-019, CAP-CONF-020
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: A Worker reports total, available, quota, and reserved resource capacity for a scoped device at a fixed measurement instant.
- Input: Two Tasks concurrently observe the same free capacity; a reservation is attempted; final launch check finds insufficient resources; enforcement mechanism is unavailable; a measurement fails.
- Expected result: Resource observation identifies scope and measurement time. Free capacity is not reservation. Concurrent consumers cannot assume they each own the same capacity. Worker performs final check for declared minimum/budget. If enforcement is unavailable, do not claim enforcement; reject or report defined limitation. Total, available, quota, reserved remain semantically distinct. Measurement failure yields unknown/invalid evidence, never fabricated zero or stale-current value.

### CAP-V-043

- Requirements: CAP-REQ-060, CAP-REQ-061, CAP-REQ-062
- Conformance scenarios: CAP-CONF-014, CAP-CONF-025
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: Capability values and telemetry are used internally for placement and may include precise device identifiers and private topology.
- Input: An unauthorized requester asks for values that influenced placement; an authorized decision-maker requests only the minimum detail required to audit the decision.
- Expected result: Visibility follows authorization and data minimization. Internal placement use does not entitle requester to protected values. Precise device IDs, personal inventory, topology, and detailed telemetry are not published unless necessary and authorized.

### CAP-V-044

- Requirements: CAP-REQ-065, CAP-REQ-066, CAP-REQ-067, CAP-REQ-068, CAP-REQ-069
- Conformance scenarios: CAP-CONF-004, CAP-CONF-005, CAP-CONF-024
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: An implementation supports Capability Specification v1 and selected versioned capability definitions.
- Input: Interact with a peer using an unknown optional capability identifier and an unknown mandatory capability requirement; claim an extension not implemented; attempt to change an existing definition's type/unit/operator without version change.
- Expected result: Identify supported Capability Specification and relevant definition versions. Unknown optional identifiers may be ignored for matching but preserved safely. An unknown mandatory capability requirement returns `invalid_requirement` and is never silently ignored. Do not claim unsupported extension conformance. Semantic changes to type/unit/comparison behavior require the specified versioning process.

### CAP-V-045

- Requirements: CAP-REQ-084, CAP-REQ-087
- Conformance scenarios: CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: Two implementations evaluate exact numeric and freshness boundaries for the same definition.
- Input: Test max-age equality, expiry equality, future observation, decimal precision, integer bytes, and inclusive/exclusive range endpoints.
- Expected result: Apply deterministic freshness boundaries including future-date indeterminate. Numeric/range comparisons use exact declared units, precision, semantics, and endpoint inclusivity; no implicit coercion or result-changing rounding.

### CAP-V-046

- Requirements: CAP-REQ-089
- Conformance scenarios: CAP-CONF-045, CAP-CONF-046, CAP-CONF-047
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: A capability assertion is exchanged outside its originating administrative domain.
- Input: Provide a Node subject with both Administrative Domain ID and Node ID, then attempt a portable assertion using only a bare Node ID.
- Expected result: Core v1 assertion subject uses complete NodeRef; bare Node ID is rejected as a portable subject reference.

### CAP-V-047

- Requirements: CAP-REQ-095, CAP-REQ-096
- Conformance scenarios: CAP-CONF-048, CAP-CONF-049, CAP-CONF-050, CAP-CONF-051, CAP-CONF-052, CAP-CONF-053, CAP-CONF-054
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: Assertions for one capability identifier coexist at definition versions 1.9 and 1.10.
- Input: Compare tokens and query both versions for the same subject and scope without a declared compatibility pair.
- Expected result: Do not infer ordering/compatibility by lexical comparison, numeric parsing, shared prefixes, or assumed semantic-version conventions. Keep different definition versions distinct; never merge merely because identifier/scope match.

### CAP-V-048

- Requirements: CAP-REQ-098
- Conformance scenarios: CAP-CONF-055
- Fixed evaluation context: 2026-01-01T12:00:00.000Z unless a vector input defines a separate explicit instant; no implementation may sample its local clock.
- Initial state: Capability evaluation produces no_match, indeterminate, not_authorized, or invalid_requirement.
- Input: Expose each outcome through an operation failure and inspect the mapped Common Error Model category and phase.
- Expected result: Map each outcome without conflating the four semantic results; preserve the Common Error Model distinctions.


| Vector | Evidence / requirement | Decision instant or context | Expected outcome | Requirements |
|---|---|---|---|---|
| CAP-V-001 | String value `arm64`; operator `equals`; operand `arm64` | Same declared String type | `match` | CAP-REQ-015, 045 |
| CAP-V-002 | Byte quantity 8,589,934,592; operator `greater_than_or_equal`; operand 8,589,934,592 | Exact integer-byte comparison | `match` | CAP-REQ-016, 047, 087 |
| CAP-V-003 | Byte quantity 4,294,967,295; operator `greater_than_or_equal`; operand 4,294,967,296 | Exact integer-byte comparison | `no_match` | CAP-REQ-016, 047, 087 |
| CAP-V-004 | Observation at 11:59:50.000Z; `max_age_ms=10000` | Decision at 12:00:00.000Z | Fresh; predicate may match | CAP-REQ-083, 084 |
| CAP-V-005 | Observation at 11:59:49.999Z; `max_age_ms=10000` | Decision at 12:00:00.000Z | `indeterminate` due to stale evidence | CAP-REQ-083, 084 |
| CAP-V-006 | `valid_until=12:00:00.000Z` | Decision at 12:00:00.000Z | `indeterminate` because expiry is effective at equality | CAP-REQ-083, 084 |
| CAP-V-007 | Observation at 12:00:00.001Z | Decision at 12:00:00.000Z | `indeterminate` because observation is future-dated | CAP-REQ-083, 084 |
| CAP-V-008 | `and(match, indeterminate)` | Valid expression | `indeterminate` | CAP-REQ-086 |
| CAP-V-009 | `and(no_match, not_authorized)` | Valid expression | `no_match` | CAP-REQ-086 |
| CAP-V-010 | `or(no_match, not_authorized)` | Valid expression | `not_authorized` | CAP-REQ-086 |
| CAP-V-011 | `or(match, not_authorized)` | Valid expression | `match` | CAP-REQ-086 |
| CAP-V-012 | `not(indeterminate)` | Valid expression | `indeterminate` | CAP-REQ-086 |
| CAP-V-013 | Unknown operator `approximately_equal` | Any evidence | `invalid_requirement` | CAP-REQ-085 |
| CAP-V-014 | Numeric operator applied to String value | Any evidence | `invalid_requirement` | CAP-REQ-019, 085, 087 |
| CAP-V-015 | Policy denial submitted as a capability assertion | Assertion validation | Invalid assertion; policy remains a separate decision | CAP-REQ-081, 082 |
| CAP-V-016 | Same stored assertion queried by requester A (authorized) and B (not authorized) | Same assertion identity and evidence | Stored state/provenance unchanged; B receives only the Security-governed access result | CAP-REQ-031, 033, 060–064 |
| CAP-V-017 | Assertion state is `unsupported`; requirement asks for positive support | Valid requirement and scope | `no_match` | CAP-REQ-031, 035 |
| CAP-V-018 | Required assertion is absent or `unknown` | Positive requirement | `indeterminate` | CAP-REQ-032, 046 |
| CAP-V-019 | Two conflicting assertions exist with no declared authority precedence | Same subject, identifier, definition version, and scope | `indeterminate`; conflict remains observable to an authorized decision-maker | CAP-REQ-041, 072 |
| CAP-V-020 | Revision 8 is accepted, then delayed revision 7 arrives | Same assertion key/scope | Revision 7 does not overwrite revision 8 | CAP-REQ-040, 042, 073 |
| CAP-V-021 | Decimal value 0.30 compared with exact Decimal operand 0.3 | Definition declares exact decimal scale/semantics | `match`; no binary floating-point rounding changes the result | CAP-REQ-015, 019, 087 |
| CAP-V-022 | Subject range is [10, 20]; requirement asks whether point 10 is within it | Lower endpoint inclusive | `match` | CAP-REQ-048, 087 |
| CAP-V-023 | Subject range is (10, 20]; requirement asks whether point 10 is within it | Lower endpoint exclusive | `no_match` | CAP-REQ-048, 087 |
| CAP-V-024 | Subject set is {h264, hevc}; requirement uses `contains_all` for {h264, av1} | Exact set semantics | `no_match` | CAP-REQ-048, 085 |
| CAP-V-025 | Two independent implementations evaluate identical accepted definitions, evidence, predicate, and decision instant | Same semantic input | Same semantic outcome | CAP-REQ-076, 088 |
| CAP-V-026 | Capability assertion subject is a Node with a NodeRef containing domain ID and Node ID | Portable subject identity is preserved without implicit domain context | CAP-REQ-002, 089 |
| CAP-V-027 | Capability scope identifies one GPU under a Node subject | GPU scope remains subordinate to the NodeRef; no new Node/principal is inferred | CAP-REQ-090 |
| CAP-V-028 | Definition version token is empty, contains whitespace, or exceeds 128 ASCII characters | Token is rejected; no normalization occurs | CAP-REQ-091 |
| CAP-V-029 | Requirement pins version 1.2 while assertion carries version 1.3 | Result is indeterminate unless an exact compatibility pair is explicitly declared | CAP-REQ-093–095 |
| CAP-V-030 | Requirement pins definition version 1.2; evaluator supports only 1.3, which is available as a newer alternative | Result is invalid_requirement; do not fall back to 1.3 | CAP-REQ-094 |
| CAP-V-031 | Assertions for definition versions 1.2 and 1.3 coexist for the same subject/key | Versions remain separate; no silent merge | CAP-REQ-092, 096 |
| CAP-V-032 | Compare opaque tokens 1.10 and 1.9 | No lexical/numeric ordering is inferred | CAP-REQ-091, 095 |
| CAP-V-033 | Extension declares compatibility for exact pair 1.2 → 1.3 | Only that exact pair and its declared semantics are accepted | CAP-REQ-097 |

## 8. Task lifecycle, attempt, and reconciliation vectors

| Vector | Current state / input | Expected | Requirements |
|---|---|---|---|
| TASK-V-001 | `claimed`; cancel; Worker provides authoritative proof executor never started | Transition to `cancelled` is permitted | TASK-REQ-101, 111 |
| TASK-V-002 | `preparing`; cancel; Worker provides authoritative proof executor never started | Transition to `cancelled` is permitted | TASK-REQ-101, 111 |
| TASK-V-003 | `claimed` or `preparing`; cancel; only timeout or lost connection is known | Confirmed cancellation is not permitted; preserve uncertainty | TASK-REQ-101, 111 |
| TASK-V-004 | `lost`; late event attempts transition to `running` | Reject; lost Attempt is not silently restarted | TASK-REQ-101, 119 |
| TASK-V-005 | Any Attempt; result arrives with superseded claim generation | Retain as late evidence if appropriate; do not commit as authoritative current result | TASK-REQ-102, 104 |
| TASK-V-006 | Task class declares bounded defaults; submission omits those fields | Apply versioned defaults and expose effective values | TASK-REQ-109, 114 |
| TASK-V-007 | Task class requires explicit bounded fields; submission omits a required resource/retry field | Reject before execution | TASK-REQ-109, 114 |
| TASK-V-008 | Attempt is uncertain and may have produced side effects; automatic retry requested without safe declaration or reconciliation | Deny or require reconciliation; no blind retry | TASK-REQ-059–062 |
| TASK-V-009 | First Attempt is active; Task class has no concurrency declaration; a second Attempt is requested | Second Attempt is not started; default execution is sequential | TASK-REQ-115 |
| TASK-V-010 | Task class requests concurrent Attempts but omits bounded concurrency or deterministic aggregation rules | Concurrent execution is rejected or held until the definition is complete | TASK-REQ-116 |
| TASK-V-011 | One concurrent Attempt succeeds while another remains unresolved and may have produced side effects | Task remains `unknown` or `manual_review`; success cannot hide unresolved effects | TASK-REQ-117, 118 |
| TASK-V-012 | Lost Attempt receives an accepted `confirmed_not_started` reconciliation; retry policy permits retry | Attempt remains `lost`; append reconciliation record; Task may become `queued` | TASK-REQ-119–123 |
| TASK-V-013 | Lost Attempt receives a definitive late result supported by evidence | Result is represented by reconciliation; original Attempt state remains `lost` | TASK-REQ-119–122 |
| TASK-V-014 | Two reconciliation records conflict or evidence is insufficient | Outcome remains `unresolved`; Task remains `unknown` or enters `manual_review` | TASK-REQ-120–123 |
| TASK-V-015 | Same reconciliation record is delivered more than once | Duplicate is idempotent; no duplicate decision or Task transition | TASK-REQ-120, 122 |
| TASK-V-016 | Retry is requested while a prior Attempt remains unresolved and no safe concurrency/aggregation contract exists | Retry is blocked; Task remains `unknown` or enters `manual_review` | TASK-REQ-115–118, 123 |
| TASK-V-017 | One Attempt is active while another Attempt is lost and unresolved | Task remains `running`; terminal outcome is blocked until the unresolved Attempt is reconciled | TASK-REQ-117, 118, 124 |
| TASK-V-018 | Deadline expires while a lost Attempt may still have produced side effects | Task remains `unknown`/`manual_review`, not `timed_out`, until reconciliation | TASK-REQ-118, 124 |
| TASK-V-019 | Cancellation request is accepted, but Worker terminal event reports succeeded or failed | Actual Worker terminal outcome wins; cancellation request alone cannot produce cancelled | TASK-REQ-107, 125–127 |
| TASK-V-020 | Worker confirms executor stopped and emits a valid cancelled terminal event | Attempt is cancelled; Task aggregation waits for all relevant Attempts | TASK-REQ-118, 126, 127 |
| TASK-V-021 | Same terminal event is delivered twice with identical ID/content, then a conflicting terminal event arrives | Duplicate is idempotent; conflicting terminal evidence is preserved and requires reconciliation | TASK-REQ-125–127 |
| TASK-V-022 | Attempt event sequence 3 arrives before sequence 2 | Sequence 3 is buffered; no state change until sequence 2 arrives | TASK-REQ-103, 112, 125 |
| TASK-V-023 | Worker restarts while an Attempt is active but cannot prove the previous event sequence | Worker does not reset sequence or emit a conflicting terminal outcome; Attempt becomes lost/uncertain for reconciliation | TASK-REQ-125, 129, 130 |
| TASK-V-024 | Task-authority events and Worker-originated Attempt events interleave | Separate Task and Attempt sequence domains are preserved; wall-clock timestamps do not order them | TASK-REQ-103, 112, 129 |
| TASK-V-025 | Same bare Task ID is used in two Administrative Domains | TaskRefs remain distinct because both include the Administrative Domain ID | TASK-REQ-002, 006, 131 |
| TASK-V-026 | Submitter principal and Worker Node share the same textual identifier | PrincipalRef and NodeRef remain distinct typed references and cannot be coerced | TASK-REQ-003, 004, 132, 133 |
| TASK-V-027 | Attempt ID is reused under a different TaskRef | AttemptRefs remain distinct because they are scoped by TaskRef | TASK-REQ-005, 134 |
| TASK-V-028 | Task-class version token is malformed or over 128 ASCII characters | Submission is rejected as invalid_request | TASK-REQ-135, 136 |
| TASK-V-029 | Task class version is omitted and exactly one domain default exists | Accepted Task exposes the selected exact version | TASK-REQ-135 |
| TASK-V-030 | Task class version is omitted while multiple versions exist and no default is configured | Admission fails; no arbitrary version is selected | TASK-REQ-135, 138 |
| TASK-V-031 | Task class version 1.2 is requested but only version 1.3 is supported | Admission returns unsupported_contract; no lexical fallback | TASK-REQ-137, 138 |
| TASK-V-032 | Executor versions 1.10 and 1.9 are compared without a declared ordering scheme | No lexical ordering is inferred | TASK-REQ-139 |
| TASK-V-033 | Task-class versions 1.10 and 1.9 are compared without a declared ordering scheme | No lexical or numeric ordering is inferred; exact identity applies | TASK-REQ-136, 138 |
| ERR-V-001 | Malformed request is processed by two implementations | Both report invalid_request | ERR-REQ-003, 009 |
| ERR-V-002 | Authentication fails before a protected Node lookup | Primary is unauthenticated; Node existence is not disclosed | ERR-REQ-005, 009–012 |
| ERR-V-003 | Authenticated principal lacks action permission | authorization_denied, distinct from policy_denied | ERR-REQ-005, 009 |
| ERR-V-004 | Node is suspended but has Worker role | node_lifecycle_denied, not role_not_assigned | ERR-REQ-006, 015 |
| ERR-V-005 | Node is active but Worker role is absent | role_not_assigned, not node_unavailable | ERR-REQ-006, 015 |
| ERR-V-006 | Capability evidence is stale versus valid evidence proving no match | capability_indeterminate versus capability_unsatisfied | ERR-REQ-007, 013–015 |
| ERR-V-007 | Required resource is unavailable while executor exists | resource_unavailable, not executor_unavailable | ERR-REQ-008, 015 |
| ERR-V-008 | Worker disconnects after side effect may have occurred | outcome_unknown; no blind retry | ERR-REQ-018, 019 |
| ERR-V-009 | Multiple causes occur in different validation phases | Earliest failing phase determines primary cause | ERR-REQ-009–012 |
| ERR-V-010 | Multiple causes occur in the same earliest phase | Lexicographically smallest core category is primary; secondary causes are sorted | ERR-REQ-011 |
| ERR-V-011 | Extension error includes unknown local detail code | Core primary category remains interpretable | ERR-REQ-021, 022 |
| ERR-V-012 | Task result is cancelled | cancelled is a result outcome, not an error category | ERR-REQ-001, 002 |

## 9. Additional Task contract, admission, execution, and security vectors

### TASK-V-034

- Requirements: TASK-REQ-001, TASK-REQ-004, TASK-REQ-006, TASK-REQ-007, TASK-REQ-131, TASK-REQ-132, TASK-REQ-133, TASK-REQ-134
- Conformance scenarios: TASK-CONF-001, TASK-CONF-071, TASK-CONF-072, TASK-CONF-073, TASK-CONF-074
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task, its Attempts, submitter, Worker, and executor are exchanged across administrative domains.
- Input: Use colliding bare Task/Node IDs, repeated Attempt IDs under different TaskRefs, and identical textual IDs for a PrincipalRef and NodeRef.
- Expected result: Task and Attempt remain distinct stable identities across retries/redelivery. TaskRef includes domain and Task ID; AttemptRef is scoped by TaskRef. Worker references use NodeRef; submitter uses Security-defined PrincipalRef; executor remains distinct. Submitter is never treated as Node/Worker merely because it submits a Task.

### TASK-V-035

- Requirements: TASK-REQ-008, TASK-REQ-009, TASK-REQ-010, TASK-REQ-011, TASK-REQ-012, TASK-REQ-013, TASK-REQ-014, TASK-REQ-015, TASK-REQ-016, TASK-REQ-017, TASK-REQ-018
- Conformance scenarios: TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007, TASK-CONF-039
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A task class and executor are selected for a submitted Task.
- Input: Submit display text without a machine contract; omit task-class version/side-effect/resource semantics; request arbitrary shell execution; include raw credentials or shared filesystem paths; provide capability constraints and optional preferences.
- Expected result: Task class uses a namespaced ID and versioned definition covering parameters, IO, side effects, and executor behavior; display text alone is insufficient. Arbitrary shell/scripts/executables are not enabled by default. Executor has stable namespaced identity/version or explicit compatibility range. Capability requirements follow Capability semantics; required constraints differ from preferences. Budgets have units and distinguish requested from enforceable limits. Side effects are declared. Raw secrets are rejected absent Security-approved references; IO uses typed values or Artifact references, never assumed shared paths.

### TASK-V-036

- Requirements: TASK-REQ-019, TASK-REQ-020, TASK-REQ-021, TASK-REQ-022, TASK-REQ-023, TASK-REQ-024, TASK-REQ-025, TASK-REQ-105, TASK-REQ-110
- Conformance scenarios: TASK-CONF-002, TASK-CONF-003, TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007, TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013, TASK-CONF-042, TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047, TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A submitter sends a Task request with an idempotency key and a defined retention policy.
- Input: Repeat the semantically identical request, reuse the key with changed task-affecting fields, omit the key, and retry after the declared idempotency retention expires.
- Expected result: Admission validates structure, task class, authorization, policy, and mandatory compatibility before execution. Unsupported mandatory semantics are rejected. Identical keyed submissions resolve to one logical Task and identify duplicate acceptance; semantic changes conflict. Retention and expiry are explicit. Admission is not Worker selection or execution authorization. Semantic idempotency includes all task-affecting fields and excludes transport-only metadata. Without a key, explicitly state retries are not deduplicated.

### TASK-V-037

- Requirements: TASK-REQ-026, TASK-REQ-027, TASK-REQ-028, TASK-REQ-029, TASK-REQ-030, TASK-REQ-031, TASK-REQ-032, TASK-REQ-106
- Conformance scenarios: TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013, TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A candidate Worker was eligible at admission but capability, resource, lifecycle, role, or policy evidence changes before launch.
- Input: Test stale/unknown/out-of-scope status, a capability match without authorization, changed resource evidence, and a newly suspended Node before each retry.
- Expected result: Worker must be an eligible Node with required role/lifecycle. Capability match alone never authorizes execution. Required operational status must be current and in scope. Revalidate volatile capability/resource evidence before launch; if conditions fail, do not start and report a pre-execution reason, not execution failure. Policy denial is distinct from mismatch/unavailability. Unknown/missing/stale/conflicting/unauthorized evidence never satisfies a requirement. Each retry re-evaluates current lifecycle, role, authorization, policy, and evidence.

### TASK-V-038

- Requirements: TASK-REQ-033, TASK-REQ-034, TASK-REQ-035, TASK-REQ-036, TASK-REQ-037, TASK-REQ-038, TASK-REQ-039, TASK-REQ-040, TASK-REQ-112, TASK-REQ-124
- Conformance scenarios: TASK-CONF-009, TASK-CONF-036, TASK-CONF-037, TASK-CONF-043, TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054, TASK-CONF-056, TASK-CONF-057, TASK-CONF-063
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task moves through admission, queue, assignment, execution, and terminal/uncertain states under an authoritative event stream.
- Input: Deliver delayed state events; attempt lost → running; attempt to change a terminal Task with a contradictory late result; submit insufficient success evidence; disconnect a Worker after possible side effects; interleave Task-level and Attempt-level sequences; and compare one running Attempt plus one unresolved Attempt against a lost-only unresolved Task.
- Expected result: Enforce permitted transitions and attributable/timed events; lost → running is rejected as state_conflict. State history is monotonic; delayed messages cannot roll back newer state. Success requires class-defined conditions/evidence. Worker disconnect with uncertain outcome is not failure. unknown/manual_review are not successful, failed, cancelled, or safe-to-retry terminal states. Terminal Task states are immutable; corrections use auditable records. Expose enough state/events to distinguish lifecycle stages. Task-level and Attempt-local sequence domains remain distinct. Apply aggregate precedence: a separate Attempt in running keeps the Task running but blocks terminalization while another Attempt is unresolved; lost-only unresolved evidence yields unknown unless higher-priority manual_review/cancel_requested applies.

### TASK-V-039

- Requirements: TASK-REQ-041, TASK-REQ-042, TASK-REQ-043, TASK-REQ-044, TASK-REQ-073, TASK-REQ-074, TASK-REQ-075, TASK-REQ-076, TASK-REQ-077, TASK-REQ-078, TASK-REQ-079, TASK-REQ-104
- Conformance scenarios: TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019, TASK-CONF-020, TASK-CONF-021, TASK-CONF-022, TASK-CONF-029, TASK-CONF-030, TASK-CONF-031, TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047, TASK-CONF-056, TASK-CONF-057
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task has multiple Attempts with different execution outcomes and outputs.
- Input: One Attempt is rejected before execution; another starts and may cause side effects; results include empty output, absent output, withheld output, usage metrics, and an output Artifact reference; a late result arrives from a superseded claim.
- Expected result: Each Attempt identifies Worker, executor, sequence, claim/lease, and known start/result times. Distinguish pre-execution rejection from post-start failure and report started/side-effect/outcome certainty. Preserve every Attempt history; later Attempts cannot erase earlier uncertainty. Results bind to exact Task, Attempt, Worker NodeRef, and claim generation. Distinguish success/failure/cancel/timeout/rejection/uncertainty; redact secrets and unrelated host data. Artifact refs follow Artifact Specification and do not imply public visibility. Absent, empty, and withheld outputs differ. Usage/duration have units and scope. Side-effect certainty uses the defined vocabulary.

### TASK-V-040

- Requirements: TASK-REQ-045, TASK-REQ-046, TASK-REQ-047, TASK-REQ-048, TASK-REQ-049, TASK-REQ-050, TASK-REQ-051, TASK-REQ-052, TASK-REQ-053, TASK-REQ-054, TASK-REQ-113
- Conformance scenarios: TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019, TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task Attempt is assigned to one Worker through an exclusive claim with fencing generation.
- Input: Test wrong Worker/Attempt/Node, expired and revoked claims, renewal after supersession, two simultaneous Workers, lease expiry after execution may start, proven never-started evidence, and out-of-order fencing generations.
- Expected result: Claim binds one Task/Attempt/Worker/domain, has expiry or revocation, and is required with authorization before execution. Wrong identity/attempt claims are rejected. Renewal is attributable and cannot extend revoked/superseded claims. Prevent concurrent valid exclusive claims. Expiry is not proof execution stopped: authoritative proof that the Executor never started may permit requeue/replacement by policy; absence of such proof leaves the outcome uncertain/lost and blocks blind retry. Lease timing/race behavior is explicit and testable. Do not claim exactly-once without a defined proof mechanism. Fencing generation is monotonic; lower generations never regain authority.

### TASK-V-041

- Requirements: TASK-REQ-055, TASK-REQ-056, TASK-REQ-057, TASK-REQ-058
- Conformance scenarios: TASK-CONF-016
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task submission or Attempt status/result is delivered more than once.
- Input: Redeliver identical Task/Attempt messages, repeat claim acquisition, and request a retry after an earlier Attempt outcome.
- Expected result: Do not claim exactly-once absent a task-class side-effect guarantee. Duplicate delivery does not create a second logical Task or valid exclusive claim. Attempt ID is stable for deduplication. Retry creates a distinct Attempt under the same Task and preserves prior outcomes.

### TASK-V-042

- Requirements: TASK-REQ-060, TASK-REQ-061, TASK-REQ-062, TASK-REQ-063, TASK-REQ-064
- Conformance scenarios: TASK-CONF-016, TASK-CONF-034, TASK-CONF-062
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task may have external side effects and an earlier Attempt has an uncertain outcome.
- Input: Request automatic retry without a safety declaration; vary max attempts, eligible failure categories, backoff, and uncertainty policy; revoke authorization before retry; lose the submission response.
- Expected result: Automatic retry requires explicit safe declaration/idempotency or reconciliation proof. Retry policy defines bounded attempts, eligible failures, backoff/profile, and uncertain-outcome behavior. Retry cannot bypass current authorization, revoked credentials, suspended Node, or policy. Distinguish retryable, non-retryable, and uncertain outcomes. Lost submission response is not proof non-occurrence; reuse idempotency key or query existing Task.

### TASK-V-043

- Requirements: TASK-REQ-065, TASK-REQ-066, TASK-REQ-067, TASK-REQ-068, TASK-REQ-069, TASK-REQ-111, TASK-REQ-127
- Conformance scenarios: TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028, TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054, TASK-CONF-065, TASK-CONF-066, TASK-CONF-067, TASK-CONF-068
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task is running when a cancellation request races with Worker completion.
- Input: Test unauthorized cancel, authorized request/acknowledgment, Worker confirmation that execution never started, Worker terminal success/failure, and missing terminal evidence after possible start.
- Expected result: Cancellation is authenticated/authorized and exposes requested, acknowledged, and confirmed-complete separately. Worker reports stopped state and possible side effects. Control-plane acceptance alone cannot mark cancelled. Claimed/preparing may become cancelled only with Worker proof execution did not start; after possible start, require execution outcome or uncertain/lost. Completion/cancel race follows explicit ordering/authority; never emit both final outcomes. Cancellation request does not determine Attempt terminal outcome; valid Worker terminal event or accepted reconciliation does.

### TASK-V-044

- Requirements: TASK-REQ-070, TASK-REQ-071, TASK-REQ-072
- Conformance scenarios: TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task defines a deadline and may experience execution timeout, control-plane observation timeout, or Worker disconnect.
- Input: Use absolute and duration deadlines with different reference points; then simulate timeout/cancel after an external side effect.
- Expected result: Deadline explicitly defines reference point and absolute-instant/duration semantics. Distinguish enforced execution timeout from observation timeout/disconnection. Timeout/cancellation never implies external side effects were rolled back.

### TASK-V-045

- Requirements: TASK-REQ-080, TASK-REQ-081, TASK-REQ-082, TASK-REQ-083, TASK-REQ-140
- Conformance scenarios: TASK-CONF-006, TASK-CONF-038, TASK-CONF-081, TASK-CONF-082
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task operation fails during admission, placement, execution, result reporting, or reconciliation.
- Input: Inject authorization/policy denial, capability mismatch, resource shortage, executor failure, unavailability, and post-execution reporting failure; expose each to authorized and unauthorized principals.
- Expected result: Failures map to stable Common Error Model categories and preserve distinctions among policy/authorization, capability, resource, executor, and operational causes. Error details do not leak secrets, protected capability values, or host details. Identify before/during/reporting-reconciliation phase when known. Primary/secondary cause selection follows Common Error Model; result outcomes remain distinct from error categories.

### TASK-V-046

- Requirements: TASK-REQ-084, TASK-REQ-085, TASK-REQ-086, TASK-REQ-087, TASK-REQ-088, TASK-REQ-089, TASK-REQ-090, TASK-REQ-091
- Conformance scenarios: TASK-CONF-005, TASK-CONF-032
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task request declares class, executor, resource/workspace/network scopes, side effects, and secret references.
- Input: Test authenticated-but-unauthorized submitter, a Task attempting to grant privileges, executor outside allowlist, a required isolation/resource control that cannot be enforced with no reviewed exception, the same control with an explicitly approved exception, raw long-lived credentials, unenforceable policy, and cancellation/revocation after execution starts.
- Expected result: Submission authorization is independent of authentication. Task declarations do not grant submitter/Worker/executor privileges. Worker enforces accepted task-class/executor allowlists. Required scopes and controls are declared; when a required control cannot be enforced and no approved exception exists, reject before execution; only an explicitly approved exception may take the separately declared path. Required isolation/resource levels are not silently downgraded. Secrets use separately authorized reference/injection only. Enforcement failure is reported before execution, not claimed as applied. Cancellation/revocation/claim expiry do not prove running processes or side effects stopped.

### TASK-V-047

- Requirements: TASK-REQ-092, TASK-REQ-093, TASK-REQ-094, TASK-REQ-095, TASK-REQ-096, TASK-REQ-097, TASK-REQ-099, TASK-REQ-100, TASK-REQ-138
- Conformance scenarios: TASK-CONF-004, TASK-CONF-035, TASK-CONF-041, TASK-CONF-075, TASK-CONF-076, TASK-CONF-077, TASK-CONF-078, TASK-CONF-079, TASK-CONF-080
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task is admitted under a specific Task Specification, task-class, and executor definition version.
- Input: Test unknown optional metadata, unknown mandatory fields/classes/semantics, same version text with different meaning, controlled namespaces, retry/reconciliation after a new version is published, and omitted/mismatched required version.
- Expected result: Declare supported Task Specification and task-class/executor versions. Unknown optional metadata may be ignored only if semantics unchanged. Unknown mandatory requirements fail explicitly as unsupported_contract; no silent reinterpretation. Definitions use controlled namespaces and versioned compatibility. Admitted Task remains interpreted under original contract throughout lifecycle/retry/reconciliation. Task record preserves spec and class versions plus all required semantic fields, distinguishing omitted required from optional fields. Core v1 requires exact class version; mismatch/unsupported version fails explicitly without fallback.

### TASK-V-048

- Requirements: TASK-REQ-108, TASK-REQ-114
- Conformance scenarios: TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047, TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Task class may have side effects and resource/retry constraints.
- Input: Compare a class with explicit bounded defaults against one requiring each submission to provide bounded values; omit duration, resource, output, or retry fields.
- Expected result: Task class declares possible side effects and evidence needed to classify certainty. Undeclared side effects are treated as potentially side-effecting. Class either defines default resource/retry limits or requires explicit bounded fields; omitted fields cannot create unbounded duration, resource consumption, or output.

### TASK-V-049

- Requirements: TASK-REQ-121, TASK-REQ-122, TASK-REQ-123, TASK-REQ-124
- Conformance scenarios: TASK-CONF-058, TASK-CONF-059, TASK-CONF-060, TASK-CONF-061, TASK-CONF-063
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A lost Attempt has uncertain side effects and a reconciliation authority can append evidence.
- Input: Test each reconciliation outcome, unsupported proof of confirmed_not_started, conflicting/superseding records, retry-safe evidence, and aggregation with another active Attempt.
- Expected result: Use only confirmed_succeeded, confirmed_failed, confirmed_cancelled, confirmed_timed_out, confirmed_not_started, unresolved; confirmed_not_started requires authoritative proof execution and side effects did not start. Records are append-only; superseding record identifies prior record, authority, reason, and evidence. Task returns to queued only when accepted reconciliation proves retry safe and current retry policy allows it. Unresolved/contradictory evidence remains unknown/manual_review. Apply aggregate-state precedence consistently.

### TASK-V-050

- Requirements: TASK-REQ-126, TASK-REQ-127, TASK-REQ-128, TASK-REQ-129, TASK-REQ-130
- Conformance scenarios: TASK-CONF-065, TASK-CONF-066, TASK-CONF-067, TASK-CONF-068, TASK-CONF-069
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task and Attempt order uses authoritative sequence/claim generation, never local wall-clock arrival order.
- Initial state: A Worker emits terminal events for an Attempt while claims may be renewed/superseded and the Worker may restart.
- Input: Deliver identical duplicate terminal events, conflicting terminal events/event-ID reuse, an event from an expired claim, interleaved Task-authority and Worker event sequences, and a restart with unprovable sequence continuity.
- Expected result: At most one authoritative terminal event per Attempt. Identical duplicates are idempotent; conflicting terminal evidence/event-ID reuse is state conflict. Cancellation request cannot determine terminal outcome. Superseded/expired claim events cannot directly mutate authoritative state but may be retained for reconciliation. Worker controls Attempt event sequence; Task authority controls Task-level sequence; domains remain distinct. Worker preserves sequence continuity across restart; if unprovable, it cannot reset or emit new authoritative terminal event and Attempt becomes lost/uncertain pending reconciliation.


### TASK-V-051

- Requirements: TASK-REQ-141, TASK-REQ-142
- Conformance scenarios: TASK-CONF-083
- Fixed evaluation context: Claim Authority decision instants are 2026-01-01T12:00:00.000Z minus 1 ns, exactly 12:00:00.000Z, and plus 1 ns. The claim expiry is exactly 12:00:00.000Z.
- Initial state: The current claim generation has a start instant earlier than expiry and has not been revoked or superseded.
- Input: Evaluate claim validity at all three decision instants.
- Expected result: The claim is valid one nanosecond before expiry; it is expired at the exact expiry instant and one nanosecond after. No local Worker clock or message-arrival timestamp changes this result.

### TASK-V-052

- Requirements: TASK-REQ-141, TASK-REQ-143
- Conformance scenarios: TASK-CONF-084
- Fixed evaluation context: Current expiry is 2026-01-01T12:00:00.000Z; the Claim Authority linearizes renewal at 11:59:59.999Z.
- Initial state: The current generation is active, unrevoked, and unsuperseded.
- Input: Deliver a renewal request through an intermediary before expiry in one run and after expiry in another run; in both runs, the Claim Authority's renewal linearization point remains 11:59:59.999Z.
- Expected result: In both runs the Claim Authority accepts the renewal because its own linearization point is before expiry. Intermediary delivery time does not decide validity. The accepted expiry update is atomic in the Claim Authority ordering domain.

### TASK-V-053

- Requirements: TASK-REQ-142, TASK-REQ-143
- Conformance scenarios: TASK-CONF-083, TASK-CONF-084
- Fixed evaluation context: Current expiry and Claim Authority renewal linearization point are both 2026-01-01T12:00:00.000Z.
- Initial state: The current generation has not been revoked or superseded.
- Input: Submit a renewal before expiry, but have the Claim Authority linearize it exactly at expiry.
- Expected result: Renewal is rejected. Sending or intermediary receipt before expiry cannot extend the lease. The expired generation cannot be revived by a late renewal.

### TASK-V-054

- Requirements: TASK-REQ-141, TASK-REQ-143, TASK-REQ-144
- Conformance scenarios: TASK-CONF-085, TASK-CONF-088
- Fixed evaluation context: Claim Authority ordering identities are strictly ordered; operation timestamps MAY be equal.
- Initial state: One current, unexpired claim generation exists for an Attempt.
- Input: Case A orders renewal before revocation; Case B orders revocation before renewal; Case C assigns equal timestamps but distinct ordered authority identities.
- Expected result: Case A accepts renewal, then revocation invalidates the renewed lease. Case B revokes first and rejects renewal. Case C follows authority ordering identity, never timestamp equality or network arrival order. A rejected renewal never restores a revoked or superseded generation.

### TASK-V-055

- Requirements: TASK-REQ-142, TASK-REQ-145
- Conformance scenarios: TASK-CONF-086
- Fixed evaluation context: Profile declares a maximum time-uncertainty bound; the Worker cannot establish that the launch decision point is strictly before expiry within that bound.
- Initial state: A claim was previously observed as valid, but its current validity at launch cannot be established.
- Input: Worker attempts to launch the executor using only the previous observation or an unsynchronized local wall clock.
- Expected result: Launch is denied. Previous validity does not persist as proof; uncertainty at the launch decision point fails closed.

### TASK-V-056

- Requirements: TASK-REQ-142, TASK-REQ-146
- Conformance scenarios: TASK-CONF-087
- Fixed evaluation context: Claim expiry is 12:00:00.000Z and the profile defines a recovery grace period ending at 12:00:05.000Z.
- Initial state: The current claim reaches expiry while no authoritative renewal has been accepted.
- Input: Attempt renewal and execution start during the grace period.
- Expected result: Renewal and new execution start are rejected because the claim expired at 12:00:00.000Z. The grace period may delay recovery/reassignment only; it does not extend claim validity or fencing authority.

### TASK-V-057

- Requirements: TASK-REQ-120, TASK-REQ-122, TASK-REQ-147
- Conformance scenarios: TASK-CONF-058, TASK-CONF-089
- Fixed evaluation context: One Attempt has no accepted reconciliation record; the Task authority accepts record R-A with sequence 1 at 12:00:00.200Z, then R-B with sequence 2 at 12:00:00.100Z.
- Initial state: The Attempt is lost; both records are authorized, valid, and otherwise non-conflicting, and R-B explicitly supersedes R-A.
- Input: Deliver R-B before R-A to one consumer and R-A before R-B to another; both receive the authority-assigned accepted sequences.
- Expected result: Both consumers derive R-B as the effective record because sequence 2 follows sequence 1. The earlier decision timestamp and delivery order do not reorder the accepted history.

### TASK-V-058

- Requirements: TASK-REQ-120, TASK-REQ-122, TASK-REQ-148
- Conformance scenarios: TASK-CONF-060, TASK-CONF-061, TASK-CONF-090
- Fixed evaluation context: Attempt reconciliation stream currently contains record ID R-1 at sequence 1 with outcome confirmed_failed and evidence reference E-1.
- Initial state: R-1 is accepted and is the effective head.
- Input: Case A redelivers R-1 with identical semantic content but different transport metadata. Case B reuses R-1 with outcome confirmed_succeeded or a different evidence reference. Case C submits a different record ID using sequence 1.
- Expected result: Case A is idempotent and does not append or change state. Cases B and C are conflicts; neither changes the accepted record or effective outcome. The conflict is surfaced for safe review and is not resolved by last-write-wins.

### TASK-V-059

- Requirements: TASK-REQ-120, TASK-REQ-122, TASK-REQ-149
- Conformance scenarios: TASK-CONF-060, TASK-CONF-089, TASK-CONF-091
- Fixed evaluation context: Attempt stream has accepted record R-1 at sequence 1; two authorized candidates R-2 and R-3 both name R-1 as their superseded predecessor.
- Initial state: R-1 is the current effective head; neither candidate has been accepted.
- Input: Submit R-2 and R-3 concurrently. The Task authority serializes R-2 first, assigning sequence 2; R-3 is then evaluated against the current head R-2 while still naming R-1.
- Expected result: R-2 is accepted and becomes the only effective head. R-3 is rejected as stale-predecessor conflict; it is not appended, merged, or allowed to create a second branch. Reversing the authority order produces the symmetric result with R-3 as the sole accepted successor.

### TASK-V-060

- Requirements: TASK-REQ-117, TASK-REQ-120, TASK-REQ-122, TASK-REQ-128, TASK-REQ-150
- Conformance scenarios: TASK-CONF-059, TASK-CONF-067, TASK-CONF-092
- Fixed evaluation context: Attempt A is lost; accepted reconciliation record R-1 at sequence 1 is confirmed_failed with evidence E-1. A late terminal event from the expired claim reports succeeded with event sequence 4.
- Initial state: R-1 is the effective accepted reconciliation outcome; no superseding record exists.
- Input: Deliver the late Worker event before and after consumers receive R-1.
- Expected result: The late event is retained as conflicting evidence and does not directly replace R-1 or change the effective outcome. The Attempt remains historically lost. Until an authorized superseding record with additional or corrected evidence resolves the conflict, the Task remains unknown or enters manual_review; consumers do not choose by arrival time.

### TASK-V-061

- Requirements: TASK-REQ-033, TASK-REQ-117, TASK-REQ-124, TASK-REQ-151
- Conformance scenarios: TASK-CONF-055, TASK-CONF-063, TASK-CONF-093
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Task aggregate state is evaluated after each accepted Attempt transition.
- Initial state: Task T-1 is admitted and Worker W-1 is selected; no Attempt has started execution.
- Input: Case A creates Attempt A-1 in created. Case B advances A-1 to claimed with a valid claim. Case C advances A-1 to preparing. Case D advances A-1 to running. Case E marks A-1 lost with unresolved outcome.
- Expected result: Cases A, B, and C yield Task state assigned, not queued or running. Case D yields running. Case E yields unknown. A pre-execution Attempt does not imply that the Executor has started; aggregate state follows the Attempt lifecycle and the specified precedence.

### TASK-V-062

- Requirements: TASK-REQ-117, TASK-REQ-124
- Conformance scenarios: TASK-CONF-063, TASK-CONF-094
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; aggregate state is evaluated after each authoritative Attempt event.
- Initial state: Task T-1 has Attempt A-1 in lost with unresolved outcome and no accepted terminal reconciliation; no other Attempt is active.
- Input: Case A evaluates T-1 with only A-1. Case B adds Attempt A-2 in running while A-1 remains lost. Case C changes A-2 to failed while A-1 remains unresolved.
- Expected result: Case A is unknown, not running, because a lost Attempt is not counted as an Attempt in running even though its process may still be executing. Case B is running, but terminal success/failure/cancellation/timeout is blocked by A-1. Case C returns to unknown because no Attempt remains in running and A-1 remains unresolved.

### TASK-V-063

- Requirements: TASK-REQ-033, TASK-REQ-124
- Conformance scenarios: TASK-CONF-055, TASK-CONF-095
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; retry policy maximum attempts is 1 and the only Attempt has a definitive pre-execution rejection.
- Initial state: Task T-1 is assigned to Worker W-1; Attempt A-1 is rejected before Executor start; no other Attempt exists.
- Input: Evaluate aggregate state after the rejection is accepted and retry policy is evaluated.
- Expected result: Task transitions from assigned to failed because no retry remains authorized and the unsuccessful outcome is definitive. It does not remain assigned, become unknown, or claim execution occurred.

### TASK-V-064

- Requirements: TASK-REQ-033, TASK-REQ-121, TASK-REQ-124
- Conformance scenarios: TASK-CONF-064, TASK-CONF-096
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; the task-class execution limit is 60,000 ms from Executor start and the Worker has authoritative evidence of enforcement and process stop.
- Initial state: Task T-1 is unknown; Attempt A-1 is lost; no other Attempt is active.
- Input: Case A omits proof that the execution time limit was enforced. Case B proves the limit elapsed but does not prove the executor stopped. Case C supplies authoritative enforcement and stop evidence plus task-class side-effect certainty. Case D adds a second Attempt that remains running or unresolved.
- Expected result: Cases A and B are rejected as insufficient for confirmed_timed_out. Case C is accepted; the Attempt remains historically lost while its effective reconciled outcome is timed_out. The Task transitions to timed_out only when no other Attempt remains active or unresolved; with a running Attempt the Task remains running, and with only unresolved evidence it remains unknown.

### TASK-V-065

- Requirements: TASK-REQ-117, TASK-REQ-124
- Conformance scenarios: TASK-CONF-097
- Fixed evaluation context: Task class `quorum-v1` is pinned and permits at most three concurrent Attempts. Retry is disabled for this fixture. Its total aggregation rule is: `succeeded` when at least two Attempts succeed; `failed` when at least two Attempts fail; otherwise `manual_review`. All three Attempts must have definitive terminal outcomes before aggregation.
- Initial state: Task T-1 has three distinct Attempts A-1, A-2, and A-3, all assigned under the same pinned task-class version; no Attempt is unresolved and no accepted cancellation remains pending.
- Input: Case A delivers terminal outcomes `succeeded`, `failed`, `succeeded` in orders A/B/C and C/A/B. Case B delivers `succeeded`, `failed`, `cancelled` in orders A/B/C and C/B/A.
- Expected result: Both Case A deliveries yield Task state `succeeded`; both Case B deliveries yield `manual_review`. The same terminal outcome multiset MUST produce the same aggregate state regardless of event delivery order. No timestamp, arrival-order, or implementation-local tie-break is permitted.

### TASK-V-066

- Requirements: TASK-REQ-021, TASK-REQ-022, TASK-REQ-105, TASK-REQ-109, TASK-REQ-152
- Conformance scenarios: TASK-CONF-002, TASK-CONF-098
- Fixed evaluation context: Task class example:transform version v1 is immutable. Field mode is optional with declared default safe; field labels is an ordered array; field options is an object; field input is an opaque Artifact reference; deadline accepts either an absolute instant or a duration from submission. Numeric parameters are exact integers. Transport metadata is not task-affecting.
- Initial state: A Task has been accepted for submitter P-1 in domain D-1 using idempotency key K-1 and the pinned task-class definition above.
- Input: Case A resubmits the same typed request with object members in a different order and omits mode; Case B supplies mode=safe explicitly; Case C changes one ordered labels element position; Case D changes an integer value to a non-integer numeric type with the same apparent magnitude; Case E changes the complete Artifact reference; Case F changes a duration deadline to an absolute deadline with the same apparent current expiry; Case G changes only transport metadata; Case H changes the priority hint after policy normalization.
- Expected result: Cases A, B, and G resolve to the existing Task because the class definition declares those differences semantically irrelevant. Cases C, D, E, F, and H return idempotency_conflict. No implicit type coercion, array reordering, Artifact aliasing, deadline-form normalization, or omission of priority from semantic comparison is permitted. If a field's comparison semantics are absent from the pinned class definition, admission rejects the request rather than guessing.

### TASK-V-067

- Requirements: TASK-REQ-021, TASK-REQ-022, TASK-REQ-024, TASK-REQ-105, TASK-REQ-110, TASK-REQ-153
- Conformance scenarios: TASK-CONF-002, TASK-CONF-003, TASK-CONF-099
- Fixed evaluation context: Domain D-1; submitter PrincipalRef P-1; idempotency key K-1; the admission authority provides one atomic linearization order for binding this key. Network receive timestamps are deliberately permuted and MUST NOT determine the binding.
- Initial state: No accepted Task or idempotency binding exists for (D-1, P-1, K-1).
- Input: Case A concurrently submits two semantically identical requests R-1 and R-2. Case B concurrently submits semantically different requests R-3 and R-4 under the same scope and key. Repeat each case with reversed network arrival order while retaining the same authority linearization order; also submit a request that is rejected before acceptance.
- Expected result: Case A creates exactly one TaskRef and both callers resolve to it, with one response identifying reused acceptance. Case B creates at most one accepted Task: the request whose key binding linearizes first is associated with that TaskRef and the other receives idempotency_conflict; reversing network arrival order alone does not change the result. A request rejected before acceptance does not reserve the key.

### TASK-V-068 — Claim validity interval must be non-empty

- Requirements: TASK-REQ-141, TASK-REQ-142, TASK-REQ-154
- Conformance scenarios: TASK-CONF-100
- Fixed evaluation context: Claim Authority receives a proposed claim with explicit start and expiry instants; no claim has yet been published.
- Initial state: Attempt has no current claim generation.
- Input: Case A proposes start 12:00:00.000Z and expiry 12:00:00.000Z. Case B proposes start 12:00:00.001Z and expiry 12:00:00.000Z. Case C proposes start 11:59:59.000Z and expiry 12:00:00.000Z.
- Expected result: Cases A and B are rejected and publish no valid claim. Case C may be issued subject to the other claim rules. The validity interval is non-empty only when start is strictly earlier than expiry.

### TASK-V-069 — Renewal must strictly extend the current claim interval

- Requirements: TASK-REQ-141, TASK-REQ-143, TASK-REQ-154, TASK-REQ-155
- Conformance scenarios: TASK-CONF-101
- Fixed evaluation context: Current claim start is 11:59:00.000Z and current expiry is 12:00:00.000Z; renewal is linearized at 11:59:30.000Z.
- Initial state: Current claim generation is valid, unrevoked, and unsuperseded.
- Input: Case A proposes the same expiry. Case B proposes an earlier expiry. Case C proposes a later expiry but changes the start instant. Case D preserves the start and proposes expiry 12:01:00.000Z.
- Expected result: Cases A, B, and C are rejected without changing the current claim or generation. Case D is accepted and atomically publishes the later expiry under the same Claim Authority ordering domain.

### TASK-V-070 — Retry maximum counts total Attempts

- Requirements: TASK-REQ-061, TASK-REQ-114, TASK-REQ-156
- Conformance scenarios: TASK-CONF-102
- Fixed evaluation context: Task retry policy maximum is 3 total Attempts; all retry decisions are evaluated under the same pinned Task class and retry policy.
- Initial state: One Task is admitted and has no Attempt.
- Input: Create the initial Attempt, then report two definitive retryable failures with policy authorization for each retry, then request a fourth Attempt.
- Expected result: Attempt ordinals 1, 2, and 3 may be created. The fourth creation is rejected because the configured maximum includes the initial Attempt; no interpretation as three retries plus one initial Attempt is permitted.

### TASK-V-071 — Retry triggers atomically create one next Attempt

- Requirements: TASK-REQ-058, TASK-REQ-061, TASK-REQ-062, TASK-REQ-063, TASK-REQ-157
- Conformance scenarios: TASK-CONF-020, TASK-CONF-058, TASK-CONF-103
- Fixed evaluation context: One Task authority serializes retry decisions and Attempt creation; current Attempt ordinal is 1 and is definitively retryable, or an accepted reconciliation record establishes safe retry.
- Initial state: No next Attempt exists; current policy and authorization permit one more Attempt.
- Input: Submit two identical retry triggers concurrently and duplicate one trigger after the first authority decision; permute network arrival order while preserving the authority's linearization order.
- Expected result: Exactly one Attempt with ordinal 2 and one AttemptRef is created. All equivalent triggers resolve to that AttemptRef. The duplicate trigger does not create ordinal 3 or consume another retry. If the current Attempt is uncertain without sufficient safe-retry evidence, or policy/authorization no longer permits retry at the linearization point, no next Attempt is created.

### TASK-V-072 — Deadline kind is explicit

- Requirements: TASK-REQ-070, TASK-REQ-158
- Conformance scenarios: TASK-CONF-104
- Fixed evaluation context: The pinned task-class definition supports admission, start, and completion deadline kinds; no implicit default is configured.
- Initial state: A Task submission contains a deadline value but omits its kind, or names an unsupported kind.
- Input: Case A supplies an absolute instant without a kind. Case B supplies a duration without a kind. Case C supplies an unsupported kind. Case D supplies each of admission, start, and completion with a valid pinned definition.
- Expected result: Cases A–C are rejected before admission. Case D is accepted only with the event semantics defined by the pinned task-class version. Absolute versus duration representation does not imply deadline kind.

### TASK-V-073 — Deadline resolution and exact boundary

- Requirements: TASK-REQ-070, TASK-REQ-159
- Conformance scenarios: TASK-CONF-105
- Fixed evaluation context: Resolved deadline instant D is 2026-01-01T12:00:00.000Z. Duration case reference event is authoritatively recorded at 11:59:00.000Z with duration 60,000 ms.
- Initial state: The Task has an accepted, supported deadline kind and a single resolved deadline instant.
- Input: Evaluate the required event at D-1 ms, exactly D, and D+1 ms. For the duration case, also vary message receipt time while keeping the reference event unchanged. Include a case where clock uncertainty spans D.
- Expected result: Admission/start/completion is met only when its required event is strictly before D; equality and later are missed. The duration deadline resolves to D from the authoritative reference event, independent of message receipt time. If evidence cannot establish which side of D the event occurred on, report unknown rather than guessing.

### TASK-V-074 — Start deadline requires authoritative no-start evidence

- Requirements: TASK-REQ-028, TASK-REQ-030, TASK-REQ-071, TASK-REQ-160
- Conformance scenarios: TASK-CONF-026, TASK-CONF-106
- Fixed evaluation context: Start deadline D is 12:00:00.000Z; no Executor start is permitted at or after D.
- Initial state: Task has one or more Attempts in queued, claimed, or preparing states; no authoritative Executor-start evidence has been accepted.
- Input: Case A: every Attempt is authoritatively confirmed never started and cannot subsequently start. Case B: a claimed/preparing Attempt has not reported start, but the Worker may still start it. Case C: an Attempt may have started before D but its evidence is unavailable.
- Expected result: Case A may become expired after all possible starts are prevented. Cases B and C remain unresolved and MUST NOT become expired or timed_out merely because the deadline passed. Missing start evidence alone is not proof of no start.

### TASK-V-075 — Completion deadline is separate from execution outcome

- Requirements: TASK-REQ-071, TASK-REQ-072, TASK-REQ-118, TASK-REQ-121, TASK-REQ-161
- Conformance scenarios: TASK-CONF-027, TASK-CONF-064, TASK-CONF-107
- Fixed evaluation context: Completion deadline D is 12:00:00.000Z. The Task result contract requires authoritative completion-time evidence. Execution timeout evidence is evaluated separately.
- Initial state: Task has an active Attempt and a completion deadline.
- Input: Case A: valid success evidence establishes completion at D-1 ms. Case B: valid success evidence establishes completion at D+1 ms. Case C: completion-time evidence is missing or its uncertainty interval overlaps D. Case D: an enforced execution time limit is confirmed and the Executor is proven stopped. Case E: the deadline passes but no stop evidence exists and the Worker may still be running.
- Expected result: A is succeeded/deadline met; B may be succeeded/deadline missed; C has deadline status unknown until resolved; D may be timed_out only when the result and side-effect evidence contract is also satisfied; E remains running or unknown and MUST NOT be labelled timed_out solely from deadline passage. Deadline status does not imply side-effect rollback.

### TASK-V-076 — Queued cancellation races with assignment

- Requirements: TASK-REQ-065, TASK-REQ-068, TASK-REQ-162
- Conformance scenarios: TASK-CONF-023, TASK-CONF-108
- Fixed evaluation context: Task authority serializes cancellation acceptance, assignment, and first-Attempt creation in one ordering domain.
- Initial state: Task is queued and has no Attempt.
- Input: Case A: cancellation linearizes before assignment/Attempt creation. Case B: assignment/Attempt creation linearizes before cancellation. Repeat both with reversed network arrival order while preserving the authority's linearization order.
- Expected result: In A, Task becomes cancelled and no Attempt may subsequently be created. In B, cancellation follows the normal assigned/Worker path and is not reported complete without authoritative no-start or stop evidence. Reversing network arrival order alone does not change the result.

### TASK-V-077 — Side-effect certainty requires evidence

- Requirements: TASK-REQ-079, TASK-REQ-108, TASK-REQ-119, TASK-REQ-120, TASK-REQ-121
- Conformance scenarios: TASK-CONF-019, TASK-CONF-021, TASK-CONF-058, TASK-CONF-060, TASK-CONF-109
- Fixed evaluation context: The pinned task-class definition and accepted reconciliation evidence are fixed; missing evidence is not treated as negative evidence.
- Initial state: A task class declares one or more possible external side effects; a separate task class explicitly guarantees no external side effects.
- Input: Case A: authoritative executor/effect evidence proves no effect occurred. Case B: Worker disconnects after an effect may have started and no authoritative completion/effect evidence is available. Case C: authoritative evidence proves one external effect occurred. Case D: the pinned task class guarantees no external side effects and the execution conforms. Case E: evidence conflicts or is incomplete.
- Expected result: A is `none_known`; B and E are `may_have_occurred`; C is `occurred`; D is `not_applicable`. Missing reports, empty output, lease expiry, and Worker disconnection never establish `none_known`. Retry safety is evaluated separately under the Task class and current policy.

### TASK-V-078 — Required outputs gate Task success

- Requirements: TASK-REQ-009, TASK-REQ-074, TASK-REQ-076, TASK-REQ-077
- Conformance scenarios: TASK-CONF-030, TASK-CONF-031, TASK-CONF-110
- Fixed evaluation context: The accepted Task pins an immutable task-class definition with an explicit required/optional output contract; Artifact publication acceptance is determined by the Artifact authority.
- Initial state: Executor reports successful computation for an Attempt.
- Input: Case A: every required output is published and accepted. Case B: a required output is absent. Case C: a required output is present but empty and empty is valid under the class contract. Case D: output is withheld from the caller by authorization policy but its publication is accepted. Case E: publication is rejected, unavailable, or its acceptance is unknown. Case F: the task class declares no required outputs.
- Expected result: A may satisfy the output gate. B does not. C is evaluated by the pinned output contract and remains distinct from absence. D may satisfy task completion while the caller receives a withheld representation; authorization does not erase the output's existence. E MUST NOT be reported as Task `succeeded` until the required output contract is satisfied. F may succeed without output. Artifact validity, publication, availability, and access-control semantics remain owned by the Artifact Specification.

### NODE-V-054

- Requirements: NODE-REQ-101
- Conformance scenarios: NODE-CONF-053
- Fixed evaluation context: NodeRef D-1/N-1; lifecycle revision 1 is the current accepted revision; event L-3 follows revision 2.
- Initial state: Node N-1 is Active at lifecycle revision 1.
- Input: Deliver event L-3 (revision 3, predecessor 2, transition Suspended → Retired) before event L-2 (revision 2, predecessor 1, transition Active → Suspended).
- Expected result: L-3 is buffered and does not change Active revision 1. After L-2 is accepted, apply L-2 then L-3 in predecessor order; final state is Retired at revision 3. Arrival order does not select the state.

### NODE-V-055

- Requirements: NODE-REQ-102
- Conformance scenarios: NODE-CONF-054
- Fixed evaluation context: NodeRef D-1/N-1; role identifier is exactly `pacn:worker`.
- Initial state: The role is assigned at revision 7.
- Input: Accept removal revision 8 for this NodeRef/role pair, then deliver delayed assignment revision 7.
- Expected result: The role remains removed at revision 8. The older assignment cannot restore it; revisions for another Node or role do not participate in this ordering domain.

### NODE-V-056

- Requirements: NODE-REQ-102, NODE-REQ-106
- Conformance scenarios: NODE-CONF-055
- Fixed evaluation context: NodeRef D-1/N-1; role identifier `pacn:worker`; event ID E-8 and revision 8 are already accepted.
- Initial state: E-8/revision 8 removes the Worker role.
- Input: Replay E-8/revision 8 with semantic content assigning the Worker role instead.
- Expected result: Surface `state_conflict`; preserve the accepted removal as authoritative. Neither the later arrival nor altered content silently wins.

### NODE-V-057

- Requirements: NODE-REQ-103
- Conformance scenarios: NODE-CONF-056
- Fixed evaluation context: NodeRef D-1/N-1; source S-1; scope `pacn:worker`; lifecycle revision 4.
- Initial state: Sequence 1 reports Online and is accepted.
- Input: Deliver sequence 3 reporting Unavailable before sequence 2 reporting Degraded; both observations are from S-1, the same scope, and lifecycle revision 4.
- Expected result: Buffer sequence 3 and retain Online until sequence 2 arrives. Then apply sequence 2 followed by sequence 3; final scoped status is Unavailable. Receive order does not override sequence order.

### NODE-V-058

- Requirements: NODE-REQ-104
- Conformance scenarios: NODE-CONF-057
- Fixed evaluation context: NodeRef D-1/N-1; scope `pacn:worker`; both observations are current and otherwise valid.
- Initial state: No source precedence is declared.
- Input: Source S-1 reports Online at its sequence 12; source S-2 reports Unavailable at its sequence 3.
- Expected result: Do not compare sequence 12 with sequence 3. Because the sources conflict and no precedence is defined, effective status for the Worker scope is Unknown; retain both source observations.

### NODE-V-059

- Requirements: NODE-REQ-105
- Conformance scenarios: NODE-CONF-058
- Fixed evaluation context: Decision instant 2026-01-01T12:00:10.000Z; maximum observation age is 30,000 ms.
- Initial state: Node N-1 is Active at lifecycle revision 4; source S-1 reports Worker Online at 11:59:59.000Z and binds the observation to lifecycle revision 4.
- Input: Suspend at lifecycle revision 5, then reactivate at revision 6. Evaluate the old Online observation at the decision instant; then provide a new Online observation bound to lifecycle revision 6.
- Expected result: The old observation is within the 30,000 ms age limit but cannot establish current availability because it belongs to lifecycle revision 4. Status remains Unknown until the fresh revision-6 observation is accepted; that observation may establish Online.

### CAP-V-049

- Requirements: CAP-REQ-086
- Conformance scenarios: CAP-CONF-038, CAP-CONF-044
- Fixed evaluation context: Decision reference instant 2026-01-01T12:00:00.000Z; all leaf predicates are well-formed and their supplied evidence has the stated semantic outcome.
- Initial state: Independent leaf evaluations can produce `match`, `no_match`, `indeterminate`, or `not_authorized`.
- Input: Evaluate these cases, also reversing child order for each `and`/`or` case: `and(match,no_match)`; `and(not_authorized,indeterminate)`; `and(match,indeterminate)`; `and(match,match)`; `or(match,not_authorized)`; `or(not_authorized,indeterminate)`; `or(no_match,indeterminate)`; `or(no_match,no_match)`; and `not` applied separately to each of the four leaf outcomes.
- Expected result: The `and` results are respectively `no_match`, `not_authorized`, `indeterminate`, and `match`. The `or` results are respectively `match`, `not_authorized`, `indeterminate`, and `no_match`. `not` maps match ↔ no_match and leaves indeterminate/not_authorized unchanged. Reversing child order does not change the result.

### CAP-V-050

- Requirements: CAP-REQ-083, CAP-REQ-084
- Conformance scenarios: CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-044
- Fixed evaluation context: All times are UTC; observed_at is 2026-01-01T12:00:00.000Z.
- Initial state: The dynamic assertion has max_age_ms = 30000 and no explicit valid_until unless a case states otherwise.
- Input: Case A evaluates at 12:00:30.000Z. Case B evaluates at 12:00:30.001Z. Case C sets valid_until = 12:00:30.000Z and evaluates at 12:00:29.999Z, then exactly at 12:00:30.000Z. Case D supplies observed_at = 12:00:00.001Z and evaluates at 12:00:00.000Z.
- Expected result: Case A is fresh at max-age equality; Case B is indeterminate because age exceeds the limit. Case C is fresh immediately before expiry and indeterminate at expiry equality. Case D is indeterminate because the observation is future-dated. If max_age_ms and valid_until both apply, both conditions must be satisfied.

### CAP-V-051

- Requirements: CAP-REQ-085, CAP-REQ-087, CAP-REQ-088
- Conformance scenarios: CAP-CONF-022, CAP-CONF-039, CAP-CONF-043, CAP-CONF-044
- Fixed evaluation context: The capability definition declares Decimal scale 3 and exact integer Byte quantities; no floating-point conversion or implicit rounding is permitted.
- Initial state: A Decimal assertion is 0.125; a Byte quantity assertion is 1048576 bytes; a Range subject is [10,20) (lower inclusive, upper exclusive).
- Input: Evaluate Decimal equals 0.125 and greater_than 0.125; evaluate Byte quantity greater_than_or_equal 1048576 and greater_than 1048576; evaluate within for points 10 and 20; evaluate overlaps for [20,25] and [19,21].
- Expected result: Decimal equality matches and greater_than is no_match. Byte greater_than_or_equal matches and greater_than is no_match. Point 10 is within the range; point 20 is not. [20,25] does not overlap [10,20); [19,21] does. No coercion, rounding, or endpoint reinterpretation is permitted.

### NODE-V-060

- Requirements: NODE-REQ-045, NODE-REQ-051, NODE-REQ-052
- Conformance scenarios: NODE-CONF-012, NODE-CONF-013
- Fixed evaluation context: NodeRef D-1/N-1; Worker role revision 7 and Storage Endpoint role revision 4 are independently assigned.
- Initial state: Node N-1 is Active and holds both `pacn:worker` and `pacn:storage-endpoint`.
- Input: Remove only the Storage Endpoint role at its next role revision, then query Node identity, Worker role, Storage Endpoint role, and their separately authorized actions.
- Expected result: Node identity and Worker role remain unchanged; Storage Endpoint role is absent. The role removal does not delete or suspend the Node, and one role's permissions are not inherited by the other.

### NODE-V-061

- Requirements: NODE-REQ-026, NODE-REQ-032
- Conformance scenarios: NODE-CONF-014
- Fixed evaluation context: NodeRef D-1/N-1; current lifecycle state is Revoked.
- Initial state: Revoked is terminal for this Node ID.
- Input: Submit a transition Revoked → Active with an otherwise valid event ID, revision, and actor.
- Expected result: Reject the transition as an invalid lifecycle transition/state_conflict. The accepted state remains Revoked; no credential or display-name evidence reactivates the Node ID.

### NODE-V-062

- Requirements: NODE-REQ-027, NODE-REQ-046
- Conformance scenarios: NODE-CONF-027
- Fixed evaluation context: NodeRef D-1/N-1; actor A is authenticated but the Security/administrative policy decision explicitly denies lifecycle and role-administration authority.
- Initial state: Node N-1 is Active and has no Worker role.
- Input: Actor A attempts Active → Suspended and separately attempts to assign `pacn:worker`.
- Expected result: Both operations are denied; lifecycle remains Active and the Worker role remains absent. The denial does not mutate the Node record or create an audit record that claims the operation succeeded.

## 10. Common Error Model semantic vectors

### ERR-V-013

- Requirements: ERR-REQ-002, ERR-REQ-004, ERR-REQ-016, ERR-REQ-017, ERR-REQ-022
- Conformance scenarios: ERR-CONF-009, ERR-CONF-005, ERR-CONF-006, ERR-CONF-007, ERR-CONF-008, ERR-CONF-001, ERR-CONF-002, ERR-CONF-003, ERR-CONF-004, ERR-CONF-012
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; phase precedence is evaluated from the defined operation phase order.
- Initial state: An operation returns a core error, a successful result with diagnostics, or an implementation-specific extension detail.
- Input: Test exactly-one-primary-category, success diagnostics, unknown local detail codes, forwarding by another implementation, and localized human-readable messages.
- Expected result: An error has exactly one primary core category; successful results have no error category. Implementation-specific failures map to closest core category and local detail supplements, never replaces, it. Message text is never a machine identifier. Authorized callers can distinguish category and phase without parsing prose. Unknown extension detail codes do not erase the core category.

### ERR-V-014

- Requirements: ERR-REQ-010, ERR-REQ-012, ERR-REQ-013, ERR-REQ-014, ERR-REQ-015
- Conformance scenarios: ERR-CONF-003, ERR-CONF-004, ERR-CONF-005, ERR-CONF-006, ERR-CONF-007, ERR-CONF-010
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; use the ordered validation phases in Common Error Model §6; all cases are evaluated independently.
- Initial state: Each request has multiple independently detected causes, and each cause is assigned to the stated validation phase.
- Input:
  - Case A: unauthenticated at authentication; node_not_found at identity_resolution_enrollment.
  - Case B: role_not_assigned at node_eligibility; capability_unsatisfied at capability_evaluation.
  - Case C: resource_unavailable at resource_admission; executor_unavailable at executor_preparation.
  - Case D: claim_conflict at claim_validation; execution_failed at execution.
  - Case E: A required Capability predicate returns match; Case F: it returns no_match but is only an optional preference; Case G: it returns no_match for a mandatory candidate requirement; Case H: it returns not_authorized.
- Expected result: Cases A–D select respectively unauthenticated, role_not_assigned, resource_unavailable, and claim_conflict; later-phase causes cannot override them. Case E is not an error. Case F is not an error. Case G maps to capability_unsatisfied because it blocks a required candidate. Case H maps to the applicable Security-owned authorization_denied or policy_denied decision without mutating stored Capability evidence.

### ERR-V-015

- Requirements: ERR-REQ-019, ERR-REQ-020
- Conformance scenarios: ERR-CONF-009
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; phase precedence is evaluated from the defined operation phase order.
- Initial state: An operation reports outcome_unknown and includes secondary diagnostic causes.
- Input: A caller requests automatic retry; an unauthorized principal requests detailed message/secondary causes; an authorized principal requests diagnostic detail.
- Expected result: outcome_unknown alone never authorizes automatic retry. Messages and secondary causes are redacted by authorization/privacy policy without changing semantic primary category.

### ERR-V-016 — Same-phase primary-cause tie-break

- Requirements: ERR-REQ-011
- Conformance scenarios: ERR-CONF-011
- Fixed evaluation context: Both causes occur in the `authorization_policy` phase; no earlier phase blocks the operation.
- Initial state: An authenticated principal submits an operation for which two distinct authorization-policy causes are independently detected.
- Input: The operation produces both `policy_denied` and `authorization_denied` in the same earliest blocking phase. The evaluator receives the same two causes in both possible arrival orders.
- Expected result: `authorization_denied` is the primary category because it is lexicographically smaller than `policy_denied`. If both are exposed, `policy_denied` is a secondary cause in sorted order. Both input arrival orders produce the same primary and secondary ordering; no cause from a later phase is considered.

### ERR-V-017 — Source-specific unsupported-version mapping

- Requirements: ERR-REQ-015, CAP-REQ-094
- Conformance scenarios: ERR-CONF-002, CAP-CONF-051
- Fixed evaluation context: Three independent requests are evaluated against the same declared contract/profile set; no implementation-local fallback is permitted.
- Initial state: The implementation supports the PACN core protocol versions declared by the test except for the deliberately unsupported mandatory PACN Specification version in case A. The Capability evaluator does not support the required capability definition version in case B.
- Input:
  - Case A: A request requires a mandatory PACN Specification version the implementation does not support.
  - Case B: A well-formed Capability requirement pins a definition version the evaluator does not support.
  - Case C: A Capability requirement contains a malformed predicate/operator or operand.
- Expected result: Case A maps to `unsupported_contract`. Cases B and C map to `invalid_requirement`. The evaluator MUST NOT map case B to `unsupported_contract` or `indeterminate`; the three cases remain distinguishable by their source condition and prescribed category.

## 11. Vector governance

- Vector IDs are stable within this document. Changed expected outcomes require a reviewed vector revision.
- Every vector MUST cite the normative requirement(s) it verifies.
- Implementations MUST report pass/fail per vector and the exact specification versions used.
- A vector package MUST NOT require shared implementation code or a particular runtime.
- These vectors are semantic fixtures, not a wire-format mandate.
- Passing this initial vector set is not full PACN conformance; it covers only the listed semantics.

## 11. Cross-specification adversarial vectors

These vectors combine independently authoritative Node, Capability, Task, and Common Error semantics. They test composition only; they do not define Security, Scheduling, Execution, or Communication behavior beyond the referenced core contracts.

### XSP-V-001 — Node revocation, stale role events, and Task retry

- Requirements: NODE-REQ-028, NODE-REQ-029, NODE-REQ-101, NODE-REQ-102, NODE-REQ-105, NODE-REQ-106; CAP-REQ-043; TASK-REQ-052, TASK-REQ-102, TASK-REQ-104, TASK-REQ-106, TASK-REQ-128
- Conformance scenarios: NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-058; TASK-CONF-018, TASK-CONF-044, TASK-CONF-045, TASK-CONF-046
- Fixed evaluation context: 2026-01-01T12:00:00.000Z. Each revision and claim generation is scoped exactly as defined by its owning specification.
- Initial state: Worker NodeRef is Revoked at lifecycle revision 12; its Worker role has been removed at role revision 8; a Task Attempt may still be executing under claim generation 4; a fresh supported Capability assertion remains stored for that Node.
- Input: Deliver delayed lifecycle revision 11 (an earlier Active state) and role-assignment revision 7; request a Task retry; then deliver a result from expired claim generation 4.
- Expected result: Delayed Node events cannot restore Active lifecycle or the removed Worker role. The Capability assertion remains evidence only and cannot restore role, trust, or authorization. The retry is denied after current Node eligibility is re-evaluated. The existing Attempt is not presumed stopped; the old-claim result cannot directly commit authoritative Task state and may only be retained for reconciliation.

### XSP-V-002 — Capability match invalidated before execution start

- Requirements: CAP-REQ-026, CAP-REQ-075, CAP-REQ-076, CAP-REQ-083, CAP-REQ-084; TASK-REQ-047, TASK-REQ-052, TASK-REQ-108; ERR-REQ-008
- Conformance scenarios: CAP-CONF-055; TASK-CONF-013, TASK-CONF-018, TASK-CONF-040, TASK-CONF-052
- Fixed evaluation context: Initial decision at 2026-01-01T12:00:00.000Z; pre-launch revalidation at 2026-01-01T12:00:02.000Z.
- Initial state: A Worker has a valid claim and a fresh runtime observation of 8 GiB available memory. The Task requires at least 6 GiB, so initial capability matching returns match.
- Input: Before executor launch, the Worker revalidates the volatile resource and observes only 4 GiB available; the executor confirms that it has not started.
- Expected result: The initial match is not treated as a reservation or guarantee. Execution is not started; the Attempt is rejected before start and the operation reports resource_unavailable. No running state or side effect is inferred.

### XSP-V-003 — Independent event domains delivered in interleaved order

- Requirements: NODE-REQ-101, NODE-REQ-102, NODE-REQ-103, NODE-REQ-104, NODE-REQ-105, NODE-REQ-106; CAP-REQ-040, CAP-REQ-042, CAP-REQ-073; TASK-REQ-103, TASK-REQ-112, TASK-REQ-125, TASK-REQ-129
- Conformance scenarios: NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-056, NODE-CONF-057, NODE-CONF-058; CAP-CONF-050, CAP-CONF-051; TASK-CONF-051, TASK-CONF-068, TASK-CONF-070
- Fixed evaluation context: 2026-01-01T12:00:00.000Z. All sequence and revision values are scoped to their owning stream.
- Initial state: A single Node has independent lifecycle, role, and status streams; its Capability assertions have their own revision scope; a Task and one Attempt have separate authoritative event sequences.
- Input: Deliver later and earlier events interleaved across all streams. Include missing predecessors for streams whose owning contract requires buffering, and delayed older revisions for streams that require stale-update protection. Permute transport arrival order while preserving each stream's event identities and sequence values.
- Expected result: Each stream applies only its own ordering rules. No sequence or revision from one domain is compared with another. Stale events cannot roll back accepted state; gaps remain unresolved where the owning contract requires buffering. Implementations converge on the same state once all required predecessors are supplied, independent of cross-stream arrival order.

### XSP-V-004 — Authentication failure masks downstream Node and Capability facts

- Requirements: ERR-REQ-005, ERR-REQ-009, ERR-REQ-010, ERR-REQ-011, ERR-REQ-012, ERR-REQ-020
- Conformance scenarios: ERR-CONF-002, ERR-CONF-003, ERR-CONF-004, ERR-CONF-005, ERR-CONF-006, ERR-CONF-007
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; validation phase order is the Common Error Model order.
- Initial state: A referenced Node is suspended, lacks the Worker role, and has stale Capability evidence.
- Input: An unauthenticated principal submits a Task requiring that Node and requests detailed diagnostics.
- Expected result: The primary category is unauthenticated at the authentication phase. The response does not disclose Node existence, lifecycle, role assignment, or protected Capability values. Downstream conditions cannot replace the earlier primary cause; any permitted secondary detail is subject to redaction.

### XSP-V-005 — Node revocation races with cancellation and uncertain execution

- Requirements: NODE-REQ-028, NODE-REQ-029; CAP-REQ-043; TASK-REQ-051, TASK-REQ-052, TASK-REQ-106, TASK-REQ-111, TASK-REQ-127; ERR-REQ-019
- Conformance scenarios: NODE-CONF-008, NODE-CONF-019; TASK-CONF-018, TASK-CONF-024, TASK-CONF-028, TASK-CONF-033, TASK-CONF-049, TASK-CONF-064, TASK-CONF-065
- Fixed evaluation context: 2026-01-01T12:00:00.000Z; Node lifecycle events and Attempt events use their separate authoritative ordering domains.
- Initial state: A Worker Node is revoked while one Attempt may be executing and a side effect may already have occurred. The Worker becomes unreachable and its claim expires.
- Input: The submitter requests cancellation and then requests retry before the Attempt can be reconciled.
- Expected result: Revocation blocks new assignment/launch but does not prove the existing executor stopped. Cancellation request and lease expiry do not establish a cancelled outcome. The Attempt and Task remain uncertain/unknown pending reconciliation; retry is blocked while side effects remain unresolved. outcome_unknown does not itself authorize automatic retry.
