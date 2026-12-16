# PACN — Personal AI Compute Network

PACN is a self-hosted, extensible compute fabric for personal AI workflows. It connects heterogeneous devices and exposes their capabilities through a stable task interface, so agent systems can request work without knowing which machine executes it.

**Current status: Architecture and feasibility validation. No runtime implementation is authorized by the V1 baseline yet.**

## Goals

- Connect heterogeneous Windows, macOS, Linux/ARM and optional cloud nodes.
- Discover node capabilities and availability.
- Submit, schedule, execute, observe, cancel and recover tasks through a stable contract.
- Keep agent orchestration (Orca, Herdr, Pi Agent and others) independent from compute infrastructure.
- Add or remove worker nodes without redesigning the system.
- Start with existing hardware and near-zero additional cost.

## Non-goals for V1

- Pooling CPU or RAM into one virtual machine.
- Migrating a live Agent process between machines.
- Running hundreds of heavy Agents concurrently on limited hardware.
- Building a general-purpose Kubernetes replacement.
- Distributed model inference or cross-device GPU memory pooling.
- Arbitrary remote shell access from Agents.
- Implementing a new Agent orchestration framework.

## Architecture at a glance

`Agent systems → Compute Gateway → Scheduler / Registry / Queue → Worker nodes`

Tailscale (or a validated equivalent) provides private connectivity. Workers initiate outbound polling and report heartbeats/capabilities. Native execution is preferred for OS-specific work (especially Xcode/macOS). SQLite is the provisional single-node metadata store, subject to durability and recovery validation.

## Repository map

- `docs/architecture/`: system boundaries, task lifecycle and contracts.
- `docs/adr/`: accepted and proposed architecture decisions.
- `docs/roadmap/`: phased validation and delivery plan.
- `AGENTS.md`: mandatory collaboration rules for AI coding agents.
- GitHub Issues: independently executable research and validation work.

## Current implementation baseline

| Area | V1 direction | Status |
|---|---|---|
| Private network | Tailscale | Proposed; validate on actual devices |
| Control plane | Python + FastAPI | Proposed |
| Metadata / queue | SQLite | Proposed; validate concurrency and recovery |
| Worker | Python native process/service | Proposed |
| Resource discovery | Worker-reported capabilities + psutil where supported | Proposed |
| Scheduler | Rule-based capability filter + simple scoring | Proposed |
| Agent integration | Thin adapters via Gateway API | Proposed |
| Containers | Per-task isolation where supported | Deferred |
| Ray / Nomad / K3s | Not in V1 | Deferred |

Nothing in this table authorizes implementation by itself. See the ADRs and GitHub Issues for decision gates.

## Start here

1. Read [Architecture](docs/architecture/overview.md).
2. Read [Task lifecycle and contract](docs/architecture/task-lifecycle.md).
3. Review [ADRs](docs/adr/).
4. Follow the [phase plan](docs/roadmap/phase-plan.md).
5. All AI agents must follow [AGENTS.md](AGENTS.md).

## Project principles

- Validate before implementing.
- Prefer the smallest reliable system.
- Keep control plane, worker runtime and agent adapters independently replaceable.
- Make security boundaries explicit; do not expose unrestricted command execution.
- Every implementation issue must have measurable acceptance criteria.
- No silent scope expansion. Update an ADR before changing a frozen decision.
