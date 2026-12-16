# PACN MVP v1 — G1 Core Contract Review

- Review ID: PACN-MVP-G1-CORE-REVIEW
- Version: 0.1.0
- Review date: 2026-12-17
- Status: **Desk review complete; owner acceptance pending**
- Scope: Node v0.1.12, Capability v0.1.7, Task v0.1.9, Common Error Model v0.1.0
- Method: Cross-specification and independent-implementer document review; no code execution or interoperability run

## 1. Decision

**Conditional review pass to proceed with final owner review; not a specification acceptance.**

The reviewed core contracts provide a coherent semantic foundation for the MVP's single-administrative-domain workflow. This desk review found no new normative contradiction that requires changing Node, Capability, Task, or the Common Error Model before proceeding to owner review.

G1 is **not closed**: all four documents remain Draft, and the project owner must explicitly accept each contract. This review does not authorize runtime implementation.

## 2. Cross-contract boundary checks

| Concern | Contract authority | Review result |
|---|---|---|
| Node identity, enrollment, lifecycle, roles and participation eligibility | Node | Consistent with domain-scoped NodeRef and separate operational observations |
| Capability assertion, provenance, freshness, matching and indeterminate outcomes | Capability | Does not grant Node role, trust or execution authority |
| Task identity, attempts, claims/leases, cancellation, retry, reconciliation and result | Task | Defines portable task semantics; Claim Authority mechanism remains a Scheduling profile decision |
| Shared error categories and cause precedence | Common Error Model | Separates error classification from Task result outcomes |
| Principal taxonomy and authorization | Security (future MVP contract) | Correctly not inferred from Node IDs or Capability claims |
| Candidate selection and admission | Scheduling (future MVP contract) | Must consume Node eligibility and Capability outcomes without redefining them |
| Process identity, containment and recovery | Execution (future MVP contract) | Must not treat lease expiry or Node revocation as proof of process termination |
| Message envelope, serialization, integrity and replay | Communication (future MVP contract) | Deliberately outside the core semantic contracts |
| Artifact access, integrity and transfer | Artifact (future MVP contract) | Task references results without defining storage/transfer protocol |

## 3. Safety invariants confirmed

- Node identity is distinct from physical assets, processes, credentials and principals.
- Node role, capability evidence, network reachability and task submission do not independently grant execution authority.
- Capability freshness and matching are evaluated against an explicit decision instant; a prior match is not a resource reservation.
- Task claim validity uses the half-open interval `[start, expiry)`; expiry equality is expired, and renewal/revocation/supersession follows Claim Authority ordering.
- Cancellation request, lease expiry, Node revocation or disconnection does not prove an executor stopped or that side effects did not occur.
- Unknown outcomes remain explicit; retry is constrained by task-class concurrency, side-effect and reconciliation semantics.
- Internal Claim Generation is not represented as universal external-resource fencing.
- Cross-domain trust/delegation remains outside MVP.

## 4. Findings and required follow-up

### G1-F01 — Stale version references

Node metadata and the Threat Model input list still referred to Task v0.1.8 while the current Task contract is v0.1.9. These references are corrected in this review pass.

### G1-F02 — Conformance status wording was stale

The Conformance Harness draft still reported 104 vectors and 366 requirements. The current baseline is 188 human-readable vectors and 372 requirement references. The wording is updated to distinguish reference coverage from executable coverage.

### G1-F03 — System-contract dependencies are intentional, not core blockers

The following matters remain for G2 and must not be guessed by a reference implementation:

- Security: PrincipalRef, credential binding/lifecycle, authorization, revocation and reconciliation authority.
- Scheduling: Claim Authority implementation profile, deterministic selection and admission.
- Execution: process-instance identity, containment, termination evidence and stale-worker quarantine.
- Communication: message binding, protocol compatibility, duplicate/replay and error envelope.
- Artifact: access, integrity, bounded transfer and unavailable-store behavior.

These are not reasons to expand the core specifications. They are the defined responsibilities of the five required MVP system contracts.

### G1-F04 — No executable evidence yet

The 372/372 requirement-to-vector references and 188 semantic vectors are documentation traceability only. No fixture runner, test adapter, runtime, or two-implementation interoperability evidence exists.

## 5. G1 exit checklist

- [x] Current core contract versions and requirement/scenario counts reconciled.
- [x] Existing adversarial review findings and Claim/Lease boundary review inspected.
- [x] Node / Capability / Task / Error Model authority boundaries cross-checked.
- [x] No new core normative change identified as necessary by this desk review.
- [ ] Owner explicitly accepts Node v0.1.12.
- [ ] Owner explicitly accepts Capability v0.1.7.
- [ ] Owner explicitly accepts Task v0.1.9.
- [ ] Owner explicitly accepts Common Error Model v0.1.0.

G1 remains open until the four owner-acceptance items are completed.

## 6. Evidence baseline

| Contract | Version | Requirements | Scenarios |
|---|---:|---:|---:|
| Node | 0.1.12 | 106 | 58 |
| Capability | 0.1.7 | 98 | 55 |
| Task | 0.1.9 | 146 | 88 |
| Common Error Model | 0.1.0 | 22 | 12 |
| **Total** | | **372** | **213** |

The semantic vector package contains 188 human-readable vectors. All 372 requirements have scenario and vector references in the current matrix. This does not establish exhaustive testing, machine-executable fixture coverage, implementation conformance or interoperability.

## 7. Next action

Apply the readiness criteria in [Specification Readiness and Acceptance](../governance/specification-readiness-and-acceptance.md). The initial evidence-based disposition is recorded in [Core Specification Readiness Assessment](core-specification-readiness-assessment.md): the four contracts are L1 candidates, L2 is not yet demonstrated, and owner acceptance remains pending.

The next gate is a targeted audit of the existing scenario and high-risk vector quality. This review does not authorize Runtime, Runner, Adapter, or infrastructure implementation.
