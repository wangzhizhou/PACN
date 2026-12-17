# PACN Core Specification Readiness Assessment

- Review ID: PACN-CORE-READINESS-2026-12-17
- Version: 0.1.20
- Date: 2026-12-17
- Status: **Initial evidence-based assessment — owner review pending**
- Governance basis: [Specification Readiness and Acceptance](../governance/specification-readiness-and-acceptance.md)
- Scope: Node v0.1.13, Capability v0.1.8, Task v0.1.19, Common Error Model v0.1.2
- Method: Normative text, scenario tables, acceptance checklists, requirement traceability, semantic vectors, and existing review records. No Runtime or executable fixture was run.

## 1. Decision summary

The four core Specifications form a coherent semantic design baseline with complete structural requirement/scenario/vector traceability. Their scenario semantics, cross-contract authority hand-offs, and security boundaries are **not yet demonstrated to meet L2 Independent Implementation Ready**.

This assessment does not reject the designs. It separates what is already specified from what still needs evidence before the owner should freeze the contracts.

| Specification | Design assessment | L2 assessment | Owner acceptance |
|---|---|---|---|
| Node v0.1.13 | L1 candidate; targeted closure review required | Not demonstrated | Pending |
| Capability v0.1.8 | L1 candidate; targeted test-precision review required | Not demonstrated | Pending |
| Task v0.1.19 | L1 candidate; claim/lease, retry, cancellation, and deadline semantics reviewed in targeted passes; remaining profile-boundary review | Not demonstrated | Pending |
| Common Error Model v0.1.2 | L1 candidate; mapping precision review required | Not demonstrated | Pending |

No Specification is promoted to L1 or L2 by this assessment. The L1 candidate label means the document has the expected design structure and coherent semantics in the reviewed areas; it is not a formal level award.

## 2. Evidence baseline

| Measure | Current evidence |
|---|---:|
| Normative requirements | 388 |
| Specification conformance scenarios | 233 |
| Human-readable semantic vectors | 221 |
| Requirements with scenario references | 388 / 388 |
| Requirements with vector references in the matrix | 388 / 388 |
| Scenarios referenced by at least one semantic vector | 233 / 233 |
| Detailed vector blocks with all six structural fields | 117 / 117 |
| Compact vector rows with input, expected result, and requirement IDs | 104 / 104 |
| Scenario semantic-quality dispositions completed | 0 / 224 |
| Scenarios not yet referenced by a semantic vector | 0 |
| Machine-executable fixtures demonstrated by this review | 0 |
| Runtime implementation conformance runs | 0 |
| Independent implementation pairs tested | 0 |

The matrix proves reference traceability only. The 221 semantic vectors are human-readable design artifacts, not executed fixtures. Neither figure establishes L2 or L3.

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

### 4.3 Task v0.1.19

Strengths:
- Task and Attempt identities and lifecycles are separate.
- Submission idempotency, event ordering, cancellation/completion races, retry constraints, lost-attempt reconciliation, unknown outcomes, and Claim/Lease semantics are explicit.
- Claim expiry uses the half-open interval \`[start, expiry)\`; renewal and revocation are serialized by one Claim Authority; launch validation fails closed under declared time uncertainty.
- 162 requirements and 108 scenarios are traceable.

Required L2 checks:
- Resolve the minimum MVP profile contract for resource budgets, requested/reserved/enforced values, deadline defaults, and idempotency retention without adding a general-purpose resource model.
- Define the minimum reconciliation authority/evidence contract with Security and Execution; until then, unknown outcomes must remain unknown and unsafe retries must remain prohibited.
- Audit all Task/Attempt aggregate transitions and multi-attempt combinations against exact event sequences and terminal outcomes.
- Define deterministic acceptance ordering and supersession for reconciliation records, including duplicate identity/content conflicts, concurrent successors, and late Worker evidence.
- Verify the profile-defined Claim Authority/time mechanism preserves the normative linearization and expiry invariants.
- Check cancellation, revocation, process termination, and external side-effect boundaries against the forthcoming Execution/Security contracts.

Preliminary disposition: Claim/Lease, reconciliation ordering, aggregate state, timeout evidence, non-empty lease intervals, strictly extending renewals, total-attempt limits, atomic retry creation, deadline-kind/boundary semantics, and queued-cancellation races are clarified in Task v0.1.19. Security must still define the authorized reconciliation principals and Task authority admission boundary. System-contract hand-offs and the MVP profile minimum remain L2 gates.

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

### 5.7 Scenario-to-vector linkage — CORE-L2-14 structural closure

The initial audit result of 169/221 linked scenarios and 52 unlinked scenarios is historical and superseded. The current vector package explicitly references all 233 defined scenarios, with no scenario left structurally unlinked. The structural audit confirms 117 detailed vector blocks with all six required fields and 104 compact vector rows with populated input, expected result, and requirement IDs.

**Disposition:** The structural linkage portion of CORE-L2-14 is closed. The semantic-quality portion remains open: 0/233 scenarios have completed a requirement-by-requirement quality disposition. A vector reference is not proof that a scenario is objective, complete, or executable. The 221 vectors remain human-readable and unexecuted.

### 5.8 Task 7.4–7.6 targeted semantic review — CORE-L2-15

The review found and corrected two concrete inconsistencies:
- Section 7.6's Reconciliation Record outcome enumeration omitted `confirmed_timed_out`, although TASK-REQ-121 and the later evidence rule already required it. The normative enumeration now includes the value.
- TASK-V-064 contained two consecutive `Input` fields. The cases are now consolidated into one deterministic input statement.

The review also tightened terminal aggregation for concurrent Attempts. A pinned task-class rule must be total and deterministic across every allowed terminal outcome combination, map each complete outcome set to exactly one Task terminal state after retry eligibility is evaluated, and route unmapped or unsafe combinations to `manual_review`. TASK-CONF-097 and TASK-V-065 exercise order invariance and an explicitly mapped manual-review case.

The following cross-checks were performed: Attempt/Task state separation; lost-versus-running aggregation; accepted cancellation versus actual Worker terminal outcome; lease expiry versus process termination; append-only reconciliation; sequence ordering independent of timestamps; duplicate/conflicting record identity; linear supersession; evidence sufficiency for no-start and timeout; and retry only after safe reconciliation.

**Disposition:** The identified text/vector inconsistencies are corrected and the targeted 7.4–7.6 review is closed for this pass. This is not a complete semantic disposition of every Task scenario, does not resolve Security/Execution authority dependencies, and does not award L2.



### 5.10 Task submission idempotency determinism — CORE-L2-16

The review of Sections 5.2–5.3 found that the prior contract required semantically identical submissions to resolve to one Task, but did not define how independent implementations determine semantic equality. It also did not define the atomic outcome when simultaneous submissions reuse one idempotency key. The prior scenarios covered repeat submissions and changed task-affecting fields, but not typed-value normalization or concurrent key reservation.

The Task Specification now adds:
- TASK-REQ-152: comparison is based on the pinned immutable task-class definition, typed values, explicitly declared defaults and field-specific comparison semantics; no implicit coercion, array reordering, Artifact aliasing, or ambiguous deadline normalization.
- TASK-REQ-153: accepted key binding is atomic and linearizable within the domain/submitter/key scope. Identical concurrent submissions resolve to one TaskRef; conflicting submissions cannot create a second Task and are rejected according to the first authority binding, not network arrival order.
- TASK-CONF-098 / TASK-V-066: typed semantic-equivalence and conflict cases.
- TASK-CONF-099 / TASK-V-067: concurrent duplicate/conflicting submission races and rejected-before-acceptance behavior.

**Disposition:** The identified idempotency semantic gaps are corrected in Task v0.1.16 for that review pass. The exact key length/character profile and minimum retention duration remain explicit profile/open-decision items. This targeted review does not complete the full Task semantic audit or award L2.

### 5.11 Admission/launch validation authority boundary — CORE-L2-17

Review of Task Sections 6 and 12 found a cross-contract gap rather than a Task-local rule defect. TASK-REQ-028–032 require current Node status, capability/resource revalidation, fail-closed treatment of unknown evidence, and distinct reporting of policy denial versus capability mismatch. However, the current contract set does not yet define the authoritative ordering boundary between final launch validation and actual Executor start when Node revocation, role changes, capability invalidation, authorization revocation, or resource-policy changes race with launch.

This cannot be resolved by adding an implementation-specific lock or by treating a successful capability match as authorization. The minimum hand-off is:
- Security MUST define the authority and freshness of the execution authorization decision and how revocation is ordered against launch authorization.
- Node/Capability contracts MUST provide the relevant lifecycle/role revision and capability observation identity/freshness used by the decision.
- Scheduling MUST bind the decision to the exact TaskRef, AttemptRef, NodeRef, and current Claim generation.
- Execution MUST define the authoritative launch-commit boundary and observable result when a policy or eligibility change is ordered before or after that boundary.
- If the required authority/evidence cannot be established, launch MUST fail closed; after a launch commit, later revocation MUST NOT be represented as proof that the process stopped.

**Disposition: BLOCKED — cross-specification dependency.** Do not mark TASK-CONF-008–013 or TASK-CONF-033/040 as fully semantically passed until the Security, Scheduling, and Execution contracts define this boundary and corresponding adversarial scenarios. The Task contract remains responsible for the externally observable distinction between admission, eligibility, assignment, execution authorization, and launch validation. No Task requirement is added in this pass because the missing behavior belongs to the owning system contracts.

### 5.12 Minimum system-contract hand-offs required before core L2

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

### 5.13 Task Section 8 Claim/Lease semantic review — CORE-L2-18

The targeted review compared TASK-REQ-045–054 and TASK-REQ-102/113/141–146 with TASK-CONF-014–019, TASK-CONF-040, TASK-CONF-044, TASK-CONF-083–088, TASK-V-040, and TASK-V-051–056.

Scenario dispositions for this pass:

| Scenario | Disposition | Reason |
|---|---|---|
| TASK-CONF-014 | BLOCKED | Exclusive-claim outcome is clear, but the designated per-Attempt Claim Authority and its atomic ordering/failure behavior must be fixed by Scheduling. |
| TASK-CONF-015 | PASS | Wrong Node/Attempt binding has an objective rejection outcome. |
| TASK-CONF-016 | BLOCKED | It combines duplicate claim and status-message delivery; message identity, replay, and duplicate-operation semantics require the Communication contract. |
| TASK-CONF-017 | REVISED | “Not proven started” was ambiguous. It now requires authoritative proof that the Executor never started before requeue/reassignment can be considered. |
| TASK-CONF-018 | PASS | If available evidence cannot establish whether execution started or may still be running, the Attempt is lost/uncertain and requires reconciliation. |
| TASK-CONF-019 | PASS | Possible side effects after Worker disconnection remain uncertain; blind retry is prohibited. |
| TASK-CONF-083–085 | PASS | Exact expiry equality, Claim Authority linearization, and renewal/revocation/supersession order have deterministic outcomes. |
| TASK-CONF-086 | BLOCKED | Launch-time validity evidence is specified, but the authoritative launch-commit versus revocation boundary remains CORE-L2-17. |
| TASK-CONF-087–088 | PASS | Grace period cannot extend authority; equal timestamps are resolved by the authority ordering identity. |

Two further contract defects were found and corrected in Task v0.1.17:

- A claim could be described with an empty or reversed validity interval. TASK-REQ-154 now requires start strictly earlier than expiry; TASK-CONF-100 and TASK-V-068 cover equality and reversed intervals.
- A renewal could publish an unchanged or earlier expiry, or silently change the original start. TASK-REQ-155 now requires preserving the start and strictly extending expiry; TASK-CONF-101 and TASK-V-069 cover invalid and valid renewals.

TASK-CONF-017/018 wording and TASK-V-040 expected behavior were tightened to distinguish authoritative no-start proof from missing/uncertain start evidence. The new vectors remain human-readable and unexecuted.

**Disposition:** Task Section 8's local interval, renewal, and recovery semantics are corrected for this pass. Overall L2 remains **BLOCKED** by the Scheduling Claim Authority profile, Communication duplicate-delivery contract, and CORE-L2-17 launch-commit authority boundary. This targeted review does not complete the Task semantic audit or award L2.
### 5.14 Task Section 9 Delivery/Duplication/Retry semantic review — CORE-L2-19

The targeted review compared TASK-REQ-055–064 and related Attempt-identity/retry requirements with TASK-CONF-016, TASK-CONF-020–022, TASK-CONF-034, TASK-CONF-042–047, TASK-CONF-050–051, TASK-CONF-058, TASK-CONF-062, TASK-CONF-097, and TASK-V-041/042/048/071.

Findings:

- **Maximum-attempt interpretation was underspecified.** TASK-REQ-061 required a maximum attempt count but did not state whether it included the initial Attempt. Independent implementations could permit different total execution counts. TASK-REQ-156 now defines the limit as total Attempts, including the initial one, and requires a positive integer. TASK-CONF-102 / TASK-V-070 test the boundary.
- **Concurrent retry triggers could create duplicate next Attempts.** Sequential execution limits active concurrency but did not serialize the retry decision and creation of the next Attempt. Duplicate delivery or concurrent policy/client triggers could create multiple sequential Attempt records for one retry decision. TASK-REQ-157 now requires one atomic Task-authority decision; equivalent triggers for the same next ordinal resolve to one AttemptRef. TASK-CONF-103 / TASK-V-071 test this race.

Existing retry-safety rules remain unchanged: uncertain outcomes do not authorize blind retry; external side effects require an explicit safety basis; retry must re-evaluate current authorization and policy; previous Attempt history is preserved. The new requirements do not claim resource-level fencing or exactly-once side effects.

**Disposition:** The two identified Task-local determinism gaps are corrected in Task v0.1.18. Scheduling/Communication still own the concrete authority and delivery mechanics, and Security still owns current authorization semantics. This targeted pass does not complete the full Task semantic audit or award L2. New vectors remain human-readable and unexecuted.

### 5.15 Task Section 10 Cancellation/Deadline semantic review — CORE-L2-20

The targeted review compared TASK-REQ-065–072, TASK-REQ-118/121/127, and the Task/Attempt aggregate-state and evidence rules with TASK-CONF-023–028, TASK-CONF-048/049, TASK-CONF-064–068, TASK-CONF-096, and TASK-V-043/048.

Findings and corrections in Task v0.1.19:

- **Deadline kind was not defined.** TASK-REQ-070 required a reference point and absolute/duration representation, but these do not establish whether the deadline governs admission, first Executor start, or completion. TASK-REQ-158 requires an explicit kind bound by the pinned task-class definition; unsupported or ambiguous kinds are rejected.
- **Deadline boundary and duration anchor were not deterministic.** TASK-REQ-159 defines one resolved instant, requires duration to use its authoritative reference event rather than message receipt/local wall clock, and makes equality a missed deadline. If evidence cannot place the event on one side of the instant, the result is unknown.
- **Start deadline could incorrectly imply expiry.** TASK-REQ-160 requires authoritative proof that no Executor started and no Attempt remains capable of starting before Task expired is allowed. Missing start evidence is not proof of no start.
- **Completion deadline could be confused with execution timeout.** TASK-REQ-161 separates deadline status (met, missed, unknown) from execution outcome. Late success may remain succeeded; deadline passage alone does not prove process termination or authorize timed_out.
- **Queued cancellation could race with assignment.** TASK-REQ-162 requires cancellation acceptance, assignment, and first-Attempt creation to share one Task-authority ordering domain. Cancellation-first prevents Attempt creation; assignment-first requires the normal Worker cancellation path.

Added TASK-CONF-104–108 and TASK-V-072–076. TASK-V-075 explicitly distinguishes late successful completion, uncertain completion time, enforced execution timeout, and deadline passage without stop evidence.

Cross-contract limits remain: Execution owns trustworthy start/completion/stop evidence and enforcement; Scheduling owns assignment mechanics while respecting the Task-authority ordering contract; Security owns cancellation authorization. These hand-offs are not considered closed by the Task-local changes.

**Disposition:** The Task-local semantic gaps identified in this targeted Section 10 pass are corrected. Cancellation authorization, execution-time evidence/enforcement, and assignment authority remain cross-specification dependencies. This pass does not complete the full Task semantic audit or award L2. New vectors remain human-readable and unexecuted.
### 5.16 Task Section 11 Results, Errors, and Artifacts semantic review — CORE-L2-21

The targeted review compared TASK-REQ-073–083, TASK-CONF-019/022/029–031/038/082, TASK-V-039/045, the Common Error Model v0.1.2, and the current cross-specification ownership boundaries.

Findings and corrections in Task v0.1.20:

- **Side-effect certainty values lacked normative evidence semantics.** TASK-REQ-079 listed four values but did not distinguish proof of no effect from missing evidence. It now defines `none_known` as authoritative evidence of no effect; `may_have_occurred` as unresolved/missing/conflicting evidence; `occurred` as evidence of at least one effect; and `not_applicable` as a pinned task-class guarantee of no external effects. TASK-CONF-109 / TASK-V-077 exercise all four states and reject inference from disconnection or absent reports.
- **Executor success could be mistaken for Task success despite missing required outputs.** TASK-REQ-074 now gates Task `succeeded` on satisfaction of the pinned task-class output contract and Artifact publication acceptance. It preserves the distinction between absent, empty, and authorization-withheld outputs and permits success without output only when the task class requires none. TASK-CONF-110 / TASK-V-078 cover the boundary.
- **Requirement-to-scenario mappings for result fields were too broad.** The matrix now maps absent/empty/withheld output to TASK-CONF-030, Artifact references to TASK-CONF-031, result redaction to TASK-CONF-029, and side-effect certainty to explicit evidence cases. This corrects traceability rather than increasing requirement count.

Cross-specification blockers deliberately remain:

- **Artifact authority and lifecycle:** Artifact Specification must define publication acceptance, object identity, integrity/validation, availability, access denial, corruption, and retention. Task does not define these storage or access mechanisms. Until that contract exists, TASK-REQ-074's output gate is a hand-off, not a complete cross-specification guarantee.
- **Execution evidence provenance:** Execution/Security must define which executor/Worker evidence is authoritative for start, stop, side-effect occurrence, and error claims, including compromised or disconnected Workers. Task defines the required result semantics but cannot authenticate the evidence source itself.
- **Error reporting authority:** Common Error Model v0.1.2 defines category and primary-cause precedence, but does not by itself establish whether a Worker-reported error or a Control Plane-derived error is authoritative when they conflict. This remains an Execution/Communication/Security hand-off; no new Task error taxonomy was added.
- **Artifact result distinctions:** The Task contract distinguishes absent, empty, and withheld output. Missing, inaccessible, corrupt, invalid, and temporarily unavailable Artifact states must be defined by Artifact before Task can map them to definitive result outcomes.

**Disposition:** Task-local semantic gaps and traceability defects in this targeted Section 11 pass are corrected. Artifact publication semantics and evidence/error provenance remain BLOCKED on system specifications. No L2 readiness is awarded; vectors remain human-readable and unexecuted.
## 6. Minimal closure plan

1. Complete semantic quality dispositions for all 233 scenarios against the scenario-quality checklist; structural vector linkage is already 224/224. Do not rewrite scenarios that are already objective.
2. Audit semantic vectors only for high-risk rules: identity/revocation, capability freshness/matching, task races/claims/recovery, error precedence, and cross-contract authority.
3. Record only concrete gaps as findings. Do not create new requirements merely to make counts larger.
4. Close the minimum profile decisions needed for the single-domain MVP; keep catalogue choices, wire encoding, database, transport, and deployment details out of core Specifications unless they change observable semantics.
5. Once the targeted audits pass, submit each exact core Specification version for owner acceptance and record its L1/L2 result separately.
6. Then proceed with the five minimal system Specifications. Do not start Runtime, Runner, or Adapter implementation under this review.

## 7. Explicit non-claims

This review does not claim:
- 388 normative requirements are represented in the matrix; this is not independent semantic validation.
- 233 scenarios have structural vector references; scenario-by-scenario semantic quality disposition remains pending.
- 221 human-readable vectors have not been executed as fixtures.
- Any implementation conforms.
- Any two implementations interoperate.
- The four core Specifications are Accepted.
- Runtime or test-harness implementation is authorized.
