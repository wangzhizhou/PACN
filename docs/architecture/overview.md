# PACN Architecture Overview

- Status: Accepted logical architecture baseline; detailed protocol contracts remain to be specified
- Document class: Mixed (logical architecture is governing; technology examples are informative)
- Version: 1.0
- Last reviewed: 2026-12-16

> PACN is a general-purpose private heterogeneous compute network. This document describes logical responsibilities and boundaries, not a required implementation stack. The accepted Design Foundation and future versioned Specifications are the interoperability authority. Tailscale, Python/FastAPI, SQLite, psutil, polling and other concrete choices mentioned below are provisional reference-profile candidates only.

## 1. Problem statement

Personal AI workflows increasingly need more than one machine: macOS-only build tools, Windows-specific tests, Linux services, CPU/GPU workloads and always-on control services. Existing Agent orchestrators manage reasoning and workflows, but they should not need to know host addresses, operating systems, resource state or execution details.

PACN provides a stable compute interface over a set of independently operating heterogeneous nodes.

## 2. Product goals

1. **Heterogeneous connectivity:** connect Windows, macOS, Linux/ARM and optional cloud nodes.
2. **Capability-aware placement:** select a node based on OS, architecture, installed tools, resource constraints and availability.
3. **Remote task lifecycle:** submit, queue, claim, heartbeat, stream status/logs, cancel and collect results.
4. **Extensibility:** onboard a new Worker using a documented registration and execution contract.
5. **Agent neutrality:** expose a stable API; keep Orca, Herdr, Pi Agent, Codex and future orchestrators behind adapters.
6. **Low operating cost:** reuse existing hardware and avoid a heavyweight cluster platform in V1.
7. **Safe execution:** explicit task permissions, isolation boundaries, quotas and auditable outcomes.

## 3. Non-goals

- Transparent aggregation of RAM/CPU into one host.
- Live migration of Agent processes or arbitrary process checkpointing.
- Guaranteed execution of hundreds of compute-heavy Agents on current hardware.
- General-purpose orchestration of every system service.
- Distributed storage or distributed filesystem in V1.
- Cross-device GPU memory pooling or model parallel inference in V1.
- Replacing Orca/Herdr or implementing an LLM Agent runtime.
- Public multi-tenant compute marketplace.

## 4. Conceptual architecture

```text
 Agent systems (Orca / Herdr / Pi Agent / future clients)
                         |
                 Agent adapters (optional)
                         |
                 Compute Gateway API
                         |
       +-----------------+------------------+
       |                 |                  |
   Scheduler         Registry          Task Store
       |                 |                  |
       +-----------------+------------------+
                         |
                Private overlay network
                         |
       +-----------------+------------------+
       |                 |                  |
 Worker A            Worker B           Worker C
 capabilities       capabilities       capabilities
       |                 |                  |
       +-----------------+------------------+
                         |
              Results / logs / artifacts
                         |
                Optional NAS storage
```

The control plane is logically centralized in V1. Workers are independent and communicate with it over an authenticated private network. A control-plane outage may pause new task assignment, but should not corrupt completed results or silently duplicate side effects.

## 5. Logical components

### 5.1 Compute Gateway

Responsibilities:
- Authenticated API for task submission, inspection and cancellation.
- Stable API versioning and request validation.
- Agent/client identity and authorization.
- Task status and result retrieval.
- No direct shell execution and no scheduler-specific behavior exposed to clients.

### 5.2 Scheduler

Responsibilities:
- Filter eligible Workers by required capabilities and policy.
- Apply resource thresholds, concurrency limits, priority and affinity.
- Create a time-bounded claim/lease for a Worker.
- Requeue only when retry policy and execution semantics permit it.
- Explain placement or rejection decisions.

A reference scheduler may begin with deterministic rules. Scheduling behavior and policy semantics will be defined by a separate specification; no particular algorithm is mandated by this overview.

### 5.3 Resource Registry

A Worker reports:
- Stable node ID and display name.
- OS, OS version, architecture.
- CPU logical count and observed load.
- Memory total/available.
- Filesystem capacity and free space for approved work roots.
- GPU vendor/model/VRAM when discoverable.
- Installed tool capabilities (e.g. Xcode version, compiler, SDK).
- Worker version, supported task types and configured concurrency.
- Last heartbeat and current active task count.

Resource reports are hints with timestamps, not guarantees. The Worker must re-check hard requirements immediately before execution.

### 5.4 Task Store / Queue

Stores task specification, state transitions, claim owner, lease expiry, retry count, timestamps, result metadata and audit events.

For one candidate reference profile, SQLite may be evaluated for a single control-plane instance. This is not a product requirement; any metadata store is acceptable if the implementation satisfies the relevant durability, consistency and recovery specifications. Do not infer a protocol dependency on SQLite.

### 5.5 Worker Runtime

A Worker is a host-local service or process that:
- Registers and sends heartbeats.
- Advertises capabilities.
- Pulls/claims eligible tasks.
- Validates task policy and requirements locally.
- Creates a bounded execution workspace.
- Executes an approved task type.
- Reports state, logs and result metadata.
- Cleans up temporary data according to retention policy.

Workers should initiate outbound connections. Do not expose an unauthenticated inbound command port.

### 5.6 Artifact handling

Task metadata and small status payloads may pass through the Gateway. Large source trees, build outputs and model files should not be embedded in SQLite rows or repeated in API payloads.

V1 must validate a simple artifact strategy before implementation:
- Git clone/worktree for repository-based tasks.
- Optional NAS SMB share for durable home-network artifacts.
- Explicit upload/download mechanism for cloud or remote nodes.
- Per-task workspace and retention rules.

NAS availability must not be a prerequisite for basic task execution.

## 6. Generic device and node model

PACN must not encode a single user's device list or assume a fixed home-lab topology. It must support onboarding devices from different vendors, architectures, operating systems, performance tiers and availability patterns. Device-specific examples belong in deployment-level inventory or research records, not in the portable core contract.

Classify discovered assets by capability and policy rather than by product category alone:

| Node role | Meaning | Typical suitability |
|---|---|---|
| Control-plane candidate | Runs Gateway, Registry, Scheduler and metadata store | Stable, trusted, low-maintenance host with durable local storage |
| General Worker | Runs approved native tasks | Desktop/laptop/server with supported runtime and sufficient resources |
| Specialized Worker | Exposes a bounded capability such as GPU compute, media encode/decode, cross-compilation or hardware access | Only tasks matching its declared capability and constraints |
| Utility node | Runs lightweight, bounded tasks or network-side helpers | Low-power SBCs and embedded Linux devices |
| Storage endpoint | Stores artifacts/backups but does not execute tasks | NAS or dedicated storage service |
| Client / non-Worker endpoint | Inventory-visible device with no approved PACN execution role | TVs, appliances, peripherals or unsupported systems |
| Excluded / unavailable | Unsafe, unsupported, offline or administratively disabled | Must not receive work |

A single physical device may expose more than one role, but roles and permissions remain explicit. An asset being present in inventory does not make it an eligible Worker. No node is assumed permanently online; availability is dynamic and policy-controlled.

### 6.1 Inventory provider boundary

A deployment may maintain its own device inventory outside PACN—for example, in a private repository or asset-management system. PACN may consume that source through an optional, read-only inventory adapter or import process. The provider is not a PACN dependency, and PACN must remain fully usable with manual onboarding or no external inventory source.

Separate three layers:
1. **Inventory facts:** user-maintained identity, hardware profile, ownership, intended role and operational notes.
2. **Observed capabilities:** Worker-reported OS/runtime/toolchain, current CPU/RAM/GPU/disk availability, health and heartbeat, each with a timestamp and provenance.
3. **Execution policy:** whether a node is trusted, enabled, reachable, permitted to execute particular task classes and subject to what quotas.

Inventory data is advisory. Live observations may override stale specifications for scheduling; policy always gates execution. Do not silently copy private inventory data into PACN's public repository or expose private topology in telemetry.

### 6.2 Capability discovery and portability

The protocol must represent capabilities in extensible, namespaced terms rather than hard-coded device models. Examples include `cpu.arch.arm64`, `gpu.vendor.nvidia`, `gpu.vram_bytes`, `media.decode.hevc`, `media.encode.h264`, `toolchain.xcode`, `storage.artifact.readwrite` and `network.overlay.reachable`. Capability values need source, version, observed time and confidence where appropriate. Unknown is distinct from unsupported.

Worker implementations may differ by platform. A device that cannot run the standard Worker may still be represented as a storage endpoint, gateway-routed endpoint or specialized adapter, subject to a reviewed security boundary.

## 7. Network model

- A private authenticated network path is required by the security and communication design. Tailscale is one proposed reference-profile option, not a PACN requirement.
- Validate actual client support on every target OS/device before standardizing.
- LAN access may be used for local NAS traffic; overlay traffic should not be forced through a remote relay unnecessarily.
- Use device identity and least-privilege access policies; do not rely on network membership alone as authorization.
- No Gateway or Worker service is exposed directly to the public Internet.
- If a device cannot run Tailscale, evaluate a narrowly scoped subnet-router or gateway path; do not silently widen LAN access.

## 8. Task classes

V1 candidate task types:
- `script`: predefined, reviewed script entry point.
- `build`: build a known project/toolchain.
- `test`: run a known test suite.
- `agent_run`: launch an approved Agent runtime in a bounded workspace (deferred until security and lifecycle model are validated).
- `compute`: bounded CPU/GPU workload with explicit resource request.

The task type selects a registered executor. It does not grant arbitrary shell access.

## 9. Scheduling model

First filter by hard constraints:
- OS / architecture.
- Required capabilities and tool versions.
- Available memory/disk thresholds.
- Worker online state and policy authorization.
- Per-node and per-identity concurrency limits.

Then rank eligible nodes using transparent factors:
- Current load and available resources.
- Queue depth / estimated wait.
- Data locality and workspace cache.
- Power/thermal/availability policy.
- User-defined preference and task affinity.

A deterministic score is sufficient for V1. Hard requirements must never be traded away by a score.

## 10. Reliability model

- Worker heartbeat establishes liveness, not proof that a task process is alive.
- Claims use leases with renewal.
- Task states and transitions are persisted.
- Retry policy is explicit per task type.
- At-least-once delivery may occur; exactly-once execution is not promised.
- Side-effecting tasks require idempotency keys or an explicit no-retry policy.
- When a Worker disappears during execution, mark the outcome as uncertain until reconciliation; do not blindly rerun side effects.
- Cancellation is cooperative first, followed by bounded process termination where supported.

## 11. Security model

- Separate node identity, Agent/client identity and task authorization.
- Use authenticated transport and short-lived or rotatable credentials.
- Do not accept arbitrary shell strings as the default task API.
- Use allowlisted executors and parameterized inputs.
- Run tasks under a least-privilege OS account and isolated workspace.
- Containers/sandboxes are preferred for untrusted code where the host supports them; native macOS tasks need a separate reviewed isolation strategy.
- Redact secrets from logs; never pass long-lived credentials in task payloads.
- Define resource quotas, timeout, output limits and cleanup policy.
- Treat task source code, repositories, artifacts and Agent-generated inputs as untrusted.

## 12. Observability

Every task should expose:
- task ID, submitter, type, priority and timestamps.
- selected Worker and placement rationale.
- state transitions and lease renewals.
- bounded stdout/stderr or structured logs.
- exit status, result summary and artifact references.
- retry/cancel/uncertain outcome information.

Every Worker should expose:
- last heartbeat, version and health.
- capabilities and resource snapshot timestamp.
- active task count and failures.
- host-side service status.

## 13. Deployment shape

A deployment may begin with one control-plane instance and multiple independent Workers. This is a deployment profile, not a universal topology requirement. The control-plane host and topology are selected per deployment and must not change the public contracts.

## 14. Design and implementation boundary

The logical components and interactions above are architecture-level guidance. They do not freeze wire formats, APIs, state machines or technology choices. Node, Capability and Task Specifications are the next normative design deliverables. Scheduling, execution, communication, security and artifact specifications follow. Independent implementations must validate against published conformance requirements.

## 15. Decision gates before implementation

Do not begin runtime implementation until these are answered:
1. Actual node inventory and availability/sleep constraints.
2. Private network connectivity and access policy.
3. Threat model and permitted task execution model.
4. Task protocol and state/lease semantics.
5. Artifact transfer and workspace strategy.
6. Control-plane host and SQLite backup/recovery suitability.
7. Agent integration boundary and required authentication.

See GitHub Issues linked from the project roadmap.
