# ADR 0001: Product Scope and Design Principles

- Status: Proposed
- Decision class: Product/design
- Date: 2026-12-16

> This ADR remains Proposed. Its decision class distinguishes product-level design from replaceable implementation choices; it does not override accepted Specifications or make implementation technologies mandatory for PACN.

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

## Additional portability decision

PACN is a generic, deployable project—not a hard-coded solution for its original maintainer's household. The architecture, protocol, scheduler and Worker must not depend on any specific device model, private asset repository, home network layout or fixed set of operating systems.

Personal or deployment-specific inventory is an optional external input. PACN may provide a read-only adapter/import boundary, but the external inventory remains independently owned and maintained. PACN must also support manual onboarding and operation without an inventory provider. The runtime Worker remains responsible for reporting live capabilities and availability; the scheduler combines observations with explicit authorization policy.

The node model is capability-oriented and role-neutral: general Worker, specialized Worker, utility node, control-plane candidate, storage endpoint, client endpoint or excluded/unavailable. These are policy roles, not hard-coded hardware classes. Specialized capabilities (for example GPU compute, media codecs, toolchains or storage) are discoverable and independently permissioned.

## Validation required

- Demonstrate that the same task contract can target multiple hardware vendors and OS/architectures without model-specific branches in the core.
- Validate optional external inventory ingestion without write access or runtime coupling.
- Validate capability discovery where some fields are unknown or unavailable.
- Verify that storage-only and non-Worker devices cannot receive execution tasks by accidental classification.