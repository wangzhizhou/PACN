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
| NODE-L2-MAJOR-001 — heartbeat freshness equality | Candidate profile binding proposed: observation age `<= max_age` is fresh; `> max_age` is stale. Required fixed-clock 29,999 / 30,000 / 30,001 ms triad identified. | Open pending profile/Owner acceptance and executable fixture |
| NODE-L2-MAJOR-002 — enrollment provenance authority | Authoritative control-plane admission event/result defined with exact NodeRef, method/action category and authority-assigned time; discovery/import/self-report negative cases defined. | Open pending executable fixture and Owner approval |
| NODE-L2-MINOR-001 — denial vs audit semantics | State non-mutation and Security-required denied-operation audit event are separate predicates; SEC-REQ-022/023/024 own audit authority/retention. | Open pending cross-spec fixture and Owner approval |

No finding is marked closed merely because its acceptance wording has been drafted. Closure requires the fixture to be authored and structurally validated, its oracle to be accepted by the Owner, and the appropriate protocol evidence to exist before making an L2 claim.

## 4. Remaining work

1. Materialize the candidate predicates as machine-readable Node fixtures, including positive, negative, boundary, replay/concurrency and error-category cases.
2. Create dedicated fixtures for the three findings, including the fixed-clock freshness boundary triad, authority-owned enrollment provenance, and separate state/audit assertions.
3. Validate package structure, requirement/scenario/vector traceability, unique fixture/case IDs, deterministic time, and observable-evidence declarations.
4. Update the consolidated requirement-acceptance JSON so Node `required_observables` are populated rather than empty; preserve Owner approval as false until explicit acceptance.
5. Run cross-spec consistency checks against Security, Capability, Task, Execution, Communication and Common Error Model.
6. Do not claim protocol conformance or L2 until fixtures execute against an implementation exposing the accepted normative protocol surface.

## 5. Evidence boundary

- Candidate requirement-level criteria: **102/102**
- Owner-approved criteria: **0/102**
- Machine-readable Node requirement fixtures authored: **0**
- Node protocol fixtures executed: **0**
- Findings formally closed: **0/3**
- Node L2 award: **None**

The Accepted Node Specification v0.1.13 remains unchanged. This index and its batch documents are review artifacts only.
