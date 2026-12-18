# Task Specification L2 Semantic Review — Focused Batch 1

- Review record: `PACN-TASK-L2-FOCUSED-01`
- Date: 2026-12-19
- Branch: `conformance/phase4-executable-baseline-v4`
- Normative baseline: Task Specification v0.1.22 (Accepted)
- Profile baseline: `pacn:mvp-protocol-v1/0.1.0` (accepted)
- Candidate profile: `0.1.1` (Draft; not accepted)
- Status: **In progress; no L2 award**

## 1. Inventory and traceability

The accepted Task Specification contains 117 scenarios and the Core Semantic Vector catalogue contains 84 unique Task vectors.

This batch created five focused fixture files containing 52 deterministic state-machine cases. They reference 62 distinct Task scenarios and 37 distinct Task vectors, and cover 77 Mandatory Task Requirement IDs. These are candidate fixture links, not execution evidence.

- Scenarios represented in this fixture batch: 62/117.
- Scenarios still awaiting a focused semantic fixture/review: 55/117.
- Task vectors represented in this fixture batch: 37/84.
- Task vectors still awaiting a focused semantic fixture/review: 47/84.
- Task Mandatory Requirements with reviewed candidate observable criteria: 77/165.
- Task Mandatory Requirements still not reviewed for acceptance criteria: 88/165.
- Owner-approved Task criteria: 0.

### Scenario inventory

Fixture-covered: TASK-CONF-002, TASK-CONF-003, TASK-CONF-008, TASK-CONF-012, TASK-CONF-013, TASK-CONF-017, TASK-CONF-018, TASK-CONF-020, TASK-CONF-021, TASK-CONF-022, TASK-CONF-026, TASK-CONF-028, TASK-CONF-030, TASK-CONF-031, TASK-CONF-033, TASK-CONF-034, TASK-CONF-040, TASK-CONF-043, TASK-CONF-045, TASK-CONF-046, TASK-CONF-055, TASK-CONF-056, TASK-CONF-057, TASK-CONF-058, TASK-CONF-059, TASK-CONF-060, TASK-CONF-061, TASK-CONF-062, TASK-CONF-063, TASK-CONF-083, TASK-CONF-084, TASK-CONF-085, TASK-CONF-086, TASK-CONF-087, TASK-CONF-088, TASK-CONF-089, TASK-CONF-090, TASK-CONF-091, TASK-CONF-092, TASK-CONF-093, TASK-CONF-094, TASK-CONF-095, TASK-CONF-097, TASK-CONF-098, TASK-CONF-099, TASK-CONF-100, TASK-CONF-101, TASK-CONF-102, TASK-CONF-103, TASK-CONF-104, TASK-CONF-105, TASK-CONF-106, TASK-CONF-107, TASK-CONF-108, TASK-CONF-110, TASK-CONF-111, TASK-CONF-112, TASK-CONF-113, TASK-CONF-114, TASK-CONF-115, TASK-CONF-116, TASK-CONF-117.

Still pending: TASK-CONF-001, TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-019, TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-027, TASK-CONF-029, TASK-CONF-032, TASK-CONF-035, TASK-CONF-036, TASK-CONF-037, TASK-CONF-038, TASK-CONF-039, TASK-CONF-041, TASK-CONF-042, TASK-CONF-044, TASK-CONF-047, TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054, TASK-CONF-064, TASK-CONF-065, TASK-CONF-066, TASK-CONF-067, TASK-CONF-068, TASK-CONF-069, TASK-CONF-070, TASK-CONF-071, TASK-CONF-072, TASK-CONF-073, TASK-CONF-074, TASK-CONF-075, TASK-CONF-076, TASK-CONF-077, TASK-CONF-078, TASK-CONF-079, TASK-CONF-080, TASK-CONF-081, TASK-CONF-082, TASK-CONF-096, TASK-CONF-109.

### Vector inventory

Fixture-covered: TASK-V-012, TASK-V-013, TASK-V-014, TASK-V-015, TASK-V-016, TASK-V-036, TASK-V-037, TASK-V-038, TASK-V-039, TASK-V-042, TASK-V-043, TASK-V-044, TASK-V-046, TASK-V-049, TASK-V-061, TASK-V-062, TASK-V-063, TASK-V-064, TASK-V-065, TASK-V-066, TASK-V-067, TASK-V-068, TASK-V-069, TASK-V-070, TASK-V-071, TASK-V-072, TASK-V-073, TASK-V-074, TASK-V-075, TASK-V-076, TASK-V-078, TASK-V-079, TASK-V-080, TASK-V-081, TASK-V-082, TASK-V-083, TASK-V-084.

Still pending: TASK-V-001, TASK-V-002, TASK-V-003, TASK-V-004, TASK-V-005, TASK-V-006, TASK-V-007, TASK-V-008, TASK-V-009, TASK-V-010, TASK-V-011, TASK-V-017, TASK-V-018, TASK-V-019, TASK-V-020, TASK-V-021, TASK-V-022, TASK-V-023, TASK-V-024, TASK-V-025, TASK-V-026, TASK-V-027, TASK-V-028, TASK-V-029, TASK-V-030, TASK-V-031, TASK-V-032, TASK-V-033, TASK-V-034, TASK-V-035, TASK-V-040, TASK-V-041, TASK-V-045, TASK-V-047, TASK-V-048, TASK-V-050, TASK-V-051, TASK-V-052, TASK-V-053, TASK-V-054, TASK-V-055, TASK-V-056, TASK-V-057, TASK-V-058, TASK-V-059, TASK-V-060, TASK-V-077.

## 2. Findings by requested priority

### A. Attempt state and Task aggregate consistency

The normative Task contract has a coherent state precedence model:
1. `manual_review` for conflicting evidence;
2. `cancel_requested` while accepted cancellation remains unresolved;
3. `running` while any Attempt remains running;
4. `unknown` when no Attempt is running but an Attempt remains lost/unresolved;
5. `assigned` for current created/claimed/preparing Attempts when no higher-precedence state applies;
6. `queued` only when no active/unresolved Attempt blocks retry.

A terminal Task outcome is prohibited while an Attempt remains active or unresolved unless a pinned total deterministic task-class aggregation rule proves safety. Lost Attempt state remains historically immutable; reconciliation changes the effective outcome without rewriting that state.

Candidate fixtures now exercise: pre-execution assigned state, lost-only unknown, running-plus-lost precedence, sequential default, invalid lost-to-running transition, cancellation versus Worker success, conflicting terminal events, event-sequence gaps, distinct Task/Attempt sequence domains, total aggregation under reordered terminal delivery, and timeout reconciliation evidence.

No contradiction was found in the core precedence text during this focused pass. Remaining work is to complete the other Attempt/event scenarios, including every cancellation, duplicate, restart, and interleaving boundary.

### B. Retry, Reconciliation and idempotency linearization

The accepted contract provides explicit authority ordering for:
- Task submission idempotency binding: one atomic binding per (Administrative Domain, submitter PrincipalRef, key), with the first authority linearization deciding conflicts.
- Retry creation: retry eligibility and creation of the next Attempt are serialized by Task Authority; duplicate triggers for the same next ordinal resolve to one AttemptRef.
- Reconciliation: Task Authority assigns strictly increasing per-Attempt sequence values; accepted records form one append-only linear supersession chain; stale competing successors are rejected.
- Semantic equality: exact typed task-affecting fields under the pinned immutable task-class definition; transport metadata excluded; no implicit coercion.
- Retry safety: uncertain side effects require safe declaration or accepted reconciliation evidence; authorization and Node eligibility are rechecked.

Candidate fixtures cover concurrent same-key submissions, typed equality and conflict, 24-hour uncertain-submission handling, concurrent duplicate retry triggers, total Attempt limit, uncertain side-effect retry denial, duplicate reconciliation delivery, ID reuse conflict, competing supersession, timestamp-independent reconciliation ordering, late Worker evidence, and retry after authorization/Node eligibility changes.

No new defect was confirmed in the atomic key-binding or retry-ordinal rules. These still require execution evidence; their presence in accepted prose alone does not prove implementations obey them.

### C. Deadline and Claim Lease time boundaries

The Task contract distinguishes deadline kind from absolute/duration representation and defines a strict-before boundary. Duration deadlines resolve from their declared authoritative reference event, not message receipt or local wall clock. Equality is missed. Uncertain event time is unknown. Start-deadline expiry requires authoritative proof that no Attempt started and none can still start. Completion deadline status is separate from execution outcome.

Claim leases use a half-open interval `[start, expiry)`. Claim Authority acceptance, not intermediary arrival, linearizes renewal. Renewal must occur before expiry and preserve the original start while strictly extending expiry. Revocation/supersession order is authority-defined; grace periods do not extend validity.

Candidate fixtures cover before/equal/after expiry, invalid claim intervals, strict renewal extension, renewal accepted before expiry despite delayed intermediary delivery, renewal at expiry, renewal/revocation order including equal timestamps, grace-period non-extension, uncertain clock fail-closed behavior, duration reference time, start-deadline no-start evidence, completion late-success, and cancellation/assignment races.

A further exact boundary has been added: LaunchGate authorization before a start deadline does not satisfy the start deadline if positive Executor-start evidence is exactly at or after the deadline. The deadline's required event is Executor start, not authorization decision.

### D. Launch Authorization and Node Lifecycle race

Security, Task and Execution agree that launch authorization is bound to one exact LaunchRef and execution context, is single-use, and is consumed at the observable Execution LaunchGate. Revocation before the Security launch decision denies; decision before later revocation permits only that exact launch within validity/scope. Execution must revalidate current Node lifecycle evidence, claim generation, executor policy, capabilities/resources and isolation at LaunchGate.

**Major finding TASK-L2-MAJOR-001 remains open:** the specifications identify the Node lifecycle revision used by Security and require authoritative lifecycle evidence at LaunchGate, but do not fully state the ordering rule for a Node lifecycle transition that races with the LaunchGate itself. The candidate fixture covers a lifecycle revision change between the Security decision snapshot and LaunchGate and expects fail-closed rejection. A normative rule is still needed to state whether a lifecycle transition ordered before the LaunchGate invalidates the launch and how that ordering is proven across Node, Security and Execution authorities. Do not infer the answer from wall-clock timestamps or message arrival.

Candidate fixtures also cover exact decision binding, revocation order, delayed message delivery, one-use consumption, expiry, launch prerequisites and pre-execution versus post-start failure evidence.

### E. Artifact publication versus Task result authority

The Artifact Specification explicitly separates authorities:
- Artifact service owns Artifact metadata, bytes, publication and transfer state.
- Task Authority owns Task/Attempt lifecycle, result acceptance and generation supersession.

A published Artifact is therefore not automatically an accepted Task output. A Task result must bind exact immutable Artifact identities/versions to the exact Task Attempt; stale Attempt output may be rejected or quarantined and must not become authoritative Task output.

Candidate fixtures now separate Artifact publication state from Task-authority output acceptance, cover stale Attempt generation, exact Task/Attempt/Worker/claim binding, required output absent/empty/withheld/published/rejected/unknown cases, and tasks with no required outputs.

The existing F-005/Profile 0.1.1 work remains open until the candidate Profile fixes the exact reservation/publication/acceptance handshake and its error/authority outcomes, and the fixture is executed against a conforming protocol implementation.

## 3. Requirement-level acceptance criteria

The Requirement Acceptance Criteria inventory now has concrete candidate `required_observables` for 77 Task Mandatory Requirements in this focused batch. Observable sources are specified as protocol-facing Task/Attempt projections, Task-authority event/reconciliation streams, Claim Authority decisions/read-back, LaunchGate and correlated process evidence, and Artifact publication plus Task result-acceptance records.

All 77 remain `reviewed_candidate_not_approved`; none is owner-approved. The other 88 Task Mandatory Requirements remain unreviewed. Candidate observables are not proof of implementation conformance.

## 4. Machine-readable fixture package

A standalone package was added at `fixtures/task-l2-review/package.json` with exact Task v0.1.22 and all nine contract versions pinned. It is separate from the accepted MVP v1.0 fixture package and does not alter its four-fixture inventory.

Files:
- `fixtures/task-l2-review/task-aggregation.json`
- `fixtures/task-l2-review/retry-reconciliation-idempotency.json`
- `fixtures/task-l2-review/deadline-lease-boundaries.json`
- `fixtures/task-l2-review/launch-authorization-gates.json`
- `fixtures/task-l2-review/artifact-authority-boundary.json`

Structural checks passed for all five fixture records: manifest identity, requirement references, scenario references, deterministic UTC decision time, input and expected objects. All 77 package Requirement IDs are covered by fixture references.

**Execution status: not executed.** The package uses a dedicated review profile identifier and needs a compatible adapter that implements the declared Task state-machine actions. It is not evidence of PACN Runtime conformance and is not yet part of the accepted MVP profile runner batch.

## 5. Closure status

- Attempt aggregation: semantic baseline reviewed for the focused cases; remaining Task scenarios/vectors pending.
- Retry/idempotency/reconciliation: semantic baseline reviewed for the focused cases; fixtures authored, not executed.
- Deadline/lease: semantic baseline reviewed for the focused cases; fixtures authored, not executed.
- Launch authorization: one Major cross-authority ordering gap remains open.
- Artifact/Task authority: F-005 remains open pending Profile 0.1.1 acceptance and fixture execution.
- Overall Task L2: **not achieved**.
- Full PACN conformance and L3 interoperability: **not claimed**.

No accepted Task specification was modified. No Runtime feature was added. No CONF-005, CONF-011 or CONF-015 Runtime implementation was started.


## 6. Focused Batch 2 update (2026-12-19)

The follow-up review record [Task L2 focused semantic review — Batch 2](task-l2-focused-semantic-review-02.md) individually reviewed the 55 remaining Scenario IDs and 47 remaining Task Vector IDs. The combined semantic-review inventory is now 117/117 Scenarios and 84/84 Vectors reviewed at document level.

This is not the same as fixture coverage: the first batch's five authored fixtures still reference 62/117 Scenarios and 37/84 Vectors. Batch 2 has not yet been materialized as an executable fixture package and has not been executed.

The review also publishes [Task Authority Boundary — Minimal Normative Candidate 01](task-authority-boundary-candidate-01.md), proposing minimal amendments for TASK-L2-MAJOR-001 and F-005. Both findings remain Open pending owner acceptance, schema/profile binding, and implementation evidence. Task L2 remains not achieved; no Runtime feature was added.
