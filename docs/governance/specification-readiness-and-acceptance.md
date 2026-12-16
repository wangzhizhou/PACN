# PACN Specification Readiness and Acceptance

- Document ID: PACN-SPEC-READINESS
- Version: 1.0.0
- Status: **Proposed governance baseline — owner review pending**
- Date: 2026-12-17
- Applies to: all PACN normative Specifications and versioned profiles

## 1. Purpose

This document defines when a PACN Specification is sufficiently complete to be reviewed, independently implemented, or claimed interoperable. It prevents document size, requirement counts, traceability percentages, or owner acceptance alone from being mistaken for implementation readiness.

The governing test is:

> Independent developers, using only the same normative contract and declared profile, can derive the same externally observable behavior; every mandatory behavior has an objective conformance test.

Specifications are the product contract. Reference implementations, deployment choices, and internal architecture MUST NOT silently redefine normative semantics.

## 2. Readiness levels

Readiness is assessed per Specification and, where necessary, for a named coherent contract set. A level is earned only when its exit criteria are evidenced.

### L1 — Design Complete

A Specification is L1 when:
- Its purpose, scope, non-goals, terms, and authority boundaries are explicit.
- Normative language and stable requirement identifiers are used consistently.
- Every decision-relevant concept has a defined semantic meaning.
- Required states, transitions, ordering rules, and terminal/unknown outcomes are described where applicable.
- Security, privacy, trust, and authorization boundaries are assigned to an owning contract.
- Cross-spec dependencies are explicit and do not contradict one another.
- Open decisions are either resolved or clearly deferred to a named owner/profile/specification without changing this contract's required observable behavior.
- Normative requirements have traceable conformance scenarios.

L1 permits detailed review. It does not claim that every scenario is yet sufficiently precise for independent implementation.

### L2 — Independent Implementation Ready

A Specification is L2 only when all L1 criteria hold and:
- Two independent implementers can derive the same externally observable result from the normative text and the same declared profile.
- Every MUST/MUST NOT requirement has at least one objective, decidable conformance test.
- Each test identifies sufficient setup, inputs/evidence, decision instant or event ordering where relevant, action/event sequence, expected observable result, and failure/negative behavior.
- Boundary, race, duplicate, stale/out-of-order, revocation, restart, and uncertainty cases are specified wherever the contract exposes those conditions.
- State machines and event ordering are deterministic; no decision-relevant behavior is left to unspecified implementation choice.
- Unsupported, unknown, unavailable, invalid, indeterminate, unauthorized, and not-run outcomes are distinguishable where relevant.
- Cross-spec ownership, error mapping, and authority precedence are explicit.
- No unresolved Blocker or Major finding remains.
- Every intentional implementation freedom is bounded by observable invariants and does not permit divergent conforming behavior.
- The exact Specification version, applicable profile, and test package version can be identified together.

A test may be specified before it is executable. L2 therefore does not require a completed Runtime, Adapter, or Runner, but it does require a test design precise enough to implement without inventing expected behavior.

### L3 — Interoperability Proven

A Specification or contract set is L3 only when:
- At least two independently developed implementations exist.
- They do not share the core implementation under test or rely on one implementation's private behavior as the oracle.
- Both identify the same normative Specification versions and applicable profile.
- Both pass the same applicable mandatory conformance suite.
- Cross-implementation interaction succeeds in both directions for the declared roles/profiles where applicable.
- Failure injection and recovery cases pass, not only the happy path.
- Reproducible reports identify implementation versions, profile, fixture package, test results, and known exclusions.

L3 is evidence of interoperability within the declared profile and test scope. It is not a universal guarantee for untested extensions or deployments.

## 3. Six mandatory review dimensions

Each dimension is marked PASS, FAIL, or N/A with a written rationale. N/A is allowed only when the contract genuinely has no such behavior.

| Dimension | Required evidence |
|---|---|
| Scope and authority | In-scope/out-of-scope list; single owner for each normative concept; no duplicate or contradictory authority |
| Semantic determinism | Definitions for all decision-relevant values, defaults, comparison rules, ordering, boundary conditions, and unknown cases |
| Lifecycle and failure | States, legal transitions, terminal behavior, retries, cancellation, races, restart/recovery, and uncertain outcomes as applicable |
| Security and privacy | Identity, authentication, authorization, revocation, disclosure, least privilege, and fail-closed behavior assigned and testable |
| Conformance verifiability | Requirement-to-scenario traceability plus objective expected outcomes, including negative and boundary cases |
| Implementation independence | No mandatory language, database, transport, schema, operating system, vendor, or internal architecture unless explicitly part of a named profile |

## 4. Normative requirement and scenario quality

### 4.1 Requirement quality

Every normative requirement MUST:
- Have a stable unique ID.
- Use one clear normative strength.
- Identify the subject/actor and the required or prohibited behavior.
- Define the condition under which it applies.
- Define the externally observable consequence.
- Avoid combining unrelated obligations that cannot be independently tested.
- Avoid references to undefined terms or unversioned external assumptions.

A requirement may rely on another Specification, but the dependency and the owning authority MUST be explicit.

### 4.2 Scenario quality

A conformance scenario is objective only if another implementer can determine pass/fail without asking the author what was intended. It SHOULD specify:
1. Scenario ID and covered requirement IDs.
2. Initial state and relevant authority/identity context.
3. Fixed input values, evidence, timestamps, revisions, or sequence values as applicable.
4. Action or event sequence, including the relevant ordering.
5. Expected externally observable state, response, event, or side effect.
6. Forbidden outcomes and failure behavior.
7. Any profile assumptions required to make the result determinate.

A short scenario is acceptable for a simple rule. Complex concurrency, time, authorization, or recovery rules need explicit vectors with fixed values and expected outcomes. One broad scenario MUST NOT be treated as proof of every requirement it references unless it actually exercises each obligation.

### 4.3 Coverage is not conformance

PACN reports these measures separately:

| Measure | Meaning | Does not prove |
|---|---|---|
| Requirement reference coverage | Every requirement ID links to a scenario/vector | That the linked test is sufficiently precise |
| Scenario design coverage | Each mandatory behavior has an objective test design | That the test has been automated |
| Executable fixture coverage | A machine-readable fixture exercises the behavior | That an implementation passes it |
| Implementation conformance | An implementation passes the applicable suite | That two implementations interoperate |
| Pairwise interoperability | Independent implementations exchange valid interactions | Untested profiles/extensions or universal correctness |

A 100% reference-coverage figure MUST NOT be described as 100% test coverage or conformance.

## 5. Finding severity and readiness decision

- **Blocker** — contradictory or missing semantics can cause unsafe behavior, incompatible outcomes, unauthorized access, or inability to determine the required result.
- **Major** — a mandatory behavior or important boundary is insufficiently specified for independent implementations, but is not an immediate safety contradiction.
- **Minor** — a bounded ambiguity or missing non-critical case that does not change core interoperability or safety outcomes.
- **Editorial** — wording, formatting, stale links, or non-semantic consistency.

L2 requires zero open Blocker and Major findings. Minor findings may remain only when the owner records why they cannot change mandatory behavior and provides a closure plan. Editorial findings do not block L2 unless they make normative text ambiguous.

An unresolved question is not automatically a blocker if the contract explicitly delegates it to a named profile or future Specification and constrains the observable behavior. Conversely, labelling a decision "profile-defined" does not make it safe if different profile choices can violate a MUST requirement.

## 6. Acceptance and version control

- Readiness level and owner acceptance are separate fields.
- Owner acceptance freezes a reviewed normative baseline; it does not prove L2 or L3 by itself.
- A Specification MUST identify its exact version, status, dependencies, and applicable profile.
- Any normative change after acceptance requires a versioned change and impact review of requirements, scenarios, vectors, and dependent Specifications.
- A profile may choose among permitted mechanisms but MUST NOT weaken or redefine normative semantics.
- A reference implementation is evidence, not the source of normative authority.

Recommended status vocabulary:
- Draft — not accepted.
- L1 Design Complete — reviewable design baseline.
- L2 Independent Implementation Ready — independent implementation contract is complete.
- Accepted — owner has accepted this exact normative version; readiness level is reported separately.
- L3 Interoperability Proven — interoperability evidence exists for a declared profile and implementation pair.

## 7. PACN MVP application

For PACN MVP v1:
- Node, Capability, Task, and Common Error Model are assessed as the core semantic contract set.
- Security, Scheduling, Execution, Communication, and Artifact are separate required MVP Specifications. They are not prerequisites for the core documents to reach L2, but the core contracts MUST not pretend to define their authority.
- Any core behavior that requires a system Specification must have a stable hand-off contract and a fail-closed/unsupported boundary until that Specification is accepted.
- MVP release requires all five system Specifications to reach L2, the complete MVP mandatory fixture suite to be executable, and at least two independent implementations to pass interoperability tests.
- Runtime, Runner, Adapter, deployment, and infrastructure work remain separately authorized activities; this governance document does not authorize them.

## 8. Review record template

For each Specification, record:
- Specification ID, exact version, and source commit.
- Readiness level claimed and reviewer/date.
- Six-dimension PASS/FAIL/N/A matrix with evidence references.
- Requirement count and scenario count as descriptive metadata only.
- Mandatory requirements lacking an objective test.
- Open Blocker/Major/Minor/Editorial findings and dispositions.
- Explicitly delegated profile choices and their invariant boundaries.
- Cross-spec dependencies and error/authority mappings.
- Owner acceptance status and date.
- Fixture package/version and execution evidence, if any.
- Independent implementation/interoperability evidence, if any.

A readiness claim MUST be reproducible from the recorded evidence and MUST NOT be inferred from document status labels or aggregate counts.
