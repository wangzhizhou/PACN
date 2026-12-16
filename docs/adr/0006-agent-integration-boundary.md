# ADR 0006: Agent Integration Boundary

- Status: Proposed
- Decision class: Mixed (client boundary; API and adapter approach)
- Date: 2026-12-16

> This ADR remains Proposed. Its decision class distinguishes product-level design from replaceable implementation choices; it does not override accepted Specifications or make implementation technologies mandatory for PACN.

## Context

PACN should support Orca, Herdr, Pi Agent, Codex and future systems without importing their internal orchestration models into the compute core.

## Decision

Expose a versioned, authenticated Compute Gateway API. Agent-specific adapters translate orchestration requests into PACN task envelopes and map PACN results back to the caller.

The core does not depend on Orca, Herdr, Pi Agent, Codex or any LLM provider. Adapters remain optional and independently versioned.

Agent clients may submit only task types and executor capabilities authorized for their identity. They do not receive Worker credentials or direct host access.

## Consequences

Positive:
- Agent frameworks can be replaced independently.
- Multiple orchestrators can share the same compute pool.
- Authorization and audit remain centralized.

Trade-offs:
- Adapter maintenance is required when upstream APIs change.
- The Gateway contract must be stable and versioned.

## Validation required

- Identify the minimum common task abstraction across intended Agent workflows.
- Verify Orca/Herdr integration extension points without modifying their core repositories.
- Decide API authentication, client identity and permission mapping.
