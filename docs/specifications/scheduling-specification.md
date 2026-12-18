# PACN Scheduling Specification

- Document ID: PACN-SCHEDULING
- Version: 0.1.0
- Status: **Accepted — PACN MVP v1 baseline**
- Date: 2026-12-17
- Related specifications: Node, Capability, Task, Security, Execution, Common Error Model
- Profile boundary: One administrative domain; one logical scheduling authority per scheduling scope; one designated Claim Authority per Attempt

> This specification defines portable scheduling decisions for the PACN MVP. It does not define a wire format, database schema, transport, scheduler process topology, consensus algorithm, or deployment technology. The normative requirements in this specification are accepted as part of the PACN MVP v1 baseline.

## 1. Purpose and scope

Scheduling selects an eligible Worker Node for an admitted Task Attempt, applies bounded admission and concurrency policy, and coordinates the handoff to the Claim Authority.

The MVP scheduler is deterministic and policy-bounded. It is intended to provide predictable placement and safe Claim/Lease coordination, not to optimize global utilization.

### 1.1 In scope

- Domain-local candidate eligibility and deterministic placement.
- Bounded queue admission and concurrency-slot accounting.
- Stable queue ordering and bounded priority hints.
- Designation and invocation of the Claim Authority for each Attempt.
- Idempotent scheduling decisions, rejection reasons, and recovery behavior.
- Clear separation between candidate eligibility, authorization, claim ownership, and execution launch.

### 1.2 Out of scope

- Cross-domain scheduling, federation, delegation, and global resource pooling.
- Predictive, learning-based, weighted multi-objective, or continuously adaptive optimization.
- Complex fairness guarantees, preemption, gang scheduling, topology-aware placement, and live migration.
- Defining Node lifecycle, Capability matching, Task state/Attempt/retry/lease semantics, Security policy, Executor behavior, or message transport.
- Claim/lease cryptographic formats or a distributed consensus implementation.
- External-resource fencing. A PACN claim generation does not fence a downstream resource unless that resource or an unavoidable enforcement point independently validates and enforces it.

## 2. Normative language and identifiers

The terms MUST, MUST NOT, REQUIRED, SHOULD, SHOULD NOT, and MAY are normative.

Requirement identifiers use the stable prefix `SCHED-REQ-NNN`; conformance scenarios use `SCHED-CONF-NNN`. Implementations claiming conformance MUST identify the exact Scheduling Specification version and applicable scheduling profile.

## 3. Terminology

| Term | Definition |
|---|---|
| Scheduling Authority | The authority that evaluates scheduling policy, queue order, candidate eligibility, and placement decisions within one declared scheduling scope. |
| Scheduling Decision | An attributable outcome for one scheduling evaluation, including the Task/Attempt, policy version, input snapshot references, selected Worker or rejection reason. |
| Candidate | A Node considered for a particular Task Attempt before final placement. |
| Admission Slot | A bounded scheduling-accounting slot for a queued Task or an active assignment/claim, as defined by the profile. It is not a reservation of arbitrary CPU, memory, disk, or external resources. |
| Claim Authority | The single authority designated for one Attempt to serialize claim issuance, renewal, revocation, and supersession under the Task Specification. |
| Queue Sequence | An authoritative, monotonically increasing ordering value assigned when a Task is accepted into the scheduling queue. |

## 4. Authority and responsibility boundaries

Scheduling is a policy consumer and placement authority. It is not a substitute for any upstream or downstream authority.

**SCHED-REQ-001** Each scheduling scope MUST identify one authoritative Scheduling Authority and one immutable scheduling-policy identity/version for every Scheduling Decision. Implementations MAY co-host scheduling functions, but MUST preserve the semantic authority boundary and attributable decision evidence.

**SCHED-REQ-002** The MVP scheduling scope MUST be one Administrative Domain. A NodeRef or TaskRef from another domain MUST NOT be treated as a local candidate or task without a separately accepted federation/delegation contract.

**SCHED-REQ-003** Every Scheduling Decision MUST identify the exact TaskRef, Attempt ID, scheduling scope, policy identity/version, decision reference instant or authority ordering identity, and the authoritative input revisions/references used for eligibility and ranking. Missing, stale, contradictory, or unverifiable required inputs MUST NOT be silently treated as eligible.

**SCHED-REQ-004** Task admission, scheduling eligibility, Security authorization, Claim issuance, and Execution launch authorization MUST remain separate decisions. Admission MUST NOT imply placement; placement MUST NOT imply authorization; authorization MUST NOT create a claim; and a valid claim MUST NOT by itself authorize Executor launch.

## 5. Candidate eligibility

A candidate is eligible only when every mandatory predicate for the current scheduling decision is satisfied. The scheduler MUST preserve distinct reasons for exclusion rather than collapsing all failures into “unavailable”.

**SCHED-REQ-005** A candidate Worker MUST resolve to a NodeRef in the Task's Administrative Domain and MUST have authoritative Node lifecycle state Active at the scheduling decision point. Pending, Suspended, Revoked, Retired, unknown, or unverifiable lifecycle state MUST exclude the candidate.

**SCHED-REQ-006** The candidate MUST have the policy-assigned `pacn:worker` role at the relevant authoritative role-assignment revision. A self-advertised role, capability value, network membership, or display name MUST NOT satisfy this requirement.

**SCHED-REQ-007** Required trust and action authorization MUST be established through the Security contract. Node registration, role assignment, reachability, or capability publication MUST NOT be treated as authorization. Scheduling MUST NOT implement or infer Security policy.

**SCHED-REQ-008** The candidate MUST have a sufficiently fresh operational observation for the execution interaction scope required by the Task/profile. Unknown, stale, missing, or contradictory observations MUST exclude the candidate when current availability is required. A policy denial or missing role MUST NOT be rewritten as operational Unavailable.

**SCHED-REQ-009** Required capability predicates MUST be evaluated using the Capability Specification's exact definition versions, typed comparison semantics, provenance, scope, and freshness rules. Only `match` satisfies a mandatory predicate. `no_match`, `indeterminate`, `not_authorized`, and `invalid_requirement` MUST remain distinguishable.

**SCHED-REQ-010** The candidate MUST have evidence that the required Task class and pinned Executor definition/version are supported by its applicable Execution profile. Scheduling MUST consume the declared support evidence and MUST NOT redefine Executor compatibility or infer support from a Node role.

**SCHED-REQ-011** A Task is eligible for scheduling only when the Task Authority's current state and retry/Attempt policy permit assignment of that exact Attempt. A Task in a terminal, cancelled, expired, unresolved, or otherwise non-assignable state MUST NOT be scheduled. Scheduling MUST NOT create Attempts or decide retry safety.

## 6. Queue order and deterministic placement

The MVP uses a stable, reviewable ordering rule. Implementations MUST NOT use hidden local preferences or arrival timing to choose between otherwise equivalent requests.

**SCHED-REQ-012** When a Task becomes eligible for queueing, the Scheduling Authority MUST assign or preserve one Queue Sequence at an authoritative linearization point. Queue Sequence MUST be unique and monotonically increasing within its declared queue scope. Redelivery or repeated scheduling evaluation MUST NOT allocate a new sequence for the same queued Task.

**SCHED-REQ-013** The default queue order MUST be ascending Queue Sequence (FIFO). A profile MAY enable bounded priority classes, but MUST define the exact priority range, mapping, and class order before use; Queue Sequence MUST remain the tie-break within each priority class. The profile MUST document whether sustained higher-priority traffic can starve lower-priority Tasks. A Task's priority hint MUST NOT be an authorization level or allow a submitter to exceed policy limits.

**SCHED-REQ-014** Candidate ordering MUST be deterministic under the same policy version and equivalent authoritative input snapshot. The profile MUST define an explicit ordered ranking tuple. The MVP default is an administrator-configured integer preference rank for every candidate (an omitted rank MUST resolve to 0), followed by a canonical NodeRef ordering as a stable tie-break. Compare the Administrative Domain ID first and the Node ID second, each as its canonical identifier encoded in UTF-8 and compared lexicographically by unsigned octet value; implementations MUST NOT apply locale-sensitive comparison, case folding, normalization, randomization, or local scoring.

**SCHED-REQ-015** The MVP MUST NOT require weighted scoring, machine-learning inference, predictive load, or opaque multi-objective optimization. A profile MAY define additional deterministic ranking fields only when their value semantics, freshness, ordering, and tie-break behavior are explicit and independently testable.

## 7. Admission limits and capacity accounting

Admission limits protect the domain and prevent unbounded queues or over-assignment. They do not claim that observed free resources are reserved.

**SCHED-REQ-016** A scheduling profile MUST declare finite limits for the queue and active scheduling scope it supports, including applicable domain-wide, Task-class, submitter, and per-Worker limits. An omitted limit MUST NOT be interpreted as unlimited for a resource that the implementation cannot safely bound.

**SCHED-REQ-017** The profile MUST define each Admission Slot counter, its scope, limit, and exact acquire/release events. At minimum, a queued-Task slot is acquired atomically when queue acceptance linearizes and released when the Task leaves the queue; an active-assignment slot is acquired before a placement is published and released only when the Task Authority confirms that the assignment/claim no longer occupies that slot under Task semantics. A claim expiry, revocation, Worker disconnection, or Attempt transition to lost MUST NOT by itself release a per-Worker execution-concurrency slot while the prior process may still be running; release requires positive termination evidence or an accepted reconciliation that establishes no-start/safe completion under the Task and Execution contracts. The Scheduling Authority MUST atomically account for each counter. Concurrent decisions MUST NOT exceed any applicable configured limit. Slot acquisition/release MUST be idempotent and attributable to the Task/Attempt and policy version.

**SCHED-REQ-018** A capability observation such as free CPU, memory, disk, GPU memory, or queue depth MUST NOT be represented as a reservation. Scheduling MAY use fresh observations to filter or rank candidates, but MUST NOT claim that those resources remain available or exclusively allocated unless a separate enforceable reservation contract exists.

**SCHED-REQ-019** A profile MUST define what happens when a queued Task has no eligible candidate or no available Admission Slot. The Task MUST remain queued or receive a defined admission/scheduling rejection according to the Task contract; it MUST NOT be silently dropped, assigned to an ineligible Worker, or treated as a retryable execution failure. The profile MUST state whether later Tasks may be considered when an earlier Task is currently unplaceable.

## 8. Claim Authority and assignment handoff

Scheduling chooses a Worker; Task defines claim semantics; the designated Claim Authority serializes the actual claim lifecycle.

**SCHED-REQ-020** Before claim issuance for an Attempt, the applicable profile MUST designate exactly one Claim Authority for that Attempt and identify its administrative-domain scope and authoritative decision-time/ordering mechanism. The designation MUST remain unambiguous for the lifetime of that Attempt.

**SCHED-REQ-021** Scheduling MUST NOT independently mint, renew, revoke, or supersede a Claim, and MUST NOT create a competing Claim Authority. It MUST request the applicable Claim Authority operation using the exact TaskRef, Attempt ID, Worker NodeRef, and domain binding.

**SCHED-REQ-022** Claim issuance, renewal, revocation, and supersession MUST follow the Task Specification's per-Attempt serialization, generation, half-open validity interval, renewal, expiry, and grace-period semantics. The Claim Authority's ordering—not scheduler message arrival order or local wall-clock observation—determines the result.

**SCHED-REQ-023** If the Claim Authority rejects or cannot establish a claim, Scheduling MUST NOT report the Attempt as claimed or executing. It MAY evaluate another candidate only after the prior assignment/claim outcome is authoritatively known to be absent or rejected and the Task Authority confirms that the same Attempt remains assignable. Revocation or supersession alone MUST NOT permit a competing Worker when execution may already have started; Task/Execution reconciliation MUST first establish safe reassignability. An unknown claim outcome MUST block a competing claim for the same Attempt until reconciled.

**SCHED-REQ-024** Scheduling MUST NOT create a replacement Attempt, retry an uncertain Attempt, or bypass Task retry limits. It MUST schedule only the exact Attempt made eligible by the Task Authority and MUST preserve all prior Attempt history.

## 9. Deadlines, decisions, and failure reporting

**SCHED-REQ-025** Scheduling MUST respect the deadline kind, reference event, and resolved instant defined by the Task Specification. A start deadline MUST NOT be met by queueing or assignment alone; the required Executor-start event must be established by the authoritative execution evidence. If deadline ordering cannot be established, the result MUST remain unknown rather than guessed.

**SCHED-REQ-026** Each Scheduling Decision MUST expose an attributable outcome: selected Worker and handoff state, queued/no-candidate outcome, admission-limit outcome, or a specific exclusion/rejection reason. The decision record MUST retain enough evidence to explain the selected candidate and the candidates excluded by mandatory policy, subject to Security visibility controls.

**SCHED-REQ-027** Scheduling failures MUST map to the Common Error Model and preserve the distinction between Node lifecycle/role/trust/availability failures, capability mismatch or indeterminacy, resource/admission limits, authorization denial, claim conflict, unsupported contract, and internal failure. A finite queue/slot capacity exhaustion MUST map to resource_unavailable; an explicit policy prohibition MUST map to policy_denied; malformed scheduling input MUST map to invalid_request. Scheduling MUST NOT label an eligibility failure as an Executor failure or an execution failure.

**SCHED-REQ-028** Repeated or redelivered scheduling requests for the same Task/Attempt and unchanged authoritative state MUST be idempotent: they MUST return or reference the same effective Scheduling Decision/assignment and MUST NOT allocate duplicate Admission Slots or competing claims. A changed policy version or authoritative input state MUST produce a new attributable decision rather than silently mutating the previous record.

## 10. Conformance scenarios

| Scenario | Setup and input | Expected observable outcome |
|---|---|---|
| SCHED-CONF-001 | Two eligible Workers in one domain; same Task/Attempt, policy version, and input snapshot; repeat evaluation | The same Worker and decision outcome are selected; no duplicate slot or claim is created. |
| SCHED-CONF-002 | Candidate is Suspended, Revoked, or lifecycle evidence is stale/unknown | Candidate is excluded; lifecycle/indeterminate reason is preserved; no assignment or claim is issued. |
| SCHED-CONF-003 | Candidate is Active and Online but lacks assigned Worker role, trust, or required authorization | Candidate is excluded with the corresponding distinct reason; operational status is not rewritten. |
| SCHED-CONF-004 | Capability predicate yields match, no_match, indeterminate, not_authorized, or invalid_requirement | Only match is eligible; all other outcomes remain distinguishable. |
| SCHED-CONF-005 | Candidate lacks the exact required Executor class/version or support evidence | Candidate is excluded as unsupported/unavailable; no claim is requested for it. |
| SCHED-CONF-006 | Two Tasks are queued concurrently with different Queue Sequences; priority extension is disabled | Tasks are processed in ascending Queue Sequence independent of message arrival order. |
| SCHED-CONF-007 | Candidate preference ranks tie; compare NodeRefs with different case/byte ordering and repeat selection | The declared canonical NodeRef tie-break selects the same candidate; no random/local tie-break is used. |
| SCHED-CONF-008 | Concurrent submissions exceed a domain, class, submitter, or Worker Admission Slot limit; a lost Attempt may still have a process running | The atomic limit is not exceeded; rejected/deferred Tasks receive the declared outcome; an uncertain process does not free a per-Worker execution-concurrency slot; no slot leaks occur. |
| SCHED-CONF-009 | Two Workers observe the same free-memory value while no resource reservation contract exists | Scheduler does not treat the observation as reserved capacity; Worker/Execution performs required launch-time checks. |
| SCHED-CONF-010 | Claim Authority accepts, rejects, or has an uncertain response; a previously claimed Worker may have started before revocation/supersession | Only an accepted authoritative claim is reported as claimed; an uncertain claim or possible prior process blocks a competing Worker until Task/Execution establish safe reassignability. |
| SCHED-CONF-011 | Claim renewal/expiry/revocation races occur while Scheduling evaluates placement | Task's Claim Authority ordering decides validity; Scheduling does not extend leases, use grace as authority, or issue a competing claim. |
| SCHED-CONF-012 | Task start deadline passes while queued or assigned but no authoritative Executor-start evidence exists | Scheduling does not report the start deadline met; Task deadline state follows Task's unknown/expired semantics. |

## 11. Requirement traceability

| Requirement range | Conformance scenarios |
|---|---|
| SCHED-REQ-001–004 | SCHED-CONF-001, 010 |
| SCHED-REQ-005–008 | SCHED-CONF-002, 003 |
| SCHED-REQ-009–011 | SCHED-CONF-004, 005, 012 |
| SCHED-REQ-012–015 | SCHED-CONF-001, 006, 007 |
| SCHED-REQ-016–019 | SCHED-CONF-008, 009 |
| SCHED-REQ-020–024 | SCHED-CONF-001, 010, 011 |
| SCHED-REQ-025–028 | SCHED-CONF-001, 010, 012 |

## 12. Cross-specification authority

| Concern | Primary authority | Scheduling obligation |
|---|---|---|
| Node identity, lifecycle, role assignment, operational observations | Node | Consume authoritative scoped facts; do not redefine Node eligibility state. |
| Capability vocabulary, matching, provenance and freshness | Capability | Consume exact matching outcomes; do not treat observations as reservations. |
| Task admission, Task/Attempt state, deadlines, retry, Claim/Lease semantics | Task | Schedule only an eligible existing Attempt; preserve Task state and retry rules. |
| Authentication, action authorization, trust policy and revocation | Security | Require the applicable authorization decision; do not infer permission from placement. |
| Executor definitions, support, isolation and launch enforcement | Execution | Consume declared support evidence; do not claim launch or enforcement. |
| Shared error categories and phase precedence | Common Error Model | Preserve the primary cause and validation phase. |
| Message identity, ordering, delivery and replay semantics | Communication | Require stable references and idempotent scheduling operations; do not define transport. |
| Artifact identity, access and integrity | Artifact | Treat artifact requirements as Task inputs; do not define artifact storage or transfer. |

## 13. Open decisions and acceptance

The following are profile choices, not reasons to expand the portable core:

- Exact finite queue, Task-class, submitter, and per-Worker limits.
- Whether the initial profile enables priority classes; FIFO is the default.
- Static Worker preference configuration and the canonical NodeRef comparison encoding.
- The concrete Scheduling Authority and Claim Authority deployment topology.
- The source and precision of the Claim Authority decision-time/ordering mechanism.
- The profile's behavior for skipping an unplaceable queue head.
- The exact evidence source used to establish Executor support before claim issuance.

A profile MUST publish these choices and their observable behavior. It MUST NOT redefine Task lease semantics, Node lifecycle, Capability matching, Security authorization, or Execution launch semantics.

This specification MUST remain Draft until reviewed for independent implementation, cross-specification consistency, scenario quality, and explicit project-owner acceptance. Creating this document does not authorize runtime implementation or infrastructure changes.

## 14. Change control

Any change to normative scheduling semantics MUST update the affected requirements, conformance scenarios, semantic vectors, coverage matrix, specification index, and MVP acceptance baseline. Stable requirement and scenario identifiers MUST NOT be silently reassigned.
