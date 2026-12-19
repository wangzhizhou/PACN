# PACN Node Specification

- Specification ID: PACN-NODE
- Version: 0.1.13
- Status: **Accepted — PACN MVP v1 baseline**
- Document class: Accepted normative specification
- Date: 2026-12-16
- Depends on: Design Foundation v1.0
- Related specifications: Capability Specification v0.1.8 Accepted; Task Specification v0.1.22 Accepted

> This specification is accepted as part of the PACN MVP v1 design baseline. Its normative requirements are binding within their defined scope; the MVP Protocol Profile supplies the selected interoperable bindings. Acceptance does not authorize PACN runtime implementation.

## 1. Purpose and scope

This specification defines the meaning, identity, registration, administrative lifecycle, operational status, roles, trust boundaries, and compatibility behavior of a PACN Node.

A Node is a logical participant in a PACN administrative domain. It is not synonymous with a physical computer, virtual machine, process, network address, inventory record, or Worker process.

The specification is intended to allow independently developed implementations to identify and manage Nodes consistently, even when those implementations use different programming languages, operating systems, databases, transports, and deployment topologies.

### 1.1 In scope

- Logical Node identity and identity provenance.
- Registration, enrollment, activation, suspension, revocation, retirement, and recovery.
- Separation of administrative lifecycle from observed operational status.
- Node roles and role assignment.
- Discovery, authentication, trust, and authorization boundaries.
- Node metadata boundaries and references to Capability and Task contracts.
- Version compatibility and externally observable errors.
- Initial conformance requirements and test scenarios.

### 1.2 Out of scope

- Detailed capability identifiers, values, freshness, and resource measurements; these belong to the Capability Specification.
- Task submission, claiming, execution, cancellation, and recovery; these belong to the Task Specification.
- Scheduling algorithms, wire protocols, transport selection, cryptographic algorithms, storage schemas, and deployment-specific service topology.
- A requirement that every Node run a standard Worker process.
- A requirement that every Node be continuously online or directly reachable.
- A particular inventory provider or device catalogue.

## 2. Normative language

The terms **MUST**, **MUST NOT**, **REQUIRED**, **SHOULD**, **SHOULD NOT**, and **MAY** are to be interpreted as normative requirement levels.

Each normative requirement has a stable identifier. Implementations claiming conformance MUST identify the specification version and applicable requirements they implement.

## 3. Terminology

| Term | Definition |
|---|---|
| Administrative domain | A PACN deployment boundary within which Node identity, policy, and lifecycle are administered. |
| Administrative Domain ID | A stable, opaque, non-reusable identifier for one administrative domain; globally unique among PACN administrative domains. |
| Node Reference (NodeRef) | The pair of Administrative Domain ID and Node ID that identifies one Node without relying on implicit domain context. |
| Node | A logical participant registered or recognized in an administrative domain. |
| Node ID | An opaque, stable identifier for a logical Node within its identity scope. |
| Node agent | An implementation component that represents or manages a Node. It may be a process, service, embedded component, or remote adapter. |
| Service / process | A component running within or on behalf of a Node; it is not automatically a separate Node identity. |
| Host / asset | A physical or virtual computing resource that may host one or more Nodes. |
| Enrollment | The controlled process by which a candidate Node establishes an identity relationship with an administrative domain. |
| Registration | Recording a Node identity and its administrative metadata in the domain. Registration alone does not authorize execution. |
| Trust | An administrative assessment that an identity and its credentials are acceptable for specified interactions. |
| Authorization | A policy decision permitting a specific principal to perform a specific action on a specific resource. |
| Role | An assigned responsibility or participation category for a Node. |
| Administrative lifecycle | The control-plane-managed state describing whether a Node is pending, active, suspended, revoked, or retired. |
| Operational status | A time-sensitive observation of whether a Node is reachable or functioning for a particular purpose. |
| Inventory fact | User- or administrator-maintained information about an asset; not proof of current runtime state. |

## 4. Node conceptual model

### 4.1 Logical identity

**NODE-REQ-001** A Node MUST have a stable Node ID within its administrative identity scope.

**NODE-REQ-002** A Node ID MUST be opaque. Consumers MUST NOT infer hardware model, owner, network address, operating system, role, or permissions from the identifier.

**NODE-REQ-003** A Node ID MUST NOT be reused for a different logical Node after retirement or revocation.

**NODE-REQ-004** Implementations MUST distinguish a logical Node identity from the physical asset, process instance, network endpoint, and credentials used by that Node.

**NODE-REQ-005** A restart, network-address change, operating-system update, or credential rotation MUST NOT by itself create a new logical Node identity.

**NODE-REQ-006** If an implementation cannot establish whether a reappearing participant is the previously registered Node or a different participant, it MUST treat identity continuity as unverified and MUST NOT silently merge the identities.

### 4.2 Identity scope and uniqueness

Node IDs are scoped to an administrative domain. Cross-domain federation is explicitly outside the initial Node Specification; a future federation specification may define how domain-scoped identities are referenced and trusted.

**NODE-REQ-007** Within one administrative domain, two distinct active or retained Node records MUST NOT share the same Node ID.

**NODE-REQ-008** Implementations that support federation MUST preserve the originating identity scope when exchanging Node references; they MUST NOT assume that a bare Node ID is globally unique.

**NODE-REQ-009** Implementations MUST NOT require a particular identifier algorithm, textual encoding, or identifier authority as a condition of conformance, provided the identity requirements above are met.

**NODE-REQ-076** A Node identity MUST represent one independently administered PACN participation and policy boundary, not necessarily one host or one process.

**NODE-REQ-077** Multiple services or processes that share the same Node identity and administrative policy boundary MUST NOT be treated as separate Nodes solely because they are separate processes.

**NODE-REQ-078** Separate logical Nodes MAY be hosted on the same asset when they have independently managed identity and authorization boundaries.

**NODE-REQ-079** A service or process requiring an independently authenticated principal without an independent Node lifecycle MUST be modeled by the Security Specification, not by inventing an additional Node identity.

**NODE-REQ-083** Node identity MUST be distinct from Agent/client identity and service-principal identity. A client principal MUST NOT be treated as a Node solely because it submits tasks to the domain.

**NODE-REQ-084** Credentials or authentication evidence issued for a client principal or service principal MUST NOT be accepted as proof of a Node identity unless an explicit, separately authorized identity binding is established.

**NODE-REQ-085** An administrative domain MUST retain a minimal, non-sensitive tombstone for each retired or revoked Node ID sufficient to prevent its reuse. The tombstone MUST NOT require retention of personal inventory or detailed operational metadata.

**NODE-REQ-086** Any role extension MUST use a namespaced identifier outside the reserved `pacn:` namespace and MUST be defined by a profile or extension specification that controls or is explicitly delegated the namespace. An implementation MUST NOT infer authority from an unknown or undefined role identifier.





### 4.3 Identity provenance

**NODE-REQ-010** A conforming implementation MUST be able to distinguish an identity that was enrolled through an authorized process from an identity merely observed through discovery or inventory import.

**NODE-REQ-011** An implementation MUST retain sufficient provenance to explain how a Node identity was created or admitted, at least at the level of enrollment method or administrative action category and time.

**NODE-REQ-012** Imported inventory identifiers MUST NOT automatically be treated as authenticated Node IDs.

### 4.4 Domain-scoped Node reference

A Node ID is unique only within its administrative domain. When a Node is referenced outside an unambiguous domain-local context, implementations MUST use a Node Reference (NodeRef), whose semantic components are:

```text
NodeRef = {
  administrative_domain_id,
  node_id
}
```

The Administrative Domain ID identifies the domain that issued or recognizes the Node ID. Both components are opaque identifiers; this specification does not mandate their textual encoding, storage representation, or transport representation. The Administrative Domain ID MUST be stable and non-reusable and MUST be globally unique among PACN administrative domains. A Node ID MUST be unique within its Administrative Domain ID.

A NodeRef is compared as the exact pair of Administrative Domain ID and Node ID. Two references with the same Node ID but different Administrative Domain IDs identify different Nodes. A bare Node ID MAY be used only inside a context in which the administrative domain is already unambiguous; it MUST NOT be persisted, forwarded, or exchanged as a portable cross-component reference without its Administrative Domain ID.

A NodeRef identifies a Node, not a principal, process, executor, device, or authorization grant. Subresources such as a GPU, storage volume, service, or interaction scope remain scopes within the referenced Node unless a separately accepted extension defines another subject identity model.

**NODE-REQ-096** Every administrative domain MUST have a stable, opaque, non-reusable Administrative Domain ID that is unique within the PACN interoperability namespace; no particular identifier format is required.

**NODE-REQ-097** A portable NodeRef MUST contain both the Administrative Domain ID and the Node ID; the pair MUST identify one Node unambiguously.

**NODE-REQ-098** Implementations MUST compare NodeRefs using both components; the same bare Node ID under different Administrative Domain IDs MUST be treated as different identities.

**NODE-REQ-099** A bare Node ID MUST NOT be persisted, forwarded, or exchanged as a portable reference outside a domain-unambiguous local context.

## 5. Node record boundaries

A Node record is a logical collection of identity and administrative information. This specification does not mandate a serialized record format.

A conforming implementation SHOULD represent, directly or by reference, the following conceptual information:

| Concept | Meaning | Authority |
|---|---|---|
| Node ID | Stable logical identity | Administrative domain |
| Identity scope | Domain that issued or recognizes the identity | Administrative domain |
| Display label | Human-readable label | Administrator or Node policy |
| Enrollment provenance | How the identity was admitted | Enrollment process |
| Administrative lifecycle | Pending, active, suspended, revoked, retired | Control plane / administrator |
| Assigned roles | Responsibilities permitted for this Node | Policy authority |
| Trust assessment | Whether credentials and identity are trusted for defined interactions | Security policy |
| Protocol compatibility | Supported Node contract versions | Node implementation |
| Created / updated times | Administrative record timestamps | Recording authority |
| Last observed time | Most recent authenticated operational observation | Observation source |

**NODE-REQ-013** Implementations MUST distinguish authoritative administrative fields from self-reported or externally imported metadata.

**NODE-REQ-014** A Node record MUST NOT treat a network address, hostname, MAC address, hardware serial number, or device fingerprint as the Node's stable identity.

**NODE-REQ-015** A Node record MUST NOT require disclosure of personal inventory data that is irrelevant to Node identity, lifecycle, role, or authorization.

**NODE-REQ-016** A conforming implementation MUST support a Node being represented without exposing private network topology or sensitive hardware identifiers to ordinary clients.

## 6. Discovery, enrollment, registration, trust, and authorization

These are separate operations and MUST NOT be conflated.

1. **Discovery** observes a potential participant or learns that a candidate exists.
2. **Enrollment** establishes an identity relationship through an approved admission procedure.
3. **Registration** records the admitted identity and its administrative metadata.
4. **Trust assessment** evaluates whether the identity and its credentials are acceptable.
5. **Authorization** decides whether a particular action is permitted.

**NODE-REQ-017** Discovery MUST NOT create execution authority.

**NODE-REQ-018** Inventory presence MUST NOT create execution authority.

**NODE-REQ-019** Network reachability or membership in a private network MUST NOT, by itself, establish trust or authorize task execution.

**NODE-REQ-020** Registration MUST NOT, by itself, grant permission to execute tasks, access artifacts, administer other Nodes, or modify policy.

**NODE-REQ-021** Authorization MUST be evaluated for the requested action and relevant resource or scope; a generic “trusted Node” flag MUST NOT be treated as unrestricted authority.

**NODE-REQ-022** Implementations MUST provide a way for an administrator or policy authority to reject or suspend an enrollment attempt.

**NODE-REQ-023** Enrollment and credential proof MUST be bound to the Node identity being admitted; credentials for one Node MUST NOT silently authenticate another Node.

**NODE-REQ-024** An implementation MUST be able to invalidate or withdraw a Node's credentials or trust relationship without relying on the Node being online.

**NODE-REQ-025** A Node whose identity is revoked MUST NOT regain active status merely by reconnecting with previously issued credentials.

The exact authentication mechanism, credential format, enrollment UX, and cryptographic protocol are defined by later security and communication specifications or by a deployment profile.

## 7. Administrative lifecycle

Administrative lifecycle describes the domain's decision about the Node. It is independent of whether the Node is currently reachable.

### 7.1 States

| State | Meaning | May receive new work? |
|---|---|---|
| Pending | Identity or enrollment is recorded but admission is incomplete | No |
| Active | Admitted and administratively enabled | Only if role, trust, capability, availability, and task policy also permit |
| Suspended | Temporarily disabled by an authorized policy or administrator | No |
| Revoked | Identity or trust relationship has been withdrawn; re-enrollment is required | No |
| Retired | Node has been administratively removed from service; identity is retained to prevent reuse | No |

### 7.2 State transitions

Permitted transitions:

- Pending → Active
- Pending → Suspended
- Pending → Revoked
- Active → Suspended
- Active → Revoked
- Active → Retired
- Suspended → Active
- Suspended → Revoked
- Suspended → Retired

Revoked and Retired are terminal for that Node ID. A replacement participant MUST enroll as a new logical Node with a new Node ID.

**NODE-REQ-026** Implementations MUST enforce the permitted administrative lifecycle transitions.

**NODE-REQ-027** Every administrative lifecycle transition MUST be attributable to an authorized actor or documented automated policy.

**NODE-REQ-028** A transition to Suspended, Revoked, or Retired MUST prevent new task assignments to that Node.

**NODE-REQ-029** A transition to Suspended, Revoked, or Retired MUST NOT be represented as proof that already-running processes have stopped.

**NODE-REQ-030** Implementations MUST preserve sufficient transition history to explain the current lifecycle state and its cause.

**NODE-REQ-031** Reactivation from Suspended MUST require an authorized action and MUST NOT bypass any required credential or trust revalidation.

**NODE-REQ-032** Revoked or Retired Node IDs MUST NOT be reactivated.

### 7.3 Recovery and replacement

A Node may restart, lose connectivity, reinstall its agent, rotate credentials, or move to a different network endpoint.

**NODE-REQ-033** A Node that returns after a temporary outage MAY resume its existing identity only when identity continuity can be established and its administrative lifecycle remains eligible.

**NODE-REQ-034** A Node reinstall or agent replacement MUST use an explicit recovery or re-enrollment procedure when the previous identity credentials are unavailable.

**NODE-REQ-035** Implementations MUST NOT infer that a Node is safe to reactivate solely because it presents a previously known display name, hostname, or network address.

### 7.4 Lifecycle event ordering

Each authoritative administrative lifecycle transition MUST be represented by a domain-authorized event with a stable event ID and a monotonically increasing revision scoped to the NodeRef. A transition MUST identify the revision it follows. An event whose predecessor revision is missing MUST be buffered and MUST NOT change the current lifecycle state until the gap is resolved. An event older than the current accepted revision MUST NOT roll back state. Reuse of an event ID or revision with different semantic content MUST be surfaced as `state_conflict`.

## 8. Operational status and availability

Operational status describes observations, not administrative permission. It is time-sensitive and MUST be scoped to the interaction or function being observed. A Node may be reachable for status reporting but unavailable for execution, or available for storage while not eligible as a Worker. A single domain-wide status MAY be exposed as a derived summary, but MUST NOT erase the underlying scope of observations. A policy decision that denies an action, or the absence of a required role or authorization, MUST NOT by itself be represented as an operational status of Unavailable; operational status and policy eligibility are separate facts.

Suggested observation values:

| Status | Meaning |
|---|---|
| Unknown | No sufficiently fresh observation is available |
| Online | A recent valid observation indicates the Node is responsive for the reported interaction |
| Degraded | The Node responds but reports or exhibits a limitation |
| Unavailable | A sufficiently current observation indicates that the Node cannot currently serve the relevant interaction |
| Maintenance | The Node reports an intentional maintenance condition for the relevant interaction or function |

**NODE-REQ-036** Implementations MUST represent operational status separately from administrative lifecycle.

**NODE-REQ-037** Absence of a recent heartbeat MUST NOT be interpreted as proof that the Node or its running processes have stopped.

**NODE-REQ-038** Operational observations MUST include or be associated with an observation time and source.

**NODE-REQ-039** Implementations MUST be able to represent status as Unknown when evidence is absent, stale, contradictory, or insufficient.

**NODE-REQ-040** Implementations MUST NOT treat Online as equivalent to trusted, authorized, capable, or eligible to execute a task.

**NODE-REQ-041** When evaluating availability for a requested interaction or role, an implementation MUST use an observation whose scope covers that interaction or role. An observation for an unrelated or narrower scope MUST NOT be treated as sufficient evidence of availability for the request.

**NODE-REQ-042** Heartbeat expiry and freshness thresholds MUST be configurable by implementation or deployment profile; no universal timing value is mandated by this specification.

**NODE-REQ-043** A status change MUST NOT silently alter the Node's administrative lifecycle or assigned roles.

**NODE-REQ-044** An implementation MUST expose enough information to distinguish an explicit administrative disablement from a transient communication failure.

**NODE-REQ-080** An operational status observation MUST identify, directly or by reference, the Node and the interaction, role, or service scope to which it applies.

**NODE-REQ-081** An implementation MUST NOT infer that a Node is globally Online merely because one of its functions is responsive.

**NODE-REQ-082** A derived aggregate status MUST be identified as derived and MUST NOT replace the underlying scoped observations.




### 8.1 Operational observation ordering

An operational status observation MUST identify its source, NodeRef, scope, observation time, lifecycle revision, and a monotonically increasing sequence within that source and scope. Sequence order, not receive order or wall-clock arrival time, determines which observation supersedes another from the same source and scope. Missing sequence predecessors MUST be buffered; an older observation MUST NOT overwrite a newer accepted observation.

Sequence values from different sources MUST NOT be compared. If sources disagree and no explicit profile defines an authoritative source precedence, the effective status for that scope MUST be Unknown. A status observation tied to an earlier lifecycle revision MUST NOT establish current availability after the Node lifecycle changes; a fresh observation associated with the current lifecycle revision is required.

## 9. Node roles

A role describes a Node's assigned responsibility. A role is not a hardware class, operating system, capability declaration, or security credential.

### 9.1 Core role identifiers

PACN core roles use stable, machine-readable, namespaced identifiers. The identifier is the normative value exchanged and stored by implementations; the display name is for human-readable presentation and MAY be localized.

| Role identifier | Display name | Responsibility |
|---|---|---|
| `pacn:control-plane` | Control Plane | Hosts or participates in coordination functions such as registry, policy administration, or scheduling |
| `pacn:worker` | Worker | Can be considered for approved task execution, subject to capability and execution policy |
| `pacn:storage-endpoint` | Storage Endpoint | Exposes explicitly authorized artifact or data storage operations |
| `pacn:gateway` | Gateway | Provides an authorized ingress/egress boundary between PACN and another network, administrative environment, or protocol domain |
| `pacn:relay` | Relay | Forwards or relays PACN communications between participants without necessarily acting as an ingress/egress policy boundary |
 
Gateway and Relay are distinct roles and MUST NOT be treated as synonyms. A Node MAY hold both roles only when each responsibility is separately assigned and authorized.

There is no core Client role. A submitting Agent or API client is a principal, not necessarily a Node; it is modeled separately from Node identity.


Core and extension role identifiers MUST use the following shared PACN identifier syntax:

```text
identifier  = namespace ":" local-name
namespace   = "pacn" / reverse-domain
reverse-domain = label "." label *("." label)
local-name  = segment *("." segment)
segment     = lowercase-letter / (lowercase-letter *(lowercase-letter / digit / "-" / "_") (lowercase-letter / digit))
label       = alnum / (alnum *(alnum / "-") alnum)
alnum       = lowercase-letter / digit
```

Identifiers MUST contain only lowercase ASCII characters, digits, dots, hyphens, underscores, and the single namespace separator colon; MUST NOT contain whitespace; and MUST NOT exceed 255 ASCII bytes. The `pacn` namespace is reserved for the five core roles in this specification. Extension namespaces MUST use a reverse-domain name controlled by the defining authority or explicitly delegated by that authority. Reverse-domain labels MUST begin and end with a lowercase letter or digit. Each local-name segment MUST begin with a lowercase letter and end with a lowercase letter or digit; hyphens and underscores MAY appear only internally. Implementations MUST compare identifiers exactly and MUST NOT lowercase, normalize, alias, or infer equivalence at runtime. Display labels are not identifiers.

The identifier strings above are stable protocol identifiers. Implementations MUST compare and exchange these identifiers as exact, case-sensitive values and MUST NOT derive them from localized display names. A future specification may define an explicit, versioned identifier migration, but implementations MUST NOT silently rename or reinterpret an existing core identifier.

The `pacn:` namespace is reserved for the five core role identifiers defined in this specification. Extensions MUST NOT define additional identifiers in the `pacn:` namespace. Roles may be extended by future specifications or deployment profiles. An extension identifier MUST use a namespace controlled by, or explicitly delegated to, the authority defining that extension; the defining profile or extension specification MUST define the identifier and its semantics. The vocabulary above does not require every implementation to support every role. A client that submits or observes tasks is not automatically a Node and MUST be modeled as a client principal. A deployment MAY represent a client host as a Node only when it independently participates in the Node lifecycle and has an assigned Node role.

**NODE-REQ-045** A Node MAY have more than one role when each role is explicitly assigned and authorized.

**NODE-REQ-046** Role assignment MUST be controlled by an administrative authority or policy; a Node MUST NOT grant itself additional roles solely by self-declaration.

**NODE-REQ-047** A role MUST NOT imply capabilities that have not been independently established.

**NODE-REQ-048** A Worker role MUST NOT, by itself, authorize arbitrary task execution. Task class, executor, resource limits, and principal authorization remain separate policy decisions.

**NODE-REQ-049** A Storage Endpoint role MUST NOT imply permission to execute tasks.

**NODE-REQ-050** If a deployment defines a Client role as an extension, that role MUST NOT imply permission to administer Nodes or change domain policy.

**NODE-REQ-051** Implementations MUST be able to remove or suspend an individual role without necessarily deleting the Node identity.

**NODE-REQ-052** Role names and meanings MUST be distinguishable from capability identifiers. Roles express responsibility; capabilities express what the Node can provide.

**NODE-REQ-087** Implementations MUST use the exact stable identifiers defined in Section 9.1 for the five core roles. Display names MUST NOT be used as protocol identifiers, and Gateway and Relay MUST remain distinct role values.

### 9.2 Role assignment ordering

Role assignment and removal are authoritative policy events, not operational status observations. Each role assignment record MUST carry a stable event ID and a monotonically increasing revision scoped to the pair (NodeRef, role identifier). A newer accepted revision supersedes an older revision for that same pair. A delayed older assignment MUST NOT restore a role after a newer removal. Reuse of an event ID or revision with different semantic content MUST be surfaced as `state_conflict`. Authority to assign or remove a role remains governed by the Security and administrative policy contracts.

## 10. Node and physical asset relationship

A physical asset may host multiple logical Nodes or expose multiple roles. A logical Node may also be implemented by a distributed or virtualized component, provided its identity and authority boundaries remain explicit. A Node may contain multiple services and processes; those components share the Node identity unless a separate Node is deliberately enrolled with an independent lifecycle and policy boundary. Component-level principals and credentials are a separate Security Specification concern.

**NODE-REQ-053** Implementations MUST NOT assume a one-to-one relationship between a physical device and a logical Node.

**NODE-REQ-054** Implementations MUST NOT require a physical asset identifier to be disclosed as part of the portable Node identity contract.

**NODE-REQ-055** If multiple logical Nodes share one host, implementations SHOULD support policy boundaries that prevent one Node's authority from being silently inherited by another. A host-level compromise may affect multiple co-resident Nodes; deployments MUST NOT treat process separation alone as proof of independent security isolation.

**NODE-REQ-056** Inventory records MAY be associated with Node records through an optional adapter or administrative mapping, but inventory records MUST NOT be treated as authenticated runtime identity.

**NODE-REQ-057** PACN core operation MUST remain possible without an external inventory provider.

## 11. Node compatibility and versioning

Node compatibility is about contract behavior, not implementation language or platform.

**NODE-REQ-058** A Node implementation MUST declare the Node Specification version or compatible version range it supports during enrollment or protocol negotiation.

**NODE-REQ-059** Implementations MUST NOT assume that matching software version strings imply protocol compatibility.

**NODE-REQ-060** If a required Node contract version cannot be negotiated, the interaction MUST fail explicitly with a compatibility error; it MUST NOT silently downgrade to an incompatible behavior.

**NODE-REQ-061** Additive optional metadata MAY be ignored by implementations that do not understand it, provided doing so does not change required semantics or weaken security.

**NODE-REQ-062** Unknown mandatory fields, unsupported required semantics, and incompatible major versions MUST be handled explicitly rather than silently misinterpreted.

**NODE-REQ-063** A conforming implementation MUST distinguish unsupported protocol behavior from an unavailable Node or a denied authorization request.

No programming language, schema format, serialization, API style, transport, database, or operating system is mandated.

## 12. Errors and failure semantics

Implementations SHOULD expose structured errors with a stable machine-readable category and a human-readable explanation. The exact envelope is defined by a later communication specification.

At minimum, implementations MUST be able to distinguish:

- Invalid or malformed Node identity.
- Unknown Node ID.
- Duplicate identity or identity collision.
- Enrollment required or enrollment rejected.
- Authentication failure.
- Trust not established or trust withdrawn.
- Authorization denied.
- Invalid lifecycle transition.
- Node suspended, revoked, or retired.
- Operational status unknown or stale.
- Protocol version incompatible.
- Required role not assigned.

**NODE-REQ-064** An error MUST NOT reveal credentials, private keys, sensitive inventory data, or unnecessary private topology.

**NODE-REQ-065** Authentication failure MUST NOT be reported as successful enrollment or authorization.

**NODE-REQ-066** An implementation MUST NOT convert an unknown Node, stale status, or missing trust evidence into an implicit allow decision.

**NODE-REQ-067** An implementation MUST provide a distinguishable outcome when a request is denied because of lifecycle state versus role assignment versus action-specific authorization.

The semantic categories and primary/secondary cause precedence for Node failures MUST follow the [Common Error Model](common-error-model.md). Node-specific conditions map as follows: unknown Node → `node_not_found`; identity collision/continuity conflict → `node_identity_conflict`; enrollment required/rejected → `enrollment_required`/`enrollment_rejected`; authentication failure → `unauthenticated`; trust absent/withdrawn → `trust_not_established`; action permission denied → `authorization_denied`; lifecycle denial → `node_lifecycle_denied`; missing role → `role_not_assigned`; scoped operational unavailability → `node_unavailable`; incompatible required protocol → `unsupported_contract`; invalid lifecycle transition → `state_conflict`.

**NODE-REQ-100** Every externally observable Node error MUST use the Common Error Model category and phase semantics; implementations MUST preserve distinct outcomes for lifecycle denial, missing role, trust failure, authentication failure, authorization denial, and scoped operational unavailability.


## 13. Security and privacy requirements

**NODE-REQ-068** Node identity credentials MUST be protected against unauthorized disclosure and use.

**NODE-REQ-069** Implementations SHOULD support credential rotation and MUST support credential invalidation.

**NODE-REQ-070** Node identity and administrative metadata MUST be disclosed only to principals authorized to access them.

**NODE-REQ-071** Implementations MUST minimize collection and publication of asset metadata to what is needed for the declared PACN function.

**NODE-REQ-072** Private network addresses, serial numbers, hardware fingerprints, personal inventory records, and credentials MUST NOT be required fields in the portable Node contract.

**NODE-REQ-073** Node enrollment, role changes, suspension, revocation, and retirement MUST be auditable.

**NODE-REQ-074** Audit records MUST avoid storing secrets and MUST apply an explicit retention policy.

**NODE-REQ-075** A Node MUST NOT gain authority merely by advertising a role, capability, hostname, or inventory attribute.

## 14. Cross-specification boundaries

The following responsibilities are deliberately deferred:

| Concern | Owning specification | Node Specification responsibility |
|---|---|---|
| Capability names, values, provenance, freshness and confidence | Capability | Identify the Node to which observations belong; do not define the capability vocabulary |
| Task envelope, requirements, claims, leases, execution and results | Task | Define whether the Node is administratively eligible for a role; do not define task state |
| Placement and ranking | Scheduling | Provide identity, roles, lifecycle and status inputs |
| Authentication protocol, credential format and cryptographic details | Security / Communication | Require separation of identity, trust and authorization |
| Artifact access and storage semantics | Artifact | Define Storage Endpoint as a role only |
| Wire format and transport | Communication | Remain transport-independent |

A Capability record MUST be attributable to a Node identity, but the Capability Specification defines the record's semantics. A Task may reference a Node as submitter, selected Worker, or result source, but the Task Specification defines those relationships.


**NODE-REQ-088** A Node reference exchanged through a Capability assertion or Task record MUST preserve both the administrative identity scope and the Node ID; a bare Node ID MUST NOT be assumed globally unique.

**NODE-REQ-089** Capability assertions MUST NOT create, remove, or modify Node identity, assigned roles, administrative lifecycle, trust, or authorization.

**NODE-REQ-090** Capability assertions from a Suspended, Revoked, or Retired Node MUST NOT be treated as current evidence that the Node is eligible to receive or start new Worker tasks.

**NODE-REQ-091** A Task submitter reference MUST identify the principal category and identity scope defined by the Security contract; a client/Agent principal MUST NOT be represented as a Node unless it independently satisfies Node enrollment and identity requirements.

**NODE-REQ-092** A Task's selected Worker reference MUST identify the administrative domain and Node ID of the assigned Worker; executor identity MUST remain distinct from Worker Node identity.

**NODE-REQ-093** Implementations MUST preserve separate decisions for Node lifecycle eligibility, assigned role, scoped operational status, capability matching, and task-specific authorization; a combined readiness value MUST NOT erase the underlying decision outcomes.

**NODE-REQ-094** When a Node becomes Suspended, Revoked, or Retired, no new Task attempt may be assigned or launched on it; this MUST NOT be represented as proof that an already-running attempt or its side effects have stopped.

**NODE-REQ-095** Core and extension role identifiers MUST conform to the identifier syntax defined in Section 9.1; implementations MUST reject malformed identifiers and MUST NOT normalize or alias them.

**NODE-REQ-101** Each administrative lifecycle transition MUST carry a stable event ID and monotonically increasing per-Node lifecycle revision; implementations MUST buffer events with missing predecessor revisions and MUST NOT apply older events over newer accepted state.

**NODE-REQ-102** Each role assignment or removal MUST carry a stable event ID and monotonically increasing revision scoped to the NodeRef and role identifier; delayed older assignments MUST NOT restore a role after a newer removal.

**NODE-REQ-103** Each operational status observation MUST carry a stable event ID and monotonically increasing sequence scoped to its NodeRef, observation source, and status scope; older observations MUST NOT overwrite newer accepted observations from the same source and scope.

**NODE-REQ-104** Implementations MUST NOT compare observation sequence values from different sources; conflicting sources without an explicit authoritative precedence MUST produce an effective Unknown status for the affected scope.

**NODE-REQ-105** An operational status observation MUST identify the Node lifecycle revision under which it was produced; an observation from an earlier lifecycle revision MUST NOT establish current availability after a lifecycle transition.

**NODE-REQ-106** Reuse of a lifecycle, role, or status event ID/revision with different semantic content MUST be surfaced as `state_conflict`; event receive order and wall-clock arrival time MUST NOT silently determine authoritative state.

## 15. Conformance requirements

An implementation claiming conformance to PACN-NODE 0.1.13 MUST:

1. Implement the applicable normative requirements in this document.
2. Publish or provide its supported Node Specification version.
3. Demonstrate the positive, negative, boundary, and failure scenarios below.
4. Preserve the separation between identity, lifecycle, operational status, roles, trust, and authorization.
5. Document any explicitly unsupported optional roles or capabilities without claiming those roles.

Conformance MUST be determined through externally observable behavior. Internal unit tests alone are insufficient.

### 15.1 Initial conformance scenarios

| ID | Scenario | Expected result |
|---|---|---|
| NODE-CONF-001 | Enroll a new candidate using an authorized process | A unique Node ID is established and provenance is recorded |
| NODE-CONF-002 | Discover a candidate without enrollment | Candidate may be observed, but no trusted or executable Node is created |
| NODE-CONF-003 | Import an inventory record | Inventory identity is not treated as authenticated Node identity |
| NODE-CONF-004 | Register a Node without assigning Worker role | Node is registered but cannot receive Worker tasks |
| NODE-CONF-005 | Attempt to reuse an existing Node ID for a different identity | Request is rejected or identity collision is explicitly surfaced |
| NODE-CONF-006 | Restart a valid Node with the same identity credentials | Existing identity is retained if continuity is established |
| NODE-CONF-007 | Return with invalidated credentials after revocation | Node remains revoked; prior credentials do not reactivate it |
| NODE-CONF-008 | Suspend an active Worker | New task assignments are denied; running-process termination is not falsely assumed |
| NODE-CONF-009 | The configured heartbeat freshness threshold is exceeded without a newer valid observation | Operational status becomes Unknown for the affected scope; administrative lifecycle is unchanged. Heartbeat absence alone MUST NOT be reported as Unavailable or as proof that the Node or its processes have stopped |
| NODE-CONF-010 | Node is Online but lacks Worker role | It remains ineligible for Worker task assignment |
| NODE-CONF-011 | Node advertises a role not assigned by policy | Advertisement does not grant the role |
| NODE-CONF-012 | Assign Worker and Storage Endpoint roles to one Node | Both roles are represented independently with separate permissions |
| NODE-CONF-013 | Remove Storage Endpoint role while retaining Node identity | Storage role is removed without requiring identity deletion |
| NODE-CONF-014 | Attempt an invalid lifecycle transition | Transition is rejected with a distinguishable error |
| NODE-CONF-015 | Negotiate an incompatible mandatory Node contract version | Interaction fails explicitly; no silent incompatible downgrade occurs |
| NODE-CONF-016 | Query a Node without permission to view sensitive inventory metadata | Sensitive metadata is not disclosed |
| NODE-CONF-017 | Reconnect using a changed hostname or network address | Identity is not silently replaced or merged based on endpoint metadata |
| NODE-CONF-018 | Retire a Node and attempt to reuse its Node ID | Reuse is rejected |
| NODE-CONF-019 | Run multiple services under one Node identity | Services share the Node identity unless independently enrolled with separate Node lifecycle and policy boundaries |
| NODE-CONF-020 | Host two independently enrolled Nodes on one physical asset | Each Node retains its own identity, lifecycle, roles, and authorization boundary |
| NODE-CONF-021 | Report one Node as responsive for status while Worker task assignment is denied by role or policy | The operational observation remains distinct from the task-eligibility decision; a policy denial does not relabel the Node as operationally Unavailable |
| NODE-CONF-022 | Submit a task using a client principal that is not enrolled as a Node | The client may be authenticated as a client, but is not misidentified as a Worker or Node |
| NODE-CONF-023 | Present client or service credentials as proof of a different Node identity | Authentication is rejected unless an explicit, separately authorized identity binding exists |

### 15.2 Additional conformance scenarios

| ID | Scenario | Expected result |
|---|---|---|
| NODE-CONF-024 | Rotate a Node credential and attempt authentication with both old and new credentials | The new credential works only after authorized rotation; the invalidated credential is rejected and cannot restore trust |
| NODE-CONF-025 | Run two independently enrolled Nodes on one host and attempt to use one Node's authority through the other | Identity and authorization remain separate; no authority is inherited merely from co-residence |
| NODE-CONF-026 | Present an unsupported optional field, an unknown mandatory field, and an unsupported required semantic | Optional data may be ignored without semantic change; mandatory incompatibility is reported explicitly |
| NODE-CONF-027 | Attempt a lifecycle or role change without an authorized actor | The operation is denied and does not mutate administrative state |
| NODE-CONF-028 | Trigger failures for unknown Node, stale status, missing trust, denied authorization, and invalid lifecycle state | Outcomes remain distinguishable and fail closed; no missing evidence becomes implicit permission |
| NODE-CONF-029 | Request sensitive Node metadata as an unauthorized principal and inspect audit output | Sensitive metadata and secrets are not disclosed or logged; auditable events follow the declared retention policy |
| NODE-CONF-030 | Advertise an unassigned role, capability, hostname, or inventory attribute as authority evidence | The advertisement does not establish identity, trust, role assignment, or authorization |
| NODE-CONF-031 | Exchange a Node reference across administrative domains without federation support | The originating identity scope is preserved; a bare Node ID is not treated as globally unique |
| NODE-CONF-032 | Operate the domain without an external inventory provider | Core enrollment, registration, status and policy functions remain usable |
| NODE-CONF-033 | Attempt to enroll using imported inventory identifiers without authorized identity proof | Inventory identifiers remain advisory and do not authenticate or create an executable Node |
| NODE-CONF-034 | Request an interaction using a protocol version or required semantic the implementation does not support | The interaction fails with a distinguishable compatibility outcome rather than being misreported as unavailable or unauthorized |
| NODE-CONF-035 | Retire or revoke a Node, delete personal inventory and operational metadata under retention policy, then attempt to reuse its ID | A minimal non-sensitive tombstone remains and the Node ID cannot be reused |
| NODE-CONF-036 | Present an unknown or undefined role extension identifier as a basis for elevated access | The role is not treated as valid authority; the implementation requires a namespaced, profile-defined role |
| NODE-CONF-037 | Exchange all five core roles, including Gateway and Relay, between implementations using localized display names | Stable `pacn:` identifiers are preserved exactly; display-name localization does not change role identity, and Gateway is not conflated with Relay |
| NODE-CONF-038 | Attempt to define an extension role inside the reserved `pacn:` namespace, then define one in a namespace controlled by its extension specification | The reserved core namespace cannot be extended; the valid extension is recognized only under its defined namespace and unknown identifiers confer no authority |
| NODE-CONF-039 | Observe a Node as Online for one role or service and Unavailable or Unknown for another, then request availability and inspect any aggregate | Each observation remains scoped; the unrelated observation cannot satisfy the request, and any aggregate is explicitly derived without replacing the scoped observations |
| NODE-CONF-040 | Submit otherwise identical requests that fail respectively because the Node is suspended, the required role is absent, or action-specific authorization is denied | Each denial is externally distinguishable by its cause; none is represented as operational Unavailable or converted into an allow decision |


| NODE-CONF-041 | Exchange a Node reference through Capability or Task data across two administrative domains with colliding bare Node IDs | The domain scope remains part of the reference; the two Nodes are not conflated |
| NODE-CONF-042 | A Node publishes a capability value that resembles a Worker role or permission | Capability publication does not mutate Node role, lifecycle, trust, or authorization |
| NODE-CONF-043 | A suspended/revoked Node retains previously published positive capability assertions | Assertions remain historical evidence only and cannot make the Node eligible for new Worker work |
| NODE-CONF-044 | A client principal submits a Task and is referenced as submitter | It remains a client principal, not a Node, unless independently enrolled as a Node |
| NODE-CONF-045 | A Task attempt references a Worker and executor | Worker Node identity and executor identity remain separate and domain-scoped |
| NODE-CONF-046 | A Node is suspended while an attempt may already be running | New assignment/launch is blocked; the existing attempt is not falsely reported as stopped and must follow Task reconciliation semantics |
| NODE-CONF-047 | Exchange role identifiers with malformed syntax or case/normalization variants | Invalid identifiers are rejected; core identifiers are preserved exactly |
| NODE-CONF-048 | Two administrative domains use the same bare Node ID | NodeRefs remain distinct because Administrative Domain IDs differ |
| NODE-CONF-049 | A portable NodeRef omits Administrative Domain ID | Reference is rejected as incomplete; no implicit domain is guessed |
| NODE-CONF-050 | A local API receives a bare Node ID while the domain context is explicit and unambiguous | Local lookup may resolve it only within that domain; exported references include both components |
| NODE-CONF-051 | Two components exchange the same Administrative Domain ID and Node ID | Both resolve the same Node identity; no display label or endpoint participates in identity |
| NODE-CONF-052 | Node request fails due to authentication, lifecycle, missing role, authorization, or scoped availability | Each condition maps to its distinct Common Error Model category |
| NODE-CONF-053 | Lifecycle event revision 3 arrives before revision 2 | Revision 3 is buffered; no lifecycle change is applied until the missing predecessor is resolved |
| NODE-CONF-054 | Role removal revision 8 is accepted, then delayed assignment revision 7 arrives | Role remains removed; older assignment cannot restore it |
| NODE-CONF-055 | Same role revision/event ID is reused with different content | state_conflict is surfaced; no last-write-wins behavior |
| NODE-CONF-056 | Status observation sequence 3 arrives before sequence 2 from the same source/scope | Sequence 3 is buffered; older observations cannot roll back newer state |
| NODE-CONF-057 | Two status sources disagree and no source precedence is defined | Effective status is Unknown for the affected scope |
| NODE-CONF-058 | Node is suspended and reactivated while an older Online observation remains within its nominal freshness window | Old lifecycle-revision observation cannot establish current availability; a fresh observation is required |

### 15.3 Requirement-to-conformance traceability

Every normative requirement in this draft is covered by at least one scenario. The grouped ranges below are inclusive; each identifier within a range has the listed verification coverage.

| Requirement IDs | Conformance coverage |
|---|---|
| NODE-REQ-001–006 | CONF-001, 005, 006, 017, 018 |
| NODE-REQ-007–009 | CONF-005, 031 |
| NODE-REQ-010–012 | CONF-001, 002, 003, 033 |
| NODE-REQ-013–016 | CONF-016, 029, 033 |
| NODE-REQ-017–025 | CONF-002, 003, 007, 022, 023, 030 |
| NODE-REQ-026–032 | CONF-008, 014, 018, 027, 028 |
| NODE-REQ-033–035 | CONF-006, 007, 017, 024 |
| NODE-REQ-036–044 | CONF-009, 010, 021, 028, 039 |
| NODE-REQ-045–052 | CONF-004, 010, 011, 012, 013, 030 |
| NODE-REQ-053–057 | CONF-019, 020, 025, 032 |
| NODE-REQ-058–063 | CONF-015, 026, 034 |
| NODE-REQ-064–067 | CONF-016, 027, 028, 029, 040 |
| NODE-REQ-068–075 | CONF-024, 025, 029, 030 |
| NODE-REQ-076–079 | CONF-019, 020, 025 |
| NODE-REQ-080–082 | CONF-009, 021 |
| NODE-REQ-083–084 | CONF-022, 023 |
| NODE-REQ-085 | CONF-018, 035 |
| NODE-REQ-086 | CONF-011, 030, 036, 038 |
| NODE-REQ-087 | CONF-011, 012, 037 |
| NODE-REQ-088 | CONF-041, 045 |
| NODE-REQ-089 | CONF-042 |
| NODE-REQ-090 | CONF-043 |
| NODE-REQ-091 | CONF-044 |
| NODE-REQ-092 | CONF-045 |
| NODE-REQ-093 | CONF-040, 042, 043 |
| NODE-REQ-094 | CONF-046 |
| NODE-REQ-095 | CONF-038, 047 |
| NODE-REQ-096–099 | CONF-048–051 |
| NODE-REQ-100 | CONF-052 |
| NODE-REQ-101–106 | CONF-053–058 |
| NODE-REQ-101–106 | CONF-053–058 |

The conformance scenarios are externally observable behavioral tests, not a requirement to use a particular API, serialization, transport, or test framework. A test binding may be added by the Communication Specification without changing the semantics above.

### 15.4 Threat-model coverage boundary

The Node contract addresses identity and administrative-boundary consequences of the threats in Issue #4:

| Threat | Node-level control | Owning follow-up |
|---|---|---|
| Forged Worker / Node identity | Identity provenance, credential-to-identity binding, no role self-assignment | Security Specification |
| Credential theft or rotation | Credential protection, invalidation, rotation and revocation semantics | Security Specification |
| Compromised Agent/client | Client principal remains distinct from Node; task submission does not grant Node authority | Security and Task Specifications |
| Lateral movement between co-resident Nodes | Independent Node policy boundaries; no implicit authority inheritance | Security Specification and deployment profile |
| Malicious Worker | Node identity and role do not imply unrestricted trust or execution rights | Security and Execution Specifications |
| Replay, duplicate claims, uncertain task outcome | Not defined by Node lifecycle | Task Specification |

This table does not claim that the Node Specification alone mitigates these threats. Cryptographic mechanisms, isolation strength, task-level authorization, replay resistance, executor policy, resource limits, and network egress controls remain security/system-specification responsibilities.

## 16. Design resolutions and owner decisions

The following design resolutions were recorded on 2026-12-16. Items explicitly marked ACCEPTED reflect owner-confirmed decisions; other resolutions remain proposals until separately reviewed. None of these individual decisions constitutes acceptance of this entire specification.

1. **Identity scope — domain-scoped.** A Node ID is unique within one administrative domain. Cross-domain federation is deferred to a future specification. This keeps the initial trust and identity model bounded.
2. **Node versus service and client identity — ACCEPTED.** A Node always represents an independent participation and authorization boundary. Multiple processes and services may belong to one Node. Create multiple Nodes on one host only when each requires independent enrollment, lifecycle, and Node-level authorization. Service principals and Agent/client principals are defined by the Security Specification, not modeled as child Nodes merely to obtain separate credentials. An Agent or API client that submits tasks is a client principal, not a Node by default.
3. **Control Plane — a Node role.** Control Plane is an assigned Node role, not a separate identity class. Individual control-plane services may have their own service principals under the Security Specification. This permits a single Node to host several control-plane functions without multiplying Node identities.
4. **Role extensibility — ACCEPTED.** The base specification defines a small core vocabulary. Additional roles MUST use namespaced identifiers and MUST be defined by a profile or extension specification; implementations MUST NOT infer authority from an unknown role.
5. **Operational status — scoped observations.** Status is reported for a Node and a function, role, or interaction. A global summary may be derived for convenience but cannot replace the scoped observations.
6. **Retirement and retention — ACCEPTED.** The administrative domain MUST retain a minimal, non-sensitive identity tombstone sufficient to prevent Node ID reuse. Personal inventory and detailed operational metadata MUST follow an explicit retention policy and MAY be deleted when no longer required. No universal retention duration is imposed.
7. **Enrollment recovery — proof or new identity.** Reuse the existing Node ID only when continuity is established through a valid recovery credential or an explicitly authorized, auditable administrative recovery process. If continuity cannot be established, enroll a new Node with a new ID; do not merge based on hostname, address, or asset label. Exact proof mechanisms belong to the Security Specification.
8. **Compatibility negotiation — Communication owns the exchange.** Node Specification defines the compatibility information and failure semantics; Communication Specification defines when and how versions are exchanged and negotiated.

### 16.1 Review status

The owner-confirmed review points are **resolved and accepted as design decisions**:

- Node is always an independent participation and authorization boundary, including single-process Workers and multi-service Control Plane deployments. Co-resident Nodes do not inherit authority implicitly; isolation strength remains a Security/deployment concern.
- Service principals and Agent/client principals are defined by the Security Specification, not modeled as child Nodes by default.
- A minimal non-sensitive identity tombstone is retained to prevent Node ID reuse; personal inventory and detailed operational metadata follow explicit retention policy.
- Role extensions use namespaced identifiers defined by profiles or extension specifications; unknown roles confer no authority.
- The five core role identifiers are stable, case-sensitive protocol values; `pacn:gateway` and `pacn:relay` are distinct roles and may be assigned together only with separate authorization.

These five decisions are part of the owner-accepted Node v0.1.13 baseline recorded in the MVP Protocol Design Readiness Assessment. This acceptance does not award L2/L3 or prove implementation conformance.

## 17. Acceptance checklist

- [ ] Node is defined as a logical participant, not a physical device.
- [ ] Identity is stable, opaque, scoped, and distinct from credentials/endpoints.
- [ ] Discovery, enrollment, registration, trust, and authorization are separate.
- [ ] Administrative lifecycle is separate from operational status.
- [ ] Roles are policy-assigned responsibilities, not capabilities or hardware classes.
- [ ] Multiple roles and multiple logical Nodes per physical asset are addressed.
- [ ] Node identity represents an independent participation and policy boundary; service/process and Agent/client identities are not conflated with Node identities.
- [ ] Operational status is scoped to the function or interaction observed.
- [ ] Retirement prevents ID reuse while allowing unnecessary personal metadata to be deleted.
- [ ] Inventory, runtime observations, and execution policy are not conflated.
- [ ] Security, privacy, recovery, and compatibility behavior are testable.
- [ ] Requirements have stable IDs and map to conformance scenarios.
- [ ] Cross-specification boundaries do not preempt Capability or Task design.
- [ ] Open questions are resolved or explicitly deferred by the project owner.

## 18. Change control

This specification is owner-accepted at v0.1.13 as part of the PACN MVP v1 design baseline. Any normative change requires a reviewed versioned revision and corresponding conformance updates. Implementation-specific choices belong in deployment profiles or implementation ADRs and MUST NOT silently alter this contract. Acceptance does not award L2/L3 or establish implementation conformance.
