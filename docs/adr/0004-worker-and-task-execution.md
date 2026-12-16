# ADR 0004: Worker and Task Execution Model

- Status: Proposed
- Decision class: Mixed (execution security boundary; Worker technology choice)
- Date: 2026-12-16

> This ADR remains Proposed. Its decision class distinguishes product-level design from replaceable implementation choices; it does not override accepted Specifications or make implementation technologies mandatory for PACN.

## Context

PACN must run OS-specific tasks on the correct host while preventing Agent clients from obtaining unrestricted remote command execution.

## Decision

Use a lightweight Python Worker as a host-local service/process. Worker responsibilities:
- Register node and report capabilities/heartbeats.
- Poll/claim tasks permitted by its policy.
- Validate requirements locally before execution.
- Dispatch only to installed, allowlisted executors.
- Enforce time, memory/concurrency where supported, output and workspace limits.
- Report status, logs and results.

Prefer native execution for OS-specific tasks (e.g. Xcode). Container/sandbox isolation is a per-task capability and is not assumed to be uniformly available across Windows, macOS and Linux.

No generic arbitrary-shell executor is enabled by default. Any future shell executor requires a separate security decision and explicit allowlist/permission model.

## Consequences

Positive:
- Cross-platform behavior is explicit.
- Worker can be installed incrementally.
- Agent clients cannot choose arbitrary host commands.

Trade-offs:
- Executor catalog must be maintained.
- Native isolation differs by OS.
- Worker must handle sleep, disconnect and local process reconciliation.

## Validation required

- Prototype executor contract on Windows, macOS and Linux without building a full product.
- Verify process termination, output capture, workspace cleanup and restart behavior.
- Threat-model malicious repositories and Agent-generated parameters.
