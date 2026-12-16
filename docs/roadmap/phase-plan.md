# PACN Delivery Plan — Validation Before Implementation

- Baseline date: 2026-12-16
- Current phase: Phase 0 — project and architecture validation
- Runtime implementation: not yet authorized

## Delivery principles

- Issues are the execution units for humans and AI Agents.
- Research and validation precede runtime code.
- Each phase has an explicit gate.
- A phase is not complete because documents were written; evidence must satisfy acceptance criteria.
- The project owner approves changes to scope, ADR status and phase transitions.

## Phase 0 — Repository and collaboration baseline

Deliverables:
- Project README and architecture overview.
- ADR set with Proposed status.
- AI Agent collaboration contract.
- Issue plan with dependencies and acceptance criteria.

Exit gate:
- Owner confirms scope, ADRs and issue plan are an acceptable baseline.

## Phase 1 — Environment and network feasibility

Questions:
- What are the actual CPU/RAM/GPU/storage/OS/toolchain and specialized capabilities of each candidate asset?
- Can device inventory be consumed through an optional read-only provider without coupling the PACN core to a private repository or fixed device list?
- Which assets are Workers, specialized endpoints, storage-only, control-plane candidates or excluded?
- Which nodes are always-on, intermittent or unsafe to operate?
- Can Tailscale connect every intended node?
- What are real LAN/overlay latency and transfer characteristics?
- What access policies prevent lateral movement?

Exit gate:
- A generic node-role and capability model validated across multiple hardware/OS families.
- A deployment-specific inventory report with source/provenance and freshness; private inventory contents stay outside the PACN repository unless explicitly approved.
- Optional inventory-provider contract and manual-onboarding fallback.
- Network topology and connectivity matrix.
- Connectivity matrix and least-privilege policy proposal.
- Decision whether Pi 4 is suitable as the control-plane host.

## Phase 2 — Security and execution feasibility

Questions:
- Which task types are allowed?
- How are untrusted repositories and Agent-generated inputs isolated?
- What identity authorizes a task?
- How are credentials supplied without leaking to task logs?
- What are output, time, memory, disk and concurrency limits?

Exit gate:
- Threat model and approved execution policy.
- Explicitly documented unsupported/high-risk cases.
- ADR 0004 security implications accepted.

## Phase 3 — Protocol and reliability design

Questions:
- What is the minimum portable task envelope and extensible capability model, including specialized accelerators and non-compute endpoints?
- How are claims, leases, heartbeats, cancellation and UNKNOWN outcomes handled?
- What retry semantics are safe?
- How are source trees and artifacts transferred?
- Can SQLite meet measured workload and recovery requirements?

Exit gate:
- Versioned protocol specification.
- State-transition table and failure matrix.
- Backup/restore and artifact strategy.
- ADRs 0003 and 0005 accepted or revised.

## Phase 4 — Agent integration feasibility

Questions:
- What is the smallest common interface for Orca, Herdr and Pi Agent?
- Which tasks should be submitted to PACN versus remain local to an Agent?
- How are client identity and permissions represented?
- Can adapters be added without changing upstream Agent cores?

Exit gate:
- Adapter boundary and API contract.
- At least one documented end-to-end workflow design.
- ADR 0006 accepted.

## Phase 5 — Authorized technical spike

Only after the owner approves the phase transition:
- Build a minimal local Worker/Gateway vertical slice.
- Use non-sensitive, allowlisted test tasks.
- Validate registration, capability filtering, task claim, execution, logs, result and failure recovery.
- Do not add production deployment or broad executor support in this phase.

Exit gate:
- All spike acceptance tests pass on selected Windows/macOS/Linux nodes.
- Security review and operational runbook completed.
- Owner explicitly authorizes broader implementation.

## Phase 6 — Incremental V1 implementation

Potential sequence:
1. Protocol models and conformance tests.
2. Worker registration and heartbeat.
3. Task submission and persistent queue.
4. Capability-aware scheduler.
5. Approved executors and isolated workspaces.
6. Logs, results, cancellation and reconciliation.
7. Agent adapters.
8. Monitoring, backup and deployment packaging.

Each item requires a separate implementation Issue and review.

## Phase transition rule

A phase transition requires:
- Linked issues accepted by the owner.
- Evidence attached to issues or docs.
- Relevant ADRs updated and accepted.
- Remaining risks listed with explicit owner decision.
- No unresolved critical security blocker.

## Initial GitHub Issue sequence

See the open Issues created with this baseline. Issues are deliberately research/validation oriented; they do not authorize runtime implementation.
