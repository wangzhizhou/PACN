# PACN Specifications

This directory contains the normative protocol contracts for independent PACN implementations.

**Current status:** Node, Capability, Task, and the shared Common Error Model are Draft and are not yet accepted. They are review baselines, not authorization to implement runtime services.

## Core specifications

| Specification | Version | Status | Responsibility |
|---|---:|---|---|
| [Node](node-specification.md) | 0.1.12 | Draft | Domain-scoped identity, enrollment, roles, lifecycle, operational status and participation boundary |
| [Capability](capability-specification.md) | 0.1.7 | Draft | Namespaced capability vocabulary, typed values, provenance, freshness, state and matching semantics |
| [Task](task-specification.md) | 0.1.9 | Draft | Task submission, requirements, attempts, claims/leases, lifecycle, retry, cancellation, errors and results |
| [Common Error Model](common-error-model.md) | 0.1.0 | Draft | Shared error categories, validation phases, and primary/secondary cause semantics |

## Conformance specifications

| Specification | Version | Status | Responsibility |
|---|---:|---|---|
| [Conformance Harness](../conformance/conformance-harness-specification.md) | 0.1.0 | Draft | Fixture packaging, test adapter, runner behavior, coverage and reporting |
| [Requirement Coverage Matrix](../conformance/requirement-coverage-matrix.md) | 0.1.10 | Draft | Requirement-to-scenario/vector coverage and implementation test gaps |

## Dependency and authority

```text
Design Foundation v1.0 (Accepted)
             |
             v
      Node Specification
             |
             v
   Capability Specification
             |
             v
      Task Specification
             |
             v
 System Specifications (Security, Scheduling, Execution,
 Communication, Artifact, Observability)
             |
             v
 Conformance and Interoperability Specifications
```

The dependency order expresses semantic prerequisites; cross-cutting security review applies to all three specifications. The specifications are mutually consistent contracts, not three independent silos.

## Contract boundaries

- **Node** is authoritative for domain-scoped Node identity, assigned roles, administrative lifecycle and scoped operational observations.
- **Capability** is authoritative for capability identifiers, value semantics, provenance, freshness and matching outcomes. Capability claims never grant authority.
- **Task** is authoritative for logical task identity, submission semantics, attempts, claims, state transitions, retry safety, cancellation, errors and results.
- **Security** will define principal taxonomy, authentication, credential lifecycle and authorization decisions. These core specifications reference those decisions without inventing a competing security model.
- **Scheduling** will define candidate selection and ranking. Capability match and Node eligibility are inputs, not scheduling algorithms.
- **Execution** will define executor catalogues, isolation and enforcement mechanisms. Task contracts declare requirements and observable outcomes.
- **Communication** will bind these semantics to message exchange, version negotiation and replay protection without changing their meaning.
- **Artifact** will define artifact storage, transfer, access, integrity and retention.

## Implementation independence

No specification requires a programming language, database, serialization format, transport, API framework, operating system, container runtime, or deployment topology. Any future machine-readable schema or protocol binding is subordinate to the normative semantics here.

Independent implementations must demonstrate conformance through externally observable behavior and interoperability tests. Passing private unit tests of one reference implementation is insufficient.

## Initial semantic vectors

[Core semantic conformance vectors v1.4.0](../conformance/core-semantic-test-vectors.md) provide 187 human-readable language-neutral cases across the current Node, Capability, Task, and Common Error Model drafts, including Claim/Lease expiry and renewal races. They are review vectors, not machine-executable fixtures or proof of implementation conformance. They are Draft fixtures, not yet the complete accepted conformance suite.

## Active adversarial design review

[Claim, Worker Recovery, and External Resource Fencing Review](../reviews/claim-recovery-and-external-fencing-review.md) records the current cross-domain authority, partition recovery, and downstream resource-fencing gaps. These are follow-up system-contract topics; they do not silently extend the current Task lease contract.

## Review status and acceptance

- Draft requirements are proposals until the project owner explicitly accepts the relevant specification.
- Acceptance of individual design decisions does not accept an entire specification.
- A specification may not be treated as stable implementation authority while unresolved ambiguity blocks independent implementations.
- Requirement IDs and conformance scenario IDs are stable review references; revisions must preserve traceability.
- Runtime implementation, device/network changes and technical spikes require separate authorization.
