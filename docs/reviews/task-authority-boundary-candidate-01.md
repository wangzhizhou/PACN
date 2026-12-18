# Task Authority Boundary — Minimal Normative Candidate 01

- Candidate ID: PACN-TASK-AUTHORITY-CANDIDATE-01
- Date: 2026-12-19
- Status: **Draft proposal; not accepted**
- Applies to review of Task v0.1.22 / Profile `pacn:mvp-protocol-v1/0.1.1`
- Does not modify accepted Task, Node, Security, Execution, or Artifact specifications.

## 1. Purpose

This proposal resolves only two demonstrated authority-boundary ambiguities:
- `TASK-L2-MAJOR-001`: Node lifecycle transition versus Execution LaunchGate commit.
- `F-005`: Artifact publication versus Task Authority acceptance of an Attempt output.

It does not introduce a new scheduler, broker, global clock, distributed transaction manager, or new Runtime feature.

## 2. Candidate amendment for TASK-REQ-167 — Node lifecycle fence

### 2.1 Required authority evidence

For each NodeRef, Node Authority MUST expose:
- current lifecycle state;
- a monotonically increasing lifecycle revision scoped to that NodeRef;
- an authority-issued ordering identity for each accepted lifecycle transition;
- an atomic conditional operation that validates an expected lifecycle revision and records a LaunchRef launch-commit reservation only if that revision remains eligible.

Lifecycle revision is an opaque monotonic counter/token, not a timestamp. It MUST NOT be reset or reused for the same NodeRef.

### 2.2 LaunchGate linearization point

The LaunchGate MUST define one observable launch-commit linearization point. At that point, the Worker/Execution authority MUST invoke the Node Authority conditional operation with the exact NodeRef, expected lifecycle revision, and LaunchRef.

The operation MUST atomically:
1. read the current authoritative lifecycle revision/state;
2. compare it with the expected revision and required eligible state;
3. reject if the revision differs, the Node is no longer eligible, or the evidence is unavailable;
4. otherwise record that this exact LaunchRef passed the Node lifecycle fence.

The LaunchGate MUST NOT initiate the Executor unless this conditional operation succeeds and all other LaunchGate checks, including exact Security decision validation/consumption, succeed.

### 2.3 Race outcomes

- If a Node lifecycle transition is ordered before the LaunchGate conditional operation, the operation observes the newer revision and MUST reject. No Executor initiation is permitted.
- If the LaunchGate conditional operation is ordered before a later Node lifecycle transition, the already committed LaunchRef remains a valid launch authorization for that one launch, subject to its other validity bounds. The later lifecycle transition MUST NOT be represented as proof that the process stopped.
- A later transition MAY trigger a separately authorized Execution stop/revocation procedure. That procedure MUST produce independent process-stop evidence before the Attempt may be reported cancelled or confirmed stopped.
- If the Node Authority cannot prove the conditional operation's ordering or current revision, LaunchGate MUST fail closed.

### 2.4 Security decision interaction

The Security decision MUST remain bound to the exact LaunchRef, PrincipalRef, TaskRef, AttemptRef, Worker NodeRef, Task Class/Executor versions, scopes, and validity. Security revocation ordering remains governed by Security Authority DecisionOrder.

The Node lifecycle fence does not replace Security authorization. A successful Node fence does not grant permission; a valid Security decision does not bypass the Node fence.

If the Security decision is consumed but the Node lifecycle conditional operation rejects, that decision MUST remain consumed and MUST NOT be replayed. A fresh decision bound to the refreshed lifecycle revision and exact LaunchRef is required. The protocol MUST return a deterministic denial outcome and MUST NOT initiate the Executor.

### 2.5 Observable conformance evidence

A conforming implementation MUST expose protocol-correlatable evidence for:
- expected and observed Node lifecycle revision;
- Node Authority conditional-operation outcome and ordering identity;
- LaunchRef and whether launch-commit was recorded;
- Executor initiation evidence from the trusted execution boundary.

A fixture MUST test both authority orders while permuting message arrival and wall-clock timestamps. The result MUST depend only on Node Authority ordering. A stale revision or unavailable authority MUST produce no Executor initiation.

## 3. Candidate amendment for F-005 — Output Reservation and acceptance

### 3.1 Output Reservation

Before an Attempt publishes a required output, Task Authority MUST issue an Output Reservation or an equivalent immutable reservation record. It MUST bind:
- Reservation ID;
- TaskRef and AttemptRef;
- Worker NodeRef and Claim generation;
- pinned Task Class identifier/version;
- output slot/name and whether it is required;
- applicable output constraints;
- reservation validity and single-use state.

The reservation MUST be created and revoked/consumed under Task Authority ordering. A reservation MUST NOT be transferred to another Attempt, Worker, or Claim generation.

A Task Class MAY declare that it has no required output and therefore needs no output reservation. This MUST be explicit in its immutable versioned definition.

### 3.2 Artifact publication

Artifact Authority MUST validate that an upload/completion is bound to the exact Output Reservation and producer identity. It MUST independently verify declared byte length and digest before publishing an immutable ArtifactRef.

Publication establishes only that an Artifact object is complete and immutable. It MUST NOT imply Task result acceptance, Attempt success, or Task success.

Artifact publication metadata MUST retain the reservation and producer binding sufficiently for Task Authority to validate the handoff. Artifact Authority MUST NOT decide whether an Attempt generation is still authoritative for the Task.

### 3.3 Task result acceptance

Task Authority MUST accept a published Artifact as a Task output only through one atomic result-acceptance operation. At its linearization point it MUST verify:
1. Reservation exists, is unconsumed, unexpired, and bound to the exact TaskRef/AttemptRef/Worker NodeRef/Claim generation.
2. Attempt generation remains authorized to submit results under Task/Claim authority ordering.
3. Artifact Authority confirms the exact ArtifactRef is published and its integrity metadata is complete.
4. Artifact producer binding matches the reservation.
5. The Artifact satisfies the pinned Task Class output slot/type/count/size contract.
6. No conflicting ArtifactRef has already been accepted for that reservation/slot.

On success, Task Authority MUST atomically consume the reservation and append the ArtifactRef to the authoritative accepted-output set. The operation MUST be idempotent for the same reservation and exact ArtifactRef.

### 3.4 Stale, duplicate, and uncertain outcomes

- A publication from a superseded Attempt/Claim generation MUST NOT be accepted as authoritative Task output.
- A published but unaccepted Artifact MAY remain stored as an immutable orphan. It MUST NOT be returned as an accepted Task output, satisfy a required output, or make Task succeeded.
- Repeating the same acceptance request with the same reservation and ArtifactRef MUST return the same accepted result without adding a second output.
- Reusing the reservation/slot with a different ArtifactRef or producer binding MUST return a deterministic conflict and MUST NOT replace the accepted output.
- If Task Authority acceptance outcome is unknown, the producer MUST query/retry the same reservation/ArtifactRef binding. It MUST NOT create a new reservation or claim acceptance from Artifact publication alone.
- A failed/unknown acceptance MUST leave the Task non-succeeded until the authoritative accepted-output set proves all required outputs.

### 3.5 Task terminal success gate

Task Authority MUST mark Task succeeded only when:
- the Attempt's success outcome is authoritative;
- all required output reservations are consumed by accepted ArtifactRefs;
- every accepted output satisfies the pinned Task Class contract;
- no other Attempt remains unresolved in a way that can invalidate the Task result or side-effect policy.

Artifact publication, upload completion, Worker-reported success, or an ArtifactRef alone MUST NOT satisfy this gate.

### 3.6 Error and evidence binding

The Profile MUST map reservation missing/expired/revoked, stale Attempt generation, Artifact integrity failure, Artifact unpublished/unknown, output contract mismatch, duplicate identical acceptance, and conflicting acceptance to the existing Common Error Model categories/phases. This proposal deliberately does not invent new core error categories. Profile 0.1.1 MUST specify exact category, phase, detail code and transport status before acceptance.

The externally inspectable evidence MUST distinguish:
- transfer state;
- Artifact publication state;
- Output Reservation state;
- Task Authority accepted-output state;
- Attempt terminal state;
- Task aggregate/terminal state.

## 4. Minimal acceptance criteria

| Area | Required deterministic assertion |
|---|---|
| Node lifecycle before LaunchGate | Conditional fence rejects; no Executor initiation |
| Node lifecycle after LaunchGate | Exact committed LaunchRef remains committed; later stop is separate |
| Equal timestamps / reordered messages | Authority order, not time or delivery, determines result |
| Stale lifecycle revision | Fail closed; no Executor initiation |
| Artifact published, not accepted | Task output set unchanged; required output unsatisfied |
| Current Attempt output accepted | One immutable ArtifactRef added once |
| Superseded Attempt output | No authoritative acceptance; orphan may remain |
| Duplicate same acceptance | Same result; no second output |
| Conflicting ArtifactRef for reservation | Conflict; accepted output not overwritten |
| Task Authority unavailable/uncertain | No inferred acceptance or Task success |

## 5. Non-goals and status

This candidate does not claim a cross-service distributed transaction. It requires a per-Node atomic conditional fence and a per-Task atomic output-acceptance operation at their respective authorities.

It does not close `TASK-L2-MAJOR-001` or F-005. Closure requires:
1. owner acceptance of the normative/profile wording;
2. schema and operation binding updates;
3. machine-readable fixtures for both authority orderings and output lifecycle;
4. execution against a conforming protocol implementation;
5. independent implementation agreement on the same outcomes.

Until then, both findings remain **Open**.
