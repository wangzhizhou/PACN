# PACN MVP v1 Implementation Readiness Audit

- Review ID: PACN-MVP-IMPLEMENTATION-READINESS-AUDIT
- Version: 0.1.0
- Date: 2026-12-19
- Status: **In progress — structural baseline verified; semantic L2 audit and full execution coverage remain open**
- Normative baseline: `0f8bee1ab17f47143dbddb62bc92f35e90875902`
- Profile: `pacn:mvp-protocol-v1/0.1.0`
- Related: [MVP Protocol Design Readiness Assessment](mvp-protocol-design-readiness-assessment.md), [Requirement Coverage Matrix](../conformance/requirement-coverage-matrix.md), [Requirement Execution Traceability](../conformance/requirement-execution-traceability.json)

## 1. Purpose and decision boundary

This audit evaluates whether the accepted PACN MVP v1 contracts are sufficiently precise for independent implementation, objectively testable, and on a credible path to cross-implementation interoperability.

It separates four different claims:

1. Structural traceability exists.
2. A requirement has a machine-readable fixture.
3. A fixture has been executed against a real implementation and produced passing evidence.
4. Two independent implementations have interoperated.

These claims are not interchangeable. This audit does not award L1/L2/L3, certify full Profile conformance, or claim interoperability.

## 2. Accepted contract inventory

All nine normative specifications are marked Accepted for the MVP v1 design baseline.

| Specification | Version | Requirement count |
|---|---:|---:|
| Node | 0.1.13 | 106 |
| Capability | 0.1.8 | 98 |
| Task | 0.1.22 | 168 |
| Common Error Model | 0.1.4 | 22 |
| Security | 0.1.0 | 24 |
| Scheduling | 0.1.0 | 28 |
| Execution | 0.1.0 | 32 |
| Communication | 0.1.0 | 26 |
| Artifact | 0.1.0 | 40 |
| **Total** | | **544** |

The 544 normative requirements comprise 536 mandatory requirements and 8 optional requirements. The 536 figure is the mandatory conformance set, not the total normative requirement count.

## 3. Structural traceability audit

The following checks were performed against all nine specification files, the machine-readable fixture plan, the required-requirement registry, and the first-batch fixture package.

| Check | Result |
|---|---:|
| Requirement declarations in nine specifications | 544 |
| Unique requirement IDs | 544 |
| Duplicate requirement IDs | 0 |
| Requirements missing from fixture plan | 0 |
| Plan requirement IDs missing from specifications | 0 |
| Mandatory requirements | 536 |
| Mandatory requirements with scenario references | 536 |
| Mandatory requirements with semantic-vector references | 536 |
| Mandatory requirements with planned fixture references | 536 |
| Required IDs in fixture package | 536 |
| Required IDs matching the profile registry exactly | Yes |

This establishes structural traceability only. It does not prove that each scenario is objectively worded, each vector tests the full normative meaning, or each planned fixture exists and executes.

## 4. Executable coverage audit

The plan contains 320 planned fixture records: 303 specification scenarios and 17 profile scenarios.

Current first-batch materialization and execution status:

| Measure | Count |
|---|---:|
| Planned fixture records | 320 |
| Authored machine-readable fixtures in the package | 4 |
| Planned fixtures not yet authored | 316 |
| Mandatory requirements referenced by the four authored fixtures | 32 |
| Mandatory requirements exercised by the local semantic harness | 5 |
| Mandatory requirements with valid normative protocol-surface evidence | 0 |
| Authored-fixture requirements not yet executed | 27 |
| Mandatory requirements with planned fixtures only | 504 |

Only `PACN-MVP-MVP-CONF-004` passes in the local semantic harness. It does not yet have valid normative protocol-surface implementation evidence. The other first-batch fixtures (`MVP-CONF-005`, `MVP-CONF-011`, and `MVP-CONF-015`) remain explicitly unexecuted errors under the current Adapter. The CI harness asserts this partial state and rejects a false full-conformance result. The overall Profile result remains `incomplete`.

The complete requirement-level chain is recorded in [requirement-execution-traceability.json](../conformance/requirement-execution-traceability.json). Each requirement records its source statement, scenarios, vectors, planned fixtures, authored fixtures, executed fixtures, case references, and evidence status.

## 5. CONF-004 review disposition

### 5.1 Scope exercised

The independent Reference Runtime is limited to a local compatibility-negotiation slice. It does not implement enrollment, authentication, authorization, Task admission, scheduling, execution, or Artifact transfer.

The six fixture cases exercise:

- exact supported Profile and nine-Contract declaration;
- unsupported Profile major version;
- unsupported Node Contract version;
- unknown required semantic field;
- unsupported required Contract version;
- missing required Contract version.

The five Requirement references retained by this fixture are:

- COMM-REQ-017
- COMM-REQ-018
- COMM-REQ-019
- NODE-REQ-058
- NODE-REQ-060

TASK-REQ-094 was removed from this fixture because it concerns unknown mandatory Task fields/classes/executor requirements and is not exercised by the compatibility-only Runtime. Its owning Task scenarios and Task-specific planned fixtures remain its coverage path.

### 5.2 Defects found and corrected

| Finding | Correction |
|---|---|
| Adapter `describe` reported imported constants instead of the implementation under test | It now reads implementation identity, Profile and Contract versions from the running Runtime's public Discovery interface |
| CONF-004 incorrectly claimed TASK-REQ-094 coverage | Removed the false Requirement-to-fixture mapping |
| CONF-004 did not exercise an unsupported Node Contract version | Added an explicit unsupported Node version case |
| CONF-004 did not exercise an unknown required semantic field | Added an explicit unknown required semantic field case; Runtime rejects it before application processing |
| Runtime returned HTTP 409 for `unsupported_contract` | Changed to HTTP 415, matching the accepted Profile's mandatory HTTP status mapping |
| Coverage report did not distinguish planned, authored and executed fixtures | Added execution status to the Requirement Coverage Matrix and a machine-readable execution traceability artifact |
| CI could pass while other fixtures were merely unsupported | CI now asserts exactly one executed passing fixture, keeps the other three explicitly unexecuted errors, and requires overall Profile result `incomplete` |
| The Runtime uses local HTTP test endpoints instead of the Profile's normative Discovery and message endpoints, TLS 1.3/mTLS and Envelope/ErrorResponse bindings | Recorded as harness-only evidence; no implementation-conformance credit is awarded until the normative public protocol surface is exercised |

### 5.3 Evidence

- Reference Runtime PR #1: https://github.com/wangzhizhou/PACN-Reference-Runtime/pull/1
- Runtime commit: `d12fee05f76e0077569fec187b8556f572a48412`
- PACN fixture baseline pinned by CI: `0f8bee1ab17f47143dbddb62bc92f35e90875902`
- CI run: https://github.com/wangzhizhou/PACN-Reference-Runtime/actions/runs/50347892975
- Result: all CI steps passed; the local CONF-004 semantic fixture passed; the overall Profile remained incomplete.
- Evidence class: local harness semantic test only. No normative Discovery endpoint, PACN Envelope, TLS 1.3/mTLS protected request or schema-conforming ErrorResponse was exercised.

**Disposition: the six-case CONF-004 semantic fixture passes in the local harness, but CONF-004 is NOT accepted as implementation conformance.** The current Runtime does not exercise the normative PACN public protocol surface required by the Adapter Integration Contract. It proves a compatibility-gate behavior in a local test transport only; it does not prove a conforming PACN Discovery or protected-message exchange.


## 6. Independent implementation readiness — open work

### 6.0 Scenario and vector inventory

The nine specifications contain 303 uniquely identified conformance scenarios. The current inventory is:

| Specification | Scenarios |
|---|---:|
| Node | 58 |
| Capability | 55 |
| Task | 117 |
| Common Error Model | 12 |
| Security | 12 |
| Scheduling | 12 |
| Execution | 14 |
| Communication | 10 |
| Artifact | 13 |
| **Total** | **303** |

The MVP Profile adds 17 profile-binding scenarios. The conformance package contains 379 unique human-readable semantic vectors. Structural linkage is present, but the full 303-scenario / 379-vector L2 quality disposition is not complete. The 17 profile scenarios have a separate audit, but that audit still has the five open P0 findings listed below.

A first scenario-quality spot check also found that COMM-CONF-010 is a broad umbrella scenario covering bounds, error classification, secret redaction and diagnostics. Its linked vectors provide some expected outcomes, but exact expired/oversized-message category and HTTP mapping remain open under F-001. This is not counted as a new independent defect; it is part of the same closure item.


The accepted design baseline and prior cross-specification reviews provide a coherent starting point. However, the project has not completed the full L2 Independent Implementation Ready assessment.

The remaining semantic audit must inspect all 303 specification scenarios and all 17 profile scenarios for:

- deterministic preconditions, actions and externally observable outcomes;
- clear authority and linearization points;
- exact state-transition and error semantics;
- time, expiry, retry, duplicate-delivery and concurrency boundaries;
- security principal, authorization, revocation and disclosure behavior;
- explicit treatment of unsupported, unknown and optional fields;
- implementer freedom only where observable behavior remains equivalent.

A first lexical scan identified review candidates, not confirmed defects: COMM-REQ-020 ("appropriate to its Security context"), EXEC-REQ-029 ("as appropriate"), and requirements using "sufficient", "where applicable", or "relevant". Each candidate must be judged in its surrounding contract and referenced definitions. Do not mechanically replace valid domain language or add requirements merely to eliminate words.

The existing independent-implementer review is historical and based on earlier core-contract versions. It is not a substitute for a fresh nine-contract MVP v1 L2 review.


### 6.1 Existing profile-level P0 findings

The existing 17-scenario profile audit records five unresolved P0 findings. These are real readiness blockers and must be closed before those profile scenarios can be treated as fully implementation-ready.

| Finding | Scenario | Gap | Disposition |
|---|---|---|---|
| F-001 | MVP-CONF-003 | Expired and over-limit envelope rejection lacks exact Common Error Model category, phase and HTTP mapping | Normative clarification required |
| F-002 | MVP-CONF-009 | Canonical NodeRef byte-order comparator is not fully defined | Normative comparator definition required |
| F-003 | MVP-CONF-002 | Enrollment retry/idempotency lookup is not ordered explicitly against one-time bootstrap credential consumption | Normative ordering and atomicity clarification required |
| F-004 | MVP-CONF-010 / 012 | OS enforcement and Security audit assertions require privileged, isolated evidence sources; a fake Adapter cannot prove them | Test-environment and evidence-source prerequisite, not a reason to weaken the assertion |
| F-005 | MVP-CONF-013 | Artifact object creation/publication and acceptance as authoritative Task output are not asserted separately for stale Attempts | Normative outcome clarification and two-part fixture required |

F-001, F-002, F-003 and F-005 require narrowly scoped Profile/schema/fixture updates. F-004 requires a separately authorized controlled test environment. No new general-purpose specification is justified by these findings.

## 7. Interoperability readiness — open work

One Reference Runtime can demonstrate that a bounded requirement is implementable and testable. It cannot prove that independent implementations agree.

Interoperability remains unproven until a second implementation, developed independently from the first, executes the same pinned fixtures and completes bidirectional protocol exchanges. The pair must cover successful behavior and failure/recovery cases, not just discovery.

No second implementation or pairwise interoperability run is claimed by this audit.

## 8. Next gates

1. Finish the 303 + 17 scenario semantic-quality audit; record only concrete normative defects.
2. Expand machine-readable fixtures from the four authored first-batch fixtures toward all 320 planned fixtures, prioritizing mandatory security, identity, Task, retry, scheduling, execution and Artifact boundaries.
3. Extend Reference Runtime coverage only after a separate scope authorization for each new scenario group.
4. Complete the normative CONF-004 protocol binding in a separately authorized scope: `GET /.well-known/pacn`, the full `DiscoveryResponse`, `POST /pacn/v1/messages`, the normative Envelope and ErrorResponse, and TLS 1.3/mTLS as required by the accepted Profile.
5. Establish an independent second implementation and a shared conformance test environment.
6. Run both implementations against the same package, then run bidirectional interoperability and failure/recovery tests.
6. Publish a final evidence report with explicit pass/fail/incomplete results and no unsupported L2/L3 claims.

## 9. Governance and non-claims

- PACN PR #20 remains Draft and is not merged.
- PACN-Reference-Runtime PR #1 remains Draft and is not merged.
- CONF-005 and other new Runtime scenarios are not authorized. Completing the normative public protocol binding for CONF-004 also requires a separately reviewed implementation scope because the current authorization covered only the local HTTP semantic harness. Obtain a separate, scenario-specific implementation scope before changing Runtime behavior.
- No production deployment, home-device access, public service binding, credentials, or network changes are included.
- This audit is a living review artifact, not a new normative specification.
