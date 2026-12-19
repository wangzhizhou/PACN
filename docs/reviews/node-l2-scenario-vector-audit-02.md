# Node Specification L2 Scenario / Vector Audit — Batch 02

- Audit ID: `PACN-NODE-L2-SV-02`
- Date: 2026-12-19
- Status: **Complete for assigned Scenario / Vector inventory; no L2 award**
- Branch: `conformance/phase4-executable-baseline-v4`
- Normative baseline: Node Specification v0.1.13 (Accepted)
- Vector source: Core Semantic Conformance Vectors v1.33.0 (Draft review vectors)
- Scope: NODE-CONF-011–058; NODE-V-041–062
- Method: Individual semantic review against actor/authority, preconditions, trigger, state transition, ordering, observable outcome, error/security boundary, and requirement traceability. A passing disposition means the case is semantically usable as a review case; it is not implementation conformance.

## 1. Scenario-by-scenario dispositions

| Scenario | Disposition | Review note |
|---|---|---|
| NODE-CONF-011 | pass | Self-advertised roles do not establish assigned roles or authority; V-038/V-047/V-050 provide negative coverage. |
| NODE-CONF-012 | pass | Multiple roles are independently assigned and authorized; V-009 and V-060 preserve role separation. |
| NODE-CONF-013 | pass | Removing one role does not delete or suspend Node identity or mutate other roles; V-040/V-060. |
| NODE-CONF-014 | pass_with_error_binding | Invalid lifecycle transition is rejected; V-061 gives terminal-state negative coverage. Bind the externally visible error to Common Error Model category/phase. |
| NODE-CONF-015 | pass_with_profile_dependency | Required-version negotiation fails explicitly without downgrade; V-042. Concrete negotiated version/feature tuples belong to the selected Profile/Communication binding. |
| NODE-CONF-016 | pass_with_security_dependency | Unauthorized sensitive inventory access is denied and protected data/secrets are not disclosed; V-026/V-043/V-045. |
| NODE-CONF-017 | pass | Hostname/address changes do not create or merge identity; V-019/V-033. |
| NODE-CONF-018 | pass | Retired Node ID remains reserved by a minimal tombstone; V-007/V-050. |
| NODE-CONF-019 | pass_with_security_dependency | Multiple services share one Node identity absent an independently administered Node boundary; component principals remain a Security concern; V-041. |
| NODE-CONF-020 | pass_with_security_dependency | Independently enrolled co-resident Nodes retain distinct identity/policy boundaries; V-041. Process separation alone is not proof of isolation. |
| NODE-CONF-021 | pass | Scoped operational responsiveness remains distinct from role/policy eligibility; V-048. |
| NODE-CONF-022 | pass_with_security_dependency | Authenticated client submitter remains a principal, not a Worker/Node; V-049/V-051. |
| NODE-CONF-023 | pass_with_security_dependency | Client/service credentials cannot prove Node identity without separately authorized binding; V-049. |
| NODE-CONF-024 | pass_with_security_dependency | Credential invalidation is mandatory; rotation is recommended; old credentials cannot restore trust. V-044/V-046. |
| NODE-CONF-025 | pass_with_security_dependency | Co-residence does not transfer one Node's authority to another; V-041/V-051. |
| NODE-CONF-026 | pass_with_profile_dependency | Optional metadata, unknown mandatory fields and unsupported required semantics are distinguished; V-042. Profile determines concrete wire-visible binding. |
| NODE-CONF-027 | pass_with_security_dependency | Authenticated actor without administrative authority cannot mutate lifecycle or roles; V-062. |
| NODE-CONF-028 | pass_with_error_model_dependency | Unknown Node, stale status, missing trust, denied authorization and invalid lifecycle remain fail-closed and distinguishable; V-043. |
| NODE-CONF-029 | pass_with_security_dependency | Unauthorized metadata and secret disclosure are prevented; audit output is governed by Security/Audit policy; V-043/V-045/V-046. |
| NODE-CONF-030 | pass | Advertised role/capability/hostname/inventory claims do not create authority; V-047/V-050. |
| NODE-CONF-031 | pass_with_profile_dependency | Cross-domain references preserve origin scope; unsupported federation does not make bare Node IDs globally unique; V-052. |
| NODE-CONF-032 | pass | Core Node operation does not require an external inventory provider; V-041. |
| NODE-CONF-033 | pass_with_security_dependency | Imported identifiers remain advisory absent authorized identity proof; V-003/V-024/V-041. |
| NODE-CONF-034 | pass_with_profile_dependency | Unsupported protocol behavior is a compatibility outcome, not unavailability/authorization denial; V-042/V-043. |
| NODE-CONF-035 | pass | Personal inventory may be removed while a minimal non-sensitive non-reusable ID tombstone remains; V-050. |
| NODE-CONF-036 | pass_with_profile_dependency | Unknown/undefined extension role grants no authority; namespace ownership/delegation must be profile-defined; V-050. |
| NODE-CONF-037 | pass | Exact core role identifiers survive localized display labels; Gateway and Relay remain distinct; V-050. |
| NODE-CONF-038 | pass_with_profile_dependency | Reserved `pacn:` namespace cannot be extended; extension namespace authority and semantics are explicitly controlled; V-050. |
| NODE-CONF-039 | pass | Per-scope observations and derived aggregate remain separate; V-048. |
| NODE-CONF-040 | pass_with_error_model_dependency | Lifecycle denial, missing role and action authorization denial remain distinct and are not operational Unavailable; V-043. |
| NODE-CONF-041 | pass_with_profile_dependency | Capability/Task portable references preserve NodeRef scope; V-051/V-052. |
| NODE-CONF-042 | pass_with_capability_dependency | Capability values cannot mutate role, lifecycle, trust or authorization; V-051. |
| NODE-CONF-043 | pass_with_capability_dependency | Historical assertions from suspended/revoked/retired Nodes cannot establish current Worker eligibility; V-051. |
| NODE-CONF-044 | pass_with_security_dependency | Task submitter principal category and identity scope remain Security-defined; V-049/V-051. |
| NODE-CONF-045 | pass_with_task_dependency | Worker NodeRef and executor identity remain distinct in Task data; V-051. |
| NODE-CONF-046 | pass_with_task_dependency | Suspension blocks new assignment/launch without claiming an in-flight Attempt or side effects stopped; V-006/V-051. |
| NODE-CONF-047 | pass | Malformed/case/normalization variants are rejected; exact role identifiers are preserved; V-050. |
| NODE-CONF-048 | pass | Same bare Node ID in different domains resolves to distinct NodeRefs; V-010/V-052. |
| NODE-CONF-049 | pass | Portable NodeRef missing Administrative Domain ID is incomplete and rejected; V-052. |
| NODE-CONF-050 | pass | Bare Node ID is permitted only in explicit, unambiguous local context; exports use complete NodeRef; V-052. |
| NODE-CONF-051 | pass | Exact pair (Administrative Domain ID, Node ID) identifies the same Node across components; V-052. |
| NODE-CONF-052 | pass_with_error_model_dependency | Authentication, lifecycle, role, authorization and scoped availability map to distinct Common Error Model categories; V-043. |
| NODE-CONF-053 | pass | Lifecycle predecessor gaps are buffered and later applied in revision order; V-054. |
| NODE-CONF-054 | pass | Delayed role assignment cannot undo a newer removal in the same NodeRef/role ordering domain; V-055. |
| NODE-CONF-055 | pass | Reused role event ID/revision with changed content yields state_conflict; V-056. |
| NODE-CONF-056 | pass | Status sequence gaps are buffered within the same source/scope; V-057. |
| NODE-CONF-057 | pass | Conflicting status sources without declared precedence yield Unknown; sequence values are not cross-compared; V-058. |
| NODE-CONF-058 | pass | Observation tied to an earlier lifecycle revision cannot establish current availability after suspend/reactivate; V-059. |

## 2. Vector-by-vector dispositions

| Vector | Disposition | Review note |
|---|---|---|
| NODE-V-041 | pass_with_decomposition_followup | Correctly preserves Node/host/process/service/principal/inventory boundaries. It bundles multiple requirements and scenarios; acceptance fixtures must assert each observable independently so one successful branch cannot mask another failure. NODE-REQ-055's SHOULD strength must not be upgraded into a universal MUST. |
| NODE-V-042 | pass_with_profile_binding | Version negotiation, optional metadata and required-semantic rejection are correct. Machine fixtures still need concrete supported/unsupported version and feature combinations from the selected Profile/Communication binding. |
| NODE-V-043 | pass_with_error_mapping_followup | Correctly separates authentication, trust, lifecycle, role, authorization and availability failures and protects secrets. Add a per-input expected Common Error Model category/phase matrix; prose saying outcomes remain distinct is not by itself a complete executable oracle. |
| NODE-V-044 | pass | Correctly distinguishes mandatory credential invalidation from recommended rotation; invalidated credentials cannot authenticate. |
| NODE-V-045 | pass | Separates authorized administrative disclosure from portable identity minimization; private addresses, serials, fingerprints, personal inventory and credentials are not required portable fields. |
| NODE-V-046 | pass_with_audit_predicate_followup | Correct audit scope and secret exclusion. Fixture must pin configured retention policy/time boundary and assert event classification/authority without requiring secrets in audit evidence. |
| NODE-V-047 | pass | Self-advertised role/capability/hostname/inventory cannot establish identity, trust, role or authorization. |
| NODE-V-048 | pass | Correctly scopes Control Plane, Worker and Storage observations; aggregate is derived and cannot substitute for role/policy eligibility. |
| NODE-V-049 | pass | Client/Agent and service principals remain distinct from Node identity; explicit separately authorized binding is required. |
| NODE-V-050 | pass_with_decomposition_followup | Covers tombstone, role namespace, malformed identifiers and display-name localization correctly, but bundles unrelated predicates; fixtures must report separate outcomes for reuse, namespace, syntax and exact core-role identifiers. |
| NODE-V-051 | pass_with_decomposition_followup | Cross-spec boundaries are directionally correct: NodeRef, principal, Worker, executor, capability, lifecycle and in-flight Attempt remain distinct. It is a composite vector over seven requirements and nine scenarios; acceptance must expose separate predicates and preserve each owning specification's authority. |
| NODE-V-052 | pass | Complete NodeRef pair, cross-domain collision, incomplete portable reference and local bare-ID exception are unambiguous. |
| NODE-V-053 | pass_with_specific_vector_followup | Correctly asserts same event ID/revision with changed semantics yields state_conflict. V-054–059 provide the necessary lifecycle/role/status-specific ordering cases; do not use V-053 as a substitute for those domain-specific cases. |
| NODE-V-054 | pass | Lifecycle revision gap is buffered; after predecessor arrives, transitions apply in predecessor order, not arrival order. |
| NODE-V-055 | pass | Role revision is scoped to NodeRef/role pair; delayed older assignment cannot restore a removed role. |
| NODE-V-056 | pass | Same role event ID/revision with changed content yields state_conflict and preserves accepted state. |
| NODE-V-057 | pass | Same-source/scope status sequence gap is buffered; final state follows sequence order. |
| NODE-V-058 | pass | Sequence values from different status sources are not compared; unresolved source conflict produces Unknown while retaining source observations. |
| NODE-V-059 | pass | Freshness age alone does not override lifecycle-revision binding; only a current-revision observation can establish current availability. |
| NODE-V-060 | pass | Multiple roles are independent; removing Storage Endpoint leaves Node identity and Worker role intact. |
| NODE-V-061 | pass | Revoked is terminal for the Node ID; attempted Revoked-to-Active transition is rejected and state remains Revoked. |
| NODE-V-062 | pass_with_security_audit_followup | Unauthorized authenticated actor cannot mutate lifecycle or role. Assert unchanged authoritative state separately from any denied-operation audit event required by Security/Audit policy; never interpret an audit record as successful mutation. |

## 3. Findings and follow-up

### Existing findings retained from Batch 01

- **NODE-L2-MAJOR-001 — heartbeat freshness equality is not demonstrated.** V-035 covers 30,001 ms over a 30,000 ms threshold but no 29,999 ms / 30,000 ms / 30,001 ms triad. NODE-REQ-039 requires Unknown when evidence is stale but the accepted Node specification does not state the exact equality rule in this section. Add a fixed-decision-instant boundary triad and resolve the inclusive/exclusive boundary at the normative/profile owner before claiming deterministic interoperability. Status: Open.
- **NODE-L2-MAJOR-002 — admission provenance acceptance observable needs authority binding.** V-023 requires method/action category and time but does not identify the externally observable authoritative provenance projection or its source authority. Add a trusted control-plane admission result/event predicate and reject inventory-import/self-asserted provenance. Status: Open.
- **NODE-L2-MINOR-001 — denial and audit semantics need explicit separation.** Unchanged authoritative state and any Security-required denied-operation audit event are separate assertions. No audit entry may imply a successful mutation; no-state-change must not be interpreted as no audit event. Status: Open.

### Additional batch observations (fixture-readiness follow-ups; not new normative defects)

1. **Composite vector decomposition:** V-041, V-050 and V-051 cover several independently testable requirements. Keep them as scenario bundles if useful, but acceptance fixtures must expose each required observable independently and identify partial failures.
2. **Compatibility/error oracle binding:** V-042/V-043 need concrete Profile version/feature cases and an explicit per-failure Common Error Model category/phase expectation.
3. **Audit oracle binding:** V-046/V-062 need configured retention and event-classification predicates, while keeping secrets out of audit evidence and separating denied attempts from successful state mutation.
4. **Normative strength preservation:** V-041 must preserve NODE-REQ-055's SHOULD level; fixture design must not silently turn a recommendation into a universal MUST.

No additional normative defect is established by this batch. No Node Specification amendment is proposed.

## 4. Cross-specification boundary check

- Security owns principal identity, authentication evidence, credential invalidation/rotation, authorization and protected disclosure.
- Task owns Task submitter/Worker/Executor relationships, Attempt launch and in-flight reconciliation after Node lifecycle changes.
- Capability owns capability assertion semantics; assertions cannot mutate Node identity, role, lifecycle, trust or authorization.
- Communication/Profile own concrete version negotiation, wire-visible NodeRef and externally visible error category/phase bindings.
- Audit/retention policy owns exact audit event requirements and retention boundaries.
- Lifecycle revision, role revision and per-source/per-scope status sequence are separate ordering domains; values MUST NOT be compared across them.

## 5. Batch result

| Measure | Result |
|---|---:|
| Scenarios individually reviewed in this batch | 48/48 |
| Vectors individually reviewed in this batch | 22/22 |
| Cumulative Node scenarios reviewed | 58/58 |
| Cumulative Node vectors reviewed | 62/62 |
| Existing Open Major findings | 2 |
| Existing Open Minor findings | 1 |
| New normative defects established | 0 |
| Runtime protocol tests executed by this semantic audit | 0 |
| L2 award | None |

This completes the individual semantic review of all 58 Node scenarios and 62 Node vectors against the Accepted Node Specification v0.1.13 and Draft Core Semantic Conformance Vectors v1.33.0. It does not accept the Draft vector document, execute a PACN implementation, close the three existing findings, or establish L2/full-conformance/interoperability.
