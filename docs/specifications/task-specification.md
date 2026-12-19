# PACN Task Specification

- Specification ID: PACN-TASK
- Version: 0.1.22
- Status: **Accepted — PACN MVP v1 baseline**
- Document class: Accepted normative specification
- Date: 2026-12-17
- Depends on: Design Foundation v1.0; Node Specification v0.1.13; Capability Specification v0.1.8; Common Error Model v0.1.4
- Related specifications: Security, Scheduling, Execution, Communication, Artifact, Observability

> This accepted specification defines the portable task contract and externally observable lifecycle. It does not define a wire protocol, API, scheduler algorithm, executor implementation, sandbox mechanism, or artifact-transfer protocol; those bindings are supplied by the accepted MVP profile and system specifications.

## 1. Purpose and scope

The Task Specification defines how an authorized client requests bounded work from a PACN administrative domain, how the domain validates and tracks that request, how a Worker claims and reports an attempt, and how results, cancellation, retries, and uncertain outcomes are represented.

PACN coordinates tasks; it does not promise transparent CPU/RAM pooling, live process migration, exactly-once execution, or unrestricted remote shell access.

### 1.1 In scope

- Task identity, submitter reference, idempotent submission, and task envelope semantics.
- Task intent, executor selection constraints, inputs, outputs, and resource requirements.
- Admission, assignment, claim, lease, execution, cancellation, completion, and reconciliation states.
- Attempt identity and at-least-once delivery implications.
- Error categories, retryability, uncertainty, and side-effect reporting.
- Result and artifact reference semantics.
- Compatibility, authorization boundaries, and conformance scenarios.

### 1.2 Out of scope

- Principal taxonomy, authentication, credentials, and authorization policy details (Security Specification).
- Candidate ranking and scheduling algorithms (Scheduling Specification).
- Executor catalogue, command invocation, isolation, OS-specific process management, and resource enforcement mechanisms (Execution Specification).
- Artifact transfer, storage API, content scanning, retention, and access-control implementation (Artifact Specification).
- Transport, message delivery mechanism, API routes, serialization, and cryptographic protocol (Communication Specification).

## 2. Normative language and identifiers

MUST, MUST NOT, REQUIRED, SHOULD, SHOULD NOT, and MAY are normative terms. Requirements use stable identifiers `TASK-REQ-nnn`; scenarios use `TASK-CONF-nnn`.

An implementation claiming conformance MUST identify the exact Task Specification version and any optional task-class or executor profile it supports.

## 3. Terminology

| Term | Definition |
|---|---|
| Task | A durable logical request for a bounded unit of work. |
| Submitter | An authenticated principal that requests task creation; not necessarily a Node. |
| Task ID | Stable identifier for one logical task within its administrative domain. |
| Administrative Domain ID | The stable identifier for the domain in which a Task or Node identity is scoped. |
| NodeRef | The Node Specification's exact pair of Administrative Domain ID and Node ID. |
| TaskRef | The exact pair of Administrative Domain ID and Task ID. |
| AttemptRef | The TaskRef plus the Attempt ID scoped to that Task. |
| PrincipalRef | A Security-defined typed reference to a submitting or acting principal; Task does not define its categories. |
| Idempotency key | Submitter-scoped key used to recognize repeated submission of the same logical request. |
| Attempt | One authorized execution try associated with a Task. |
| Executor | A named, versioned implementation capability that performs a defined task class. |
| Worker | A Node assigned and authorized to execute a task attempt. |
| Claim | A time-bounded assignment accepted by a Worker for one attempt. |
| Lease | A bounded validity interval for a claim or execution ownership. |
| Side effect | A change outside the task's isolated transient computation, including external writes, deployments, messages, or persistent mutations. |
| Uncertain outcome | A state in which the system cannot establish whether execution or side effects occurred. |
| Reconciliation | A process that resolves an uncertain attempt using authoritative evidence or explicit human review. |
| Artifact reference | An opaque reference to an input or output object governed by the Artifact Specification. |

## 4. Task conceptual model

A Task is distinct from its submitter, selected Worker, executor, and execution attempt. A Task may have zero or more attempts, but attempts MUST NOT be confused with separate logical tasks.

A Task is identified by a TaskRef consisting of its Administrative Domain ID and Task ID. An Attempt is identified within that Task by the TaskRef and Attempt ID. A Worker is identified by a NodeRef from the Node Specification. A submitter is identified by a Security-defined PrincipalRef; Task does not define or reinterpret principal categories.

A task request has five conceptual groups:

1. **Identity and authority references** — Task ID, administrative domain, submitter principal reference, idempotency scope.
2. **Intent and constraints** — task class, executor requirement, capability predicates, platform constraints, priority hint and deadline.
3. **Inputs and execution parameters** — typed parameters and authorized input artifact references.
4. **Resource and side-effect policy** — budgets, workspace scope, network and external side-effect declarations, retry policy.
5. **Lifecycle and result** — state, attempt history, timestamps, result summary, failure details and output artifact references.

The exact field names and encoding are not mandated, but all required semantics MUST be represented.

**TASK-REQ-001** An implementation MUST distinguish a logical Task from each execution Attempt.

**TASK-REQ-002** Every Task MUST have a stable, domain-scoped Task ID that is not reused for another logical Task.

**TASK-REQ-003** Every accepted Task MUST identify the authenticated submitter principal or an auditable delegated submission authority.

**TASK-REQ-004** A submitter principal MUST NOT be treated as a Node or Worker solely because it submits a Task.

**TASK-REQ-005** Every attempt MUST have a distinct attempt identity or an equivalent unambiguous sequence identity within its Task.

**TASK-REQ-006** A Task MUST reference its administrative domain and MUST NOT be interpreted as globally addressable without an explicit federation contract.

**TASK-REQ-007** Task identity and attempt identity MUST remain stable across retries, reconciliation, and transport redelivery.

## 5. Submission contract

A submit request MUST express the desired work as a declared task class and typed parameters, not as an unrestricted command string.

Conceptual task request information:

| Member | Required semantics |
|---|---|
| task_class | Namespaced, policy-recognized kind of work |
| task_class_version | Exact version of the immutable task-class definition used for admission and execution |
| executor_constraint | Optional executor identifier and version/range constraints |
| requirements | Capability predicates using Capability Specification semantics |
| inputs | Typed values and/or authorized Artifact references |
| parameters | Task-class-defined structured parameters |
| resource_budget | Requested and enforceable limits with explicit units |
| side_effects | Declared external effects and required permission scopes |
| retry_policy | Maximum attempts and rules for safe retry |
| deadline | Optional absolute deadline or bounded duration with defined start point |
| priority | Optional policy-bounded hint, not an authorization level |
| idempotency_key | Submitter-scoped duplicate-submission key |

**TASK-REQ-008** A Task MUST identify a task class using a fully qualified, namespaced identifier.

**TASK-REQ-009** A Task class MUST have a versioned definition that specifies parameter semantics, input/output contract, side-effect expectations, and required executor behavior.

**TASK-REQ-010** A Task MUST NOT rely on a display label or natural-language prompt as the sole machine-readable execution contract.

**TASK-REQ-011** Arbitrary shell commands, unrestricted scripts, or arbitrary uploaded executables MUST NOT be enabled by default.

**TASK-REQ-012** An executor MUST be identified by a stable namespaced identifier and version or an explicitly defined compatibility range.

**TASK-REQ-013** A Task MUST express capability requirements using identifiers, types, predicates, freshness and scope semantics defined by the Capability Specification.

**TASK-REQ-014** A Task MUST distinguish required constraints from optional preferences or ranking hints.

**TASK-REQ-015** A Task MUST identify resource budgets with unambiguous units and distinguish requested resources from limits the Worker can enforce.

**TASK-REQ-016** A Task MUST declare externally visible side effects or explicitly declare that its task-class definition has no external side effects.

**TASK-REQ-017** A Task MUST NOT contain credentials or secrets as ordinary parameters or artifact content unless a separately accepted Security contract authorizes a controlled secret reference mechanism.

**TASK-REQ-018** A Task MUST reference inputs and outputs through typed values or Artifact references; it MUST NOT assume shared filesystem paths between Nodes.

**TASK-REQ-019** A Task submission MUST be validated for structure, task-class support, authorization, policy, and mandatory compatibility before it can be admitted to execution.

**TASK-REQ-020** A Task MUST be rejected before execution when required task-class semantics, mandatory executor constraints, or mandatory capability definitions are unsupported.

### 5.1 Identifier syntax

```text
identifier  = namespace ":" local-name
namespace   = "pacn" / reverse-domain
reverse-domain = label "." label *("." label)
local-name  = segment *("." segment)
segment     = lowercase-letter / (lowercase-letter *(lowercase-letter / digit / "-" / "_") (lowercase-letter / digit))
label       = alnum / (alnum *(alnum / "-") alnum)
alnum       = lowercase-letter / digit
```

Identifiers MUST contain only lowercase ASCII characters, digits, dots, hyphens, underscores, and the single namespace separator colon; MUST NOT contain whitespace; and MUST NOT exceed 255 ASCII bytes. The `pacn` namespace is reserved to PACN. Extension task classes and executors MUST use a namespace controlled by or explicitly delegated to their defining authority. Reverse-domain labels MUST begin and end with a lowercase letter or digit. Each local-name segment MUST begin with a lowercase letter and end with a lowercase letter or digit; hyphens and underscores MAY appear only internally. Implementations MUST compare identifiers exactly and MUST NOT lowercase, normalize, alias, or infer equivalence at runtime. Display labels are not identifiers.

### 5.2 Idempotent submission

The idempotency key is scoped to the submitter principal and administrative domain. It prevents accidental creation of multiple logical tasks when a submission is retried due to lost responses; it does not make execution itself exactly-once.

**TASK-REQ-021** A repeated submission with the same submitter scope, idempotency key, and semantically identical request MUST resolve to the same logical Task.

**TASK-REQ-022** Reuse of an idempotency key with a semantically different request MUST be rejected as an idempotency conflict.

**TASK-REQ-023** Idempotency records MUST be retained for a declared period sufficient for the implementation's documented retry behavior; expiry behavior MUST be explicit.

**TASK-REQ-024** A submitter MUST be able to distinguish a newly created Task from a previously accepted Task returned due to duplicate submission.

**TASK-REQ-152** Idempotency comparison MUST use the typed semantic request defined by the exact task-class definition version pinned or deterministically resolved for admission. The task-class definition MUST identify every task-affecting field and MUST state any deviation from the default comparison rules in this requirement. Unless explicitly overridden by the pinned immutable definition, comparison MUST use exact typed values without implicit type coercion or numeric rounding; object member order MUST NOT affect equality; array order MUST affect equality; opaque Artifact references and identifiers MUST compare by their complete defined identity; and absolute deadlines and duration deadlines MUST retain their distinct declared reference-point semantics. An omitted optional field is equivalent to its effective default only when that default is declared by the pinned immutable task-class definition. Explicit null, omission, and a supplied value MUST remain distinct unless the definition explicitly declares them equivalent. All task-affecting request fields, including priority and policy-relevant hints, MUST participate in comparison after applying only explicitly defined policy normalization. Transport-only metadata MUST be excluded. A request whose task-affecting comparison semantics cannot be determined MUST be rejected rather than guessed.

**TASK-REQ-153** For each (Administrative Domain ID, submitter PrincipalRef, idempotency key) scope, the admission authority MUST atomically establish, at a single linearization point, a binding for an accepted idempotency key to exactly one semantic request and TaskRef. Concurrent semantically identical submissions MUST resolve to that same TaskRef and identify reused acceptance. Concurrent submissions with different semantic requests MUST NOT create multiple Tasks under that key: the request whose binding linearizes first MAY be accepted, and every conflicting request MUST receive an idempotency conflict. Network arrival time and wall-clock timestamps MUST NOT determine the winner. A submission rejected before acceptance MUST NOT reserve the key.

**TASK-REQ-154** A newly issued claim MUST have a non-empty validity interval: its expiry instant MUST be strictly later than its start instant. A Claim Authority MUST reject a claim whose expiry is equal to or earlier than its start and MUST NOT publish it as a valid claim.

**TASK-REQ-155** An accepted renewal MUST preserve the current claim's start instant and MUST set an expiry strictly later than the current expiry. A renewal that does not extend the current validity interval MUST be rejected without changing the current claim or its generation. Profiles MAY choose renewal durations and scheduling policy, but MUST NOT redefine a shortening or same-expiry operation as a successful renewal.

**TASK-REQ-156** The maximum-attempt limit in a Task's retry policy MUST count the total number of Attempts created for that Task, including the initial Attempt. The limit MUST be a positive integer. Once the number of created Attempts reaches the limit, no further Attempt may be created for that Task.

**TASK-REQ-157** The Task authority MUST atomically serialize retry-eligibility evaluation and creation of the next Attempt for a Task. Concurrent or duplicate retry triggers for the same next Attempt ordinal MUST resolve to one identical AttemptRef and MUST NOT create or consume additional Attempt ordinals. A new ordinal MAY be created only when the prior Attempt history, accepted reconciliation evidence where applicable, current retry policy, and current authorization permit another Attempt.

### 5.3 Task-class definition version

A task-class definition version is an opaque identity token, not an ordered version number. It MUST use the same token syntax as the Capability Specification: 1–128 ASCII characters from letters, digits, dot, underscore, hyphen, and plus; the first character MUST be a letter or digit; comparison is exact and case-sensitive.

An accepted Task MUST pin one exact task-class definition version for its entire lifecycle, including retries and reconciliation. If a submission omits the version, the admission authority MAY resolve it only when the domain has one explicitly configured default for that task class; the accepted Task MUST expose the selected version. If no unique default exists, admission MUST fail rather than select an arbitrary or latest version.

A task-class definition is immutable for a given identifier and version. Changes to required fields, defaults, input/output semantics, side effects, resource bounds, retry rules, or aggregation semantics require a new version. Core v1 requires exact version identity; implementations MUST NOT infer compatibility by lexical or numeric ordering. A future compatibility extension MUST declare exact compatible version pairs and deterministic semantic preservation rules.

Executor versions are separate from task-class definition versions. An executor definition MUST declare its own version scheme and compatibility rules; implementations MUST NOT assume lexical ordering unless that scheme explicitly defines it.

## 6. Admission and eligibility

Task admission, scheduling eligibility, and execution authorization are separate decisions.

- **Admission** validates whether the domain accepts the request.
- **Eligibility** determines whether a candidate Worker appears to satisfy role, status, capability, and policy constraints.
- **Assignment** selects a candidate according to Scheduling policy.
- **Execution authorization** determines whether the specific principal, Node, executor, task class, resources, inputs, and side effects are permitted.
- **Launch validation** rechecks volatile evidence and enforceable constraints immediately before execution.

**TASK-REQ-025** Successful admission MUST NOT be represented as proof that a Worker has been selected or execution is authorized.

**TASK-REQ-026** A Worker MUST be a Node with the required assigned role and eligible administrative lifecycle as defined by the Node Specification.

**TASK-REQ-027** Capability match MUST NOT be treated as authorization to execute the Task.

**TASK-REQ-028** A Task MUST NOT be assigned to a Node whose relevant operational observation is stale, unknown, unavailable, or outside the requested interaction scope when current availability is required.

**TASK-REQ-029** A Worker MUST revalidate volatile capability and resource requirements before launch.

**TASK-REQ-030** If a required condition ceases to hold before launch, the attempt MUST NOT start and the reason MUST be reported distinctly from task execution failure.

**TASK-REQ-031** A policy or authorization denial MUST NOT be mislabeled as a capability mismatch or operational unavailability.

**TASK-REQ-032** Unknown, missing, stale, conflicting, or unauthorized evidence MUST NOT be treated as satisfying a required predicate.

## 7. Task lifecycle

The lifecycle describes the logical Task. Attempt-level states and Worker process states are separate.

### 7.1 Task states

| State | Meaning | Terminal |
|---|---|---|
| submitted | Request received but admission decision not complete | No |
| rejected | Request rejected before execution | Yes |
| queued | Admitted and awaiting assignment | No |
| assigned | Worker selected; claim not yet accepted | No |
| running | At least one attempt has started and is executing | No |
| cancel_requested | Cancellation accepted as a request; execution may continue | No |
| succeeded | Task completed successfully under its declared result contract | Yes |
| failed | Task definitively failed and no further attempt is authorized | Yes |
| cancelled | Task is confirmed stopped according to cancellation semantics | Yes |
| timed_out | Deadline or execution time limit ended the Task with a known outcome | Yes |
| expired | Task expired before execution began | Yes |
| unknown | Outcome cannot currently be determined; reconciliation is required | No |
| manual_review | Automated reconciliation cannot safely resolve the outcome | No |

Allowed logical transitions:

- submitted → queued | rejected
- queued → assigned | cancel_requested | expired
- assigned → queued | running | failed | cancel_requested | unknown
- running → succeeded | failed | cancel_requested | timed_out | unknown
- cancel_requested → cancelled | succeeded | failed | timed_out | unknown
- unknown → queued | succeeded | failed | cancelled | timed_out | manual_review
- manual_review → queued | succeeded | failed | cancelled | timed_out (only through an authorized, auditable resolution)

Terminal states MUST NOT transition to a different terminal state. A new execution after a terminal result requires a new Task, linked by an explicit relationship if needed.

**TASK-REQ-033** Implementations MUST enforce the permitted Task state transitions.

**TASK-REQ-034** Every state transition MUST be attributable to an authorized principal or documented automated policy and MUST have an event time.

**TASK-REQ-035** State changes MUST be monotonic with respect to the recorded event history; delayed messages MUST NOT silently roll back a newer state.

**TASK-REQ-036** A Task MUST NOT be marked succeeded until its task-class-defined success conditions and required result evidence are satisfied.

**TASK-REQ-037** A Task MUST NOT be marked failed when the system only knows that the Worker disconnected and the execution outcome is uncertain.

**TASK-REQ-038** unknown and manual_review MUST NOT be treated as successful, failed, cancelled, or safe-to-retry terminal outcomes.

**TASK-REQ-039** A Task terminal state MUST be immutable. Corrections to erroneous records MUST be represented by an auditable correction or superseding record, not silent mutation.

**TASK-REQ-040** A Task MUST expose enough state and event information for a client to distinguish admission, queueing, assignment, execution, cancellation, completion, and uncertainty.

### 7.2 Attempt states

An attempt has its own state independent of the logical Task:

| Attempt state | Meaning |
|---|---|
| created | Attempt record exists but has not been claimed |
| claimed | A Worker accepted the attempt under a valid claim |
| preparing | Worker is validating inputs and preparing the execution context |
| running | Executor has started the task-class operation |
| succeeded | Attempt produced a valid success result |
| failed | Attempt definitively failed |
| cancelled | Attempt is confirmed stopped |
| timed_out | Attempt exceeded a declared enforced time limit |
| lost | Worker/claim was lost and outcome requires reconciliation |
| rejected | Worker rejected the assignment before execution |

**TASK-REQ-041** Every attempt MUST identify the Worker Node, executor, attempt sequence, claim/lease reference, and start/result times when known.

**TASK-REQ-042** A Worker MUST distinguish rejection before execution from failure after execution has started.

**TASK-REQ-043** A Worker MUST report whether execution started, whether side effects may have occurred, and whether the outcome is known.

**TASK-REQ-044** A Task with multiple attempts MUST preserve the history and result of every attempt; a later attempt MUST NOT erase an earlier uncertain or side-effecting attempt.

### 7.3 Attempt transition rules

The attempt lifecycle is distinct from the logical Task lifecycle. The normal path is:

```text
created → claimed → preparing → running → succeeded
                                  ├──→ failed
                                  ├──→ cancelled
                                  ├──→ timed_out
                                  └──→ lost
created ──→ rejected
claimed ──→ rejected | cancelled (confirmed no-start) | lost
preparing ──→ rejected | cancelled (confirmed no-start) | lost
```

A Worker rejection is valid only before the executor starts. A claimed or preparing attempt MAY become cancelled only when the Worker provides authoritative evidence that execution did not start, such as an executor launch record proving no launch occurred; a mere timeout or lost connection is insufficient. Once execution may have started, loss of contact or lease expiry MUST be represented as `lost`/uncertain, not as a pre-execution rejection or confirmed cancellation. An attempt in `lost` requires reconciliation and MUST NOT be silently reset to `created`.

### 7.4 Attempt concurrency and Task outcome aggregation

The default execution model is sequential attempts: a Task MUST NOT have more than one active Attempt at a time. A Task class MAY explicitly permit concurrent attempts only when its versioned definition declares a bounded concurrency limit, the side-effect/concurrency safety conditions, and a deterministic result-aggregation rule. An implementation MUST NOT infer concurrency safety from idempotency alone.

The logical Task state is an aggregate over its attempts and accepted reconciliation records:

| Task state | Required aggregate condition |
|---|---|
| cancel_requested | Cancellation has been accepted but all relevant Attempts are not yet confirmed stopped or reconciled |
| running | At least one Attempt remains in the `running` state with no authoritative terminal outcome accepted |
| unknown | No Attempt remains in `running`, and at least one Attempt is `lost` or otherwise has unresolved execution or side-effect uncertainty |
| assigned | At least one current Attempt is `created`, `claimed`, or `preparing`; no Attempt is `running` or unresolved |
| succeeded | A valid success satisfies the task-class result contract, and no other Attempt remains unresolved in a way that could invalidate the result or violate side-effect policy |
| failed | No Attempt is active or unresolved, no retry remains authorized, and the Task has a definitive unsuccessful outcome |
| cancelled | Cancellation is confirmed for every Attempt that could still execute; no unresolved Attempt may still produce effects |
| queued | No Attempt is active or unresolved in a way that blocks retry, and another Attempt is permitted by the retry policy |
| timed_out | The deadline or enforced limit has a known outcome and no Attempt remains active or unresolved |
| expired | The Task expired before any Attempt began |
| manual_review | Conflicting evidence or policy makes automated aggregation unsafe |

For a Task with concurrent Attempts, a successful Attempt MUST NOT by itself make the Task succeeded while another Attempt remains unresolved, unless the task-class definition explicitly defines an aggregation rule that proves the unresolved Attempt cannot invalidate the Task outcome or violate its side-effect contract. A task class that permits concurrent attempts MUST define how partial success, duplicate effects, cancellation, timeout, and conflicting results are aggregated. Its aggregation rule MUST be total and deterministic over every terminal Attempt outcome combination admitted by the declared concurrency model. After retry eligibility is evaluated, the rule MUST map each permitted complete outcome set to exactly one terminal Task state (`succeeded`, `failed`, `cancelled`, `timed_out`, or `manual_review`). A missing, partial, nondeterministic, or inapplicable rule MUST result in `manual_review`; implementations MUST NOT choose a terminal outcome by event arrival order, timestamp, or implementation-local preference.

A Task MUST NOT become cancelled merely because a cancellation request was accepted. All Attempts that could still execute MUST be confirmed stopped or otherwise safely reconciled. A Task MUST NOT become failed, succeeded, or timed_out while unresolved side effects could invalidate that outcome, except where an explicit task-class aggregation contract defines a safe result.

When aggregate conditions overlap, implementations MUST apply this precedence: manual_review for conflicting evidence; cancel_requested while an accepted cancellation remains unresolved; running while at least one Attempt remains in the `running` state; unknown when no Attempt remains in `running` but at least one Attempt is lost or unresolved; assigned when at least one current Attempt is in `created`, `claimed`, or `preparing` and no higher-precedence condition applies; queued only when no current Attempt is active or unresolved and retry is permitted. A lost Attempt is not counted as `running` merely because its process may still be executing; that uncertainty is represented by Task state `unknown` unless another Attempt remains `running`. A Task may become timed_out only when the deadline/limit outcome is known and no Attempt remains active or unresolved; expired applies only before any Attempt begins.

### 7.5 Attempt event ordering and cancellation/completion races

An Attempt event is a protocol-visible fact that may affect Attempt or Task state. A Worker-originated Attempt event MUST be bound to the Task ID, Attempt ID, Worker Node reference, and claim generation.

For Worker-originated Attempt events, the assigned Worker is the sequence authority and MUST use a monotonically increasing, contiguous sequence beginning at 1 for each Attempt. The sequence MUST NOT reset across process restarts, reconnections, or redelivery. The Worker MUST persist or otherwise preserve sufficient sequence continuity to prove the ordering. If continuity cannot be established, the Attempt outcome MUST be treated as lost/uncertain and reconciled. The Task authority separately assigns the monotonically increasing Task-level sequence for accepted logical Task events; Task-level and Worker Attempt-level sequences MUST NOT be conflated. Every event MUST also have a stable event ID. Event timestamps are diagnostic and MUST NOT determine event order.

A consumer MUST apply events in sequence order. An event received with a sequence greater than the next expected sequence MUST be buffered; it MUST NOT change authoritative state until all preceding sequence values have been received. A repeated event with the same event ID and identical semantic content is a duplicate and MUST be idempotent. Reuse of an event ID with different semantic content is a conflict.

A Worker MUST emit at most one authoritative terminal event for an Attempt. Its outcome MUST be one of succeeded, failed, cancelled, timed_out, or rejected. Rejected is valid only when execution is proven not to have started. Cancelled is valid only when the executor is confirmed stopped. Timed_out is valid only when an enforced execution time limit is confirmed. A terminal event MUST include the side-effect certainty and evidence required by the task-class result contract.

A cancellation request is not a terminal event and MUST NOT itself determine the Attempt outcome. The Worker-reported terminal outcome is authoritative for what happened in that Attempt: if execution completed, the Worker reports succeeded or failed; if the executor was confirmed stopped before completion, it reports cancelled; if the outcome cannot be established, the Attempt is lost/uncertain. A control plane MUST NOT infer cancellation or completion from message arrival order, request acceptance time, or wall-clock timestamps.

If two distinct terminal events for the same Attempt conflict, or an event sequence gap prevents establishing the terminal history, the consumer MUST preserve the evidence and mark the outcome unresolved; the logical Task MUST remain unknown or enter manual_review. It MUST NOT select the last-arriving event as authoritative.

An event from a superseded or expired claim generation MUST NOT directly commit authoritative Attempt or Task state. It MAY be retained as evidence for a Reconciliation Record under Section 7.6.

### 7.6 Lost Attempt reconciliation

An Attempt that enters `lost` remains in the `lost` state as an immutable historical execution state. Reconciliation does not rewrite the Attempt state; it appends a separate Reconciliation Record linked to the Task and Attempt.

A Reconciliation Record MUST contain:
- a stable record ID and revision/sequence within the Attempt;
- the Task ID, Attempt ID, Worker Node reference, and relevant claim generation;
- the reconciliation authority and decision time;
- an outcome of `confirmed_succeeded`, `confirmed_failed`, `confirmed_cancelled`, `confirmed_timed_out`, `confirmed_not_started`, or `unresolved`;
- side-effect certainty and evidence references;
- the prior record reference when it supersedes an earlier reconciliation record.

Only an authority permitted by the Security contract MAY issue or supersede a Reconciliation Record. Security authorization MUST be evaluated when the record is accepted, not inferred from the authority's identity at an earlier decision time. The Task authority MUST serialize acceptance of Reconciliation Records within each Attempt's reconciliation stream and assign each accepted record a strictly increasing sequence beginning at 1. This sequence is the authoritative record order; decision timestamps are diagnostic and MUST NOT determine order. A sequence value MUST NOT be reused.

Each Attempt's accepted Reconciliation Records MUST form one linear append-only chain with at most one effective head. The first accepted record MUST NOT name a superseded record. Every later accepted record MUST identify the current effective head as the record it supersedes. A record that names an older head, creates a second successor to an already superseded record, or otherwise creates a branch MUST be rejected as a state conflict and MUST NOT change the effective outcome. A concurrent submission is ordered by the Task authority's acceptance sequence; the first valid append advances the head, and a competing append based on the previous head is stale and MUST be rejected rather than silently merged or applied as last-write-wins.

A record ID and its sequence MUST each be unique within the Attempt. Redelivery of the same record ID with identical semantic content MUST be idempotent and MUST NOT append another record. Reuse of a record ID with different semantic content, or reuse of a sequence for a different record, MUST be surfaced as a conflict and MUST NOT alter the accepted chain. The semantic content comparison MUST include the Task/Attempt/Worker/claim references, authority, outcome, side-effect certainty, evidence references, and supersession reference; transport-only metadata and delivery timestamps are excluded.

A `confirmed_not_started` outcome requires authoritative evidence that the executor never started and no task side effect occurred. A `confirmed_timed_out` outcome requires authoritative evidence that the declared execution time limit was enforced and the executor stopped, plus evidence sufficient for the task-class result and side-effect certainty contract. A `confirmed_succeeded`, `confirmed_failed`, or `confirmed_cancelled` outcome requires evidence sufficient for the task-class result contract. If evidence conflicts or is insufficient, the outcome MUST remain `unresolved` and the Task MUST remain `unknown` or enter `manual_review`. A late Worker event, including one from an expired or superseded claim, is evidence only; it MUST NOT directly replace an accepted reconciliation outcome. Any changed conclusion MUST be recorded through a valid superseding record with additional or corrected evidence.

A reconciled Attempt remains `lost`; its effective outcome is obtained from the single latest accepted record in the ordered chain. A Task MAY transition from `unknown` to `queued` only when that effective record establishes that retry is safe and the current retry policy permits another Attempt. A Task MAY transition to a final state only when the aggregate conditions in Section 7.4 are satisfied.

## 8. Assignment, claim, and lease

A selected Worker must accept a bounded assignment before it owns an attempt. The lease is a coordination mechanism, not proof that a process has stopped when it expires.

**TASK-REQ-045** A claim MUST be bound to one Task, one attempt, one Worker Node, and one administrative domain.

**TASK-REQ-046** A claim MUST have an expiry or explicit revocation condition.

**TASK-REQ-047** A Worker MUST NOT execute an attempt without a valid claim and required authorization.

**TASK-REQ-048** A Worker MUST reject a claim addressed to a different Node identity or attempt.

**TASK-REQ-049** Claim renewal MUST be attributable to the assigned Worker and MUST NOT extend a claim that has been revoked or superseded.

**TASK-REQ-050** The system MUST prevent two Workers from simultaneously holding valid exclusive claims for the same attempt.

**TASK-REQ-051** Claim expiry MUST NOT be interpreted as proof that the Worker process or side effects have stopped.

**TASK-REQ-052** If a claim expires after execution may have started, the attempt MUST enter an uncertain/lost state until reconciled.

**TASK-REQ-053** If the system can prove an attempt never started, it MAY return the Task to queued or create a replacement attempt according to policy.

**TASK-REQ-054** Lease duration, renewal interval, and grace period MAY be profile-configurable, but their expiry and race behavior MUST be explicit and testable.

## 9. Delivery, duplication, and retry semantics

PACN does not promise exactly-once execution. Communication may redeliver messages; a Worker may crash after performing side effects but before reporting completion.

**TASK-REQ-055** Implementations MUST NOT claim exactly-once execution unless a separately specified mechanism proves that guarantee for the relevant task class and side effects.

**TASK-REQ-056** Duplicate delivery of the same Task or attempt MUST NOT create a second logical Task or a second valid exclusive claim.

**TASK-REQ-057** Each attempt MUST have a stable identifier so duplicate status/result messages can be recognized.

**TASK-REQ-058** A retry MUST create a distinct attempt under the same logical Task and MUST preserve previous attempt outcomes.

**TASK-REQ-059** Automatic retry after an uncertain outcome MUST be disabled by default.

**TASK-REQ-060** Automatic retry of a task with external side effects MUST require an explicit task-class or policy declaration that makes the retry safe, such as a proven idempotency mechanism or a reconciliation result showing the prior attempt did not perform the side effect.

**TASK-REQ-061** A retry policy MUST define maximum attempts, eligible failure categories, backoff behavior or profile reference, and behavior for uncertain outcomes.

**TASK-REQ-062** A retry MUST NOT bypass a changed authorization decision, revoked credential, suspended Node, or current policy restriction.

**TASK-REQ-063** A Task MUST distinguish retryable failure, non-retryable failure, and uncertain outcome.

**TASK-REQ-064** A client MUST NOT interpret a lost response as proof that submission or execution did not occur; it MUST use the same idempotency key or query the existing Task.

## 10. Cancellation and deadlines

Cancellation is a request to stop, not a guarantee of immediate process termination or rollback of side effects.

**TASK-REQ-065** A cancellation request MUST be authenticated and authorized for the target Task.

**TASK-REQ-066** A Task MUST expose whether cancellation is requested, acknowledged by the Worker, and confirmed complete.

**TASK-REQ-067** A Worker MUST report whether the attempt was stopped and whether side effects may already have occurred.

**TASK-REQ-068** A Task MUST NOT be marked cancelled solely because the control plane accepted a cancellation request.

**TASK-REQ-069** If completion races with cancellation, the implementation MUST resolve the outcome using an explicit event ordering or authoritative result rule; it MUST NOT report both success and cancellation as final outcomes.

**TASK-REQ-070** A deadline MUST define its reference point (for example, submission, admission, or execution start) and whether it is an absolute instant or duration.

**TASK-REQ-071** A timeout MUST distinguish a known enforced execution timeout from a control-plane observation timeout or Worker disconnection.

**TASK-REQ-072** A timeout or cancellation MUST NOT imply that external side effects were rolled back.

**TASK-REQ-158** Every Task deadline MUST declare exactly one deadline kind: `admission`, `start`, or `completion`. The pinned task-class definition MUST define the observable event that satisfies that kind: Task admission acceptance, first Executor start, or Task completion respectively. An implementation MUST NOT infer deadline kind from whether the value is absolute or duration-based. A deadline whose kind or required event semantics are absent or unsupported MUST be rejected before admission.

**TASK-REQ-159** An absolute deadline MUST resolve to one unambiguous instant. A duration deadline MUST identify one authoritative reference event and MUST resolve to an instant by adding the declared duration to that event's authoritative instant; message receipt time or an implementation-local wall clock MUST NOT substitute for the reference event. For admission and start deadlines, the required event MUST occur strictly before the resolved deadline instant. For a completion deadline, completion is met only when its authoritative completion instant is strictly before the deadline instant. Equality is a missed deadline. If the required event's time cannot be established with sufficient certainty to determine which side of the deadline it falls on, the deadline result MUST be unknown; implementations MUST NOT guess.

**TASK-REQ-160** When a start deadline is reached before any Executor has started, a Task MAY become `expired` only when authoritative evidence establishes that no Attempt started and no Attempt remains capable of starting. If any Attempt may have started or may still start, the Task MUST remain unresolved (`unknown` or another applicable non-terminal state) until that uncertainty is resolved; deadline passage alone MUST NOT establish `expired` or `timed_out`.

**TASK-REQ-161** A Task with a completion deadline MUST expose a separate deadline status of `met`, `missed`, or `unknown`, based on authoritative completion-time evidence. This status MUST NOT replace or rewrite the execution outcome: a Task that completes successfully after a completion deadline MAY remain `succeeded` with deadline status `missed`. A completion deadline MUST NOT by itself prove that an Executor stopped or authorize the Task state `timed_out`; `timed_out` requires the enforced execution-timeout evidence defined by the Task and Execution contracts.

**TASK-REQ-162** Cancellation of a Task with no Attempt yet created MUST be serialized atomically with assignment and first-Attempt creation by the Task authority. If cancellation linearizes first, the Task MUST become cancelled and no Attempt may subsequently be created. If assignment or Attempt creation linearizes first, cancellation MUST follow the normal cancellation path for the resulting assignment or Attempt and MUST NOT be reported as immediately complete without the required no-start or stop evidence. Network arrival time and wall-clock timestamps MUST NOT determine the winner.

## 11. Results, errors, and artifacts

A result reports what is known about an attempt and the logical Task. It must not overstate certainty.

A result SHOULD include:
- Task ID and attempt ID.
- Worker Node reference and executor identity/version.
- Attempt state and Task state.
- Whether execution started and timestamps when known.
- Duration and resource usage observations, with source and units.
- Structured outcome/error category and stable code.
- Whether side effects occurred, may have occurred, or are known not to have occurred.
- Bounded diagnostic/log references.
- Output Artifact references, size and integrity metadata where available.
- A concise summary safe for the authorized submitter.
- Reconciliation status and reason when the outcome is uncertain.

**TASK-REQ-073** A result MUST identify the Task and attempt to which it belongs.

**TASK-REQ-074** A result MUST distinguish success, definitive failure, cancellation, timeout, rejection, and uncertainty. A Task MUST NOT be reported as `succeeded` unless every output required by the pinned task-class result contract has been produced and accepted for publication under the Artifact contract. If the task class requires no output, absence of output alone MUST NOT prevent success. If completion of a required output cannot be established, the Task MUST NOT be reported as `succeeded`; the outcome remains subject to the applicable failure or uncertainty rules.

**TASK-REQ-075** A result MUST NOT include secrets, unrestricted environment dumps, or unrelated host data.

**TASK-REQ-076** Output Artifact references MUST be governed by the Artifact Specification and MUST NOT imply public visibility.

**TASK-REQ-077** A result MUST distinguish absent output from an empty output and from output withheld by authorization policy.

**TASK-REQ-078** Resource usage and duration values MUST include units and measurement scope.

**TASK-REQ-079** A result MUST report side-effect certainty using exactly one applicable value from this minimum vocabulary: `none_known`, `may_have_occurred`, `occurred`, or `not_applicable`. `none_known` means authoritative evidence establishes that no external side effect occurred; absence of a report or evidence is not sufficient. `may_have_occurred` means the available evidence cannot establish whether any possible side effect occurred, including when evidence is missing, incomplete, or conflicting. `occurred` means authoritative evidence establishes that at least one external side effect occurred; it does not imply that every declared effect occurred. `not_applicable` means the pinned task-class definition guarantees that the task has no external side effects and the execution conforms to that definition; an undeclared or unverified effect is not not_applicable. Implementations MUST NOT infer `none_known` from Worker disconnection, missing events, an empty result, or the absence of a side-effect report. A reconciliation may refine `may_have_occurred` only when its accepted evidence establishes one of the other applicable states.

### 11.1 Stable error categories

The following semantic categories are required. Implementations may define local codes, but MUST map them to one of these categories and preserve the distinction.

| Category | Meaning | Typical handling |
|---|---|---|
| `invalid_request` | Malformed request or invalid field | Correct request; do not retry unchanged |
| `unsupported_contract` | Required Task/class/executor semantics unsupported | Negotiate or use a supported contract |
| `unauthenticated` | Authentication evidence absent or invalid | Obtain valid authentication |
| `authorization_denied` | Principal lacks permission for the requested action | Do not retry without authorization change |
| `policy_denied` | Request violates domain or execution policy | Do not retry unchanged |
| `node_not_found` | Worker Node reference does not resolve in its domain | Correct the reference or enrollment |
| `node_lifecycle_denied` | Node lifecycle prevents assignment | Select another eligible Node or resolve policy |
| `role_not_assigned` | Required Worker role is absent | Select another eligible Node or assign role |
| `trust_not_established` | Required trust relationship is absent or withdrawn | Resolve trust under Security policy |
| `node_unavailable` | Scoped operational observation says Worker cannot serve the request | Refresh status or select another Worker |
| `capability_unsatisfied` | Valid evidence proves required predicate false | Select another Worker or revise requirements |
| `capability_indeterminate` | Capability evidence is missing, stale, conflicting, or insufficient | Refresh evidence; do not treat as match |
| `invalid_requirement` | Capability predicate or mandatory requirement is malformed/unsupported | Correct or support the requirement |
| `resource_unavailable` | Required resource cannot currently be reserved or enforced | Retry only under declared policy |
| `claim_conflict` | Claim is invalid, expired, superseded, or owned by another Worker | Do not execute |
| `executor_unavailable` | Required executor/version is absent or disabled | Use supported executor or reject |
| `input_invalid` | Input or Artifact violates task-class contract | Correct input |
| `execution_failed` | Executor reports a definitive failure | Apply task-class retry policy |
| `execution_timed_out` | Enforced execution limit expired | Apply declared retry policy |
| `outcome_unknown` | Execution or side effects may have occurred but cannot be established | Reconcile; no blind retry |
| `state_conflict` | State/event history prevents a safe transition | Reconcile or resolve authoritative history |
| `internal_error` | Unexpected implementation failure | Retry only if operation is idempotent and policy permits |

A Task or Attempt result outcome (`succeeded`, `failed`, `cancelled`, `timed_out`, `rejected`, or `unknown`) is separate from its error category. Error categories and primary/secondary cause precedence MUST follow the [Common Error Model](common-error-model.md).

**TASK-REQ-080** Externally observable failures MUST map to a stable semantic error category.

**TASK-REQ-081** Implementations MUST distinguish authorization/policy denial from capability mismatch, resource shortage, executor failure, and operational unavailability.

**TASK-REQ-082** Error details MUST NOT disclose secrets, protected capability values, or internal host details to unauthorized principals.

**TASK-REQ-083** An error MUST identify whether it occurred before execution, during execution, or while reporting/reconciling an outcome when that distinction is known.

## 12. Security and execution boundary

The Task contract assumes that task content and all externally supplied inputs are untrusted, including Agent-generated parameters, repository content, scripts, dependencies, archives, filenames, and artifacts.

**TASK-REQ-084** Task submission MUST be authorized independently of the submitter's authentication.

**TASK-REQ-085** A Task MUST NOT grant its submitter, Worker, or executor additional privileges merely by declaring a task class, capability requirement, role, resource budget, or side effect.

**TASK-REQ-086** A Worker MUST enforce the task-class authorization policy defined by Security and the executor support/allowlist defined by Execution. Neither a task-class declaration nor executor availability alone authorizes execution.

**TASK-REQ-087** A Task MUST declare the resource, workspace, network, and external side-effect scopes required by its task class; unsupported required controls MUST result in rejection or an explicit reviewed profile exception.

**TASK-REQ-088** A Worker MUST NOT silently downgrade a required isolation or resource-enforcement level.

**TASK-REQ-089** Secrets MUST be provided only through a separately authorized secret-reference/injection contract; ordinary Task payloads and results MUST NOT transport raw long-lived credentials.

**TASK-REQ-090** A Worker MUST report a policy or enforcement failure before execution rather than claim that an unenforced restriction was applied.

**TASK-REQ-091** Task cancellation, Node revocation, or claim expiry MUST NOT be reported as proof that already-started processes or external side effects have stopped.

The following requirements define the Task-side contract for authorization at execution launch. They do not define principal taxonomy, authentication, credential formats, policy evaluation algorithms, or executor isolation mechanisms; those remain owned by Security and Execution.

**TASK-REQ-163** Any authorization decision used to permit an execution launch MUST be bound to the acting Security-defined PrincipalRef, the originating submitter PrincipalRef where applicable, the exact TaskRef and Attempt ID, the assigned Worker NodeRef, the pinned task-class and executor definition versions, and the effective resource, workspace, network, artifact, secret, and side-effect scopes applicable to that launch. A decision for a different identity, task, attempt, worker, definition version, or scope MUST NOT authorize the launch.

**TASK-REQ-164** The Security Specification MUST define the authority, policy identity/version, validity, audience, scope, and revocation semantics of authorization decisions used for execution launch. A Worker MUST NOT treat an absent, expired, superseded, out-of-scope, or unverifiable decision, or a decision invalidated by a revocation ordered before its launch authorization decision, as authorization. Task admission, assignment, or a prior launch decision MUST NOT be reused as authorization for a different Attempt or a later launch.

**TASK-REQ-165** The Security contract MUST define an authoritative ordering between authorization revocation and the launch authorization decision. The launch authorization decision's linearization point MUST be the launch gate at which the specific launch is authorized, not an earlier admission, assignment, or preparatory check. If revocation is ordered before the launch authorization decision, the launch MUST be denied. If the launch authorization decision is ordered first, that specific launch is authorized and MAY proceed only within the decision's declared validity and scope; the revocation MUST prevent subsequent launch authorizations as defined by Security, but MUST NOT retroactively invalidate the already-authorized launch. Neither ordering establishes whether the Executor was physically created or whether an already-started process or side effect has stopped.

**TASK-REQ-166** An execution-launch authorization decision MUST be single-use, bound to no more than the exact launch identified by its binding, and MUST NOT be replayed for another Attempt, Worker, executor, or launch. The applicable Security/Execution contract MUST define the maximum validity interval and the observable launch gate. The Worker MUST obtain and consume the decision at that gate; if its validity expires before consumption, the Worker MUST obtain a new decision or fail closed.

**TASK-REQ-167** At the launch gate defined by the applicable Security and Execution contracts, the Worker MUST establish that the current claim generation, Worker Node lifecycle, executor policy/version, required capability/resource evidence, isolation level, and enforceable execution scopes satisfy the Task contract, and MUST obtain and consume the bound launch authorization decision. The Security authority's decision MUST be based on the effective authorization policy and the authoritative Node lifecycle state/revision supplied by the Node authority at its decision point; it MUST NOT independently redefine Node lifecycle or infer current eligibility from stale observations. The Worker MUST NOT rely on a prior admission, assignment, or preparation check as a substitute. A superseded or expired claim, ineligible Node, disabled or incompatible executor, unsatisfied required resource, or unenforceable required control MUST prevent launch.

**TASK-REQ-168** A failure to establish any required launch condition MUST be observable as a pre-execution failure, and the Worker MUST provide evidence sufficient to distinguish that no Executor launch was initiated from an execution that started and later failed. Implementations MUST use the Common Error Model and MUST NOT report an execution failure, enforced restriction, or stopped process when the corresponding event did not occur or cannot be established.

## 13. Compatibility and extensibility

**TASK-REQ-092** Implementations MUST identify supported Task Specification versions and supported task-class and executor definition versions.

**TASK-REQ-093** Unknown optional metadata MAY be ignored if doing so does not change required semantics.

**TASK-REQ-094** Unknown mandatory fields, task classes, executor requirements, or semantic extensions MUST cause an explicit unsupported-contract outcome.

**TASK-REQ-095** Implementations MUST NOT silently reinterpret an unknown field or task-class version as a known meaning.

**TASK-REQ-096** A task-class or executor definition MUST use a controlled namespace and versioned compatibility rules.

**TASK-REQ-097** A Task MUST remain interpretable using the contract version under which it was admitted for its entire lifecycle, including retries and reconciliation.

**TASK-REQ-098** Task class and executor identifiers MUST conform to the identifier syntax in Section 5.1; implementations MUST NOT normalize or alias identifiers.

**TASK-REQ-099** An admitted Task MUST identify the Task Specification version and task-class definition version under which it was validated.

**TASK-REQ-100** An accepted Task record MUST preserve the semantic fields required by Section 5, including task class/version, submitter reference, requirements, inputs/parameters, resource budget, side-effect declaration, retry policy, and idempotency scope; optional fields MUST be explicitly distinguishable from omitted required fields.

**TASK-REQ-101** Attempt state transitions MUST follow the attempt lifecycle: created → claimed → preparing → running → succeeded | failed | cancelled | timed_out | lost; created MAY transition to rejected; claimed or preparing MAY transition to rejected or lost only with an explicit reason; and claimed or preparing MAY transition to cancelled only when the Worker provides authoritative evidence that the executor did not start. Invalid transitions MUST be rejected.

**TASK-REQ-102** Each claim generation MUST have a monotonically increasing generation number or equivalent ordered fencing value within the attempt, and MUST be uniquely bound to the Task, attempt, and Worker. A superseded or expired claim MUST NOT start or renew an attempt or commit a new authoritative Task state.

**TASK-REQ-103** Task and attempt events MUST have a unique event identity and an unambiguous ordering identity within their scope so duplicate and delayed events can be detected without relying solely on wall-clock timestamps. The authoritative Task event stream MUST expose a monotonically increasing sequence per Task; attempt-local events MUST expose a monotonically increasing sequence per attempt or an equivalent ordering contract.

**TASK-REQ-104** A result MUST be bound to the exact Task ID, attempt ID, Worker Node reference, and claim generation that produced it; a result from a superseded claim MUST NOT silently overwrite a newer authoritative result.

**TASK-REQ-105** An idempotency comparison MUST include all task-class-affecting semantic fields (including task class/version, executor constraint, requirements, inputs, parameters, resource budget, side effects, retry policy, and deadline semantics) and MUST exclude transport-only metadata; reuse with a different semantic request MUST be an explicit conflict. If no idempotency key is supplied, the submitter MUST be informed that a repeated request may create a new logical Task.

**TASK-REQ-106** Before each retry, the implementation MUST re-evaluate current Node lifecycle, role, authorization, task policy, and required capability/resource evidence; prior admission or assignment MUST NOT be treated as continuing authorization.

**TASK-REQ-107** Attempt and Task state changes MUST follow the shared event-ordering and authority rules in Section 7.5; implementations MUST NOT define incompatible local cancellation/completion precedence.

**TASK-REQ-108** A Task class definition MUST state which side effects are possible, either its default resource and retry constraints or the submission fields that MUST provide explicit bounded values, and the evidence required to classify side-effect certainty for its result. A task class with undeclared side effects MUST be treated as potentially side-effecting.

**TASK-REQ-109** Each Task class definition MUST state which request fields are required, optional, defaulted, or forbidden; an implementation MUST expose the effective values used for admission and execution.

**TASK-REQ-110** A Task submission MUST either provide an idempotency key or explicitly receive an outcome stating that submission retries are not deduplicated; a client MUST NOT assume deduplication when no key was supplied.

**TASK-REQ-111** A claimed or preparing Attempt MAY transition to cancelled only when the Worker confirms execution did not start; after execution may have started, cancellation requires an execution outcome or an uncertain/lost state.

**TASK-REQ-112** The authoritative Task event stream MUST provide monotonically ordered Task-level event sequence values, and each attempt MUST provide an equivalent attempt-local ordering identity or an explicitly defined equivalent.

**TASK-REQ-113** A claim fencing generation MUST be monotonically ordered within an attempt; a lower generation MUST never regain authority after a higher generation is issued.

**TASK-REQ-114** A Task class MUST either define default resource limits and retry behavior or explicitly require them in every submission; a Task MUST NOT be admitted with unbounded execution duration, resource consumption, or output solely because a field was omitted.

**TASK-REQ-115** Unless the versioned Task class explicitly declares bounded concurrent execution, a Task MUST execute Attempts sequentially and MUST NOT have more than one active Attempt at a time.

**TASK-REQ-116** A Task class that permits concurrent Attempts MUST declare its maximum concurrency, concurrency/side-effect safety conditions, and deterministic aggregation semantics for partial success, duplicate effects, cancellation, and conflicting outcomes.

**TASK-REQ-117** A Task MUST derive its logical state from all Attempts and accepted Reconciliation Records; a successful Attempt MUST NOT hide another unresolved Attempt that could invalidate the result or violate the side-effect contract.

**TASK-REQ-118** A Task MUST NOT become succeeded, failed, cancelled, or timed_out while an Attempt remains active or unresolved in a way that could invalidate that outcome, except where the Task class explicitly defines a safe aggregation rule.

**TASK-REQ-119** An Attempt that enters lost MUST remain lost as an immutable historical execution state; reconciliation MUST be represented by a separate linked Reconciliation Record and MUST NOT rewrite the Attempt state.

**TASK-REQ-120** A Reconciliation Record MUST identify the Task, Attempt, Worker Node, claim generation, reconciliation authority, decision time, outcome, side-effect certainty, and supporting evidence references.

**TASK-REQ-121** Reconciliation outcomes MUST use the defined values `confirmed_succeeded`, `confirmed_failed`, `confirmed_cancelled`, `confirmed_timed_out`, `confirmed_not_started`, or `unresolved`; `confirmed_not_started` MUST be supported by authoritative evidence that execution and task side effects did not start. `confirmed_timed_out` MUST be supported by authoritative evidence that the declared execution time limit was enforced, the executor stopped, and the task-class result contract's outcome and side-effect certainty requirements are satisfied.

**TASK-REQ-122** Reconciliation Records MUST be append-only; a superseding record MUST identify the prior record, issuing authority, reason, and additional or corrected evidence.

**TASK-REQ-123** A Task MAY transition from unknown to queued only when an accepted Reconciliation Record establishes that retry is safe and the current retry policy permits another Attempt; unresolved or contradictory evidence MUST keep the Task unknown or require manual review.

**TASK-REQ-124** Implementations MUST apply the aggregate-state precedence and terminal-state evidence rules in Section 7.4 consistently. An Attempt in `running` keeps the Task running even if another Attempt is lost or unresolved, but blocks terminal success/failure/cancellation/timeout unless the task-class aggregation contract proves safety. If no Attempt remains in `running` and any Attempt is lost or unresolved, the Task is unknown unless manual_review or cancel_requested takes precedence. Attempts in `created`, `claimed`, or `preparing` yield assigned only when no unresolved Attempt or higher-precedence state applies. For a Task class permitting concurrent Attempts, its pinned aggregation rule MUST be total and deterministic for every terminal outcome combination allowed by that class and MUST yield exactly one terminal Task state after retry eligibility is evaluated; an unmapped or unsafe combination MUST yield manual_review.

**TASK-REQ-125** Every protocol-visible Attempt event MUST carry a stable event ID and a contiguous, monotonically increasing Attempt-local sequence; consumers MUST buffer out-of-order events and MUST NOT apply an event while a preceding sequence value is missing.

**TASK-REQ-126** A Worker MUST emit at most one authoritative terminal event per Attempt; identical duplicate delivery MUST be idempotent, while conflicting terminal events or reuse of an event ID with different semantic content MUST be surfaced as a conflict.

**TASK-REQ-127** A cancellation request MUST NOT determine an Attempt's terminal outcome; only a valid Worker terminal event or accepted Reconciliation Record may establish succeeded, failed, cancelled, timed_out, or rejected, under the evidence rules in Section 7.6.

**TASK-REQ-128** A terminal event from a superseded or expired claim generation MUST NOT directly mutate authoritative Attempt or Task state; it MAY be retained as evidence for reconciliation.

**TASK-REQ-129** The assigned Worker MUST be the sequence authority for its Worker-originated Attempt events; the Task authority MUST separately assign Task-level event sequence values, and the two sequence domains MUST remain distinct.

**TASK-REQ-130** A Worker MUST preserve Attempt event sequence continuity across restarts and reconnections; if continuity cannot be proven, it MUST NOT reset the sequence or emit a new authoritative terminal outcome and MUST treat the Attempt as lost/uncertain pending reconciliation.

**TASK-REQ-131** A portable TaskRef MUST contain both the Administrative Domain ID and Task ID; a bare Task ID MUST NOT be exchanged or persisted as an unambiguous cross-domain reference.

**TASK-REQ-132** Every Worker reference in a Task, Attempt, claim, result, or reconciliation record MUST use a NodeRef containing both Administrative Domain ID and Node ID.

**TASK-REQ-133** A submitter reference MUST use the Security-defined PrincipalRef semantics and MUST remain distinct from NodeRef, TaskRef, and executor identifiers; Task implementations MUST NOT invent or infer principal categories.

**TASK-REQ-134** An Attempt reference MUST be scoped by its TaskRef and Attempt ID; an Attempt ID alone MUST NOT be treated as globally unique.

**TASK-REQ-135** Every admitted Task MUST pin an exact task-class definition version; omission MAY be resolved only through one explicitly configured domain default, which MUST be exposed in the accepted Task record.

**TASK-REQ-136** Task-class definition version identifiers MUST use the opaque version-token syntax in Section 5.3 and MUST be compared exactly and case-sensitively.

**TASK-REQ-137** A task-class identifier and definition-version pair MUST identify immutable semantics; normative changes to parameters, defaults, inputs/outputs, side effects, resource limits, retry, or aggregation require a new version.

**TASK-REQ-138** Core v1 admission MUST require exact task-class definition-version identity; unsupported or mismatched mandatory versions MUST produce an explicit unsupported_contract outcome and MUST NOT silently fall back to another version.

**TASK-REQ-139** Executor version comparison MUST follow the version scheme declared by that executor definition; implementations MUST NOT infer ordering or compatibility through lexical comparison unless the declared scheme explicitly defines it.

**TASK-REQ-140** Every externally observable Task error MUST use the Common Error Model categories, phase ordering, and primary/secondary cause selection; Task result outcomes MUST remain separate from error categories.


The claim lease uses a strict, authority-ordered validity interval. A lease expiry is a semantic boundary, not a transport timeout.

**TASK-REQ-141** Each Attempt's claims MUST be governed by one Claim Authority designated by the applicable Scheduling profile. Claim issuance, renewal, revocation, and supersession for that Attempt MUST be serialized in one authoritative per-Attempt ordering domain. The profile MUST identify the Claim Authority and the authoritative decision-time source; message arrival order at other components MUST NOT establish claim ordering.

**TASK-REQ-142** A claim lease MUST define a validity interval with an explicit start instant and expiry instant. The interval MUST be interpreted as half-open: the claim is valid only when the authoritative decision instant is greater than or equal to its start instant and strictly earlier than its expiry instant. At the exact expiry instant, the claim is expired and MUST NOT authorize a new execution start or renewal.

**TASK-REQ-143** A renewal MUST be accepted only if its linearization point at the Claim Authority occurs strictly before the current claim expiry and the same claim generation remains current, unrevoked, and unsuperseded at that point. A request sent or received by an intermediary before expiry MUST NOT be treated as renewed unless the Claim Authority accepts it before expiry. An accepted renewal MUST atomically publish its resulting expiry under the same claim authority ordering domain.

**TASK-REQ-144** Renewal, revocation, and supersession races MUST be resolved by the Claim Authority's per-Attempt ordering. If renewal is accepted before a subsequent revocation or supersession, the subsequent operation MUST invalidate the renewed lease. If revocation or supersession is ordered first, renewal MUST be rejected. If expiry occurs before the renewal linearization point, renewal MUST be rejected and MUST NOT revive that generation. Equal wall-clock timestamps MUST be disambiguated by the authority's ordering identity; timestamps alone MUST NOT select a winner.

**TASK-REQ-145** Before an executor is launched, the Worker MUST establish that the claim is valid at the launch decision point using the validity evidence and time/authority rules defined by the applicable profile. A Worker MUST NOT infer validity from an unsynchronized local wall clock or from a previously valid observation. If validity cannot be established within the profile's declared time-uncertainty bounds, the Worker MUST fail closed and MUST NOT start execution.

**TASK-REQ-146** A profile-defined grace period MUST NOT extend claim validity, permit renewal after expiry, or authorize execution start after expiry. A grace period MAY govern recovery, reassignment delay, or uncertainty handling only, and its effect MUST be explicitly declared without changing claim-generation fencing or the expiry boundary.

**TASK-REQ-147** The Task authority MUST serialize acceptance of Reconciliation Records within each Attempt and assign each accepted record a strictly increasing sequence beginning at 1. The assigned sequence, not decision time or message arrival order, MUST determine the authoritative record order; a sequence value MUST NOT be reused.

**TASK-REQ-148** A Reconciliation Record ID and its accepted sequence MUST each be unique within the Attempt. Redelivery with the same record ID and identical semantic content MUST be idempotent. Reuse of a record ID with different semantic content, or reuse of a sequence for a different record, MUST be surfaced as a conflict and MUST NOT change the accepted reconciliation history.

**TASK-REQ-149** Accepted Reconciliation Records for one Attempt MUST form a single linear supersession chain. The first record MUST NOT name a predecessor; each later record MUST supersede the current effective record. A stale predecessor, competing successor, or branched history MUST be rejected as a state conflict and MUST NOT change the effective outcome.

**TASK-REQ-150** A late Worker event MUST NOT directly replace an accepted Reconciliation Record or its effective outcome. Any changed reconciliation conclusion MUST be represented by an authorized superseding record with additional or corrected evidence; unresolved contradictory evidence MUST remain unknown or require manual review.

**TASK-REQ-151** A Task MUST have aggregate state `assigned` when at least one current Attempt is in `created`, `claimed`, or `preparing`, no Attempt may currently be executing, no Attempt is unresolved, and no higher-precedence aggregate state applies. It MUST NOT remain `queued` while such a current pre-execution Attempt exists.

## 14. Cross-specification contract

| Concern | Authority | Task contract |
|---|---|---|
| Node identity, Administrative Domain ID, NodeRef, roles, lifecycle, scoped operational status | Node | Worker references MUST use NodeRef; do not redefine Node identity |
| Capability identifiers, values, freshness, matching outcomes | Capability | Express requirements and preserve indeterminate/no-match distinctions |
| Task identity, submission, attempts, state and results | Task | Normative authority |
| Principal taxonomy, PrincipalRef, authentication, authorization, credentials, policy versioning and revocation | Security | Preserve Security-defined PrincipalRef semantics; define launch-decision binding, validity, revocation ordering, and separately authorized secret injection; Task consumes decisions and does not define policy |
| Candidate selection, ranking, fairness, queue policy, and Claim Authority designation | Scheduling | Designate one per-Attempt Claim Authority and its decision-time/ordering profile; enforce claim operations using Task's normative lease semantics |
| Executor catalogue, sandbox, resource enforcement, launch boundary and process lifecycle | Execution | Declare effective execution scopes, define the observable launch boundary and enforce controls; report whether launch actually occurred and what was enforced |
| Message exchange, replay protection and version negotiation | Communication | Require stable IDs and explicit duplicate/failure semantics |
| Input/output object lifecycle and integrity | Artifact | Reference typed artifacts without assuming shared filesystems |
| Logs, metrics, audit and event retention | Observability | Expose task/attempt events without leaking secrets |

The Task Specification MUST NOT define a universal scheduling algorithm or imply that a Worker role grants unrestricted execution. It MUST preserve the distinction between Node eligibility, capability matching, policy authorization, resource feasibility, and executor availability.

## 15. Conformance requirements and scenarios

A conforming implementation MUST demonstrate externally observable positive, negative, boundary, race, and failure behavior. Conformance MUST NOT depend on a specific transport, serialization, database, programming language, or executor technology.

| ID | Scenario | Expected result |
|---|---|---|
| TASK-CONF-001 | Submit a valid task request with authorized submitter | One logical Task is created and identified |
| TASK-CONF-002 | Repeat identical submission with same submitter and idempotency key | Existing Task is returned; no second logical Task is created |
| TASK-CONF-003 | Reuse idempotency key with changed parameters | Explicit idempotency conflict |
| TASK-CONF-004 | Submit an unqualified task class or unknown mandatory task class | Rejected as invalid/unsupported |
| TASK-CONF-005 | Submit arbitrary shell command without an accepted executor policy | Rejected before execution |
| TASK-CONF-006 | Submit a Task with malformed typed parameters or unsupported required executor version | Rejected with a stable category |
| TASK-CONF-007 | Submit a task with unknown optional metadata | Optional metadata may be ignored without changing required semantics |
| TASK-CONF-008 | Submit a Task without authorization | Denied; authentication alone is insufficient |
| TASK-CONF-009 | Admit a Task while no Worker is selected | State is queued/admitted, not running |
| TASK-CONF-010 | Select a Node without Worker role or with suspended lifecycle | Assignment is denied; not mislabeled as capability mismatch |
| TASK-CONF-011 | Candidate capability evidence is stale or unknown | Candidate does not satisfy required predicate |
| TASK-CONF-012 | Capability matches but task authorization is denied | Task is denied; capability is not treated as permission |
| TASK-CONF-013 | Required volatile resource disappears before launch | Worker revalidates and rejects before execution |
| TASK-CONF-014 | Two Workers attempt to claim the same attempt | At most one valid exclusive claim is accepted |
| TASK-CONF-015 | Worker presents a claim for another Node or attempt | Claim is rejected |
| TASK-CONF-016 | Duplicate claim or status message is delivered | No duplicate logical Task or concurrent valid claim is created |
| TASK-CONF-017 | Claim expires and authoritative evidence proves the Executor never started | Attempt is confirmed not started; Task may return to queue or be reassigned only under retry and scheduling policy |
| TASK-CONF-018 | Claim expires and available evidence cannot establish whether the Executor started or may still be running | Attempt becomes lost/unknown and requires reconciliation; absence of start evidence is not proof of no start |
| TASK-CONF-019 | Worker disconnects after a side effect may have occurred | Outcome is unknown; no blind retry |
| TASK-CONF-020 | Retry is requested after definitive idempotent failure | New attempt is created under declared retry policy |
| TASK-CONF-021 | Retry is requested after uncertain non-idempotent execution | Retry is denied or held for reconciliation/manual review |
| TASK-CONF-022 | Earlier attempt was uncertain and later attempt succeeds | Both attempt records remain; uncertainty is not erased |
| TASK-CONF-023 | Cancel a queued Task | Task becomes cancelled without creating an execution attempt |
| TASK-CONF-024 | Cancel a running Task | Cancellation request and Worker acknowledgement are distinct; final result reflects actual stop/side-effect certainty |
| TASK-CONF-025 | Completion races with cancellation | Exactly one final logical outcome is recorded according to the defined event rule |
| TASK-CONF-026 | Task deadline expires before execution | Task becomes expired or timed_out according to its declared deadline semantics |
| TASK-CONF-027 | Worker reports enforced execution time limit | Result is timed_out with known enforcement context |
| TASK-CONF-028 | Control-plane heartbeat expires but Worker may still run | Outcome is unknown, not falsely reported as stopped |
| TASK-CONF-029 | Result contains secret or unrestricted environment dump | Sensitive data is withheld/redacted |
| TASK-CONF-030 | Result omits output versus returns empty output versus hides output by policy | Three cases remain distinguishable |
| TASK-CONF-031 | Task produces output Artifact references | References are typed and access remains governed by Artifact policy |
| TASK-CONF-032 | A required isolation/resource control cannot be enforced | Task is rejected or requires explicit reviewed exception; no silent downgrade |
| TASK-CONF-033 | Node is revoked while a task is queued or assigned | New assignment/launch is denied; in-flight outcome is not falsely assumed stopped |
| TASK-CONF-034 | Authorization is revoked before retry | Retry is denied under current policy |
| TASK-CONF-035 | Unknown mandatory task semantics are received | Explicit unsupported-contract outcome |
| TASK-CONF-036 | Task state update arrives out of order | Older event does not silently roll back newer state |
| TASK-CONF-037 | A terminal Task receives a contradictory late result | Terminal state is not silently mutated; conflict is surfaced for audit/reconciliation |
| TASK-CONF-038 | Error is caused by policy denial, capability mismatch, resource shortage, or executor failure | Stable categories distinguish the causes |
| TASK-CONF-039 | Task references a filesystem path that exists only on the submitter's host | Request is rejected or requires an explicit Artifact/input transfer reference |
| TASK-CONF-040 | Worker attempts to start without valid claim or authorization | Execution is denied |


| TASK-CONF-041 | Submit task-class or executor identifiers with invalid namespace syntax or normalization variants | Invalid identifiers are rejected; exact identifier identity is preserved |
| TASK-CONF-042 | Compare two submissions with the same idempotency key but a changed task-class-affecting field | An idempotency conflict is returned |
| TASK-CONF-043 | Attempt an invalid Attempt transition, including lost → running | Transition is rejected; uncertain state is not silently cleared |
| TASK-CONF-044 | A Worker attempts to start or renew using a superseded claim generation | Operation is rejected; stale claim cannot regain authority |
| TASK-CONF-045 | A delayed result arrives from an old claim after a newer attempt/result is authoritative | Old result is retained for audit but cannot overwrite current state |
| TASK-CONF-046 | Retry after Node suspension or authorization revocation | Current eligibility and authorization are re-evaluated; retry is denied when no longer permitted |
| TASK-CONF-047 | Two implementations process the same ordered Task/Attempt event sequence with duplicates and delays | Both converge on the same semantic state or surface the same unresolved conflict |


| TASK-CONF-048 | Cancel a claimed/preparing attempt before execution starts | Worker confirms no start and attempt becomes cancelled |
| TASK-CONF-049 | Request cancellation after execution may have started but Worker disconnects | Attempt becomes lost/uncertain, not confirmed cancelled |
| TASK-CONF-050 | Submit Task without an idempotency key and retry the request | Client is explicitly warned/directed that a new logical Task may be created |
| TASK-CONF-051 | Deliver duplicate and out-of-order Task/Attempt events | Sequence and event identity prevent rollback; unresolved conflicts are surfaced |
| TASK-CONF-052 | Omit resource limits from a Task submission | Versioned task-class defaults are applied and exposed, or admission is rejected |
| TASK-CONF-053 | Cancel a claimed/preparing Attempt with authoritative proof that execution did not start | Attempt becomes cancelled; the same transition without no-start proof is rejected or remains uncertain |
| TASK-CONF-054 | Use one task class with defaults and another requiring explicit per-submission limits/retry policy | Defaults are applied for the first; missing required fields reject the second |

| TASK-CONF-055 | Run a second Attempt while the first Attempt is active and the Task class has no concurrency declaration | Second Attempt is not started; default is sequential |
| TASK-CONF-056 | Task class declares bounded concurrency and complete safe aggregation semantics | Concurrent Attempts are limited and aggregate outcome follows the declared semantics |
| TASK-CONF-057 | One concurrent Attempt succeeds while another remains unresolved with possible side effects | Task does not become succeeded unless the declared aggregation contract proves safety |
| TASK-CONF-058 | A lost Attempt is reconciled as confirmed_not_started and retry remains authorized | Attempt remains lost; an append-only reconciliation record is added and Task may return to queued |
| TASK-CONF-059 | A lost Attempt receives a late definitive result | Result is evaluated through reconciliation; original Attempt state remains lost |
| TASK-CONF-060 | Two reconciliation records conflict or evidence is insufficient | Outcome is unresolved/manual_review; no silent last-write-wins |
| TASK-CONF-061 | Same reconciliation record is delivered more than once | Duplicate is idempotent; no duplicate decision or Task transition |
| TASK-CONF-062 | Retry is requested while an earlier Attempt remains unresolved and task class has no safe concurrency/aggregation declaration | Retry is blocked; Task remains unknown or enters manual_review |
| TASK-CONF-063 | One Attempt is active while another Attempt is lost and unresolved | Task remains running; terminal outcome is blocked until the unresolved Attempt is safely reconciled |
| TASK-CONF-064 | Deadline expires while a lost Attempt may still have produced side effects | Task remains unknown/manual_review, not timed_out, until the outcome is reconciled |

| TASK-CONF-065 | Cancellation request is accepted but Worker reports a valid succeeded/failed terminal event | Actual execution outcome wins; Task is not falsely marked cancelled |
| TASK-CONF-066 | Worker confirms executor stopped before completion and emits a valid cancelled terminal event | Attempt is cancelled; Task becomes cancelled only when all relevant Attempts satisfy aggregate rules |
| TASK-CONF-067 | Same terminal event is duplicated, or two distinct conflicting terminal events are received | Identical duplicate is idempotent; conflicting outcomes remain unresolved/manual_review |
| TASK-CONF-068 | Attempt event sequence 3 arrives before sequence 2 | Event 3 is buffered; no authoritative state change occurs until the missing sequence is resolved |
| TASK-CONF-069 | Worker restarts while an Attempt is active but cannot prove its previous event sequence | Worker does not reset the sequence or emit a conflicting terminal outcome; Attempt becomes lost/uncertain for reconciliation |
| TASK-CONF-070 | Task-authority events and Worker-originated Attempt events interleave | Task-level and Attempt-level sequence domains remain distinct and are not ordered by wall-clock timestamps |
| TASK-CONF-071 | Two domains use the same bare Task ID and exchange Task references | TaskRefs remain distinct because Administrative Domain IDs differ |
| TASK-CONF-072 | Submitter principal and Node have the same textual identifier | PrincipalRef and NodeRef remain distinct typed references; no identity coercion occurs |
| TASK-CONF-073 | Worker reference is exchanged with only a bare Node ID | Reference is rejected as incomplete; Worker identity requires NodeRef |
| TASK-CONF-074 | Two Attempts use the same Attempt ID under different Tasks | AttemptRefs remain distinct because each includes its TaskRef |

| TASK-CONF-075 | Task-class version token is malformed, empty, contains whitespace, or exceeds the defined length | Submission is rejected as invalid_request |
| TASK-CONF-076 | Same task-class identifier and version are published with changed required fields or side-effect semantics | Definition conflict is rejected; a new version is required |
| TASK-CONF-077 | Submission pins an unsupported task-class version while another version is available | Admission returns unsupported_contract; no silent latest-version fallback occurs |
| TASK-CONF-078 | Submission omits task-class version and exactly one domain default is configured | Accepted Task records and exposes that exact selected version |
| TASK-CONF-079 | Submission omits task-class version while multiple versions exist and no default is configured | Admission fails; implementation does not choose arbitrarily |
| TASK-CONF-080 | Task-class versions `1.10` and `1.9` are compared without an explicit ordering scheme | No lexical or numeric ordering is inferred; exact version identity applies |
| TASK-CONF-081 | Task request fails due to role denial, policy denial, capability indeterminate, or resource shortage | Each maps to its distinct Common Error Model category |
| TASK-CONF-082 | Task result is cancelled or unknown | Result outcome remains separate from error category; cancellation is not mislabeled as an error |
| TASK-CONF-083 | Claim decision occurs immediately before, exactly at, and immediately after expiry | Claim is valid only before expiry; equality is expired |
| TASK-CONF-084 | Renewal is linearized before expiry although the request reaches an intermediary before or after expiry | Only Claim Authority acceptance before expiry renews the lease; intermediary arrival time is irrelevant |
| TASK-CONF-085 | Renewal races with revocation or supersession in both authority orderings | The first serialized operation determines the result; later revocation invalidates any renewed lease |
| TASK-CONF-086 | Worker cannot establish lease validity at launch within the profile's time-uncertainty bounds | Worker fails closed and does not start execution |
| TASK-CONF-087 | Profile defines a grace period after expiry | Grace period cannot extend validity, permit renewal, or authorize new execution start |
| TASK-CONF-088 | Renewal and expiry share an equal timestamp but distinct authority ordering identities | Authority ordering identity resolves the race; timestamps alone do not |
| TASK-CONF-089 | Reconciliation records are accepted with equal or reversed decision timestamps | The Task authority assigns strictly increasing per-Attempt sequences; accepted sequence, not timestamp or arrival order, determines the effective record |
| TASK-CONF-090 | A reconciliation record is redelivered identically, then its ID or sequence is reused with different semantic content | Identical redelivery is idempotent; conflicting ID/sequence reuse is rejected and does not alter the accepted history |
| TASK-CONF-091 | Two superseding records concurrently name the same prior effective record | At most one append advances the chain; the other is rejected as stale, and no branched history or last-write-wins outcome is created |
| TASK-CONF-092 | A late Worker event contradicts an accepted reconciliation outcome | The event is retained as evidence only; the accepted outcome changes only through an authorized superseding record with additional or corrected evidence |
| TASK-CONF-093 | A current Attempt is created, claimed, or preparing but its Executor has not started | Task aggregate state is assigned; it changes to running only when execution may be occurring and does not remain queued |
| TASK-CONF-094 | One Attempt is lost and unresolved, with no Attempt in running; compare with a second Attempt in running | Lost-only uncertainty yields unknown; a separate Attempt in running keeps the Task running while blocking terminalization |
| TASK-CONF-095 | All Attempts have definitive pre-execution rejection and retry is exhausted | Task transitions from assigned to failed; it does not remain assigned or become unknown |
| TASK-CONF-096 | A lost Attempt is later proven to have ended through an enforced execution timeout | An accepted confirmed_timed_out reconciliation outcome permits Task timed_out only after all Attempts are terminal and no unresolved evidence remains |
| TASK-CONF-097 | Concurrent terminal Attempt outcomes are aggregated under a pinned total task-class rule and delivered in different event orders | The same outcome multiset yields the same single Task terminal state; an outcome combination mapped to manual_review is not guessed or ordered by arrival time |
| TASK-CONF-098 | Idempotency comparison receives equivalent and non-equivalent typed request representations under one pinned task-class definition | Only class-declared semantic equivalences resolve to the same Task; meaningful differences return idempotency_conflict; transport-only metadata does not affect equality |
| TASK-CONF-099 | Concurrent submissions reuse one submitter-scoped idempotency key with identical or conflicting semantic requests | Identical requests resolve to one TaskRef; conflicting requests cannot create a second Task and are rejected according to the first atomic key binding, independent of network arrival order |
| TASK-CONF-100 | A Claim Authority is asked to issue a claim whose expiry equals or precedes its start instant | Claim issuance is rejected; no valid claim is published |
| TASK-CONF-101 | A Worker requests renewal with an unchanged or earlier expiry, or with a changed start instant | Renewal is rejected without changing the current claim; a valid renewal preserves start and strictly extends expiry |
| TASK-CONF-102 | A Task retry policy sets maximum attempts to three and the Task reaches successive definitive retryable failures | The initial Attempt and two retries may be created; a fourth Attempt is rejected because the limit counts total Attempts |
| TASK-CONF-103 | Concurrent or duplicate retry triggers target the same eligible next Attempt ordinal | Exactly one next AttemptRef is created and returned to all equivalent triggers; no duplicate Attempt or consumed ordinal is created |
| TASK-CONF-104 | A Task deadline omits or uses an unsupported deadline kind | Admission rejects the deadline contract rather than inferring its meaning from absolute/duration representation |
| TASK-CONF-105 | Admission, start, and completion deadlines are evaluated immediately before, exactly at, and after their resolved instant; duration deadlines use their declared reference event | Admission/start/completion at or after the deadline are not met; duration resolution uses only the authoritative reference event; uncertain timing yields unknown |
| TASK-CONF-106 | A start deadline expires while Attempts are queued, claimed, preparing, or have uncertain start evidence | Task becomes expired only with authoritative no-start evidence and no Attempt capable of starting; otherwise it remains unresolved |
| TASK-CONF-107 | A Task completes successfully after its completion deadline, or completion time is uncertain; compare with an enforced execution timeout | Late success remains succeeded with deadline status missed; uncertain timing yields deadline status unknown; timed_out requires enforced stop evidence |
| TASK-CONF-108 | Cancellation of a queued Task races atomically with assignment or first-Attempt creation | The Task-authority linearization winner determines whether no Attempt can be created or cancellation must follow the Worker stop path |
| TASK-CONF-109 | Classify side-effect certainty with positive, negative, missing, and conflicting evidence | `none_known` requires authoritative no-effect evidence; `may_have_occurred` covers unresolved/missing/conflicting evidence; `occurred` requires evidence of at least one effect; `not_applicable` requires a pinned no-side-effect task-class contract |
| TASK-CONF-110 | Executor reports success while one or more required task-class outputs are absent, empty, withheld, unpublished, or of uncertain publication status | Task is not reported as `succeeded` unless all required outputs satisfy the pinned result contract and Artifact publication is accepted; optional/no-output tasks may succeed without output |
| TASK-CONF-111 | Present a launch authorization decision bound to a different PrincipalRef, TaskRef, Attempt, Worker NodeRef, task-class/executor version, or execution scope | Launch is denied before an Executor is initiated; the mismatched decision is not accepted or replayed |
| TASK-CONF-112 | Authorization is revoked and ordered before the launch authorization decision | Launch is denied; no Executor is initiated |
| TASK-CONF-113 | Launch authorization is ordered before a subsequent revocation | Only the specifically bound launch may proceed within its declared validity; subsequent launch authorizations are denied, and revocation is not reported as proof of process termination |
| TASK-CONF-114 | Deliver the same authorization/revocation race with different message delays but identical authoritative ordering identities | Implementations produce the same allow/deny outcome; message arrival order and wall-clock timestamps alone do not select the winner |
| TASK-CONF-115 | At the launch boundary, claim expires/is superseded, Node becomes ineligible, executor policy changes, required resource disappears, or required isolation cannot be enforced | Worker fails closed and does not initiate the Executor; the applicable failure cause remains distinguishable |
| TASK-CONF-116 | Authorization decision expires before the defined launch boundary or is replayed for a second launch | The launch is denied unless a new valid decision is obtained; one decision cannot authorize multiple launches |
| TASK-CONF-117 | A required launch check fails before Executor initiation versus an Executor starts and then fails | The two outcomes are observably distinct and mapped to the appropriate Common Error Model phase/category |


### 15.1 Requirement traceability

| Requirement IDs | Conformance coverage |
|---|---|
| TASK-REQ-001–007 | TASK-CONF-001, 016, 022, 036 |
| TASK-REQ-008–020 | TASK-CONF-004–007, 031, 039 |
| TASK-REQ-021–024 | TASK-CONF-002, 003 |
| TASK-REQ-025–032 | TASK-CONF-008–013, 033, 034 |
| TASK-REQ-033–040 | TASK-CONF-009, 023–028, 036, 037 |
| TASK-REQ-041–044 | TASK-CONF-014–022 |
| TASK-REQ-045–054 | TASK-CONF-014–019, 028, 040 |
| TASK-REQ-055–064 | TASK-CONF-016, 018–022 |
| TASK-REQ-065–072 | TASK-CONF-023–028, 033 |
| TASK-REQ-073–079 | TASK-CONF-022, 024, 027, 029–031, 109, 110 |
| TASK-REQ-080–083 | TASK-CONF-006, 010–013, 038 |
| TASK-REQ-084–091 | TASK-CONF-005, 008, 012, 019, 021, 029, 032–034, 040 |
| TASK-REQ-092–097 | TASK-CONF-004, 006, 007, 035 |
| TASK-REQ-098–100 | TASK-CONF-041, 042, 044, 045 |
| TASK-REQ-101 | TASK-CONF-043, 048, 053 |
| TASK-REQ-102–108 | TASK-CONF-044–047, 051 |
| TASK-REQ-109–114 | TASK-CONF-048–054 |
| TASK-REQ-115–118 | TASK-CONF-055–057, 062, 097 |
| TASK-REQ-119–123 | TASK-CONF-058–061 |
| TASK-REQ-124 | TASK-CONF-063, 064, 097 |
| TASK-REQ-125–128 | TASK-CONF-065–068 |
| TASK-REQ-129–130 | TASK-CONF-069, 070 |
| TASK-REQ-131–134 | TASK-CONF-071–074 |
| TASK-REQ-135–139 | TASK-CONF-075–080 |
| TASK-REQ-140 | TASK-CONF-081, 082 |
| TASK-REQ-141–146 | TASK-CONF-083–088 |
| TASK-REQ-147–150 | TASK-CONF-089–092 |
| TASK-REQ-151 | TASK-CONF-055, TASK-CONF-093 |
| TASK-REQ-152 | TASK-CONF-002, TASK-CONF-098 |
| TASK-REQ-153 | TASK-CONF-002, TASK-CONF-003, TASK-CONF-099 |
| TASK-REQ-154 | TASK-CONF-100 |
| TASK-REQ-155 | TASK-CONF-101 |
| TASK-REQ-156 | TASK-CONF-102 |
| TASK-REQ-157 | TASK-CONF-020, TASK-CONF-058, TASK-CONF-103 |
| TASK-REQ-158 | TASK-CONF-104 |
| TASK-REQ-159 | TASK-CONF-105 |
| TASK-REQ-160 | TASK-CONF-026, TASK-CONF-106 |
| TASK-REQ-161 | TASK-CONF-027, TASK-CONF-064, TASK-CONF-107 |
| TASK-REQ-162 | TASK-CONF-023, TASK-CONF-108 |
| TASK-REQ-163 | TASK-CONF-111 |
| TASK-REQ-164–165 | TASK-CONF-112–114 |
| TASK-REQ-166 | TASK-CONF-116 |
| TASK-REQ-167 | TASK-CONF-115 |
| TASK-REQ-168 | TASK-CONF-117 |

## 16. Open decisions and acceptance checklist

The following require explicit review and must not be inferred from a reference implementation:

- Initial PACN task-class and executor catalogues and their namespace governance.
- Whether task-class definitions are maintained in the core specification repository or separate extension packages.
- Canonical resource budget dimensions and the distinction between requested, reserved, and enforced values.
- Cross-specification interaction between in-flight Task attempts, deadline enforcement, Node revocation, and execution shutdown; Security and Execution specifications MUST define the enforcement/authority boundary without changing the Task event semantics.
- Security and Execution MUST define the launch authorization decision binding, validity interval, revocation ordering, single-launch use, and observable Executor launch boundary required by TASK-REQ-163–168. Until those dependent contracts exist and are accepted, implementations MUST NOT claim complete conformance to the Task launch-security requirements.
- The concrete Claim Authority and time/ordering mechanism are Scheduling-profile decisions; the portable per-Attempt serialization, non-empty half-open validity interval, strictly extending renewal, renewal/revocation precedence, launch validation, and grace-period constraints are fixed by TASK-REQ-141–146 and TASK-REQ-154–155.
- The implementation/profile mechanism used to preserve Worker Attempt event sequence continuity across restart; the portable continuity requirement is fixed by TASK-REQ-130.
- Idempotency retention requirements and key length/character constraints.
- Reconciliation authority and evidence requirements for unknown outcomes, which are defined by the Task contract and applicable Execution/Artifact evidence rules; Security governs authorization to access protected evidence but does not define reconciliation semantics.
- Task priority bounds, deadline defaults, and queue-expiry defaults.
- Minimum result and audit retention requirements.
- Formal schema and transport bindings, which belong to later Communication/Conformance work.

The project owner accepted Task v0.1.22 as part of the PACN MVP v1 design baseline. The open decisions above remain deferred or profile-bound as stated; they do not authorize implementations to guess missing semantics. Acceptance does not award L2/L3 or establish implementation conformance.

## 17. Change control

Any accepted change to task identity, lifecycle, attempt, claim, retry, cancellation, result, or error semantics MUST update this specification's requirements and conformance scenarios and assess impacts on Node, Capability, Security, Scheduling, Execution, Communication, and Artifact specifications. A reference implementation MUST NOT silently define task semantics.
