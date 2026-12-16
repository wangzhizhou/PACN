# Independent Implementer Review — Core Contracts

- Review ID: PACN-CORE-IIR
- Version: 0.1.10
- Status: **Draft — review findings, not an accepted specification**
- Date: 2026-12-16
- Initial review baseline: Node v0.1.9, Capability v0.1.4, Task v0.1.3; follow-up: Task v0.1.5
- Follow-up revisions: Node v0.1.9, Capability v0.1.4, Task v0.1.3
- Method: adversarial desk review from the perspective of three independent implementations with no shared code, storage, or runtime.

## 1. Review objective

Determine whether independent developers can implement the same externally observable behavior using only the three core specifications, without copying a reference implementation or guessing unspecified semantics.

This review is a design/documentation activity. It does not authorize runtime code, deployment changes, or acceptance of any Draft specification.

## 2. Executive result

**Result: NOT YET READY for independent interoperability implementation.**

The three documents establish a strong domain model and many important safety invariants. They are sufficient to guide independent internal prototypes of Node identity, capability inventory, and task lifecycle concepts. They do not yet provide a complete, deterministic cross-implementation contract.

The main blockers are semantic contradictions and under-specified shared decision rules—not language, database, or transport choices.

## 3. Findings

### BLOCKER-01 — Capability policy is both an assertion class and explicitly not an assertion

- Evidence: Capability §7 lists `information_class = policy` as an assertion member; CAP-REQ-078 requires every assertion to carry an information class; CAP-REQ-081 says policy values MUST NOT be represented as subject capability assertions.
- Impact: Implementations may model policy as a capability assertion or as a separate authorization/policy object. Their query and matching results will differ.
- Required resolution: Remove `policy` from capability assertion information classes. Define assertions as inventory facts or observations; keep policy as a separately governed decision/evidence object. If policy needs to constrain matching, define the decision composition in Security/Task/Scheduling without converting policy into subject capability evidence.
- Conformance needed: same subject assertion plus different requester policies; assertion identity remains unchanged while authorization outcome differs.

### BLOCKER-02 — `not-authorized` is modeled as an assertion state although it is requester-dependent

- Evidence: Capability §8 includes `not-authorized` in the six assertion states; CAP-REQ-031 requires preserving it as a state. The definition itself says the requester is not permitted to learn/use the capability.
- Impact: The same stored assertion could need different states for different requesters, causing one implementation to mutate evidence while another returns an access decision.
- Required resolution: Separate assertion validity/state from access-control outcome. Keep assertion states such as supported, unsupported, unavailable, unknown, invalid, and withdrawn/expired as evidence semantics; represent not-authorized only as a query/decision response governed by Security.
- Conformance needed: two requesters with different visibility permissions query the same assertion; stored assertion state and provenance remain identical, while disclosure/decision differs.

### BLOCKER-03 — Task Attempt transition rules contradict the explicit cancellation rule

- Evidence: TASK-REQ-101 says claimed/preparing may transition to rejected or lost only; TASK-REQ-111 permits claimed/preparing → cancelled when the Worker confirms execution did not start; TASK-CONF-048 expects this transition.
- Impact: A conforming implementation cannot satisfy both requirements literally.
- Required resolution: Update TASK-REQ-101 and the state table to include the narrowly constrained pre-start cancellation transition, and define the evidence required to prove the executor did not start.
- Conformance needed: claimed/preparing cancellation with confirmed no-start; same request without proof of no-start must remain uncertain/not confirmed cancelled.

### BLOCKER-04 — Task-class side-effect/resource defaults have conflicting requirements

- Evidence: TASK-REQ-108 requires every task class to state default resource and retry constraints; TASK-REQ-114 allows a task class to require those constraints in each submission instead of defining defaults.
- Impact: One implementation may reject a class without defaults while another accepts explicit per-request limits.
- Required resolution: Make TASK-REQ-108 and TASK-REQ-114 use the same alternatives: define safe defaults OR require explicit bounded values in each submission. Undeclared side effects remain conservatively treated as potentially side-effecting.
- Conformance needed: task class with defaults; task class requiring explicit fields; submission omitting required fields.

### BLOCKER-05 — Capability predicate semantics are not portable enough to evaluate

- Evidence: Capability §10 requires typed predicates and deterministic outcomes (CAP-REQ-076), but the base operator vocabulary, boolean composition, missing-value behavior at expression level, numeric boundary behavior, and structured-value semantics are not fully enumerated. Task §5 delegates its requirements to those semantics.
- Impact: Two developers may implement different predicate languages while both claim conformance.
- Required resolution: Define a minimal semantic operator set and composition rules (at least equality, ordered numeric comparisons, set membership/containment, range overlap/containment, version comparison only where a declared scheme exists, AND/OR/NOT with explicit invalid/indeterminate propagation). Do not prescribe a wire encoding.
- Conformance needed: normative language-neutral vectors for exact match, boundary, type mismatch, missing/stale evidence, unsupported operator, compound predicates, and version comparison.

### BLOCKER-06 — Freshness evaluation lacks a deterministic decision reference

- Evidence: Capability §§7–10 describe observation time, freshness policy, valid-until, and maximum freshness requirements, but do not fully define how a requirement expresses a freshness bound, what instant is used to evaluate it, or how future timestamps/clock skew are handled.
- Impact: Identical evidence may match in one implementation and be indeterminate in another.
- Required resolution: Define semantic freshness inputs (observation instant, optional expiry, maximum age, decision reference instant, and explicit clock-skew policy). Keep actual transport clock synchronization out of scope, but make the evaluation rule deterministic for a supplied decision instant.
- Conformance needed: boundary-at-max-age, just-expired, future-dated, missing observation time, and explicit expiry cases.

### BLOCKER-07 — Shared identifier grammar is not actually shared by all three contracts

- Evidence: Node and Capability include a grammar; Task provides a prose paraphrase. The reverse-domain label grammar permits trailing hyphens and is not a precise DNS-style label rule.
- Impact: Implementations may accept different task-class, executor, capability, or role identifiers.
- Required resolution: Publish one identical normative grammar for all PACN machine identifiers and use it for role, capability, task-class, and executor identifiers. Explicitly constrain reverse-domain labels (no leading/trailing hyphen), ASCII length, and exact comparison.
- Conformance needed: valid/invalid vectors shared across all three specifications.

### BLOCKER-08 — Task cancellation/completion race delegates authoritative ordering to each implementation

- Evidence: TASK-REQ-107 previously required each implementation to define which events are authoritative for cancellation/completion races. This permits incompatible outcomes for the same event history.
- Impact: One implementation may mark a Task cancelled while another marks it succeeded, depending on message arrival order or local policy.
- Required resolution: Define one shared Attempt event sequence, one Worker terminal-outcome authority, duplicate/conflict behavior, and fail-closed handling of event gaps. Wall-clock time and receive order must not determine the result.
- Conformance needed: cancellation request followed by completion; confirmed stop; duplicate/conflicting terminal events; out-of-order event sequence.

### MAJOR-08 — Task and Attempt aggregate-state semantics are incomplete for multiple attempts

- Evidence: Task §7 allows multiple attempts and defines Task state `running` as at least one running attempt, while retries preserve earlier uncertain attempts. It does not fully define whether attempts may run concurrently or how a later success interacts with an earlier unresolved side-effecting attempt.
- Impact: One implementation may allow parallel attempts and mark Task succeeded while another serializes attempts or holds the Task unknown.
- Required resolution: Default to sequential attempts. Permit parallel attempts only when the task-class definition explicitly declares safe concurrency and aggregation semantics. Define how unresolved prior attempts constrain final Task success/cancellation.
- Conformance needed: retry after uncertain attempt; two concurrent claims for distinct attempts; one success plus another uncertain side-effecting attempt.

### MAJOR-09 — Lost Attempt reconciliation has no explicit outcome representation

- Evidence: Attempt state `lost` is described as requiring reconciliation, but the Attempt state machine has no normative post-reconciliation representation or explicit immutable-loss-plus-reconciliation-result model.
- Impact: Implementations may overwrite lost with succeeded/failed, add custom states, or only update the Task.
- Required resolution: Choose one portable semantic model: either allow evidence-backed lost → reconciled outcome transitions, or keep Attempt state lost and attach an immutable reconciliation outcome record with evidence and authority. Define how this feeds the logical Task.
- Conformance needed: late Worker result after lost; administrator reconciliation; contradictory evidence; duplicate reconciliation event.

### MAJOR-10 — Domain and subject identity references need one common semantic structure

- Evidence: Node required domain scope plus Node ID, but did not define a portable NodeRef tuple; Capability allowed extension subject kinds without a core v1 restriction; Task did not define TaskRef/AttemptRef or require Security PrincipalRef preservation.
- Impact: Independent implementations could conflate identical bare IDs across domains or treat a principal, Node, executor, and Attempt as interchangeable references.
- Required resolution: Define Administrative Domain ID, NodeRef, TaskRef, AttemptRef, and the Security-owned PrincipalRef boundary. Restrict core v1 Capability subjects to NodeRef; scope remains a subresource, not a new principal.
- Conformance needed: same bare ID in different domains; same textual ID for Node and principal; unsupported subject kind; Attempt ID reused under different TaskRefs.

### MAJOR-11 — Error semantics are locally defined but cross-specification precedence is not

- Evidence: Node and Task contain overlapping error categories; Capability defines matching outcomes; Communication is expected to define an envelope later.
- Impact: Same failure can surface as incompatible categories or be misclassified at subsystem boundaries.
- Required resolution: Define a cross-spec semantic cause model (not wire envelope), precedence/primary-cause rules, and preservation of secondary causes. Communication later binds it to messages.
- Conformance needed: lifecycle denial vs role denial vs authorization denial; capability indeterminate vs policy denial; executor unavailable vs resource unavailable.

### MAJOR-12 — Capability definition version and matching contract needs more exact compatibility rules

- Evidence: Previous drafts required definition_version but did not define its token identity, ordering, exact-match behavior, or compatibility semantics.
- Impact: Independent implementations could compare or accept incompatible definitions differently.
- Required resolution: Use opaque, case-sensitive definition-version tokens; require exact version match in core v1; make unsupported required versions and mismatched assertion versions produce distinct deterministic outcomes; prohibit inferred lexical/numeric compatibility.
- Conformance needed: malformed version token; exact match; mismatched version; unsupported required version; coexisting versions; exact-pair extension compatibility.

### MAJOR-13 — Node role assignment and status observation records lack portable change/event semantics

- Evidence: Node specifies role authority and scoped status but leaves record version/event ordering, role removal effective time, and stale observation supersession to later Communication/Observability work.
- Impact: An independent implementation may continue using a stale Worker role or stale status observation.
- Required resolution: Specify the semantic revision/effective-order rules for role assignment and status observations, while leaving message transport and persistence implementation-specific.
- Conformance needed: delayed role removal; out-of-order status; old status after reactivation; duplicate administrative transition.

### MAJOR-14 — No cross-spec golden test vectors or executable conformance package exists

- Evidence: Each specification has scenario tables, but most scenarios are narrative and have no shared canonical input/evidence/expected-outcome fixtures.
- Impact: “Same externally observable behavior” cannot yet be mechanically checked by independent implementations.
- Required resolution: Create language-neutral semantic test vectors and a conformance profile describing fixtures, expected outcomes, versioning, and test coverage. A JSON fixture format may be used for the test package without making JSON the PACN wire protocol.
- Conformance needed: cross-implementation test runner contract, deterministic fixture identifiers, expected semantic outcomes, and negative vectors.

## 3.1 Follow-up disposition (2026-12-16)

The following direct contradictions have been corrected in the follow-up drafts; they remain subject to owner review:

- BLOCKER-01 and BLOCKER-02: Capability v0.1.3 separates assertion evidence classes/states from requester-specific authorization outcomes.
- BLOCKER-03 and BLOCKER-04: Task v0.1.3 aligns Attempt pre-start cancellation transitions and makes resource/retry defaults versus mandatory per-submission fields consistent.
- BLOCKER-07: Node v0.1.9, Capability v0.1.4 and Task v0.1.3 use the same tightened identifier grammar, including leading/trailing character constraints.
- BLOCKER-05 and BLOCKER-06: Capability v0.1.4 defines base predicate operators, composition outcomes, decision reference time, and deterministic freshness boundaries. Shared vectors are published in [core-semantic-test-vectors.md](../conformance/core-semantic-test-vectors.md).

The remaining MAJOR finding is the full conformance harness contract. Shared identity references, definition-version compatibility, error-cause semantics, and Node role/status event ordering have proposed resolutions in current Drafts. Task multi-attempt aggregation, lost-attempt reconciliation, and cancellation/completion ordering have proposed resolutions in Task v0.1.5 Draft. The new vectors are an initial subset, not full conformance.

## 3.2 Follow-up review — Task multi-attempt semantics

The next implementation-blocking Task gaps have been addressed in Task v0.1.4 Draft:

- **MAJOR-08 (multi-attempt aggregation):** default sequential execution is now explicit. Concurrent attempts require a versioned task-class declaration of bounded concurrency, side-effect safety, and deterministic aggregation. A success cannot hide an unresolved attempt unless the class contract proves the aggregate safe.
- **MAJOR-09 (lost-attempt reconciliation):** a lost Attempt remains an immutable `lost` record. Resolution is represented by append-only Reconciliation Records with explicit outcomes, authority, evidence, side-effect certainty, and supersession history. The logical Task state is derived from all attempts and accepted reconciliation records.
- Task state transitions now permit `unknown → queued` only when an accepted reconciliation establishes retry safety and the retry policy permits another attempt.
- Added TASK-REQ-115–124, TASK-CONF-055–064, and semantic vectors TASK-V-009–018. Aggregate-state precedence is explicit for overlapping active, unresolved, cancellation, and timeout conditions.
- Removed a duplicate traceability row for TASK-REQ-101 and split the requirement range so every Task requirement has one unambiguous traceability entry.

These are proposed normative semantics in a Draft revision. The owner must review them before acceptance.

## 3.3 Remaining independent-implementation blockers

The remaining conformance gate is **MAJOR-14 — Full fixture coverage and execution**. The [Conformance Harness Specification](../conformance/conformance-harness-specification.md) defines package structure, test adapter operations, runner behavior, profile claims, result reporting, and the distinction between semantic and pairwise interoperability testing. As of 2026-12-17, the vector package contains 187 human-readable vectors and references all 372 normative requirements. This is requirement-reference coverage, not executable fixture coverage or an execution result. The [requirement coverage matrix](../conformance/requirement-coverage-matrix.md) records requirement-to-scenario and requirement-to-vector references. Full conformance remains incomplete until MVP MUST requirements have executable fixtures and the adapter/runner are implemented and tested.

The core contracts are **not yet ready for end-to-end independent interoperability implementation**. The five MVP system contracts—Security, Scheduling, Execution, Communication and Artifact—remain necessary. Observability stays minimal and embedded in those contracts; it is not a separate MVP specification.


## 3.4 Follow-up review — canonical Task event ordering

Task v0.1.5 Draft closes BLOCKER-08 by replacing implementation-defined race precedence with a shared semantic rule:
- Attempt events have stable IDs and contiguous per-Attempt sequence values; consumers buffer gaps and apply events in order.
- The Worker terminal event reports the actual Attempt outcome; a cancellation request alone is never terminal.
- A confirmed stop may produce cancelled; a completed operation reports succeeded/failed; an unknown outcome remains lost/uncertain.
- Duplicate identical events are idempotent; conflicting terminal events, event-ID reuse with changed content, and unresolved sequence gaps fail closed.
- Superseded-claim events are evidence for reconciliation, not authority to mutate current state.
- Added TASK-REQ-125–128, TASK-CONF-065–068, and TASK-V-019–022.

Task v0.1.5 now has 130 normative requirements and 70 conformance scenarios. Worker Attempt event sequencing is explicitly separated from Task-authority event sequencing, and sequence continuity must survive Worker restart or fail closed. Added TASK-REQ-129–130 and TASK-CONF-069–070. This closes the identified Task state/attempt blockers at the semantic-contract level, subject to review and conformance testing.

## 3.5 Follow-up review — shared identity references

Node v0.1.10, Capability v0.1.5, and Task v0.1.6 Drafts resolve MAJOR-10 at the semantic-reference level:
- Node defines an opaque, stable Administrative Domain ID and NodeRef = (Administrative Domain ID, Node ID).
- Capability core v1 subjects are NodeRefs; device/service/executor scopes remain subresources. New subject kinds require a versioned extension contract.
- Task defines TaskRef = (Administrative Domain ID, Task ID), AttemptRef = (TaskRef, Attempt ID), and requires Worker references to use NodeRef.
- Submitter identity remains a Security-defined PrincipalRef; Task does not define principal categories or coerce principal references into Node references.
- Added NODE-REQ-096–099 / NODE-CONF-048–051, CAP-REQ-089–090 / CAP-CONF-045–047, TASK-REQ-131–134 / TASK-CONF-071–074, plus semantic vectors NODE-V-010, CAP-V-026–027 and TASK-V-025–027.

These rules define semantic identity tuples only; no wire format or serialization is mandated. The owner must review the Draft changes.

## 3.6 Follow-up review — definition version semantics

Capability v0.1.6 and Task v0.1.7 Drafts resolve MAJOR-12 with a deliberately conservative core-v1 rule:
- Definition version identifiers are opaque, bounded, case-sensitive tokens; they are not assumed to be semantic versions or ordered numbers.
- A definition identifier/version pair is immutable. Normative semantic changes require a new version.
- Capability matching requires exact assertion/requirement definition-version equality. Unsupported required versions are invalid requirements; mismatched assertion versions are indeterminate.
- Task admission pins an exact task-class definition version. Omission is resolved only by one explicit domain default; no implicit latest-version fallback is allowed.
- Executor version comparison follows the executor's declared version scheme; lexical comparison is not assumed.
- Any future cross-version compatibility must declare exact version pairs and deterministic semantics.
- Added CAP-REQ-091–097 / CAP-CONF-048–054 and TASK-REQ-135–139 / TASK-CONF-075–079, with CAP-V-028–033 and TASK-V-028–032.

These rules define identity and compatibility semantics without mandating a version-control tool, registry implementation, or wire encoding. The owner must review the Draft changes.

## 3.7 Follow-up review — shared error cause model

The new [Common Error Model](../specifications/common-error-model.md) v0.1.0 Draft resolves MAJOR-11 at the semantic-classification level:
- Defines one shared core category vocabulary across Node, Capability and Task.
- Separates error categories from Task/Attempt result outcomes.
- Defines ordered validation phases and deterministic primary/secondary cause selection.
- Preserves distinct authentication, authorization, policy, Node lifecycle, role, trust, availability, capability, resource, executor, claim, execution and uncertain-outcome causes.
- Keeps retryability under Task/task-class policy and leaves error envelopes/serialization to Communication.
- Added ERR-REQ-001–022 and ERR-CONF-001–012; cross-references were added to all three core specifications.

This is a shared normative Draft annex, not a wire protocol. Owner review is still required.

## 3.8 Follow-up review — Node event ordering

Node v0.1.12 Draft resolves MAJOR-13 by defining three independent, monotonic event domains:
- Administrative lifecycle revisions are scoped per NodeRef and require predecessor continuity.
- Role assignment/removal revisions are scoped per (NodeRef, role ID); delayed old assignments cannot restore removed roles.
- Operational status sequences are scoped per (NodeRef, source, status scope); cross-source sequence numbers are never compared.
- Conflicting status sources without declared precedence yield Unknown; status observations from an earlier lifecycle revision cannot prove current availability after lifecycle change.
- Event ID/revision reuse with changed content maps to state_conflict; receive order and wall-clock arrival do not determine authoritative state.
- Added NODE-REQ-101–106, NODE-CONF-053–058, and NODE-V-011–016.

These rules define semantic event ordering without mandating a database, event bus, or wire protocol. Owner review is still required.

## 3.9 Follow-up review — conformance harness contract

The [Conformance Harness Specification](../conformance/conformance-harness-specification.md) v0.1.0 Draft resolves the harness-interface design portion of MAJOR-14:
- Defines a language-neutral fixture package manifest and deterministic fixture semantics.
- Defines a test-only JSON Lines adapter with describe/reset/run_vector/shutdown operations; this does not define or constrain PACN runtime APIs.
- Defines runner behavior, profile/version pinning, pass/fail/unsupported/error results, requirement coverage, and machine-readable reports.
- Separates semantic conformance from pairwise interoperability conformance, which still depends on the Communication Specification.
- Current semantic vector package v1.3.0 contains 181 human-readable vectors and references all 366 normative requirements (100% requirement-reference coverage). This is not executable fixture coverage; the package remains incomplete for conformance execution.

MAJOR-14 is therefore partially resolved as a design contract. Full conformance remains blocked on fixture coverage and implementation of the test adapter/runner, which have not been authorized as runtime code.

## 4. Suggested order of closure

1. Complete the core-contract cross-specification review and obtain explicit owner acceptance of Node, Capability, Task and Common Error Model.
2. Draft only the five MVP system contracts: Security, Scheduling, Execution, Communication and Artifact. Keep Observability embedded and defer non-MVP concerns.
3. Define executable MVP fixtures and the smallest runner/adapter contract after the normative system contracts and common profile are stable.
4. Run pairwise interoperability fixtures against two independently developed implementations only after the Communication and other required system contracts are accepted.

## 5. Independent implementation readiness gates

A core contract set is ready for independent implementation only when:

- No normative requirements contradict one another.
- Every field that affects a decision has stable semantic meaning.
- Same supplied evidence and decision instant produce the same capability result.
- Task and Attempt state transitions and races have deterministic outcomes.
- Domain-scoped identity references are unambiguous.
- Version compatibility and unsupported behavior are testable.
- Each requirement has at least one scenario, and critical scenarios have concrete shared test vectors.
- A separate implementation can pass the same conformance suite without implementation-specific exceptions.

## 6. Review limitations

This is a desk review of the current normative text, not a code execution, protocol interoperability test, formal verification, or external standards review. Findings should be verified against subsequent specification revisions before closure.

## 3.10 Adversarial cross-specification review — 2026-12-16

The expanded review compared the 181 existing human-readable vectors against the current Node, Capability, Task, and Common Error Model drafts, with emphasis on combinations that cross specification ownership boundaries.

Five cross-specification vectors were added as XSP-V-001–005:
- **Node eligibility versus Task retry:** delayed lifecycle/role events, retained Capability evidence, expired claims, and retry reauthorization are tested together.
- **Capability match versus execution-time resource change:** a successful match is not treated as a reservation; pre-launch revalidation can prevent execution.
- **Independent event domains:** Node lifecycle, role, status, Capability assertion, Task, and Attempt ordering remain separately scoped under interleaved delivery.
- **Authentication and information disclosure:** an earlier authentication failure masks downstream Node and Capability facts.
- **Revocation and cancellation uncertainty:** Node revocation, lease expiry, cancellation, side-effect uncertainty, and retry safety are evaluated together.

The review also identified an unresolved contract-design point:

- **ADV-OPEN-01 — CLOSED by Task Specification v0.1.9.** TASK-REQ-141–146 now define one Claim Authority and per-Attempt serialization, a half-open lease interval `[start, expiry)`, strict rejection at equality, renewal acceptance at the Claim Authority linearization point, deterministic renewal/revocation/supersession ordering, fail-closed launch validation under declared time uncertainty, and the non-authoritative role of grace periods. The concrete Claim Authority and time/ordering mechanism remain profile decisions; implementations may differ while preserving the same externally observable semantics. TASK-V-051–056 and TASK-CONF-083–088 exercise the boundary and races.

No runtime, Runner, Adapter, service, device, or network changes were made. The five cross-specification vectors and six lease-boundary vectors are human-readable review cases, not executable fixtures. ADV-OPEN-01 is closed at the semantic-contract level; executable validation and independent runtime interoperability remain outstanding. The current specifications remain Draft and are not accepted by this review.

## 3.11 Claim/Lease boundary and race review — 2026-12-17

Task Specification v0.1.9 closes ADV-OPEN-01 without mandating a transport, database, consensus protocol, or specific clock implementation. It establishes the observable contract:
- One profile-designated Claim Authority serializes claim operations per Attempt.
- Lease validity is the half-open interval [start, expiry); equality with expiry is expired.
- Renewal is accepted only at a Claim Authority linearization point strictly before expiry and only for the current, unrevoked, unsuperseded generation.
- Renewal/revocation/supersession outcomes follow the authority's ordering identity, not wall-clock equality or message arrival order.
- A Worker must establish validity at executor launch and fail closed when the profile's time-uncertainty bound cannot prove validity.
- Grace periods cannot extend validity or permit post-expiry renewal/start.

Six human-readable vectors TASK-V-051–056 and six conformance scenarios TASK-CONF-083–088 cover exact expiry, renewal arrival versus linearization, equality at expiry, renewal/revocation orderings, launch-time uncertainty, and grace-period behavior.

The concrete Claim Authority and time/ordering mechanism remain Scheduling-profile decisions. This is intentional implementation freedom, not an unresolved semantic ambiguity. No Runtime, Runner, Adapter, service, device, or network change was made.



## 3.12 Cross-domain authority, Worker recovery, and external resource fencing — 2026-12-17

The follow-up design review is recorded in [Claim, Worker Recovery, and External Resource Fencing Review](claim-recovery-and-external-fencing-review.md).

The review identifies three distinct authority/enforcement boundaries that must not be collapsed:

- **Administrative-domain authority:** the current core contracts scope Node, Task, Attempt, and Claim references to a domain. They do not define federation or cross-domain delegation. A remote domain MUST NOT be assumed to share the home domain's Claim Authority or authorization state.
- **Worker process recovery:** lease expiry, Node revocation, and rejection of stale Attempt events protect control-plane state; none proves that an isolated executor process has terminated. Execution lifecycle and containment evidence belong to the Execution contract.
- **External resource fencing:** a per-Attempt Claim Generation is not automatically a fencing token understood by a storage system, device, deployment target, or other external resource. A resource can reject stale operations only when its enforcement point validates and atomically remembers an appropriately scoped fencing value.

No new normative Task requirements are introduced in this review. The current Task semantics remain unchanged. The follow-up system specifications must define the missing contracts before PACN can claim safe cross-domain execution or end-to-end fencing for side-effecting tasks.