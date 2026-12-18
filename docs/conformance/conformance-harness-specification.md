# PACN Conformance Harness Specification

- Specification ID: PACN-CONFORMANCE-HARNESS
- Version: 0.1.4
- Status: **Accepted — PACN MVP v1 conformance contract**
- Document class: Normative conformance and test-interface contract
- Date: 2026-12-16
- Applies to: Node, Capability, Task, Common Error Model, Security, Scheduling, Execution, Communication, and Artifact conformance

> This specification defines a test-only interface and conformance evidence format. It does not define PACN runtime APIs, messages, transports, or serialization.

## 1. Purpose

The conformance harness allows an independent test runner to evaluate an implementation against the semantic requirements of PACN without sharing implementation code, databases, internal types, or runtime architecture.

The harness has two distinct test layers:

1. **Semantic conformance:** the implementation produces the required observable semantic result for a controlled fixture.
2. **Interoperability conformance:** two implementations exchange protocol messages and preserve the same semantics. This layer depends on accepted Communication and other system specifications and is not yet defined by the current core fixture package.

A passing semantic suite MUST NOT be represented as proof of wire-level interoperability.

## 2. Conformance profiles

The initial profile identifiers are:

| Profile | Required specification set |
|---|---|
| `pacn:core-node-v1` | Node Specification |
| `pacn:core-capability-v1` | Capability Specification |
| `pacn:core-task-v1` | Task Specification |
| `pacn:core-errors-v1` | Common Error Model |
| `pacn:core-v1` | All four specifications above |
| `pacn:mvp-protocol-v1` | Node, Capability, Task, Common Error Model, Security, Scheduling, Execution, Communication and Artifact |

A profile MUST pin exact specification versions. A profile MUST declare whether extension requirements are included. The full MVP profile is defined by [PACN MVP Protocol Profile](../specifications/mvp-protocol-profile.md); its versioned contract set is authoritative for the pacn:mvp-protocol-v1 conformance profile. An implementation MUST NOT claim a profile version it has not tested.

## 3. Conformance package format

A conformance package is a versioned, language-neutral test artifact. The package format is JSON encoded as UTF-8. This JSON format applies only to test fixtures and the test adapter; it does not constrain PACN runtime message encoding.

The package manifest MUST contain:

- package format identifier and version;
- package identifier and revision;
- exact specification IDs and versions;
- one or more conformance profiles;
- fixture identifiers and fixture file locations;
- requirement references for every fixture;
- fixture classification (required, optional extension, negative, or regression);
- deterministic execution context, including a supplied decision instant where time affects semantics.

Each fixture MUST contain:

- stable fixture ID;
- normative requirement references;
- preconditions and initial state;
- semantic input;
- deterministic context and clock values;
- expected semantic outcome;
- expected state changes or explicit absence of state change;
- cleanup/reset requirements.

A fixture MUST NOT depend on a developer's local timezone, current wall clock, network, random seed, or undeclared external service. Any value affecting the expected result MUST be part of the fixture input or deterministic context.

## 4. Semantic value encoding in fixtures

The fixture format MUST preserve the semantic types defined by the relevant specifications:

- Integer and byte quantities use exact integer values.
- Decimal values use a decimal-string representation plus an explicit semantic type; binary floating-point serialization MUST NOT change the value.
- Version identifiers are opaque strings and MUST be compared according to the owning specification.
- Timestamps are unambiguous UTC instants.
- NodeRef and TaskRef preserve their complete domain-scoped components.
- Sets are unordered collections of unique typed values; comparison MUST ignore array order.
- Object members participate only when the owning definition declares their semantics.
- Missing, null, false, zero, and empty collection remain distinct where the specification distinguishes them.

A fixture package MAY use a canonical JSON encoding for stable hashing, but canonicalization MUST NOT change the semantic value.

## 5. Test adapter interface

An implementation claiming a conformance profile MUST expose a test-only adapter. The adapter MAY be a wrapper around the implementation and MUST NOT require the production runtime to adopt the test protocol.

The baseline adapter binding is JSON Lines (one UTF-8 JSON object per line) over standard input and standard output:

- The runner sends one request object per line.
- The adapter returns exactly one response object per request.
- Standard output is reserved for protocol responses; diagnostic logs go to standard error.
- Requests and responses MUST be independent of programming language and internal implementation types.
- The adapter MUST NOT require network access for semantic conformance tests unless a fixture explicitly declares a local test dependency.

### 5.1 Adapter operations

| Operation | Purpose |
|---|---|
| `describe` | Return implementation identity, build/version, supported PACN specification versions, claimed profiles, and supported extensions |
| `reset` | Reset to a clean fixture state and deterministic context |
| `run_vector` | Execute one fixture and return the observed semantic outcome |
| `shutdown` | End the adapter session cleanly |

### 5.2 Request and response semantics

Every request MUST include a protocol version, unique request ID, operation name, and operation arguments. Every response MUST echo the request ID and include exactly one of a successful result or a structured adapter error.

`run_vector` MUST receive the complete fixture or an immutable fixture reference plus its package digest. It MUST return:

- fixture ID;
- `pass`, `fail`, `unsupported`, or `error`;
- actual semantic result;
- observed state changes relevant to the fixture;
- implementation build and specification versions;
- evidence sufficient to reproduce a failure without exposing secrets.

An adapter MUST NOT return `pass` when it did not execute the fixture. An unsupported mandatory semantic MUST return `unsupported`, which counts as a conformance failure for a claimed profile.

## 6. Runner behavior

The runner MUST:

1. validate the package manifest and exact specification versions;
2. call `describe` and verify the implementation's declared profile;
3. create a clean test state for each fixture or an explicitly defined fixture sequence;
4. provide the fixture's deterministic clock and input;
5. execute fixtures in the order declared by the package, unless the package explicitly marks them order-independent;
6. compare actual and expected semantic outcomes, not internal representation;
7. record pass/fail/unsupported/error for each fixture;
8. calculate requirement and scenario coverage;
9. preserve the full result report and package digest.

The runner MUST NOT infer a pass from an unimplemented operation, skipped fixture, timeout, or adapter error.

## 7. Coverage and conformance claims

Every normative requirement in a claimed profile MUST map to at least one conformance scenario and at least one executable fixture before the profile can be declared fully conformant. A fixture MAY cover multiple requirements.

A profile report MUST disclose:

- specification versions and profile ID;
- implementation identity and build;
- fixture package ID, version, and digest;
- required fixture count and executed fixture count;
- pass, fail, unsupported, and error counts;
- requirement coverage numerator and denominator;
- requirements with no executable fixture;
- any extension or deployment-profile exclusions.

A profile is conformant only when all required fixtures pass and all mandatory requirements are covered. Unsupported mandatory requirements, unexecuted fixtures, and missing requirement coverage MUST NOT be silently counted as pass.

The current `core-semantic-test-vectors.md` is an initial human-readable subset, not a complete executable fixture package. It MUST NOT be used alone to claim full profile conformance.

## 8. Cross-implementation interoperability

Semantic conformance does not prove that two implementations can exchange PACN messages. Pairwise interoperability testing MUST be added after the Communication Specification defines message bindings, version negotiation, error envelopes, and transport-independent behavior.

An interoperability profile MUST identify both implementations, their exact specification/profile versions, the exchanged message sequence, expected externally observable results, and failure/recovery cases. The harness MUST preserve the distinction between one implementation passing its own semantic fixtures and two independent implementations successfully interoperating.

## 9. Security and isolation

The adapter MUST run with the minimum permissions required for the selected fixtures. Conformance fixtures MUST NOT contain production credentials, private keys, personal inventory, or private network topology. A fixture that requires privileged execution MUST declare that requirement and MUST run only in an isolated test environment.

A test adapter MUST NOT be exposed as a production PACN control endpoint.

## 10. Conformance report

A conformance report MUST be machine-readable and human-readable. At minimum it MUST include:

- report format version;
- test package identity and digest;
- implementation identity and build;
- specification versions and claimed profile;
- per-fixture outcomes;
- per-requirement coverage;
- unsupported requirements and exclusions;
- overall profile result: `conformant`, `non_conformant`, or `incomplete`.

The result `incomplete` MUST be used when required fixtures or requirement coverage are missing. It MUST NOT be presented as conformant.

## 11. Normative requirements

**CONF-REQ-001** A conformance package MUST pin exact specification versions and profile identifiers.

**CONF-REQ-002** Every fixture MUST cite one or more normative requirement IDs.

**CONF-REQ-003** Every fixture MUST declare all inputs and deterministic context that affect its expected result.

**CONF-REQ-004** Fixture encoding MUST preserve the semantic value types and distinctions required by the owning specifications.

**CONF-REQ-005** An implementation claiming a conformance profile MUST expose the test adapter operations required by that profile.

**CONF-REQ-006** The test adapter MUST use the declared adapter protocol version and MUST echo request IDs.

**CONF-REQ-007** Adapter standard output MUST contain only protocol responses; diagnostics MUST be written separately.

**CONF-REQ-008** The adapter MUST distinguish pass, fail, unsupported, and error; unsupported MUST NOT count as pass.

**CONF-REQ-009** The runner MUST provide deterministic clock/context values and MUST NOT substitute local wall-clock values.

**CONF-REQ-010** The runner MUST execute every required fixture and MUST NOT infer success from skipped or unexecuted tests.

**CONF-REQ-011** A conformant profile MUST cover every mandatory normative requirement with at least one executable fixture.

**CONF-REQ-012** A conformance report MUST disclose exact versions, implementation build, package digest, fixture outcomes, and requirement coverage.

**CONF-REQ-013** An incomplete suite or missing requirement coverage MUST produce an overall result of incomplete, not conformant.

**CONF-REQ-014** Semantic conformance MUST be distinguished from pairwise interoperability conformance.

**CONF-REQ-015** Interoperability fixtures MUST pin both implementations, their profiles/versions, and the exchanged interaction sequence.

**CONF-REQ-016** The test adapter MUST NOT be treated as a production PACN control endpoint.

**CONF-REQ-017** Conformance fixtures MUST NOT contain production credentials or private user inventory.

**CONF-REQ-018** Privileged fixtures MUST declare their requirements and execute only in an isolated test environment.

## 12. Conformance scenarios

| ID | Scenario | Expected result |
|---|---|---|
| CONF-CONF-001 | Package omits exact specification version | Package rejected |
| CONF-CONF-002 | Fixture has no normative requirement reference | Package rejected |
| CONF-CONF-003 | Fixture depends on current wall clock but supplies no decision instant | Fixture rejected as nondeterministic |
| CONF-CONF-004 | Adapter returns unsupported for a mandatory fixture | Profile is non_conformant |
| CONF-CONF-005 | Required fixture is not executed | Profile is incomplete, not conformant |
| CONF-CONF-006 | Required normative requirement has no executable fixture | Profile is incomplete |
| CONF-CONF-007 | Adapter returns pass without executing fixture | Runner rejects result |
| CONF-CONF-008 | Semantic value uses decimal 0.1 encoded as binary float with altered value | Fixture/adapter comparison fails |
| CONF-CONF-009 | Adapter logs diagnostics to standard output | Adapter protocol violation |
| CONF-CONF-010 | Two implementations pass their own semantic suites but no pairwise message test was run | Semantic conformance may pass; interoperability remains unproven |
| CONF-CONF-011 | Test adapter is exposed as a production endpoint | Security conformance failure |
| CONF-CONF-012 | Report omits unsupported requirements or package digest | Report is invalid |

### 12.1 Requirement traceability

| Requirement IDs | Conformance coverage |
|---|---|
| CONF-REQ-001–004 | CONF-CONF-001–003, 008 |
| CONF-REQ-005–008 | CONF-CONF-004, 007, 009 |
| CONF-REQ-009–010 | CONF-CONF-003, 005 |
| CONF-REQ-011–013 | CONF-CONF-005, 006, 012 |
| CONF-REQ-014–015 | CONF-CONF-010 |
| CONF-REQ-016–018 | CONF-CONF-011 |

## 13. Current coverage status

At the 2026-12-18 MVP v1 design acceptance baseline, the package contains 379 human-readable semantic vectors covering 544 normative requirement IDs across the nine accepted contracts: Node v0.1.13, Capability v0.1.8, Task v0.1.22, Common Error Model v0.1.4, Security v0.1.0, Scheduling v0.1.0, Execution v0.1.0, Communication v0.1.0 and Artifact v0.1.0. This is requirement-reference coverage only. The fixture plan contains 320 planned protocol fixtures for 536 mandatory requirements; no protocol fixture has yet been executed against a PACN implementation. Overall protocol conformance remains **incomplete**.

The next conformance work MUST expand fixtures until every mandatory requirement is covered, then implement the test adapter and run at least two independently developed implementations through the semantic and pairwise interoperability suites.

## 14. Open decisions

- Whether JSON Lines remains the only mandatory adapter binding or whether an in-process adapter binding is also standardized.
- Canonical package digest and signature mechanism.
- CI execution profile, sandbox requirements, and resource limits for the runner.
- Interoperability adapter details after the Communication Specification is accepted.

This specification is accepted for the test-only conformance contract. It does not authorize PACN runtime implementation, privileged fixture execution, deployment, or infrastructure changes.

## 15. Change control

Changes to fixture semantics, adapter request/response behavior, profile requirements, result classification, or coverage thresholds MUST update this specification and its conformance scenarios. Runtime PACN message formats remain governed by the relevant system specifications.
