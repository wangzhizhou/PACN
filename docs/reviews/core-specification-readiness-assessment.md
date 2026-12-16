# PACN Core Specification Readiness Assessment

- Review ID: PACN-CORE-READINESS-2026-12-17
- Version: 0.1.13
- Date: 2026-12-17
- Status: **Initial evidence-based assessment — owner review pending**
- Governance basis: [Specification Readiness and Acceptance](../governance/specification-readiness-and-acceptance.md)
- Scope: Node v0.1.13, Capability v0.1.8, Task v0.1.13, Common Error Model v0.1.2
- Method: Normative text, scenario tables, acceptance checklists, requirement traceability, semantic vectors, and existing review records. No Runtime or executable fixture was run.

## 1. Decision summary

The four core Specifications form a coherent semantic design baseline with complete structural requirement/scenario/vector traceability. Their scenario semantics, cross-contract authority hand-offs, and security boundaries are **not yet demonstrated to meet L2 Independent Implementation Ready**.

This assessment does not reject the designs. It separates what is already specified from what still needs evidence before the owner should freeze the contracts.

| Specification | Design assessment | L2 assessment | Owner acceptance |
|---|---|---|---|
| Node v0.1.13 | L1 candidate; targeted closure review required | Not demonstrated | Pending |
| Capability v0.1.8 | L1 candidate; targeted test-precision review required | Not demonstrated | Pending |
| Task v0.1.13 | L1 candidate; targeted profile-boundary review required | Not demonstrated | Pending |
| Common Error Model v0.1.2 | L1 candidate; mapping precision review required | Not demonstrated | Pending |

No Specification is promoted to L1 or L2 by this assessment. The L1 candidate label means the document has the expected design structure and coherent semantics in the reviewed areas; it is not a formal level award.

## 2. Evidence baseline

| Measure | Current evidence |
|---|---:|
| Normative requirements | 377 |
| Specification conformance scenarios | 221 |
| Human-readable semantic vectors | 209 |
| Requirements with scenario references | 377 / 377 |
| Requirements with vector references in the matrix | 377 / 377 |
| Scenarios referenced by at least one semantic vector | 221 / 221 |
| Detailed vector blocks with all six structural fields | 105 / 105 |
| Compact vector rows with input, expected result, and requirement IDs | 104 / 104 |
| Scenario semantic-quality dispositions completed | 0 / 221 |
| Scenarios not yet referenced by a semantic vector | 0 |
| Machine-executable fixtures demonstrated by this review | 0 |
| Runtime implementation conformance runs | 0 |
| Independent implementation pairs tested | 0 |

The matrix proves reference traceability only. The 209 semantic vectors are human-readable design artifacts, not executed fixtures. Neither figure establishes L2 or L3.

## 3. Six-dimension assessment

| Dimension | Node | Capability | Task | Common Error |
|---|---|---|---|---|
| Scope and authority | PASS candidate | PASS candidate | PASS candidate | PASS candidate |
| Semantic determinism | Targeted review | Targeted review | Targeted review | Targeted review |
| Lifecycle and failure | Targeted review | Targeted review | Targeted review | Targeted review |
| Security and privacy | Cross-contract hand-off review | Disclosure/matching boundary review | Authorization/retry/reconciliation hand-off review | Cause disclosure/redaction review |
| Conformance verifiability | Scenario precision audit | Scenario precision audit | Scenario precision audit | Scenario precision audit |
| Implementation independence | PASS candidate | PASS candidate | PASS candidate | PASS candidate |

"Targeted review" means evidence is present but not yet checked requirement-by-requirement against the scenario quality rules in the governance document. It is not a pass.

## 4. Specification-specific observations

### 4.1 Node v0.1.13

Strengths:
- Logical Node identity is clearly separated from physical assets, processes, endpoints, credentials, and principals.
- Administrative lifecycle is separated from operational status.
- Role assignment, scoped status, identity tombstones, and recovery boundaries are described.
- 106 requirements and 58 scenarios have traceability; the G1 review found no new cross-contract contradiction.

Required L2 checks:
- Audit every lifecycle and role transition for actor/authority, precondition, ordering token, resulting state, and rejection behavior.
- Verify stale lifecycle/role/status events and concurrent administrative changes have complete, independently testable outcomes.
- Verify recovery paths distinguish continuity proof from creation of a new Node identity.
- Ensure all scenarios that mention profile-defined role behavior state the profile preconditions and do not imply unknown roles grant authority.
- Review the complete acceptance checklist against actual requirement and scenario evidence; checked design decisions in §16 are not acceptance of the whole Specification.

Preliminary disposition: no specific new blocker identified in this pass; L2 remains unproven pending the targeted audit.

### 4.2 Capability v0.1.8

Strengths:
- Inventory facts, runtime observations, and execution policy are separate semantic classes.
- Capability evidence is not authorization or reservation.
- Provenance, typed values, state/absence distinctions, freshness, matching, namespace ownership, and definition-version compatibility are covered.
- 98 requirements and 55 scenarios are traceable.

Required L2 checks:
- Audit every base predicate/operator and value type for exact inputs, type/unit behavior, boundary values, and deterministic result.
- Audit freshness rules for fixed decision instants, expiry equality, missing timestamps, clock uncertainty, and stale evidence. CAP-REQ-024's implementation-defined freshness option is acceptable only where the observation is explicitly unsuitable for bounded-freshness decisions.
- Confirm every \`unknown\`, \`unsupported\`, \`unavailable\`, \`invalid\`, \`indeterminate\`, and \`not_authorized\` path remains distinguishable and maps consistently to Common Error Model.
- Confirm conflicts among provenance/authority sources have deterministic or explicitly indeterminate outcomes.
- Separate catalogue/namespace governance questions that can be deferred from any unresolved behavior that affects core matching.

Preliminary disposition: no contradiction identified in the reviewed structure; objective test precision and edge-case coverage still require audit.

### 4.3 Task v0.1.13

Strengths:
- Task and Attempt identities and lifecycles are separate.
- Submission idempotency, event ordering, cancellation/completion races, retry constraints, lost-attempt reconciliation, unknown outcomes, and Claim/Lease semantics are explicit.
- Claim expiry uses the half-open interval \`[start, expiry)\`; renewal and revocation are serialized by one Claim Authority; launch validation fails closed under declared time uncertainty.
- 151 requirements and 96 scenarios are traceable.

Required L2 checks:
- Resolve the minimum MVP profile contract for resource budgets, requested/reserved/enforced values, deadline defaults, and idempotency retention without adding a general-purpose resource model.
- Define the minimum reconciliation authority/evidence contract with Security and Execution; until then, unknown outcomes must remain unknown and unsafe retries must remain prohibited.
- Audit all Task/Attempt aggregate transitions and multi-attempt combinations against exact event sequences and terminal outcomes.
- Define deterministic acceptance ordering and supersession for reconciliation records, including duplicate identity/content conflicts, concurrent successors, and late Worker evidence.
- Verify the profile-defined Claim Authority/time mechanism preserves the normative linearization and expiry invariants.
- Check cancellation, revocation, process termination, and external side-effect boundaries against the forthcoming Execution/Security contracts.

Preliminary disposition: Claim/Lease, reconciliation ordering, aggregate state, and timeout evidence semantics have been clarified in Task v0.1.13. Security must still define the authorized reconciliation principals and Task authority admission boundary. System-contract hand-offs and the MVP profile minimum remain L2 gates.

### 4.4 Common Error Model v0.1.2

Strengths:
- Error categories are distinct from Task/Attempt result outcomes.
- Primary-cause precedence, phase ordering, extension preservation, retryability separation, and privacy redaction are addressed.
- 22 requirements and 12 scenarios are traceable.

Required L2 checks:
- Resolve each source-contract operation to one exact primary category; scenario wording must not leave alternatives unless the source contract explicitly selects the branch.
- Verify the validation-phase ordering and same-phase tie-break are complete for every MVP operation, including the later Security, Scheduling, Execution, Communication, and Artifact boundaries.
- Ensure error detail/secondary-cause redaction never leaks protected existence or data and does not change the primary semantic category.
- Review every error category for a deterministic distinction from neighboring categories under identical supplied evidence.
- Check retryability is never inferred from category alone and \`outcome_unknown\` never acts as an automatic retry signal.

Preliminary disposition: coherent initial taxonomy; final mapping precision depends on the five system Specifications and targeted scenario review.

## 5. Cross-contract findings to close before L2

| ID | Finding | Required evidence | Severity |
|---|---|---|---|
| CORE-L2-01 | Some scenario tables are concise summaries rather than fully instantiated test cases | Scenario audit identifies where fixed inputs, state, ordering, and forbidden outcomes are needed; complex cases have vectors | Major until audited |
| CORE-L2-02 | System-contract hand-offs are intentionally deferred but not yet all bounded by an accepted MVP profile | Security/Scheduling/Execution/Communication/Artifact contracts define the minimum authority and failure boundaries without changing core semantics | Major for end-to-end MVP; not a reason to block a core-only L2 rule whose hand-off is already explicit |
| CORE-L2-03 | Coverage matrix records references, not test quality or execution | Add a separate scenario-quality disposition; preserve distinct reference/design/fixture/execution measures | Major for claiming L2 based only on matrix |
| CORE-L2-04 | Error mappings will gain new cases as system contracts are written | Cross-contract mapping table and exact expected category for each mandatory operation | Major for the complete MVP contract set |
| CORE-L2-05 | Same-phase primary-cause ordering had no dedicated semantic vector, despite ERR-CONF-011 specifying a deterministic tie-break | Added ERR-V-016 with two same-phase causes, both arrival orders, exact primary category, and sorted secondary cause | Closed by vector design; execution remains pending |
| CORE-L2-06 | NODE-CONF-009 allowed heartbeat timeout to produce Unknown or Unavailable, although NODE-REQ-037/039 and NODE-V-034/035 require absence/staleness to remain Unknown and not prove process termination | Node v0.1.13 now fixes the scenario outcome to Unknown for the affected scope, with lifecycle unchanged and no inference of Unavailable/stopped | Closed by scenario clarification; execution remains pending |
| CORE-L2-07 | CAP-CONF-024 left unknown mandatory identifiers with an ambiguous unsupported/compatibility outcome, and CAP-CONF-051 did not forbid fallback to a different supported definition version despite CAP-REQ-067/094 | Capability v0.1.8 fixes the scenario to invalid_requirement; Common Error Model v0.1.2 separates unsupported PACN Specification version from unsupported Capability definition version | Closed by scenario and cross-error mapping clarification; execution remains pending |

Two concrete scenario-level ambiguities were found and corrected in the revised contract versions. No remaining normative contradiction is declared by this targeted pass. The findings are evidence and completeness gates, not instructions to expand the architecture.

### 5.1 Task reconciliation finding — CORE-L2-08

The prior Task contract required append-only reconciliation records with revision/sequence and supersession references, but did not define a single effective-head rule for concurrent supersession, conflicting record-ID/sequence reuse, or late Worker evidence that contradicts an accepted reconciliation decision. Two independent implementations could therefore derive different effective outcomes.

**Disposition:** Closed at the Task semantic-contract level in Task v0.1.11. The Task authority now assigns a strictly increasing per-Attempt accepted-record sequence; duplicate identity/content semantics are explicit; supersession must extend the current head as one linear chain; stale/forked successors are rejected; late Worker events are evidence only and require an authorized superseding record to change the conclusion. TASK-CONF-089–092 and TASK-V-057–060 provide exact cases. Security-owned authority authorization remains a cross-specification dependency and is not claimed closed.

### 5.2 Task aggregate-state finding — CORE-L2-09

A separate aggregate-state audit found that Task exposed an `assigned` state but Section 7.4 did not define when a current pre-execution Attempt (created, claimed, or preparing) produced that aggregate state. Independent implementations could leave such a Task queued or prematurely report running.

**Disposition:** Closed at the Task semantic-contract level. Task v0.1.11 now defines the `assigned` aggregate condition and precedence, with TASK-REQ-151, TASK-CONF-093 and TASK-V-061. The Task state is assigned until an Attempt may be executing; unresolved Attempts and higher-precedence conditions retain their defined precedence.

### 5.3 Task aggregate terminal-evidence finding — CORE-L2-10

The aggregate review found that `running` could be read as including a lost Attempt whose process might still be executing, while `unknown` was intended for a lost Attempt with unresolved outcome. It also found that the reconciliation outcome set could not express a lost Attempt later proven to have ended through an enforced execution timeout, and the transition table omitted assigned → failed after definitive pre-execution rejection with retries exhausted.

**Disposition:** Closed at the Task semantic-contract level in Task v0.1.12. `running` now means an Attempt remains in the `running` state; lost-only uncertainty yields `unknown`; an accepted `confirmed_timed_out` record has an explicit evidence contract; and the missing assigned → failed and unknown/manual_review → timed_out transitions are defined. Added TASK-CONF-094–096 and TASK-V-062–064. These remain human-readable vectors, not executed fixtures.

### 5.4 Node event-ordering vector precision — CORE-L2-11

The six Node event-ordering scenarios (lifecycle revision gaps, delayed role assignment, conflicting role event identity, status sequence gaps, cross-source conflict, and lifecycle-revision freshness) now have dedicated fixed vectors. Added NODE-V-054–059 with fixed NodeRef, role, revision/sequence, source/scope, event order, and expected state. The existing normative rules are unchanged; this closes the targeted vector-instantiation finding, not the full Node scenario audit.

### 5.5 Capability predicate and freshness vector precision — CORE-L2-12

The Capability contract already defines composition precedence and deterministic freshness boundaries, but the referenced vectors did not instantiate the full outcome precedence or exact time/value boundaries. Added CAP-V-049 for the complete and/or/not outcome table and child-order invariance, CAP-V-050 for fixed max-age/expiry/future-observation instants, and CAP-V-051 for exact decimal, byte, and range endpoint comparisons. Normative Capability semantics are unchanged; the targeted vector-precision finding is closed, not the full Capability scenario audit.

### 5.6 Common Error Model phase-precedence vector precision — CORE-L2-13

ERR-V-014 previously described causes in broad phases without fixing the actual phase/category pairs. It now covers authentication vs identity resolution, Node eligibility vs Capability evaluation, resource admission vs executor preparation, claim validation vs execution, and Capability match/no_match/not_authorized distinctions with exact primary outcomes. The normative phase order is unchanged; this closes the targeted vector-instantiation finding, not the full cross-contract mapping audit.

### 5.7 Scenario-to-vector coverage gap — CORE-L2-14

A structural audit found that 169 of 221 conformance scenarios are explicitly referenced by at least one semantic vector. The remaining 52 scenarios are not necessarily invalid: some may be sufficiently precise as direct conformance cases, while others may need fixed inputs, state, ordering, and expected outputs. That distinction has not yet been reviewed.

Unreferenced scenarios by specification:
- Node: 26 — NODE-CONF-003, 007, 010, 012–014, 017, 020–021, 023, 025–039, 047.
- Capability: 9 — CAP-CONF-002, 005, 015–017, 021, 023, 025–026.
- Task: 17 — TASK-CONF-003, 029–032, 034–039, 042–043, 056–057, 062, 082.
- Common Error Model: 0.

**Disposition:** Open. Review each of the 52 cases and classify it as (a) objective and independently executable directly from the scenario, (b) requiring a semantic vector, or (c) blocked on an explicitly named system-contract dependency. Do not add vectors mechanically where the scenario already supplies deterministic inputs and expected behavior. Until this audit is complete, the scenario-quality dimension cannot be marked PASS and L2 cannot be awarded.

### 5.7 Node scenario-to-vector classification — CORE-L2-14 partial closure

The targeted review linked the previously unreferenced Node scenarios to existing or newly instantiated vectors where the behavior was already covered: inventory provenance, credential revocation, role eligibility, multi-role separation/removal, invalid lifecycle transition, endpoint continuity, co-resident Node boundaries, version negotiation, error mapping, privacy/audit, self-advertisement, scoped status, principal separation, domain-scoped identity, tombstones, role namespace and identifier syntax. Added NODE-V-060–062 for multi-role removal, terminal lifecycle rejection, and unauthorized administrative mutation. The Node scenarios that remain without a dedicated vector must still be assessed for direct executability; this does not complete the full scenario audit.

### 5.8 Capability scenario-to-vector classification — CORE-L2-14 partial closure

The nine Capability scenarios previously lacking explicit vector references are now linked to vectors whose semantic inputs already cover them: inventory provenance (CAP-CONF-002), unknown namespaced identifiers (005), scoped observations (015), conflicting provenance (016), publication vs permission (017), ineligible Node lifecycle (021), insufficient/conflicting evidence (023), private topology disclosure (025), and role/capability separation (026). No new vectors were added because the existing vector bodies already exercise these behaviors. The remaining Task scenario cases still require semantic quality review; structural scenario-to-vector linkage is now complete.

### 5.9 Task scenario-to-vector classification — CORE-L2-14 partial closure

The 17 Task scenarios that initially lacked explicit vector references are now linked to existing semantic vectors covering idempotency conflicts, result redaction/output distinctions/Artifact references, unenforceable controls, authorization revocation before retry, unknown mandatory semantics, event ordering and terminal immutability, error categories, submitter-local filesystem paths, concurrency aggregation, unresolved retry blocking, and separation of result outcomes from error categories. TASK-V-038 and TASK-V-046 were tightened to make the lost → running rejection, running-plus-unresolved aggregation, and no-exception enforcement failure explicit. All 221 scenarios now have at least one vector reference; the remaining gate is semantic quality review of the vectors and scenario text, not link coverage.

### 5.7 Scenario-to-vector coverage — CORE-L2-14 structural portion closed

The initial audit found 169/221 scenarios linked to vectors. Subsequent review linked the remaining Node, Capability, and Task scenarios to existing or newly instantiated vectors. The current vector package references all 221 defined scenarios; no scenario is left without a vector reference. This closes the structural linkage portion of CORE-L2-14. Structural validation also confirms that all 105 detailed vector blocks contain Requirements, Conformance scenarios, Fixed evaluation context, Initial state, Input, and Expected result; all 104 compact vector rows contain input, expected result, and requirement IDs. This does not establish that every vector contains sufficient semantic detail, negative cases, or cross-implementation assertions; semantic quality dispositions remain 0/221 and must still be completed.

### 5.10 Minimum system-contract hand-offs required before core L2

A reference to a future specification is not, by itself, a complete hand-off. For L2, the referenced contract must define the minimum externally observable inputs, decisions, authority, failure behavior, and evidence that the core specification consumes. The implementation mechanism may remain profile-defined.

| Core dependency | Owning contract | Minimum behavior that must be bounded | L2 status |
|---|---|---|---|
| Principal identity, authentication, authorization, administrative authority, revocation, reconciliation authority, disclosure | Security | Domain-scoped PrincipalRef and principal kinds; authentication vs trust vs authorization; action/resource/scope decision; allow/deny/indeterminate behavior; decision freshness/revocation; actor authority for Node/role changes and Reconciliation Records; redaction without changing primary error category | Blocking |
| Executor lifecycle, process identity, isolation, resource enforcement, timeout, stop evidence, side-effect certainty | Execution | Stable executor/version and execution-instance identity; authoritative start/stop evidence; enforced-timeout proof; required-control enforcement result; resource/isolation budget outcome; safe treatment of unknown side effects and partitioned processes | Blocking |
| Task input/output references and stored results | Artifact | Typed ArtifactRef identity; content integrity/digest; immutable/version semantics; access control; visibility; retention and deletion; result reference validation | Blocking for Task IO/result semantics |
| Claim/Lease authority and Worker selection | Scheduling | Exactly one designated Claim Authority per Attempt; atomic ordering for claim/renew/revoke/supersede; monotonic generation; explicit authority failure behavior; profile-defined time/ordering mechanism preserving Task invariants; deterministic MVP eligibility/selection inputs | Blocking until a minimal profile contract is fixed |
| Message envelopes, version negotiation, delivery, authentication binding, error serialization | Communication | Language-neutral message identity and version negotiation; authenticated peer binding; duplicate/reorder handling; error envelope preserving category/phase; transport failure semantics | MVP end-to-end dependency; not a reason to mandate a transport in core L2 |

The core specifications MUST continue to own their semantic rules. These system contracts MUST NOT redefine Node identity, Capability matching, Task state/lease semantics, or Common Error Model precedence. No specific language, database, transport, scheduler algorithm, or deployment topology is required by this hand-off table.

**L2 gate:** A core specification may be assessed L2 only when every dependency it normatively consumes is either (a) defined in an accepted normative contract, or (b) bounded by a complete, implementation-neutral interface contract with deterministic conformance cases. A placeholder such as “defined by Security later” is not sufficient by itself.

## 6. Minimal closure plan

1. Complete semantic quality dispositions for all 221 scenarios against the scenario-quality checklist; structural vector linkage is already 221/221. Do not rewrite scenarios that are already objective.
2. Audit semantic vectors only for high-risk rules: identity/revocation, capability freshness/matching, task races/claims/recovery, error precedence, and cross-contract authority.
3. Record only concrete gaps as findings. Do not create new requirements merely to make counts larger.
4. Close the minimum profile decisions needed for the single-domain MVP; keep catalogue choices, wire encoding, database, transport, and deployment details out of core Specifications unless they change observable semantics.
5. Once the targeted audits pass, submit each exact core Specification version for owner acceptance and record its L1/L2 result separately.
6. Then proceed with the five minimal system Specifications. Do not start Runtime, Runner, or Adapter implementation under this review.

## 7. Explicit non-claims

This review does not claim:
- 377 requirements have been independently validated.
- 221 scenarios are all sufficiently precise.
- 209 human-readable vectors have not been executed as fixtures.
- Any implementation conforms.
- Any two implementations interoperate.
- The four core Specifications are Accepted.
- Runtime or test-harness implementation is authorized.
