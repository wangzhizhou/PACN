# Task Requirement Acceptance Criteria and Fixture Batch 01

- Date: 2026-12-19
- Branch: `conformance/phase4-executable-baseline-v4`
- Package revision: `0.2.0`
- Status: **Requirement mapping and structural validation complete; execution pending**

## 1. Requirement mapping

The 88 Task Mandatory Requirements that remained unreviewed after the Scenario/Vector review now have requirement-level candidate observables and linked machine-readable fixture cases. Seven previously reviewed Task Requirements that lacked fixture references were also materialized: TASK-REQ-023, TASK-REQ-057, TASK-REQ-112, TASK-REQ-125, TASK-REQ-126, TASK-REQ-129, TASK-REQ-130.

Result: **165/165 Task Mandatory Requirements** have authored fixture references. This is complete reference coverage for Task requirements, not evidence that all criteria are owner-approved or that implementations pass.

## 2. Fixture inventory

| Fixture | Requirement refs | Cases | Focus |
|---|---:|---:|---|
| task-aggregation.json | 11 | 12 | Attempt lifecycle and Task aggregate state |
| retry-reconciliation-idempotency.json | 31 | 14 | Retry, idempotency, reconciliation and stable Attempt identity |
| deadline-lease-boundaries.json | 18 | 15 | Deadline, Claim and Lease boundaries |
| launch-authorization-gates.json | 14 | 8 | Security decision and LaunchGate prerequisites |
| artifact-authority-boundary.json | 10 | 5 | Existing Artifact/Task authority separation cases |
| identity-version-contracts.json | 23 | 23 | Typed identities, immutable definitions and version compatibility |
| event-sequence-continuity.json | 24 | 24 | Event IDs, sequence continuity, duplicates, gaps and Worker restart |
| resource-constraints.json | 8 | 8 | Explicit/default resource limits and enforcement |
| cancellation-terminal-races.json | 38 | 38 | Cancel request, terminal evidence, no-start/stop and unresolved Attempts |
| error-semantics.json | 5 | 5 | Common Error Model categories, phases and result/error separation |
| launch-lifecycle-ordering.json | 13 | 5 | Node lifecycle revision ordering at LaunchGate (TASK-L2-MAJOR-001) |
| artifact-acceptance-protocol.json | 10 | 7 | Output Reservation and Task Authority acceptance (F-005) |
| **Total** | **165 unique Task Requirements** | **164** | **12 fixture files** |

Some Requirement refs intentionally appear in more than one fixture because they participate in shared lifecycle/authority boundaries. The unique package requirement set is 165.

## 3. Structural validation

Structural validation passed for JSON parsing, required fixture sections, case/result parity, case shape, unique requirement refs per fixture, Requirement references, Scenario references, Vector references, and complete Task Requirement traceability. Machine-readable details are in [task-l2-fixture-structure-validation.json](../conformance/task-l2-fixture-structure-validation.json).

## 4. Execution gate

**No fixture was executed in this batch.** The current adapter's `run_vector` contract is declared in the fixtures, but no conforming protocol-surface adapter is available for this review profile. The fixtures must not be reported as harness passes.

Before protocol execution:
1. Accept or reject the draft amendments for TASK-L2-MAJOR-001 and F-005.
2. Bind the review-profile fixture operations to the formal protocol request/response surfaces without introducing private-state assertions.
3. Run the fixtures against a conforming implementation and capture protocol-correlated evidence.
4. Only then update executed fixture refs and requirement evidence.

## 5. Findings and status

- TASK-L2-MAJOR-001: **Open**; lifecycle/LaunchGate ordering fixture is candidate-only.
- F-005: **Open**; Output Reservation/Artifact publication/Task Authority acceptance fixture is candidate-only.
- Task L2: **not achieved**; all Task Mandatory Requirements have candidate observables and fixture references, but semantic approval and execution evidence remain outstanding.
- Normative protocol-surface implementation evidence: **0**.
- Runtime: unchanged.


## 6. Formal protocol execution gate

The Task fixture package passed structural validation, but the current Reference Runtime does not expose the accepted Profile's public Discovery/protected-message bindings or Task/Security/Artifact operations. No Task fixture was executed. See [Formal Protocol-Surface Execution Readiness](task-protocol-execution-readiness-01.md).
