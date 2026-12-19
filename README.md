# PACN — Personal AI Compute Network

PACN (Personal AI Compute Network) is a general-purpose, private, extensible heterogeneous compute network. It connects independently operated nodes and exposes their capabilities through stable, implementation-independent contracts, so authorized clients—including AI Agent systems—can request work without knowing which machine executes it.

**Current status:** PACN MVP v1 protocol design baseline accepted on 2026-12-18. The nine-contract set and `pacn:mvp-protocol-v1/0.1.0` are frozen for Phase 4 executable-conformance validation. Test-only fixtures and Runner/Adapter tooling are authorized. A separate owner authorization permits exactly one isolated Reference Runtime slice for `MVP-CONF-004` in [PACN-Reference-Runtime](https://github.com/wangzhizhou/PACN-Reference-Runtime); it is loopback-only and disposable. This does not authorize broader Runtime behavior, production services, deployment, privileged execution, real credentials, home-device, network or infrastructure changes. The current slice uses private test endpoints and is not yet protocol-conformance evidence under the Adapter Integration Contract.

## Goals

- Support heterogeneous nodes across private deployments through capability-based onboarding, including Windows, macOS, Linux/ARM, optional cloud nodes and specialized endpoints.
- Keep PACN generic: no specific household inventory, device model or personal topology is part of the product contract.
- Discover node capabilities and availability.
- Submit, schedule, execute, observe, cancel and recover tasks through a stable contract.
- Keep agent orchestration (Orca, Herdr, Pi Agent and others) independent from compute infrastructure.
- Add or remove worker nodes without redesigning the system.
- Start with existing hardware and near-zero additional cost.

## MVP v1 boundary

MVP targets one administrative domain, one logical Control Plane and multiple heterogeneous Workers. It must demonstrate secure task submission, deterministic capability-based placement, allowlisted bounded execution, artifact delivery, safe recovery and interoperability between two independent implementations.

MVP explicitly excludes federation, multiple active Control Planes, arbitrary shell execution, complex/ML scheduling, distributed CPU/RAM/GPU pooling, cross-resource transactions and exactly-once guarantees for arbitrary side effects.

See [MVP v1 Scope & Acceptance Criteria](docs/roadmap/mvp-v1-scope-and-acceptance.md) for the full scope, delivery gates and Definition of Done.

## Architecture at a glance

Agent systems → Compute Gateway → Scheduler / Registry / Queue → Worker nodes

This is a logical architecture, not a technology mandate. Network transport, polling or streaming, execution runtime, metadata store and deployment topology are implementation-profile choices governed by the specifications and conformance requirements.

## Repository map

- docs/design/: accepted product principles and design governance.
- docs/architecture/: logical system boundaries and informative lifecycle proposals.
- docs/specifications/: accepted, normative, versioned interoperability contracts (see [specification index](docs/specifications/README.md)).
- docs/conformance/: conformance requirements, semantic vectors and coverage traceability.
- docs/security/: threat model and security design.
- docs/roadmap/: MVP scope, phased validation and delivery plan.
- docs/adr/: architecture decisions.
- AGENTS.md: mandatory collaboration rules for AI coding agents.

## Provisional reference-implementation profile (non-normative)

| Area | Candidate | Status |
|---|---|---|
| Private network | Tailscale | Proposed; validate in a deployment profile |
| Control plane | Python + FastAPI | Proposed |
| Metadata | SQLite | Proposed; validate concurrency and recovery |
| Worker | Native process/service | Proposed |
| Scheduler | Deterministic capability filtering | MVP behavior; implementation remains open |
| Artifact | Explicit artifact references and transfer | Contract required; implementation open |
| Agent integration | Thin clients/adapters via Gateway contract | Optional |

These are candidates for a reference implementation only. None is a PACN requirement. Independent implementations may use different technologies if they conform to accepted specifications.

## Start here

1. Read [Design Foundation](docs/design/design-foundation-v1.0.md) and [Architecture](docs/architecture/overview.md).
2. Read the [MVP v1 scope](docs/roadmap/mvp-v1-scope-and-acceptance.md).
3. Read the [Node](docs/specifications/node-specification.md), [Capability](docs/specifications/capability-specification.md) and [Task](docs/specifications/task-specification.md) specifications.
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

The [specification index](docs/specifications/README.md) lists the normative contracts. The [requirement coverage matrix](docs/conformance/requirement-coverage-matrix.md) tracks requirement-to-scenario/vector references. Current counts are documentation traceability only; they are not executable test coverage or implementation conformance.
