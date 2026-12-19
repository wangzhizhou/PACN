# Node Mandatory Requirement Acceptance Audit — Index and Status

- Audit ID: PACN-NODE-L2-REQ-INDEX
- Date: 2026-12-19
- Accepted normative baseline: Node Specification v0.1.13
- Requirement inventory source: `docs/conformance/requirement-acceptance-criteria.json`
- Total Node Mandatory Requirements: **102**
- Review state: All 102 have candidate requirement-level acceptance predicates; none is Owner-approved or executed against a PACN implementation.

## 1. Batch inventory

| Batch | Requirement scope | Mandatory requirements | Review artifact |
|---|---|---:|---|
| 01 | NODE-REQ-001–025 | 25 | [node-l2-requirement-acceptance-audit-01.md](node-l2-requirement-acceptance-audit-01.md) |
| 02 | NODE-REQ-026–032, 034–044, 046–052 | 25 | [node-l2-requirement-acceptance-audit-02.md](node-l2-requirement-acceptance-audit-02.md) |
| 03 | NODE-REQ-053–075, excluding optional REQ-061 | 22 | [node-l2-requirement-acceptance-audit-03.md](node-l2-requirement-acceptance-audit-03.md) |
| 04 | NODE-REQ-076–077, 079–106 | 30 | [node-l2-requirement-acceptance-audit-04.md](node-l2-requirement-acceptance-audit-04.md) |
| **Total** | **102 Mandatory Requirements** | **102** | Complete candidate criteria inventory |

Strength classification was checked against all 106 numbered Node requirements and the requirement-execution-traceability inventory. Four requirements are optional and excluded from the 102 mandatory inventory: NODE-REQ-033, 045, 061 and 078. NODE-REQ-055 is included because, although its first sentence is SHOULD, its mandatory second sentence states that process separation alone MUST NOT be treated as proof of independent security isolation. NODE-REQ-069 is mandatory only for credential invalidation; rotation remains SHOULD.

## 2. Required observable contract

Across the 102 requirements, acceptance evidence must come from the authority that owns the fact:

- Node administrative control plane: NodeRef, enrollment admission, identity provenance, lifecycle, role assignments, tombstones and their authoritative event histories.
- Security Authority: PrincipalRef, authentication, credential validity, authorization decisions, protected disclosure and security audit.
- Observation source / Node status projection: observation source, time, NodeRef, scope, lifecycle revision and per-source/per-scope sequence.
- Capability authority: capability assertions and their provenance/freshness; never role or Node authority.
- Task authority: Task submitter/Worker references, new assignment decisions and Task/Attempt state.
- Execution authority: executor identity, launch boundary and process/side-effect evidence.
- Communication/Profile and Common Error Model: wire-visible references, negotiated contract versions, error category/phase and response semantics.

Private implementation state, local adapter bookkeeping, self-reported Node claims, and transport acknowledgements alone are never sufficient acceptance evidence.

## 3. Existing findings

| Finding | Candidate resolution in audit | Current status |
|---|---|---|
| NODE-L2-MAJOR-001 — heartbeat freshness equality | Capability §10.3 defines equality as fresh; MVP Profile binds Worker status to 45 seconds and MVP-CONF-011 explicitly adopts Capability boundary semantics. Both 30-second and 45-second triads authored and validated. | **Closed at acceptance/fixture-readiness level** |
| NODE-L2-MAJOR-002 — enrollment provenance authority | Authority-owned admission event/result with NodeRef, method/action category and authority time; inventory/discovery/self-report negative cases authored and validated. | **Closed at acceptance/fixture-readiness level** |
| NODE-L2-MINOR-001 — denial vs audit semantics | State non-mutation and Security authorization-denial audit are separate predicates; SEC-REQ-022/023/024 and MVP-CONF-012 bind audit evidence, access and 30-day retention. | **Closed at acceptance/fixture-readiness level** |

All three original review findings are closed at acceptance-criteria and fixture-readiness level; see `node-l2-findings-closure-01.md`. This closure does not imply Owner approval of every candidate criterion or protocol execution. Those remain separate L2 gates.

## 4. Machine-readable fixture baseline

The draft review package now exists at `fixtures/node-l2-review/` with five fixtures:

- `identity-admission-record.json` — 25 requirements / 25 candidate cases.
- `lifecycle-status-roles.json` — 25 requirements / 36 candidate cases.
- `asset-compatibility-security.json` — 22 requirements / 22 candidate cases.
- `cross-spec-identity-ordering.json` — 30 requirements / 55 candidate cases.
- `finding-closure-candidates.json` — six targeted cases for the three findings.

Total: **154 candidate cases**, all 102 Node Mandatory Requirement IDs referenced, and all case IDs unique. `requirement-acceptance-criteria.json` now contains non-empty `required_observables` for all 102 Node entries and marks them `reviewed_candidate_not_approved`.

A static JSON/traceability check found 102/102 requirement coverage, 154/154 unique case IDs, non-empty expected results, vector predicates, actions and `must_observe` declarations. The harness package validator is being added to the branch CI workflow; its run is pending. These fixtures are authored candidates, not executed protocol tests.

## 5. Remaining work

1. Obtain successful harness package validation for `fixtures/node-l2-review/` and correct any schema/traceability issues.
2. Cross-check all requirement observables against the accepted Security, Capability, Task, Execution, Communication and Common Error Model clauses.
3. Resolve the three findings through Owner/profile acceptance and the dedicated fixtures; do not mark them closed merely because candidate cases exist.
4. Execute only after an implementation exposes the accepted normative protocol surface. The current fake adapter and harness self-test cannot establish Node protocol conformance.
5. Do not claim protocol conformance or L2 until required fixtures execute against an implementation and Owner-approved criteria are available.

## 5. Evidence boundary

- Candidate requirement-level criteria: **102/102**
- Owner-approved criteria: **0/102**
- Machine-readable Node requirement fixtures authored: **5 files / 144 candidate cases**
- Node protocol fixtures executed: **0**
- Findings closed at acceptance/fixture-readiness level: **3/3**
- Node L2 award: **None**

The Accepted Node Specification v0.1.13 remains unchanged. This index and its batch documents are review artifacts only.
