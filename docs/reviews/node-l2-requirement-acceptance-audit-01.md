# Node Mandatory Requirement Acceptance Audit — Batch 01

- Audit ID: PACN-NODE-L2-REQ-01
- Date: 2026-12-19
- Normative baseline: Node Specification v0.1.13 (Accepted)
- Inventory baseline: 102 Node Mandatory Requirements from requirement-acceptance-criteria.json
- Scope: NODE-REQ-001–025
- Status: Candidate acceptance criteria; not Owner-approved; not executed against a PACN implementation.

## 1. Acceptance contract

A requirement is accepted only when the test can decide its outcome from an externally observable, authority-owned protocol result, state projection, event, or evidence record. Private database inspection, adapter-local variables, test harness bookkeeping, and self-reported Node metadata are not authoritative evidence.

Each case must identify:
1. the actor and the authority permitted to perform the operation;
2. pre-state and exact trigger/input;
3. the expected externally observable result;
4. the authoritative source of that result;
5. relevant ordering, replay, concurrency, and time rules;
6. positive and negative assertions, including the expected error category/phase where an operation is rejected.

A successful transport response alone is not evidence that an administrative state transition occurred. A denied request may still require a denied-operation audit event under the Security/Audit contract; state non-mutation and audit behavior are separate assertions.

## 2. Requirement-level candidate acceptance criteria

| Requirement | Scenario / Vector | Authoritative observable and source | Positive acceptance predicate | Negative / boundary / error predicate |
|---|---|---|---|---|
| NODE-REQ-001 | CONF-001 / V-001 | Authorized domain Node lookup/list response; stable NodeRef/Node ID projection from the administrative control plane. | Enroll one logical Node, restart it with continuity evidence, and resolve it before/after; the exact Node ID remains unchanged. | A replacement participant without continuity proof must not be returned as the same Node. Reject/withhold identity continuity rather than silently creating an alias. |
| NODE-REQ-002 | CONF-001 / V-017 | Public Node identity/reference projection; no inferred hardware, owner, endpoint, OS, role, or permission fields are permitted by the identifier contract. | Treat an opaque Node ID solely as an identity token; resolution returns identity, not decoded attributes. | Try IDs with suggestive prefixes, embedded labels, or recognizable formats. Consumer must not infer any prohibited attribute; malformed references fail under the identifier/error contract rather than being heuristically decoded. |
| NODE-REQ-003 | CONF-001 / V-007 | Authoritative domain enrollment decision plus retained/revoked Node identity lookup. | Retire/revoke Node ID N; subsequent authorized enrollment of a different logical participant with N is rejected and the tombstone remains sufficient to reserve N. | Retry with same ID after process restart, database compaction, and elapsed time; no reuse. A replacement succeeds only with a distinct Node ID. |
| NODE-REQ-004 | CONF-001 / V-018 | Separate externally queryable Node identity, asset/inventory association, endpoint, process instance, and credential references where exposed. | A single Node represented by multiple processes/endpoints/credentials remains one NodeRef when continuity is established. | Changing a process ID, host association, endpoint, or credential must not create a second Node. Conversely, a distinct administrative identity must not be collapsed merely because it shares a host. |
| NODE-REQ-005 | CONF-001, CONF-017 / V-019 | Before/after authoritative NodeRef lookup and administrative event history. | Independently apply restart, address change, OS update, and credential rotation while preserving continuity; each leaves Node ID unchanged. | Exercise each event separately and in combination. A new Node ID may be issued only through explicit new enrollment/replacement, not as a side effect of these changes. |
| NODE-REQ-006 | CONF-001 / V-020 | Enrollment decision/result and Node registry projection from the domain authority. | When continuity proof is sufficient, existing identity may be resumed subject to lifecycle eligibility. | When only display name, hostname, address, or inventory match exists, observable result is continuity-unverified / enrollment pending or denied; no merge, overwrite, or reactivation occurs. Assert both candidate records remain distinct. |
| NODE-REQ-007 | CONF-005 / V-021 | Domain-authoritative enrollment result and Node registry lookup/list. | Two different domains may independently use the same local Node ID; within one domain, one accepted Node ID resolves to one retained identity. | Submit concurrent or sequential admissions of distinct Nodes with the same Node ID in one domain. At most one is accepted; the other receives a defined conflict outcome. Include retained/revoked records in uniqueness checks. |
| NODE-REQ-008 | CONF-005 / V-002 | Externally exchanged NodeRef payload and receiver-side resolution result. | A federated exchange preserves the originating Administrative Domain ID together with Node ID; receiver resolves the exact pair. | Same bare Node ID from two domains must remain distinct. Missing/stripped domain scope in a portable exchange is rejected as incomplete, not resolved by receiver-local guesswork. Applies only when federation is supported. |
| NODE-REQ-009 | CONF-005 / V-022 | Conformance behavior across valid identifier algorithms/encodings; protocol-visible NodeRef semantics. | Demonstrate conformance with any valid opaque identifier form satisfying uniqueness, stability, and scope. No specific generator, encoding, or authority is required. | Do not fail a conforming implementation solely because it uses a different valid identifier algorithm or textual encoding. Separately malformed or colliding identifiers remain rejectable under other requirements. This is a non-prescriptive acceptance guard, not a mandated algorithm test. |
| NODE-REQ-010 | CONF-001/003/033 / V-003 | Authenticated control-plane enrollment/admission result or authoritative admission event; discovery and inventory adapters are separate evidence sources. | Complete an authorized enrollment. The externally readable admission result/event identifies that the Node was admitted through an authorized process and distinguishes it from a discovery-only or inventory-only observation. | Submit an inventory import or discovery observation without enrollment. It must remain an observed candidate, not an admitted identity. Self-asserted provenance from the Node or adapter-local test state is not acceptable evidence. |
| NODE-REQ-011 | CONF-001/033 / V-023 | Same authoritative admission event/result as REQ-010, exposed through an authorized administrative audit/read interface. | The authoritative record contains enrollment method or administrative action category and authority-assigned event time; its subject is the exact NodeRef admitted. | Missing method/action category, missing authoritative time, wrong NodeRef, or a time supplied only by the Node fails. Replayed or imported metadata cannot overwrite the original admission provenance. |
| NODE-REQ-012 | CONF-001/003/033 / V-024 | Enrollment result, Node identity lookup, and authenticated-vs-inventory classification from the control plane. | An inventory identifier may be linked as inventory metadata while the Node identity is established separately through enrollment. | Attempt to use an imported asset/device identifier as authenticated Node ID without admission proof. No authenticated Node identity or execution authority is created; return a defined enrollment/trust error or retain as inventory-only data. |
| NODE-REQ-013 | CONF-016 / V-025 | Authorized administrative Node record projection with field provenance/authority classification; public/client projection for comparison. | Authoritative identity/lifecycle/role fields are distinguishable from self-reported or imported metadata in the externally visible contract. | Submit conflicting self-reported hostname, role, capability, or metadata. It cannot overwrite authoritative administrative fields or become an authority-bearing value. |
| NODE-REQ-014 | CONF-016/017 / V-025 | Authoritative NodeRef lookup before/after endpoint and asset metadata changes. | Node identity remains keyed by opaque Node ID/NodeRef while address, hostname, MAC, serial, or fingerprint are represented, if at all, only as separate metadata. | Change or collide any listed asset/network attribute; no identity merge, replacement, or reassignment is allowed on that basis. |
| NODE-REQ-015 | CONF-016/029 / V-026 | Portable Node record schema/response and authorized disclosure projection. | A conforming portable Node representation can be created, read, and exchanged without collecting irrelevant personal inventory fields. | Omit irrelevant inventory data and verify core Node operations still succeed. Requests for unrelated personal inventory must not be mandatory preconditions for identity/lifecycle/role/authorization operations. |
| NODE-REQ-016 | CONF-016/029 / V-026 | Ordinary-client response captured at protocol boundary; privileged administrative view tested separately. | Ordinary client can represent and reference the Node without receiving private topology or sensitive hardware identifiers. | Seed private addresses, serials, fingerprints, and topology in controlled test data; ordinary-client responses must omit or redact them. Authorized administrative access is tested under Security, not assumed here. |
| NODE-REQ-017 | CONF-002 / V-027 | Control-plane Node registry, admission state, and authorization decision for a protected execution action. | Discovery may return a candidate observation but only a separately authorized enrollment/authorization path can establish execution eligibility. | Discover a reachable candidate and immediately attempt execution. The decision must deny or remain ineligible; discovery alone cannot create a role, trust, or execution grant. |
| NODE-REQ-018 | CONF-002 / V-027 | Same registry and authorization decision, with inventory source provenance visible. | Inventory presence can be associated with a Node record without creating execution authority. | Import an inventory row and attempt task execution/artifact access/administration using that row alone. No authority is granted. |
| NODE-REQ-019 | CONF-002 / V-027 | Security trust decision and action-specific authorization result; network membership/reachability is only an input observation. | A separately trusted and authorized Node may perform only the action/scope granted by policy. | A reachable Node on a private network without valid trust/authorization remains denied. Network membership cannot substitute for authentication, trust, role, or action policy. |
| NODE-REQ-020 | CONF-002 / V-027 | Registration result plus separate Security/policy authorization decision for each protected action class. | Registration creates an identity record only; subsequent grants are independently authorized. | After registration, independently attempt task execution, artifact access, Node administration, and policy modification with no grants. Each is denied; no implicit permissions are added to the Node record. |
| NODE-REQ-021 | CONF-002 / V-028 | Externally observable authorization decision bound to principal, action, resource, and scope. | A request is allowed only when the decision covers its exact action/resource/scope. | Use a generic trusted=true state or permission for a different action/resource/scope. It must not authorize the request. Assert denied outcome and preserve the underlying Node lifecycle/operational status. |
| NODE-REQ-022 | CONF-002 / V-029 | Administrator/policy-authority enrollment decision response and resulting enrollment state. | Authorized administrator or policy authority can reject or suspend a pending enrollment; response and resulting state identify the target enrollment/NodeRef. | Unauthenticated or unauthorized actor cannot reject/suspend it. Rejection must not be misreported as successful admission; state and audit are separate assertions. |
| NODE-REQ-023 | CONF-002/023 / V-029 | Security-authenticated enrollment exchange and control-plane admission result binding credential subject to NodeRef. | Credential proof issued for Node A admits/authenticates only Node A under the authorized enrollment binding. | Replay or present A's credential while claiming Node B. The request is denied; Node B's identity, trust, and lifecycle remain unchanged. Include concurrent cross-binding attempts. |
| NODE-REQ-024 | CONF-002/007 / V-029 | Security credential status/revocation result and subsequent authentication decision, independent of Node connectivity. | Administrator/policy authority invalidates or withdraws credentials while Node is offline; later use of that credential is rejected. | Disconnect Node before invalidation, then reconnect and retry with old credential. Revocation must still take effect; no online acknowledgement is required. |
| NODE-REQ-025 | CONF-002/007 / V-029 | Authoritative lifecycle state plus Security authentication/trust decision after revocation. | Revoked Node remains non-active and requires the defined new enrollment path. | Reconnect with previously issued credentials, even if cryptographically valid in isolation; the domain must not restore Active or execution eligibility. Assert lifecycle and authorization separately. |

## 3. Findings addressed by this batch

### NODE-L2-MAJOR-002 — enrollment provenance authority binding

The requirement-level oracle is now specified for NODE-REQ-010/011/012:

- authoritative source: control-plane admission result/event, not the Node agent, inventory adapter, fixture harness, or local database inspection;
- mandatory data: exact NodeRef, enrollment method or administrative action category, and authority-assigned event time;
- positive case: authorized enrollment yields an externally readable authoritative admission record;
- negative cases: discovery-only and inventory-only candidates do not yield admitted provenance; self-asserted provenance is ignored; missing/wrong subject or authority time fails;
- provenance is immutable with respect to later imported metadata and replay.

Disposition: **candidate closure criteria defined; finding remains Open until the fixture is authored, validated, and Owner-approved.** This audit does not claim closure.

### Other findings

- NODE-L2-MAJOR-001 (freshness equality) is outside this requirement range and remains Open.
- NODE-L2-MINOR-001 (state non-mutation vs denied-operation audit) is touched by REQ-016/022 but requires Security/Audit contract binding and remains Open.

## 4. Batch result

| Measure | Result |
|---|---:|
| Mandatory requirements reviewed in this batch | 25 |
| Candidate observable predicates defined | 25 |
| Requirement-level machine fixtures authored in this batch | 0 |
| Owner-approved criteria | 0 |
| Runtime protocol tests executed | 0 |
| Findings formally closed | 0 |
| Node L2 award | None |

The criteria above are review-ready candidates. They are not implementation evidence, do not amend the Accepted Node Specification, and must not be treated as owner-approved until explicitly accepted.
