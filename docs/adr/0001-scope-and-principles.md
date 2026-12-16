# ADR 0001: Product Scope and Design Principles

- Status: Proposed
- Date: 2026-12-16

## Context

PACN must support heterogeneous personal devices for Agent-requested work without becoming a heavyweight cluster platform or binding itself to one Agent framework.

## Decision

Adopt a task-oriented compute fabric:
- Devices remain independent hosts with their own OS and resources.
- PACN schedules tasks, not live Agent processes.
- Agent orchestration is outside PACN.
- The public task contract is independent of the scheduler and Worker implementation.
- Prefer existing hardware, simple components and incremental validation.
- V1 focuses on remote execution, capability-aware placement, task lifecycle and observability.

Explicit V1 non-goals: CPU/RAM pooling, live process migration, distributed model inference, public multi-tenancy, general-purpose Kubernetes replacement and unrestricted remote shell.

## Consequences

Positive:
- Works with native macOS, Windows and Linux workloads.
- Keeps Orca/Herdr replaceable.
- Enables incremental node onboarding.

Trade-offs:
- A task must be designed to run on one eligible node; it cannot transparently consume aggregate RAM across hosts.
- Cross-platform execution requires platform-specific executors.
- The project must define explicit task and artifact contracts.

## Validation required

- Confirm real workloads map cleanly to task types.
- Confirm expected Agent concurrency is compatible with physical resources.
- Confirm users accept task-level rather than process-level mobility.
