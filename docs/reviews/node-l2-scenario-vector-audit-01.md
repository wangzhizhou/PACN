# Node Specification L2 Scenario / Vector Audit — Batch 01

- Audit ID: `PACN-NODE-L2-SV-01`
- Date: 2026-12-19
- Status: **Batch reviewed; no L2 award**
- Branch: `conformance/phase4-executable-baseline-v4`
- Normative baseline: Node Specification v0.1.13 (Accepted)
- Vector source: Core Semantic Conformance Vectors v1.33.0 (Draft review vectors)
- Scope: NODE-CONF-001–010; NODE-V-001–040
- Method: Individual disposition against actor/authority, preconditions, trigger, state transition, ordering, observable outcome, error/security boundary, and traceability. A `pass` means the scenario/vector is semantically usable as a review case, not that implementation conformance was executed.

## 1. Scenario dispositions

| Scenario | Disposition | L2 review |
|---|---|---|
| NODE-CONF-001 | pass_with_profile_dependency | Authorized enrollment, identity establishment and provenance are distinct and covered by V-017–020, V-023–024. The scenario itself does not name the observable enrollment result or provenance fields; exact credential proof and admission binding belong to Security/Profile. Requirement-level acceptance must assert NodeRef, lifecycle state, provenance category/time, and rejection of an unproven identity. |
| NODE-CONF-002 | pass_with_profile_dependency | Discovery is explicitly non-authoritative; V-003, V-027–029 distinguish discovery, registration, trust, action authorization and credential binding. Profile must bind externally observable denial categories without disclosing downstream Node facts to unauthenticated callers. |
| NODE-CONF-003 | pass | Inventory import is not authenticated identity creation; V-003 and V-024 provide a negative identity-promotion case. Acceptance should inspect the resulting candidate/inventory classification and absence of an enrolled Node identity, not an adapter's private state. |
| NODE-CONF-004 | pass_with_profile_dependency | Registration without Worker role and role-based eligibility are covered by V-004, V-038–040. Need distinct observable role assignment and task-eligibility decision; role alone must not authorize arbitrary execution (V-039). |
| NODE-CONF-005 | pass | Domain-local uniqueness and implementation freedom are separated by V-021 and V-022. Collision must be externally distinguishable; the protocol must not mandate a particular Node ID generation algorithm or textual encoding. |
| NODE-CONF-006 | pass_with_profile_dependency | Proven continuity permits the existing identity; reinstall/replacement and missing credentials require recovery/re-enrollment. V-001, V-019 and V-033 cover the cases. Profile/Security must supply authoritative continuity proof; display labels/endpoints are not proof. |
| NODE-CONF-007 | pass_with_profile_dependency | V-029 covers offline trust withdrawal, credential-to-Node binding and replay after revocation. The Node contract correctly does not prescribe cryptographic mechanics. Acceptance must observe revocation/trust state and authentication rejection, with Security defining the authoritative credential/revocation check. |
| NODE-CONF-008 | pass | V-006 and V-030–032 distinguish blocking new assignment from stopping an existing process, preserve history, require authorized reactivation and make Revoked/Retired terminal. A running Attempt remains a Task/Execution reconciliation concern. |
| NODE-CONF-009 | pass_with_boundary_followup | V-005, V-014–016 and V-034–037 cover scope, stale/missing observations, sequence gaps and lifecycle independence. V-035 tests one millisecond beyond a profile threshold; an explicit equality-at-threshold case should be added to make the inclusive/exclusive boundary machine-decidable. |
| NODE-CONF-010 | pass | V-004 and V-038 directly test Online without Worker role; operational responsiveness cannot imply role assignment or task eligibility. |

## 2. Vector-by-vector dispositions

### Initial vectors NODE-V-001–016

| Vector | Disposition | Review note |
|---|---|---|
| NODE-V-001 | pass | Restart with proven continuity preserves Node ID; does not define proof mechanism, correctly delegated to Security/Profile. |
| NODE-V-002 | pass | Domain-scoped identity is preserved; portable comparison must use NodeRef, not bare Node ID. |
| NODE-V-003 | pass | Discovery/inventory cannot create execution authority; covers multiple protected actions. |
| NODE-V-004 | pass | Active + Online without Worker role/authorization is ineligible; separates status from permission. |
| NODE-V-005 | pass | Worker and Storage observations are scoped and non-transitive. |
| NODE-V-006 | pass | Suspension blocks new work without asserting process termination. |
| NODE-V-007 | pass | Retired identity cannot be reused; replacement needs a new Node ID and retained tombstone. |
| NODE-V-008 | pass | Co-resident logical Nodes retain independent identity and authorization boundaries. |
| NODE-V-009 | pass | Gateway and Relay remain distinct role identifiers and assignments. |
| NODE-V-010 | pass | Cross-domain collision is resolved by both NodeRef components. |
| NODE-V-011 | pass | Missing lifecycle predecessor causes buffering; arrival order cannot advance state. |
| NODE-V-012 | pass | Stale role assignment cannot reverse accepted removal. |
| NODE-V-013 | pass | Reused role revision/event ID with different content yields state_conflict. |
| NODE-V-014 | pass | Per-source/per-scope status sequence gap is buffered; no stale rollback. |
| NODE-V-015 | pass | Conflicting sources without precedence yield Unknown, not arbitrary winner. |
| NODE-V-016 | pass | Pre-transition status cannot establish post-reactivation availability. |

### Detailed vectors NODE-V-017–040

| Vector | Disposition | Review note |
|---|---|---|
| NODE-V-017 | pass | Opaque Node ID is not a source of hardware, owner, endpoint, OS, role or permission inference. |
| NODE-V-018 | pass | Correctly separates logical Node, host, process, endpoint and credentials. |
| NODE-V-019 | pass | Restart, IP/OS change and credential rotation do not independently create identity; continuity is explicit. |
| NODE-V-020 | pass | Insufficient continuity evidence must not merge, reactivate or overwrite identity; descriptive matches are rejected as proof. |
| NODE-V-021 | pass | Same-domain active/retained ID collision is rejected; retained identity reserves the identifier. |
| NODE-V-022 | pass | Avoids over-constraining ID generation/encoding; tests implementation independence. |
| NODE-V-023 | pass_with_observable_detail | Provenance method/action category and time are required. Acceptance still needs an externally readable provenance projection and tamper/authority source, not merely a private audit row. |
| NODE-V-024 | pass | Imported inventory remains candidate data without enrollment/authentication proof. |
| NODE-V-025 | pass | Authority and provenance remain distinct; hostname/MAC/serial/fingerprint are not stable identity. |
| NODE-V-026 | pass | Data minimization and topology non-disclosure are explicit; test should compare authorized response projection and ensure secrets are absent from output/log evidence. |
| NODE-V-027 | pass_with_security_dependency | Discovery, inventory, private-network reachability and registration grant no authority. Each requested action needs its own authorization decision; Security owns exact principal and policy evidence. |
| NODE-V-028 | pass | General trust does not imply unrestricted authorization; action/resource/scope must be evaluated independently. |
| NODE-V-029 | pass_with_security_dependency | Covers reject/suspend, cross-Node credential substitution, offline invalidation and replay after revocation. The fixture must pin the Security-defined revocation linearization point and distinguish an authentication failure from lifecycle denial. |
| NODE-V-030 | pass | Active → Retired is a permitted transition, but acceptance requires authorized actor/policy attribution; event revision/predecessor is the authoritative ordering. |
| NODE-V-031 | pass | Suspended/Revoked/Retired blocks new assignment/launch while leaving in-flight process state unresolved. Task/Execution owns reconciliation. |
| NODE-V-032 | pass | History, authorized reactivation, required revalidation and terminal Revoked/Retired semantics are tested. |
| NODE-V-033 | pass | Recovery distinguishes proven continuity, lost credentials, and descriptive-only matching. |
| NODE-V-034 | pass | Heartbeat absence does not change lifecycle or prove process termination. |
| NODE-V-035 | needs_boundary_companion | Fixed clock and threshold make stale outcome reproducible; 30,001 ms tests just beyond threshold. Add exactly 30,000 ms and 29,999 ms companions to determine equality semantics and avoid an implementation-defined boundary. |
| NODE-V-036 | pass | Correctly leaves heartbeat threshold configurable by profile; no universal timeout is invented. |
| NODE-V-037 | pass | Communication degradation and administrative disablement remain separate facts. The fixture should assert both state projections, not only a combined display label. |
| NODE-V-038 | pass | Self-assigned Worker role is ignored; role assignment authority and capability evidence are separate. |
| NODE-V-039 | pass | Worker/Storage role is not blanket task authorization; task class, executor, limits and principal authorization remain separate gates. |
| NODE-V-040 | pass | Client role has no implicit administrative authority; role removal preserves Node identity and does not mutate capability assertions. |

## 3. Findings and required follow-up

### NODE-L2-MAJOR-001 — heartbeat freshness equality is not demonstrated

- Affected: NODE-CONF-009, NODE-V-035, NODE-V-036; NODE-REQ-038/039/042 as applicable.
- Evidence: The vector tests 30,001 ms against a 30,000 ms threshold, but no Node vector in this batch establishes the exact-equality result.
- Risk: Independent implementations may disagree at the freshness boundary.
- Required closure: Add 29,999 ms / 30,000 ms / 30,001 ms cases with a fixed decision instant and an explicit expected status for each. Confirm whether the accepted Node contract already defines equality; if it does, vectors must encode that rule without changing the normative text.
- Status: Open; vector clarification first. No normative amendment proposed yet.

### NODE-L2-MAJOR-002 — admission provenance acceptance observable needs authority binding

- Affected: NODE-CONF-001, NODE-V-023; NODE-REQ-010/011.
- Evidence: The vector says to retain provenance but does not identify the externally observable authoritative provenance record or distinguish its creation authority from an adapter assertion.
- Risk: A test could pass using untrusted self-reported metadata or private test bookkeeping.
- Required closure: Requirement-level predicate must read an authenticated control-plane admission result/event containing the enrollment method/action category and authoritative time, and include a negative case where inventory import or self-asserted provenance is rejected.
- Status: Open; acceptance-criteria/fixture design issue, not yet a proven normative defect.

### NODE-L2-MINOR-001 — denial and audit semantics need explicit separation

- Affected: NODE-V-026/029/030 and NODE-CONF-016/027/029.
- Evidence: Some cases combine data minimization, denial and audit inspection; an unauthorized attempt must not be represented as a successful mutation, while security audit requirements may still require recording a denied administrative attempt.
- Risk: Fixtures may conflate "no state mutation" with "no audit event".
- Required closure: Assert unchanged authoritative Node state separately from a correctly classified, secret-free denied-operation audit event where the Security/Audit contract requires one.
- Status: Open clarification in fixture predicates; no normative change proposed.

## 4. Cross-specification boundaries checked

- Security owns principal identity, authentication evidence, credential lifecycle/rotation, authorization decisions, and protected diagnostic disclosure.
- Task/Execution own Attempt launch, in-flight execution, cancellation/reconciliation and side-effect uncertainty after Node suspension/revocation.
- Capability owns capability assertion semantics; Node role or operational status cannot be inferred from capability values.
- Profile/Communication must bind any wire-visible NodeRef encoding, error category/phase, and compatibility response.
- Node lifecycle revision ordering, role revision ordering, and status-source sequence ordering are separate authority domains; their counters MUST NOT be compared across domains.

## 5. Batch result

| Measure | Result |
|---|---:|
| Scenarios individually reviewed | 10/58 |
| Vectors individually reviewed | 40/62 |
| Pass / pass with dependency or follow-up | 39 |
| Needs explicit boundary companion | 1 |
| Open Major findings | 2 |
| Open Minor findings | 1 |
| Runtime protocol tests executed | 0 |
| L2 award | None |

This batch is a semantic review artifact only. It does not alter the Accepted Node Specification v0.1.13, does not accept Core Vectors v1.33.0, and does not establish implementation conformance.
