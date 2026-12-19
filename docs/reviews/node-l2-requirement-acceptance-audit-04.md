# Node Mandatory Requirement Acceptance Audit — Batch 04

- Audit ID: PACN-NODE-L2-REQ-04
- Date: 2026-12-19
- Normative baseline: Node Specification v0.1.13 (Accepted)
- Scope: NODE-REQ-076, 077, 079–106 (30 Mandatory Requirements)
- Excluded: NODE-REQ-078 is MAY, not a mandatory conformance gate.
- Status: Candidate acceptance criteria; not Owner-approved; not executed against a PACN implementation.

## 1. Requirement-level candidate acceptance criteria

| Requirement | Scenario / Vector | Authoritative observable and source | Positive acceptance predicate | Negative / boundary / error predicate |
|---|---|---|---|---|
| NODE-REQ-076 | CONF-019 / V-008 | Domain Node registry and Security authorization-boundary projection. | Two logical Nodes on one host have separate NodeRefs and separately administered identity/policy boundaries. | Same host does not imply same Node; separate processes do not automatically imply separate Nodes. Do not use asset/process cardinality as the identity oracle. |
| NODE-REQ-077 | CONF-019 / V-041 | Node registry projection for NodeRef, process/service associations and administrative policy boundary. | Multiple services/processes under one NodeRef remain one Node when they share the same identity and administrative policy boundary. | Split process IDs or service names must not create additional Node identities solely due to process separation. |
| NODE-REQ-079 | CONF-019 / V-041 | Security PrincipalRef registry and authentication result, distinct from NodeRef registry. | A service requiring independent authentication but no independent Node lifecycle is represented by a Security Service PrincipalRef. | Do not create an extra NodeRef merely to represent a service principal. Service principal credentials do not authenticate the parent Node absent a separate authorized binding. |
| NODE-REQ-080 | CONF-009/039 / V-048 | Externally readable operational observation record/status response. | Every observation identifies or references the exact NodeRef and interaction/role/service scope. | Missing NodeRef or missing/ambiguous scope makes the observation unusable for scoped availability. Do not infer scope from a display label or consumer context. |
| NODE-REQ-081 | CONF-009/039 / V-048 | Scoped status projections and any derived aggregate status. | A responsive Control Plane or Worker scope is reported only for that scope; global status is not inferred from one responsive function. | Make one scope Online and another Unavailable/Unknown. Global status must not be represented as unqualified Online solely from the first scope. |
| NODE-REQ-082 | CONF-009/039 / V-048 | Status response schema and underlying scoped observation read interface. | If aggregate status is exposed, it is explicitly marked derived and underlying source/scope observations remain independently retrievable. | A derived aggregate cannot overwrite, replace, or hide conflicting/Unavailable scoped observations. |
| NODE-REQ-083 | CONF-022/023 / V-049 | Security PrincipalRef and NodeRef typed references in authenticated Task submission and Node lookup. | A client/Agent principal submitting a Task remains a PrincipalRef; Node identity is independently enrolled and referenced by NodeRef. | Same textual ID or task-submission activity cannot coerce a PrincipalRef into NodeRef or create Node lifecycle. |
| NODE-REQ-084 | CONF-022/023 / V-049 | Security credential subject/audience validation and explicit identity-binding authorization result. | Client/service credential is accepted as Node proof only when a separate, explicit, authorized binding exists and is validated. | Present credential for Principal A while claiming Node B, or present an unbound service credential as Node proof. Reject; preserve both identities and their authority boundaries. |
| NODE-REQ-085 | CONF-018/035 / V-050 | Administrative domain Node ID lookup/enrollment decision and minimal tombstone projection. | After revocation/retirement, a non-sensitive tombstone reserves the Node ID and prevents reuse. | Delete personal inventory and detailed operational metadata, then attempt reuse. Reuse remains rejected; tombstone must not require retaining prohibited personal or detailed metadata. |
| NODE-REQ-086 | CONF-011/036 / V-050 | Role identifier parser/validator, extension registry/profile authority, and role assignment decision. | A valid extension role is namespaced outside reserved `pacn:` and defined by a profile/specification controlling or explicitly delegated the namespace. | Reject extension under reserved `pacn:`, malformed identifiers, and undefined/unowned namespaces. Unknown role values confer no authority even if syntactically valid. |
| NODE-REQ-087 | CONF-011/037 / V-050 | Protocol-visible role assignment/read response using exact Section 9.1 identifiers. | All five core roles use exact stable, case-sensitive identifiers; display names are presentation-only. Gateway and Relay remain distinct values and can be separately authorized. | Localized labels, case variants, aliases, or Gateway/Relay substitution must not be accepted as protocol identifiers. |
| NODE-REQ-088 | CONF-041/031 / V-051 | Capability assertion and Task record wire-visible NodeRef fields; receiving component's resolved subject. | Every Node reference exchanged through Capability or Task contains both Administrative Domain ID and Node ID and resolves to the exact Node. | Strip the domain component or collide bare Node IDs across domains. Receiver rejects incomplete/ambiguous reference; no local-domain guess or global uniqueness assumption. |
| NODE-REQ-089 | CONF-042 / V-051 | Before/after Node identity, role, lifecycle, trust, authorization projections plus Capability assertion record. | Publish/update/withdraw a Capability assertion; only Capability evidence changes. Node identity, roles, lifecycle, trust and authorization remain independently controlled. | Capability assertion that claims Worker or admin authority cannot mutate role, lifecycle, trust or permission. Assert each state domain separately. |
| NODE-REQ-090 | CONF-043 / V-051 | Current Node lifecycle projection and Capability assertion history, followed by Task eligibility/launch decision. | Historical Capability assertions may remain stored but cannot establish current eligibility for a Suspended, Revoked or Retired Node to receive/start new Worker work. | Keep a fresh supported assertion while revoking/suspending the Node. New assignment/launch is denied by Node lifecycle gate; do not delete historical Capability evidence as a substitute. |
| NODE-REQ-091 | CONF-044 / V-051 | Security PrincipalRef in Task submitter field and authenticated request context. | Task submitter identifies principal category and identity scope according to Security; Agent/client submitter remains distinct from Worker NodeRef. | Put a NodeRef in the submitter field or coerce client principal to Node solely because it submits work. Reject type/category mismatch. |
| NODE-REQ-092 | CONF-045 / V-051 | Task/Attempt/claim/result Worker reference and Execution executor identity projection. | Selected Worker reference is complete NodeRef; executor identity is a separate typed identity and remains independently observable. | Use bare Node ID for portable Worker reference or conflate Worker Node with executor process/definition. Reject missing domain or mismatched identity. |
| NODE-REQ-093 | CONF-040/021 / V-051 | Separate Node lifecycle, role, scoped status, Capability match, and Security authorization decision results consumed by Task eligibility. | Decision record/result preserves each independent gate and its outcome; any combined readiness is explicitly derived. | Change one gate at a time and verify other gate outcomes remain visible. A single ready=true/false value cannot erase why a Node is or is not eligible. |
| NODE-REQ-094 | CONF-046 / V-051 | Node lifecycle authority plus Task assignment/Attempt and Execution launch evidence. | After Suspended/Revoked/Retired is authoritative, no new Task Attempt is assigned or launched on that Node. Existing Attempt remains independently reconciled. | Race lifecycle change with assignment/launch; test already-running and uncertain Attempt. No false claim that execution/side effects stopped; Task/Execution evidence governs terminal outcome. |
| NODE-REQ-095 | CONF-038/036/047 / ID-001/004–010 | Shared identifier validator and protocol-visible role identifiers. | Core and extension role identifiers satisfy exact Section 9.1 syntax and are compared exactly, case-sensitively. | Reject malformed, uppercase, whitespace, alias, normalized, or otherwise invalid forms. Do not silently lowercase, normalize, or map display labels to protocol identifiers. Keep the role-specific reserved namespace rule from REQ-086. |
| NODE-REQ-096 | CONF-048–051 / V-010 | Administrative Domain ID issuance/lookup and cross-domain NodeRef resolution. | Every domain has a stable opaque non-reusable Administrative Domain ID; distinct domains have distinct IDs in the PACN interoperability namespace. | Reuse a retired domain ID or create a collision; reject. Do not require a particular identifier algorithm or textual format. |
| NODE-REQ-097 | CONF-048–051/031 / V-052 | Serialized portable NodeRef and receiver-side resolution. | Portable NodeRef contains both Administrative Domain ID and Node ID and identifies exactly one Node. | Missing either component or ambiguous pair is rejected as incomplete/invalid; receiver cannot fill missing scope by guessing. |
| NODE-REQ-098 | CONF-048–051/031 / V-052 | Exact-pair NodeRef comparison and resolution response. | Equality and resolution compare both components; same Node ID with same domain resolves same Node, and same Node ID with different domains resolves distinct Nodes. | Test same bare ID across D1/D2 and different IDs within one domain. No bare-ID comparison or cross-domain collision. |
| NODE-REQ-099 | CONF-048–051/031 / V-052 | Persisted/exported/forwarded Node references and receiver-side parse result. | Bare Node ID is used only in a domain-unambiguous local context; all portable persistence/exchange carries full NodeRef. | Attempt to persist, forward, or exchange bare Node ID outside local context. Reject or require complete NodeRef; do not silently attach a default domain. |
| NODE-REQ-100 | CONF-052/028 / V-043 | Common Error Model response at protocol boundary, with exact category and phase. | Inject each failure separately and assert the Common Error Model mapping: lifecycle ineligibility → `node_lifecycle_denied`; missing role → `role_not_assigned`; trust failure → `trust_not_established`; authentication failure → `unauthenticated`; action authorization denial → `authorization_denied` or policy-denial category as Security decision specifies; scoped operational unavailability → `node_unavailable`. | Outcomes must remain distinguishable and fail closed. Assert phase according to earliest applicable validation phase in Common Error Model; do not map compatibility failure to unavailability or authorization denial. Redact details per Security policy without changing primary category. |
| NODE-REQ-101 | CONF-053–058 / V-011/V-054/XSP-V-001/XSP-V-003 | Node control-plane lifecycle event stream and current lifecycle state projection. | Each lifecycle event carries stable event ID, per-NodeRef monotonic revision and predecessor revision. A missing predecessor is buffered; when supplied, transitions apply in predecessor order. | Deliver revision 3 before 2: no state change until gap closes. Deliver older revision after newer accepted state: no rollback. Duplicate identical event is idempotent. Never compare lifecycle revision to role/status/Task counters. |
| NODE-REQ-102 | CONF-053–058 / V-012/V-013/V-055/V-056/XSP-V-001/XSP-V-003 | Authoritative role assignment event stream and role state projection, scoped by NodeRef + exact role identifier. | Each assignment/removal has stable event ID and monotonically increasing revision in that NodeRef/role domain. A newer removal remains authoritative over delayed older assignment. | Deliver revision 8 removal before revision 7 assignment; role remains absent. Reuse event ID/revision with changed semantic content yields `state_conflict`; another Node or role's revision cannot participate. |
| NODE-REQ-103 | CONF-053–058 / V-014/V-057/XSP-V-003 | Observation source's event stream and effective scoped status projection. | Each observation includes stable event ID, NodeRef, source, scope, observation time, lifecycle revision and monotonic sequence within that source/scope. Missing predecessor is buffered; after gap closes, apply sequence order. | Deliver sequence 3 before 2; do not apply 3 early. Delayed older sequence cannot overwrite newer accepted observation. Sequence values from another source/scope do not participate. |
| NODE-REQ-104 | CONF-053–058 / V-015/V-058/XSP-V-003 | Retained per-source status observations and effective status projection. | Sequence ordering is evaluated only within one source and scope. When sources conflict without explicit authoritative precedence, effective status is Unknown and both observations remain inspectable to authorized consumers. | Compare source S1 sequence 12 with S2 sequence 3: do not order them numerically. Do not pick last arrival or wall-clock timestamp as undocumented winner. |
| NODE-REQ-105 | CONF-053–058 / V-016/V-059/XSP-V-001/XSP-V-003 | Observation lifecycle-revision binding and current Node lifecycle revision from control plane. | Observation bound to current lifecycle revision may establish scoped availability if other freshness/source/scope conditions pass. | After suspend/reactivate increments lifecycle revision, an otherwise fresh old-revision Online observation cannot establish current availability; effective status remains Unknown until a current-revision observation is accepted. |
| NODE-REQ-106 | CONF-053–058 / V-053/V-056/XSP-V-001/XSP-V-003 | Authoritative lifecycle, role and status event streams plus Common Error Model conflict response. | Identical replay of same event ID/revision/content is idempotent. A new event with valid next revision applies under its own authority ordering. | Reuse lifecycle/role/status event ID or revision with different semantic content: surface `state_conflict`, preserve accepted authoritative state, and do not select winner by arrival order or wall-clock time. Keep event streams and sequence domains independent. |

## 2. Composite Vector V-050 decomposition

V-050 contains multiple independent contracts and must be split into separately reported fixture assertions:
1. tombstone prevents Node ID reuse without retaining personal inventory (REQ-085);
2. extension namespace authority and reserved `pacn:` namespace (REQ-086);
3. exact stable core role identifiers and Gateway/Relay distinction (REQ-087);
4. role identifier grammar and exact comparison/no normalization (REQ-095).

No single pass result may mask another predicate's failure.

## 3. Composite Vector V-051 decomposition

V-051 is a cross-specification scenario bundle, not one Node assertion. Required independent outcomes:
1. portable NodeRef in Capability and Task (REQ-088);
2. Capability cannot mutate Node authority state (REQ-089);
3. non-active lifecycle blocks new Worker eligibility despite stored Capability evidence (REQ-090);
4. submitter PrincipalRef remains distinct from NodeRef (REQ-091);
5. Worker NodeRef remains distinct from Executor identity (REQ-092);
6. lifecycle, role, scoped status, Capability and authorization gates remain separate (REQ-093);
7. lifecycle transition blocks new assignment/launch without claiming existing Attempt stopped (REQ-094).

Task, Capability, Security and Execution own their respective response/state oracles. Node tests must not assert another specification's internal state.

## 4. Composite Vector XSP-V-003 decomposition

XSP-V-003 must assert convergence independently for:
- lifecycle revision stream (REQ-101);
- per-NodeRef/role revision stream (REQ-102);
- per-source/per-scope status sequence stream (REQ-103);
- cross-source conflict behavior (REQ-104);
- lifecycle-revision binding of status observations (REQ-105);
- changed-content event replay conflict (REQ-106).

Permute transport arrival order while preserving each stream's event identity and sequence values. No cross-domain counter comparison is permitted.

## 5. Cross-specification ownership and exact boundaries

- **Node:** NodeRef, lifecycle, role assignment, scoped operational status and Node-owned event ordering.
- **Security:** PrincipalRef, authentication, credential validity, authorization decisions, policy ordering, protected metadata disclosure and security audit.
- **Capability:** capability assertions, provenance, freshness and capability authority; assertions do not create Node role/trust/authorization.
- **Task:** submitter principal reference, Worker NodeRef, Task/Attempt authority and assignment/retry semantics.
- **Execution:** executor identity, launch boundary and process/side-effect evidence.
- **Communication/Profile:** wire-visible NodeRef representation, contract version negotiation, protected message binding and compatibility response.
- **Common Error Model:** category/phase semantics, primary-cause precedence and redaction-safe externally observable error.
- **Identifier contract:** exact syntax and comparison rules used by core and extension role identifiers.

Ordering domains must remain separate: lifecycle revision; role revision per NodeRef/role; status sequence per NodeRef/source/scope; Capability assertion revision; Security decision/revocation order; Task/Attempt sequence; Execution launch/observation order. Numeric values are not cross-comparable.

## 6. Findings and disposition

- **NODE-L2-MAJOR-001 — heartbeat freshness equality:** profile boundary semantics and three-case fixture are still required. V-035/V-059 do not settle the exact threshold equality behavior. Open.
- **NODE-L2-MAJOR-002 — admission provenance:** authoritative admission event predicate is defined in Batch 01; executable fixture and owner approval remain outstanding. Open.
- **NODE-L2-MINOR-001 — denial/audit separation:** state non-mutation and any Security-required denied-operation audit record are separate assertions. Exact audit event and retention behavior must use SEC-REQ-022/023/024 and the selected profile. Open pending fixture.
- No new normative defect is established by this batch. Accepted Node Specification v0.1.13 is not modified.

## 7. Batch result

| Measure | Result |
|---|---:|
| Mandatory requirements reviewed in this batch | 30 |
| Candidate observable predicates defined | 30 |
| Composite vectors decomposed into independent assertions | 3 |
| Requirement-level machine fixtures authored in this batch | 0 |
| Owner-approved criteria | 0 |
| Runtime protocol tests executed | 0 |
| Findings formally closed | 0 |
| Node L2 award | None |

These criteria remain candidate review artifacts. They do not establish implementation conformance or Owner approval.
