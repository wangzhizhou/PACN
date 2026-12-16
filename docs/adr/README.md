# Architecture Decision Records

ADRs record the rationale and history of significant decisions. They are not the primary interoperability contract: accepted Specifications and referenced schemas define required externally observable behavior. An ADR is **Proposed** until the project owner explicitly accepts it. An ADR cannot silently override a Specification.

Each ADR must identify its decision class: **Product/design** (affects PACN's logical behavior or externally observable contract) or **Implementation profile** (selects technology for one replaceable implementation/deployment). Mixed ADRs must separate the two. Technology selections do not become universal PACN requirements merely by being recorded in an ADR.

## Status meanings

- Proposed: recommendation awaiting validation/approval.
- Accepted: approved baseline.
- Superseded: replaced by a later ADR.
- Rejected: considered and not selected.

## Index

| ADR | Decision | Class | Status |
|---|---|---|
| [0001](0001-scope-and-principles.md) | Product scope and design principles | Product/design | Proposed |
| [0002](0002-network-and-node-connectivity.md) | Private network and node connectivity | Implementation profile (network choice) | Proposed |
| [0003](0003-control-plane-and-storage.md) | Control plane and metadata storage | Implementation profile (stack choice) | Proposed |
| [0004](0004-worker-and-task-execution.md) | Worker and task execution model | Mixed: execution boundary + Worker technology | Proposed |
| [0005](0005-scheduling-and-reliability.md) | Scheduling and reliability semantics | Product/design | Proposed |
| [0006](0006-agent-integration-boundary.md) | Agent integration boundary | Mixed: integration contract + API/adapter choice | Proposed |

All ADRs remain Proposed after Design Foundation acceptance. Their status must be decided individually; this foundation does not automatically accept any ADR.
