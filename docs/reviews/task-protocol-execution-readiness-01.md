# Formal Protocol-Surface Execution Readiness — Task L2

- Date: 2026-12-19
- Status: **Blocked before protocol execution — reference implementation lacks the accepted public protocol surface**
- PACN baseline: accepted MVP Profile 0.1.0; Task Specification 0.1.22
- Candidate Profile 0.1.1: Draft, not accepted
- Runtime reviewed: `wangzhizhou/PACN-Reference-Runtime`, PR #1

## 1. Required public protocol surface

The accepted MVP Profile 0.1.0 requires HTTPS over TLS 1.3 and mTLS for protected requests. The public discovery binding is `GET /.well-known/pacn`. JSON control operations use `POST /pacn/v1/messages` with the semantic envelope, exact profile/contract versions, sender/audience binding, correlation and Operation Key. Artifact bytes use the profile's separately defined streaming bindings.

Task execution validation additionally requires the exact profile operations, including `task.submit`, `task.read`, `task.cancel.request`, `task.worker.poll`, `task.claim.accept`, `task.claim.renew`, `task.claim.read`, `task.attempt.report`, `task.reconciliation.record`, `security.authorize`, and `security.launch.consume`. Artifact acceptance requires `artifact.create`, upload/transfer operations, `artifact.read`, and the Task Authority output-acceptance semantics.

## 2. Reference Runtime surface observed

The current Reference Runtime implementation scope is only the MVP-CONF-004 version-compatibility slice. Its current routes are:

| Current route | Purpose | Formal profile binding |
|---|---|---|
| `GET /v1/discovery` | Local discovery JSON | `GET /.well-known/pacn` |
| `POST /v1/protected` | Local compatibility gate | `POST /pacn/v1/messages` |
| `POST /__test__/reset` | Test-only reset | No public protocol equivalent |
| `GET /__test__/evidence` | Test-only processing counter | No public protocol equivalent |

The current adapter drives those local routes over loopback HTTP. The implementation scope explicitly excludes TLS/mTLS, Task, Worker, Scheduler, Artifact, Security and Executor behavior. It therefore cannot exercise the Task fixtures through the formal profile surface.

## 3. Execution decision

**Do not run the Task fixtures against the current local adapter and label the result protocol conformance.** That would test a different transport and operation contract. The adapter also expects `input.sequence`, whereas the Task review fixtures use `input.cases`; they are not currently executable by that adapter.

No protocol request was sent and no Task fixture was executed in this readiness pass. This is an evidence boundary, not a test failure of Task semantics.

## 4. Minimum prerequisites to unblock formal execution

1. A separately scoped Reference Runtime implementation that exposes the accepted Profile 0.1.0 Discovery and protected-message bindings over TLS 1.3/mTLS, with real certificate identity and audience validation.
2. A black-box Adapter that sends the actual semantic envelope to `POST /pacn/v1/messages`, observes the public response and authority read-backs, and never synthesizes expected values.
3. Implemented Task Authority operations for submit/read/cancel/poll/claim/report/reconciliation, including Task/Attempt ordering, Claim generation and LaunchGate evidence.
4. Security launch authorization/consumption and Node lifecycle revision fencing for the TASK-L2-MAJOR-001 cases.
5. Artifact Reservation, byte publication and Task Authority output acceptance for F-005 cases.
6. A disposable isolated test domain with test certificates and test data. No production credentials, home devices, or public deployment.

## 5. Required execution sequence

After the above prerequisites exist, execute in this order:

1. Formal discovery and envelope compatibility negative tests.
2. Task admission, typed identity, immutable version and resource-limit tests.
3. Claim, Attempt event sequence, cancellation and terminal aggregation tests.
4. Security/Node lifecycle ordering tests for TASK-L2-MAJOR-001.
5. Artifact reservation/publication/Task acceptance tests for F-005.
6. Independent implementation replay and interop confirmation.

## 6. Current status

- Task fixtures: 12 files / 164 cases; structurally validated, not executed.
- Task Mandatory Requirements: 165/165 have candidate observables and fixture references; owner approval remains 0.
- TASK-L2-MAJOR-001: Open; candidate semantics only.
- F-005: Open; candidate semantics only.
- Normative protocol-surface implementation evidence: 0.
- Runtime source: unchanged; Reference Runtime PR #1 remains outside this change set.
