# PACN Design Foundation v1.0

- Status: **Accepted — project-owner decisions recorded**
- Version: 1.0.0
- Date: 2026-12-16
- Scope: Product principles, design governance, architecture/specification boundaries, and design-first delivery process.
- Acceptance records the product/design direction and governance baseline. It does **not** accept existing ADRs, freeze protocol details, authorize technical spikes, or authorize runtime implementation.

## 1. Purpose

PACN is an implementation-independent design for a private, extensible, heterogeneous compute network. It defines how independently operated compute nodes expose capabilities and execute authorized tasks for external clients, including AI Agent systems.

The name "Personal AI Compute Network" describes the initial deployment context and motivating use cases. It does not bind the design to one maintainer, household, device inventory, vendor, operating system, programming language, framework, database, network overlay, or Agent orchestrator.

PACN is not intended to be a general-purpose replacement for every cluster manager, distributed operating system, or public compute marketplace. Its scope and non-goals must remain explicit and testable.

The primary product output is a coherent set of design principles, architecture descriptions, protocol specifications, security requirements, and conformance criteria. A runnable implementation is a means of validating those design assets, not the definition of PACN itself.

## 2. Foundational principles

1. **Design before implementation.** Define the problem, constraints, behavior, failure cases, and acceptance criteria before selecting implementation details.
2. **Implementation independence.** A conforming implementation may choose its own language, framework, runtime, database, transport, packaging, and deployment model, provided it satisfies the normative specifications.
3. **Interoperability by contract.** Independent control-plane, Worker, client, and adapter implementations must be able to interoperate through explicitly versioned contracts.
4. **Capability-oriented heterogeneity.** Scheduling decisions are based on declared and observed capabilities, resource state, policy, and task requirements—not device model names or a fixed hardware catalogue.
5. **Independent nodes.** PACN schedules bounded tasks to eligible nodes; it does not imply transparent CPU/RAM pooling or migration of live Agent processes.
6. **Explicit authority and trust.** Discovery does not grant permission. Inventory presence, network reachability, or capability advertisement alone must never authorize execution.
7. **Observable and recoverable behavior.** Lifecycle transitions, uncertainty, cancellation, retries, and side effects must be defined rather than left to implementation assumptions.
8. **Secure defaults.** Least privilege, explicit executor authorization, bounded resource use, credential protection, and auditable actions are foundational requirements.
9. **Optional integrations.** External inventory sources, Agent adapters, storage services, and network providers are optional unless a specification explicitly defines a required protocol dependency.
10. **Evidence-led evolution.** Implementations and experiments may reveal design gaps; changes to normative design are made deliberately through review, not silently to accommodate existing code.

## 3. Product boundary

### In scope

- Node identity, onboarding, lifecycle, roles, and availability.
- Capability description, discovery, freshness, and provenance.
- Task submission, validation, scheduling, execution, cancellation, and result reporting.
- Authentication, authorization, trust boundaries, isolation, and auditability.
- Communication contracts and version negotiation.
- Artifact and log references, transfer expectations, and retention boundaries.
- Interoperability and conformance requirements for independent implementations.
- Optional integration boundaries for Agent systems and external inventory providers.

### Explicit non-goals unless separately approved

- Transparent aggregation of memory or CPU across independent hosts.
- Live migration of arbitrary Agent processes.
- Unrestricted remote shell or arbitrary command execution.
- A public multi-tenant compute marketplace.
- A universal replacement for Kubernetes, batch schedulers, or distributed storage.
- A requirement to use a particular Agent framework, vendor, operating system, or hardware family.

## 4. Design artifact taxonomy

PACN documentation must identify which kind of statement it contains.

| Artifact | Purpose | Normative authority |
|---|---|---|
| Principles | Why PACN exists and the constraints it preserves | Governing design intent |
| Architecture | Logical components, responsibilities, boundaries, and interactions | Normative where explicitly stated |
| Specifications | Required externally observable behavior, data semantics, protocol rules, and error handling | Primary normative contract |
| Schemas / IDLs | Machine-readable representation of specified structures and interfaces | Normative when referenced by a specification |
| Conformance requirements/tests | Objective criteria for determining whether an implementation conforms | Normative verification contract |
| ADRs | Rationale and history for significant decisions | Records a decision; does not silently override a specification |
| Reference implementation | One concrete implementation used to validate the design | Informative; never the sole source of protocol truth |
| Deployment profile / operational guide | A particular deployment's technology and operational choices | Informative and deployment-specific |

A document must state whether it is **Normative**, **Informative**, or **Mixed**. Mixed documents must clearly mark normative requirements separately from examples and implementation notes.

## 5. Normative language and specification rules

Specifications should use the terms **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** in their conventional standards sense. A specification must define any special interpretation.

Every normative requirement should be:
- uniquely identifiable (for example, `NODE-REQ-001`);
- externally observable or objectively testable;
- scoped to the relevant role, message, state, or operation;
- accompanied by error, boundary, and compatibility behavior where applicable.

Examples, pseudocode, JSON snippets, and one implementation's internal types are not normative unless explicitly declared as such.

A serialization format or transport may be selected as a binding for a protocol, but the abstract semantics must remain clear enough to permit another binding or implementation where the specification allows it. Machine-readable schemas must not accidentally make a specific programming language's type system the contract.

## 6. Architecture and implementation boundary

The architecture describes logical responsibilities and required interactions. It must not prescribe a specific technology unless that technology is itself an explicit product requirement justified by an ADR and reflected in the relevant specification.

Technology selections belong to a **Reference Implementation Profile** or a deployment profile. Examples include programming languages, web frameworks, databases, message brokers, VPN products, container runtimes, and packaging systems.

A reference implementation:
- MUST implement the applicable normative specifications;
- MUST NOT redefine a protocol based solely on its internal data structures;
- SHOULD provide conformance tests and traceability from requirements to tests;
- MAY use platform-specific adapters and optimizations when externally observable behavior remains conformant;
- MUST document deviations and unsupported requirements.

A different implementation must be able to replace the reference implementation without requiring changes to PACN's product principles or logical contracts.

## 7. Design governance and source of truth

When artifacts conflict, apply this order:

1. Explicit project-owner decision recorded in the relevant review or ADR.
2. Current accepted normative specifications and their referenced schemas.
3. Accepted architecture and principles.
4. Accepted ADRs, within the scope of the decision they record.
5. Informative reference implementation and deployment documentation.
6. Open issues, drafts, examples, and agent assumptions.

An ADR cannot silently weaken or redefine a normative specification. If a decision changes externally observable behavior, the affected specification and conformance tests must be revised in the same change set or through a clearly linked sequence.

### Document lifecycle

- **Draft:** under active design; not a stable contract.
- **Proposed:** complete enough for formal review; not yet approved.
- **Accepted:** approved by the project owner as the current baseline.
- **Deprecated:** retained for migration/reference but should not be used for new work.
- **Superseded:** replaced by a newer accepted artifact.
- **Rejected:** reviewed and not adopted.

Versioning guidance:
- Major: incompatible normative behavior or contract changes.
- Minor: backward-compatible normative additions.
- Patch: clarifications or corrections that do not change required behavior.

Every accepted specification must identify its version, status, scope, dependencies, compatibility policy, and change history.

## 8. Design change workflow

All changes to core behavior follow this sequence:

1. Problem statement and use cases.
2. Goals, non-goals, assumptions, and constraints.
3. Logical design and alternatives.
4. Data semantics, state transitions, trust boundaries, and failure behavior.
5. Compatibility and security analysis.
6. Normative requirements and machine-readable schemas where appropriate.
7. Conformance scenarios and acceptance criteria.
8. Independent design review.
9. Owner decision and status update.
10. Reference implementation and evidence-based validation.
11. Specification revision if validation reveals a design defect.

Implementation difficulty alone is not sufficient reason to weaken a requirement. A design may be revised when evidence shows it is incorrect, unsafe, ambiguous, impractical, or unnecessarily restrictive. The reason and compatibility impact must be recorded.

## 9. Conformance and interoperability

PACN conformance is defined by observable behavior, not by source-code similarity or technology choices.

The conformance model should distinguish:
- **Specification conformance:** an implementation satisfies the required behavior of a named specification version.
- **Role conformance:** a component (for example, Control Plane, Worker, Client, or Adapter) satisfies the requirements for that role.
- **Profile conformance:** an implementation satisfies an explicitly defined optional profile or capability set.
- **Interoperability validation:** two independently implemented components successfully exchange and process contract-defined interactions.

Tests should cover normal flows, invalid inputs, authorization failures, version negotiation, partial capability information, stale observations, resource constraints, disconnections, duplicate delivery, cancellation, uncertain outcomes, and recovery.

Passing a reference implementation's private unit tests is not, by itself, proof of PACN conformance.

## 10. Core specification dependency order

The first normative specifications should be designed in this order:

1. **Node Specification:** identity, registration, lifecycle, roles, status, and node-side policy boundaries.
2. **Capability Specification:** capability identifiers, values, resource observations, provenance, freshness, and status semantics.
3. **Task Specification:** task envelope, requirements, inputs/outputs, execution intent, lifecycle, errors, and result semantics.

These form the foundational vocabulary. Later specifications may define scheduling, execution, communication, artifacts, security, Agent integration, and conformance in greater depth. Security and trust requirements must be considered throughout—not postponed until implementation.

The order is a dependency guide, not a requirement to force every concern into one document. Cross-cutting requirements should be linked and traceable.

## 11. Reference implementation policy

PACN may maintain one or more reference implementations. The initial implementation profile may prioritize low-cost self-hosting and representative heterogeneous environments, but these choices are implementation decisions, not universal PACN requirements.

Reference implementation work is authorized only after:
- the relevant specifications have reached an owner-approved state;
- minimum conformance scenarios exist;
- security and operational risks are reviewed;
- a bounded implementation issue explicitly authorizes the work.

A technical spike is an experiment with declared scope and cleanup—not a shortcut around design approval.

## 12. Current repository audit

The following audit describes the repository state observed on 2026-12-16. The owner-approved decisions below now govern repository alignment; existing ADRs remain Proposed unless separately accepted.

| Area | Existing strength | Gap against Design-first principles | Required treatment |
|---|---|---|---|
| README | Clear goals, non-goals, generic inventory boundary, implementation not authorized | The "Current implementation baseline" table places Python/FastAPI, SQLite, Python Worker, psutil, Tailscale and rule scheduler beside product goals; readers may mistake these for PACN requirements | Reclassify as a clearly labelled provisional reference-implementation profile, or move it out of the product overview |
| Architecture overview | Good logical components, security/reliability concepts, generic node roles and inventory separation | Logical architecture and V1 technology assumptions are mixed; component boundaries are not yet tied to normative requirements or conformance criteria | Separate logical architecture from implementation profile; add requirement traceability |
| Task lifecycle | Captures useful lifecycle, lease, retry, UNKNOWN and capability concepts | Explicitly a draft proposal; example envelope contains implementation-shaped fields and is not a normative schema; error taxonomy and compatibility rules remain open | Keep informative until Node/Capability/Task specifications are designed and reviewed |
| ADRs 0001–0006 | All correctly remain Proposed; record scope, network, storage, Worker, scheduler and Agent decisions | Several ADRs mix product-level design decisions with specific technology choices (Python, FastAPI, SQLite, Tailscale); no rule explains when an ADR can bind the product versus only a reference profile | Classify each decision as product/design-level or implementation-profile-level; preserve Proposed status pending review |
| ADR index | Status meanings and index are clear | Does not distinguish normative design decisions from reference implementation decisions or define spec precedence | Extend governance after this baseline is reviewed |
| Roadmap | Has explicit gates and prohibits premature runtime implementation | Phase 0 is repository baseline review rather than Design Foundation; Phase 1 is deployment/network validation before core specifications; it includes a Pi 4 suitability decision in the generic roadmap; protocol design comes later | Reorder around design foundation → core specs → system specs/security → conformance → reference-profile validation → authorized implementation |
| AGENTS.md | Strong scope, evidence, privacy, safety, issue workflow and no-runtime-code rules | Authority order does not mention normative specifications or conformance; "architecture docs" can be read as equal authority to illustrative examples; no mandatory traceability/review process for specification changes | Update after approval to encode the new governance hierarchy and design review workflow |
| GitHub Issues | Clear permission boundaries and acceptance criteria; #2 generic node model, #4 threat model, #5 protocol, #8 technical spike | Current sequence reflects the old validation-first implementation path; deployment-specific Tailscale/SQLite validation may appear to be prerequisites for generic design | Reclassify/reorder issues; preserve deployment research as reference-profile validation, not core design authority |

### Specific observations

- The current repository has no formal Design Foundation or design-governance document.
- The README and ADRs already contain useful portability principles; the audit does not recommend discarding them.
- The six ADRs are all Proposed and must remain so until explicitly reviewed.
- The current task-lifecycle document is useful source material, but it must not be treated as a frozen Task Protocol.
- The roadmap's "Decision whether Pi 4 is suitable as the control-plane host" is deployment-specific and does not belong as a generic product exit criterion.
- Tailscale, Python/FastAPI, SQLite, psutil, and a rule-based scheduler may remain candidates for a reference implementation. None should become a universal requirement merely because the first implementation uses it.
- Existing Issues #2, #3, and #6 contain deployment-specific validation; Issue #4 contains cross-cutting security design; Issue #5 contains protocol design; Issue #7 contains Agent adapter research; Issue #8 concerns a technical spike. Their order and dependencies should be updated only after this foundation is accepted.

## 13. Phase 0 exit criteria

Phase 0 is complete only when the project owner explicitly accepts this Design Foundation and the repository reflects the approved governance model.

Owner review decisions recorded on 2026-12-16:
- [x] PACN is a general-purpose private heterogeneous compute network, not merely an extension of one person's AI workflow.
- [x] Independent implementations may choose different languages, databases, communication protocols and deployment architectures.
- [x] Specifications are the primary mandatory contracts that conforming implementations must follow.
- [x] Independent implementations must be validated through Conformance Tests; reference-implementation private tests alone are insufficient.
- [x] Core specification order is Node → Capability → Task, followed by system specifications for scheduling, execution, communication, security and related concerns.
- [x] Runtime implementation remains unauthorized pending a separate explicit decision.

The owner has accepted the five core product/design decisions above. Repository alignment is now being applied. Existing ADRs remain Proposed, and the acceptance of this foundation does not freeze wire schemas or approve any technology choice. After repository alignment, proceed with the design of Node, Capability and Task specifications; do not start runtime implementation.

## 14. Out of scope for this baseline

This document does not:
- define the final Node, Capability, or Task wire schemas;
- select a required transport, serialization, database, programming language, or deployment platform;
- accept ADRs 0001–0006;
- authorize device/network changes, service installation, technical spikes, or runtime implementation;
- publish private deployment inventory or topology.
