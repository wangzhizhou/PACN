# ADR 0003: Control Plane and Metadata Storage

- Status: Proposed
- Decision class: Implementation profile (control-plane and storage choices)
- Date: 2026-12-16

> This ADR remains Proposed. Its decision class distinguishes product-level design from replaceable implementation choices; it does not override accepted Specifications or make implementation technologies mandatory for PACN.

## Context

The first deployment has a small number of nodes and needs low operating cost. The control plane needs a durable task queue, registry and audit trail.

## Decision

Candidate V1 stack:
- Python + FastAPI for the Gateway/API.
- A single control-plane process or small set of processes.
- SQLite on local persistent storage for task metadata and queue state.
- A background scheduler within the control plane initially.
- Worker polling rather than requiring a message broker.

No hardware model is preferred by the PACN product architecture. Each deployment selects a control-plane host from its own inventory using explicit criteria: supported OS/runtime, sufficient memory and CPU headroom, durable local storage, stable power/network, security posture, maintainability and tested backup/restore. A small SBC may be suitable for low-volume use, while a desktop, mini-PC or cloud VM may be more appropriate in other deployments. SQLite must not be hosted on an SMB/NFS share.

## Consequences

Positive:
- Few components and near-zero software cost.
- Easy local development and backup.
- Sufficient for early low-volume validation if write patterns are controlled.

Trade-offs:
- Single control-plane failure pauses new scheduling.
- SQLite has one-writer constraints and is not a distributed database.
- Scaling to multiple control-plane replicas or high write volume requires a migration.

## Validation required

- Benchmark expected heartbeat/task write rates.
- Test concurrent API and Worker polling patterns.
- Test process restart, power-loss recovery assumptions and backup restore.
- Decide WAL mode, busy timeout, transaction boundaries and backup procedure.
- Confirm the selected deployment host's local storage health and write endurance.
- Compare at least two plausible host classes so the recommendation does not become a model-specific product assumption.
