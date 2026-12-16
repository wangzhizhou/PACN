# ADR 0003: Control Plane and Metadata Storage

- Status: Proposed
- Date: 2026-12-16

## Context

The first deployment has a small number of nodes and needs low operating cost. The control plane needs a durable task queue, registry and audit trail.

## Decision

Candidate V1 stack:
- Python + FastAPI for the Gateway/API.
- A single control-plane process or small set of processes.
- SQLite on local persistent storage for task metadata and queue state.
- A background scheduler within the control plane initially.
- Worker polling rather than requiring a message broker.

Raspberry Pi 4 is the preferred candidate host, not yet approved. Validate actual memory, storage medium, reliability, power and backup/restore. SQLite must not be hosted on an SMB/NFS share.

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
- Confirm Pi 4 storage health and write endurance.
