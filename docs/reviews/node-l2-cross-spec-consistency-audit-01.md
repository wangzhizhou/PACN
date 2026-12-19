# Node Cross-Specification Consistency Audit

- Audit ID: PACN-NODE-XSP-01
- Date: 2026-12-19
- Normative baselines:
  - Node Specification v0.1.13
  - Capability Specification v0.1.8
  - Task Specification v0.1.22
  - Security Specification v0.1.0
  - Execution Specification v0.1.0
  - Communication Specification v0.1.0
  - Common Error Model v0.1.4
  - MVP Protocol Profile v0.1.0
- Scope: Node's 102 Mandatory Requirements, 58 Scenarios, 62 Vectors, and the candidate acceptance/fixture package.
- Result: **No cross-specification contradiction or new normative Blocker/Major established.** Several fixture and evidence boundaries are made explicit below.

## 1. Authority and contract consistency

| Concern | Node contract | Owning cross-spec contract | Consistency result |
|---|---|---|---|
| Node identity and portable reference | NODE-REQ-001–009, 096–099 | CAP-REQ-002/089 and TASK-REQ-132 require complete NodeRef; Security SEC-REQ-003 prohibits NodeRef/PrincipalRef coercion; Communication binds sender to authenticated Security context; MVP Profile encodes NodeRef as domain ID + Node ID | Consistent. NodeRef remains an exact pair; profile UUIDv7 is a concrete profile choice, not a universal Node-spec requirement. |
| Enrollment and credential identity | NODE-REQ-010–012, 023–025, 034–035 | Security SEC-REQ-005–009 owns principal authentication/credential validity; MVP Profile binds bootstrap enrollment, pending NodeRef and Service Principal, and derives certificate SANs from the approved enrollment record | Consistent. Enrollment/admission, credential authentication, trust and authorization remain separate. Provenance is owned by the enrollment/control-plane authority; credential validity is Security-owned. |
| Principal vs Node | NODE-REQ-083/084/091 | Security SEC-REQ-001–006 defines Agent/Service PrincipalRef and says Principal credentials do not establish Node identity; TASK-REQ-133 requires submitter PrincipalRef; MVP Profile places PrincipalRef and NodeRef in separate certificate SANs | Consistent. Same textual identifier cannot coerce typed references. Task submitter is not a Node merely because it submits a Task. |
| Roles vs capabilities vs authorization | NODE-REQ-046–052, 075, 086–087, 089 | CAP-REQ-003/035/063/064 separates capability evidence from role/trust/authority; Security SEC-REQ-010/011 evaluates principal/action/resource/scope and defaults to deny; TASK-REQ-026/027 requires Worker role but rejects capability match as authorization | Consistent. Worker role is an eligibility input, not arbitrary execution permission; Storage Endpoint does not imply Worker; capability claims cannot mutate roles or permissions. |
| Node and host/process topology | NODE-REQ-053–057, 076–079; NODE-REQ-055 mixed SHOULD/MUST | Security distinguishes NodeRef from PrincipalRef; Execution EXEC-REQ-016/017 requires declared/enforceable isolation and forbids treating logical Node separation as proof of OS isolation | Consistent. Process separation is not proof of security isolation. NODE-REQ-055's SHOULD support recommendation is not upgraded, while its MUST caveat remains mandatory. |
| Lifecycle and Task assignment/launch | NODE-REQ-026–032, 094, 101 | TASK-REQ-026/028/030/052/167; Security SEC-REQ-018; Execution EXEC-REQ-011–013 | Consistent. Node owns lifecycle; Task owns assignment/Attempt; Execution owns launch gate and process evidence; Security consumes authoritative Node lifecycle revision but does not redefine it. |
| In-flight execution after suspension/revocation | NODE-REQ-029/094 | TASK-REQ-052 and TASK-REQ-165; EXEC-REQ-023–025/032; Security SEC-REQ-017 | Consistent. Lifecycle change blocks new assignment/launch but does not prove an existing process or side effect stopped. Task/Execution evidence and reconciliation determine outcome. |
| Operational status and freshness | NODE-REQ-036–044, 080–082, 103–105 | TASK-REQ-028; CAP §10.3 deterministic freshness; MVP Profile sets Worker status stale after 45 seconds and MVP-CONF-011 states boundary equality follows Capability rule | Consistent. Node status and lifecycle remain separate; scoped status cannot be generalized from one responsive function. Capability resource observations use their own 30,000 ms max-age; Node Worker status uses the profile's 45-second threshold. Do not mix the two clocks/scopes. |
| Node status ordering | NODE-REQ-038/039, 101–106 | Communication COMM-REQ-012/013 prohibits global/arrival-order semantics; CAP has its own assertion revision/freshness authority; Task and Execution have their own event/Attempt ordering | Consistent. Node status sequence is per NodeRef/source/scope; lifecycle and role revisions are separate. Cross-authority counters are not comparable. |
| Role assignment ordering | NODE-REQ-046, 051, 102, 106 | Security owns authorization; Node §9.2 owns role event order; Communication transports but does not define global order | Consistent. Revision scope is exact NodeRef + role identifier. Delayed older assignment cannot restore a newer removal. |
| Compatibility and version negotiation | NODE-REQ-058–063 | Communication COMM-REQ-017–019 requires exact contract/profile version negotiation and explicit failure; Common Error Model maps unsupported mandatory PACN contract version to unsupported_contract; MVP Profile pins exact contract versions | Consistent. Software build strings do not establish compatibility; profile UUID/encoding constraints are profile-level bindings. |
| Error category and phase | NODE-REQ-064–067, 100 | Node §12 maps Node conditions; Common Error Model ERR-REQ-005/006/009–012/015/017/020 defines distinct categories, validation phase order, primary-cause precedence and redaction; Communication COMM-REQ-025 forwards the same semantics | Consistent. Lifecycle denial, missing role, trust failure, unauthenticated, action authorization denial, scoped unavailability and unsupported contract remain distinct. |
| Audit and privacy | NODE-REQ-013–016, 064, 070–074 | Security SEC-REQ-022–024 defines attributable audit events, required event fields, secret exclusion, authorized access and profile retention; MVP-CONF-012 specifies at least 30 days and denies ordinary-principal access | Consistent. Node administrative events remain Node-authority facts; Security/Audit supplies the event/access/retention contract. New fixtures now assert each required Node event class independently. |

## 2. Independent ordering domains

The following ordering domains are distinct and must never be compared by numeric value or inferred from transport arrival order:

| Domain | Authority | Ordering key / scope | Required behavior |
|---|---|---|---|
| Node lifecycle | Node control plane | Monotonic revision per NodeRef, with predecessor revision and stable event ID | Buffer missing predecessor; stale event cannot roll back; changed-content reuse yields state_conflict. |
| Node role assignment | Node administrative/policy authority | Monotonic revision per (NodeRef, exact role identifier), with stable event ID | Delayed old assignment cannot restore newer removal; changed-content reuse yields state_conflict. |
| Node operational status | Observation source for each NodeRef + source + scope | Monotonic sequence per source/scope; observation time and lifecycle revision are separate evidence | Buffer missing predecessor; never compare sources; unresolved source conflict yields Unknown. |
| Capability assertion | Capability source/authority | Capability-defined assertion revision and freshness policy | Cannot mutate Node role/lifecycle/trust/authorization; its own revision is not a Node sequence. |
| Security authorization/revocation | Security Authority | DecisionOrder / revocation ordering identity within the Security authority domain | Launch decision ordering is evaluated at the exact LaunchGate; wall-clock timestamps alone do not select a winner. |
| Task / Attempt events | Task authority and assigned Worker, per owning stream | Task-level and Worker-originated Attempt sequences remain distinct | Task Specification owns Task/Attempt state, cancellation and reconciliation; no Node revision can replace Task sequence. |
| Execution launch/process evidence | Worker / Execution authority | LaunchRef-correlated launch and process evidence | Positive process-start/stop evidence is required; Node disconnection or revocation does not establish process termination. |
| Communication delivery | Message sender/receiver and owning authority | Message ID, Correlation ID, Operation Key and any owning authority order token | No global ordering; retry preserves logical operation identity and cannot imply non-execution. |

The Node review vectors NODE-V-054–059 and cross-spec vectors XSP-V-001/XSP-V-003 align with these boundaries. The candidate fixtures retain separate evidence fields for each domain.

## 3. Exact Common Error Model mapping

The Node contract and Common Error Model agree on these externally observable categories:

| Failure cause | Required category |
|---|---|
| Unknown Node reference | `node_not_found` |
| Identity collision or unverified continuity conflict | `node_identity_conflict` |
| Enrollment required / rejected | `enrollment_required` / `enrollment_rejected` |
| Authentication failure | `unauthenticated` |
| Trust absent or withdrawn | `trust_not_established` |
| Authenticated principal lacks action permission | `authorization_denied` |
| Domain/execution policy forbids operation | `policy_denied` |
| Suspended, Revoked or Retired Node | `node_lifecycle_denied` |
| Required role absent | `role_not_assigned` |
| Scoped operational evidence says unavailable | `node_unavailable` |
| Unsupported required PACN contract | `unsupported_contract` |
| Invalid lifecycle/event transition or changed-content replay | `state_conflict` |

Primary phase is selected by the Common Error Model's validation order. A role denial must not be mislabeled as capability mismatch; lifecycle denial must not be mislabeled as missing role; an unsupported contract must not be reported as unavailable or authorization denied. Redaction may hide secondary details but must not change the primary semantic category.

## 4. Audit event consistency

Node REQ-073/074 requires enrollment, role assignment/removal, suspension, revocation and retirement to be auditable, secret-free and governed by explicit retention. Security SEC-REQ-022/023/024 supplies attributable audit events, event type, acting principal where known, target, outcome, policy reference/version where applicable, authority ordering identity and event time, plus authorized audit access and declared retention.

The Node fixture package now splits the administrative event coverage into independent cases for:
- enrollment;
- role assignment;
- role removal;
- suspension;
- revocation;
- retirement.

The finding fixture separately tests a denied lifecycle/role operation: Node state must remain unchanged while the Security authorization-denial audit event remains visible to an authorized auditor and contains no secret. MVP-CONF-012 supplies the minimum 30-day retained-event read boundary.

This preserves the distinction between a Node state transition event and a Security authorization-decision audit event. The fixture does not invent a new public event-name vocabulary; it asserts the event class and required audit semantics.

## 5. Compatibility and profile-specific bindings

- Node Specification v0.1.13 is transport-independent. MVP Profile v0.1.0 selects UUIDv7 canonical identifiers, JSON NodeRef fields, mTLS principal/Node certificate binding, exact contract versions, and operation identifiers. These profile restrictions do not contradict the generic Node specification's refusal to mandate a universal identifier algorithm or wire encoding.
- Node's configurable heartbeat threshold is not a universal timeout. The MVP profile selects 45 seconds for Worker status; equality remains fresh under the Capability freshness rule. Capability resource observations have a separate 30-second max-age rule.
- The five core role identifiers remain exact protocol values. Localized display names are not protocol identifiers; Gateway and Relay remain distinct.
- Unknown mandatory semantics and incompatible major versions fail explicitly. Unknown optional metadata may be ignored only where the selected profile safely permits it and required semantics/security are unchanged.

## 6. Findings

| Finding | Disposition |
|---|---|
| NODE-L2-MAJOR-001 — heartbeat freshness equality | Closed at acceptance/fixture-readiness level; profile and Capability rule bound; both fixed-clock triads authored. |
| NODE-L2-MAJOR-002 — enrollment provenance authority | Closed at acceptance/fixture-readiness level; control-plane admission observable and negative cases authored. |
| NODE-L2-MINOR-001 — denial vs audit semantics | Closed at acceptance/fixture-readiness level; separate state/audit predicates and retention/access cases authored. |

**New normative Blocker/Major defects: 0.** No accepted specification amendment is justified by this consistency pass.

## 7. Remaining conformance gates

- All 102 Node Mandatory Requirements have candidate acceptance predicates and non-empty `required_observables`.
- The review package is a Draft semantic review profile, not the accepted MVP Protocol Profile.
- Machine-readable fixtures are authored and structurally validated, but no PACN Node protocol implementation has executed them.
- Owner-approved acceptance criteria remain 0/102 in the generated inventory.
- Node L2/full conformance/interoperability is not awarded.

The Accepted Node Specification v0.1.13 and all other accepted baselines remain unchanged.
