# ADR 0005: Scheduling and Reliability Semantics

- Status: Proposed
- Decision class: Product/design
- Date: 2026-12-16

> This ADR remains Proposed. Its decision class distinguishes product-level design from replaceable implementation choices; it does not override accepted Specifications or make implementation technologies mandatory for PACN.

## Context

Heterogeneous nodes have different OS/toolchain capabilities and are intermittently online. Tasks can fail or become uncertain when a laptop sleeps or a network connection drops.

## Decision

V1 scheduler uses:
1. Hard eligibility filters (OS, architecture, capabilities, tool versions, policy, resource thresholds and online state).
2. A transparent deterministic score among eligible nodes (available resources, queue depth, locality, affinity and configured preference).
3. Per-node and per-client concurrency limits.
4. Explicit task leases and heartbeats.
5. Explicit retry policy per task type.

Do not promise exactly-once execution. If a Worker disappears after a task may have started, mark the outcome UNKNOWN and reconcile; do not blindly retry side-effecting tasks. Retry only when task policy and idempotency allow it.

## Consequences

Positive:
- Predictable, explainable placement.
- Avoids premature machine-learning scheduling.
- Correctly models intermittent laptops.

Trade-offs:
- Some tasks require manual reconciliation.
- Lease/heartbeat parameters need measurement.
- Idempotency must be part of executor design.

## Validation required

- Simulate Worker crash before claim, after claim and during execution.
- Test duplicate submission and lease expiry.
- Validate cancellation and retry semantics.
- Measure scheduling behavior with changing resource snapshots.
