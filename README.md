# PACN — Personal AI Compute Network

PACN (Personal AI Compute Network) is a general-purpose, private, extensible heterogeneous compute network. It connects independently operated nodes and exposes their capabilities through stable, implementation-independent contracts, so authorized clients—including AI Agent systems—can request work without knowing which machine executes it.

**Current status: Design Foundation v1.0 accepted. Node v0.1.12, Capability v0.1.7, Task v0.1.8, Common Error Model v0.1.0 and Conformance Harness v0.1.0 are Draft contracts under review; runtime implementation is not authorized.**

## Goals

- Support heterogeneous nodes across private deployments through capability-based onboarding, including Windows, macOS, Linux/ARM, optional cloud nodes and specialized endpoints.
- Keep PACN generic: no specific household inventory, device model or personal topology is part of the product contract.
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

This is a logical architecture, not a technology mandate. Network transport, polling or streaming, execution runtime, metadata store and deployment topology are implementation-profile choices governed by the specifications and conformance requirements.

## Repository map

- `docs/design/`: accepted product principles and design governance.
- `docs/architecture/`: logical system boundaries and informative lifecycle proposals.
- `docs/specifications/`: normative, versioned interoperability contracts (currently Draft; see [specification index](docs/specifications/README.md)).
- `docs/adr/`: accepted and proposed architecture decisions.
- `docs/roadmap/`: phased validation and delivery plan.
- `AGENTS.md`: mandatory collaboration rules for AI coding agents.
- GitHub Issues: independently executable research and validation work.

## Provisional reference-implementation profile (non-normative)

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

Every entry in this table is a candidate for one reference implementation only. None is a PACN requirement or an authorization to implement. Independent implementations may use different technologies if they conform to the accepted specifications.

## Start here

1. Read [Design Foundation](docs/design/design-foundation-v1.0.md) and [Architecture](docs/architecture/overview.md).
2. Read the [Node](docs/specifications/node-specification.md), [Capability](docs/specifications/capability-specification.md) and [Task](docs/specifications/task-specification.md) specifications. The older [Task lifecycle proposal](docs/architecture/task-lifecycle.md) is informative only.
3. Review [ADRs](docs/adr/).
4. Review the [Conformance Harness](docs/conformance/conformance-harness-specification.md) and [Requirement Coverage Matrix](docs/conformance/requirement-coverage-matrix.md).
5. Follow the [phase plan](docs/roadmap/phase-plan.md).
6. All AI agents must follow [AGENTS.md](AGENTS.md).

## Project principles

- Design before implementing; specifications define the interoperability contract.
- Keep PACN implementation-independent; reference implementations are validation tools, not product definitions.
- Independent implementations must pass the applicable conformance tests.
- Prefer the smallest reliable system.
- Keep control plane, worker runtime and agent adapters independently replaceable.
- Make security boundaries explicit; do not expose unrestricted command execution.
- Every implementation issue must have measurable acceptance criteria.
- No silent scope expansion. Update an ADR before changing a frozen decision.

## Device inventory boundary

PACN does not own a user's personal device catalogue. A deployment may provide inventory through a local file, a private repository, an inventory service or manual onboarding. Such sources are read-only inputs to discovery/onboarding; they are not runtime dependencies and must not be copied into the PACN source repository by default. PACN Workers independently probe and report current capabilities and availability, then reconcile them with user policy. The same PACN release must remain usable without any particular inventory provider.

Device records describe potential assets, not guaranteed Workers. A device may be storage-only, a specialized capability endpoint, an intermittent Worker, a control-plane candidate or excluded. Eligibility is decided by PACN policy and live Worker checks—not by the fact that a device appears in an inventory.

## PACN specifications and conformance

The [specification index](docs/specifications/README.md) lists the normative contracts. The [requirement coverage matrix](docs/conformance/requirement-coverage-matrix.md) shows which requirements have conformance scenarios and which are represented in the current semantic vectors.
