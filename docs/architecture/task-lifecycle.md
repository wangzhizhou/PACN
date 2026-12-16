# PACN Task Lifecycle and Protocol (Informative legacy proposal)

- Status: **Informative — superseded as a contract by PACN Task Specification v0.1.x**
- Scope: historical design source only; do not implement this document as a protocol contract

> The normative Task contract is [docs/specifications/task-specification.md](../specifications/task-specification.md). Capability semantics are defined in [capability-specification.md](../specifications/capability-specification.md). This file is retained for design history; where it differs, the Specifications take precedence.

## 1. Design goals

- Stable across Agent orchestrators and Worker operating systems.
- Explicit requirements, permissions, resource limits and retry semantics.
- Observable state transitions.
- No arbitrary command execution by default.
- Versioned and forward-compatible.

## 2. Task envelope

Illustrative shape (field names and schema require validation before implementation):

```json
{
  "protocol_version": "1",
  "task_id": "server-generated-id",
  "idempotency_key": "client-generated-key",
  "submitted_by": "agent-or-client-id",
  "task_type": "build",
  "executor": "xcodebuild",
  "priority": 50,
  "requirements": {
    "os": ["macos"],
    "architecture": ["arm64"],
    "capabilities": ["xcode"],
    "tool_constraints": {"xcode": ">=16"},
    "memory_available_gb_min": 4,
    "disk_free_gb_min": 10,
    "gpu": null
  },
  "resources": {
    "cpu_slots": 2,
    "memory_limit_mb": 4096,
    "wall_time_seconds": 1800,
    "output_limit_mb": 100
  },
  "execution": {
    "workspace": {"kind": "git", "repository": "https://example.invalid/repo.git", "ref": "main"},
    "entrypoint": "build-ios",
    "parameters": {}
  },
  "retry": {"max_attempts": 1, "policy": "never_on_uncertain"},
  "artifacts": {"inputs": [], "outputs": []},
  "created_at": "server timestamp"
}
```

This is a conceptual example, not a final API schema. Never copy the example repository URL into production configuration.

## 3. Task types and executors

A task type identifies a policy-approved operation. An executor is a Worker-local implementation registered by name and version.

Examples:
- `build` + `xcodebuild`
- `test` + `pytest`
- `script` + `approved-script-id`
- `compute` + `approved-workload-id`

The client cannot upload an arbitrary executable and gain permission to run it. The Worker validates executor allowlists, parameters and resource bounds.

## 4. Lifecycle

Proposed states:

```text
SUBMITTED → QUEUED → CLAIMED → PREPARING → RUNNING
                                      |        |
                                      |        +→ SUCCEEDED
                                      |        +→ FAILED
                                      |        +→ CANCEL_REQUESTED → CANCELLED
                                      |        +→ TIMED_OUT
                                      |
                                      +→ REJECTED

Worker loss / lease expiry during execution → UNKNOWN
UNKNOWN → RECONCILED_SUCCEEDED | RECONCILED_FAILED | MANUAL_REVIEW
```

Terminal states: SUCCEEDED, FAILED, CANCELLED, TIMED_OUT, REJECTED, RECONCILED_SUCCEEDED, RECONCILED_FAILED. UNKNOWN is a reconciliation state, not an automatic retry signal.

## 5. Claim and lease

Proposed model:
1. Worker authenticates and polls for work it is eligible to execute.
2. Scheduler creates an atomic claim with Worker ID and lease expiry.
3. Worker acknowledges claim and begins preparation.
4. Worker renews lease/heartbeat while running.
5. On completion, Worker reports result and final status.
6. If lease expires, Scheduler marks the execution outcome UNKNOWN unless it can prove the task never started.
7. Retry depends on task policy and idempotency; side-effecting work must not be blindly repeated.

Lease duration, heartbeat interval and grace period are open parameters to be measured in the prototype.

## 6. Delivery semantics

V1 does not promise exactly-once execution.

- Queue delivery is at-least-once in the presence of failures.
- The task ID and idempotency key prevent duplicate submissions from creating independent logical tasks.
- A Worker must persist or report claim state sufficiently to support reconciliation.
- Non-idempotent tasks default to no automatic retry after uncertain execution.
- A task executor must document whether it is idempotent and what side effects it can perform.

## 7. Worker capability record

Minimum conceptual fields:
- node_id, worker_version, protocol_versions.
- os_family, os_version, architecture.
- cpu_model (optional), logical_cpu_count.
- memory_total_bytes, memory_available_bytes.
- filesystems: approved work root capacity/free bytes.
- `capabilities`: extensible namespaced capability identifiers with structured values, source, version, observed_at and confidence where applicable.
- `gpu_devices`: vendor, model, memory_total/free, driver/runtime (when discoverable).
- `accelerators`: optional non-GPU accelerators and platform-specific compute devices.
- `media`: supported hardware decode/encode formats, profiles, resolutions and concurrency (when discoverable).
- `storage_endpoints`: explicitly granted artifact read/write capabilities, protocol and limits; storage does not imply task-execution permission.
- `network`: reachable control-plane/peer paths and observed properties; avoid publishing sensitive topology to clients.
- `power_thermal`: power mode, thermal state and throttling indicators where supported.
- `availability`: online/intermittent/scheduled/disabled policy plus last observed time; do not infer always-on from registration.
- tools: name, version, capabilities.
- supported_task_types and executor IDs.
- concurrency_limit, active_tasks.
- observed_at and heartbeat_at.

Capability records must distinguish:
- **static facts** (OS, architecture, installed toolchain).
- **dynamic observations** (available RAM, disk, load, GPU free memory).
- **policy** (allowed task types, concurrency and permissions).

Dynamic observations are stale quickly and must be rechecked by the Worker before launch.

## 8. Result envelope

A result should include:
- task_id, worker_id, attempt.
- terminal or reconciliation state.
- started_at, finished_at, duration.
- exit_code or structured failure_code.
- bounded log references or log chunks.
- artifact references with size and checksum.
- summary safe for Agent consumption.
- retryability and uncertainty reason.

Secrets and full environment dumps must never be included.

## 9. Cancellation

Cancellation is a request, not a guarantee of immediate termination:
- Scheduler marks CANCEL_REQUESTED.
- Worker receives cancellation on next poll/heartbeat or through an authenticated control channel.
- Executor attempts graceful stop.
- Worker may terminate the task process after a configured grace period.
- Final state and whether side effects may have occurred must be reported.

## 10. Open questions for validation

- JSON over HTTPS polling versus a persistent channel.
- Whether task logs are streamed or uploaded in chunks.
- How to transfer source and artifacts across LAN, Tailscale and cloud.
- How to handle credentials for GitHub checkout and deployment.
- Whether Worker local durable state is required for V1.
- Lease and heartbeat timings under laptop sleep/wake.
- How to represent GPU requirements portably.
- Whether Agent runtimes should be task executors in V1 or a later phase.

These questions are tracked in GitHub Issues. Do not freeze this contract until the validation issues are complete.


Capability identifiers must be portable and extensible; do not make hardware model names the scheduler contract. Unknown, unsupported, unavailable and not-authorized are distinct states. Inventory-sourced static facts must be marked as such and reconciled with Worker observations. External inventory providers are optional, read-only inputs and never a prerequisite for protocol operation.