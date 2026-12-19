# Task / Node / Capability L2 Review Progress

- Review ID: `PACN-MVP-V1-TNC-L2-REVIEW`
- Date: 2026-12-19
- Status: **In progress — no L2 award**
- Reviewed branch: `conformance/phase4-executable-baseline-v4`
- Reviewed head: `17955cf73f9e63827708d0f089e9b361aed3a73c`
- Normative baseline: accepted Task 0.1.22, Node 0.1.13, Capability 0.1.8
- Candidate Profile: `pacn:mvp-protocol-v1/0.1.1` remains Draft

## 1. Inventory cross-check

| Specification | Mandatory requirements | Scenarios | Semantic vectors |
|---|---:|---:|---:|
| Task | 165 | 117 | 84 |
| Node | 102 | 58 | 62 |
| Capability | 97 | 55 | 51 |
| **Total** | **364** | **230** | **197** |

The three specification requirement totals are 168 Task, 106 Node and 98 Capability. The difference from Mandatory totals is exactly eight Optional requirements:
- Task: TASK-REQ-053, TASK-REQ-093, TASK-REQ-111.
- Node: NODE-REQ-033, NODE-REQ-045, NODE-REQ-061, NODE-REQ-078.
- Capability: CAP-REQ-066.

The acceptance-criteria inventory intentionally contains Mandatory requirements only. The eight omitted IDs are correctly marked `optional_not_required` in the Requirement Execution Traceability record; this is not a coverage defect.

## 2. Review disposition

This pass cross-checked every Scenario ID in the three specification tables against the fixture plan, counted and inspected the corresponding vector inventory, checked requirement-to-vector links, and inspected the acceptance-criteria records. It is an inventory and cross-reference pass, not yet a completed line-by-line L2 semantic review of all 230 scenarios and 197 vectors.

No requirement, scenario, vector, accepted specification, or accepted Profile was changed in this pass.

## 3. Confirmed acceptance-criteria gap

All 364 Task / Node / Capability Mandatory Requirement records currently have an empty `required_observables` array. Their candidate predicates are copied or derived from vectors, but do not yet identify a concrete externally observable response, state projection, event, or independently verifiable evidence source.

This is a **Major acceptance-readiness gap**, not evidence that the underlying normative requirements are necessarily defective. It prevents these records from being treated as executable acceptance criteria.

Required remediation for each record:
1. Name the externally observable surface (response field, authoritative event, published state, or trusted evidence).
2. State the exact expected value or allowed value set.
3. Identify the authority that owns that observable.
4. Include at least one negative or boundary case that a plausible non-conforming implementation would fail.
5. State any required ordering, clock input, or replay conditions.
6. Link the concrete fixture case that asserts the predicate.

Private database state, unverified Adapter declarations, log text without provenance, and test-harness bookkeeping are not sufficient protocol evidence.

## 4. Cross-specification semantic checks

### Task deadlines

The current Task contract distinguishes:
- admission/start/completion deadline kinds;
- the authoritative reference event for duration deadlines;
- strict-before success, with equality counted as missed;
- uncertain event time as `unknown`;
- start-deadline expiry, which requires authoritative no-start evidence and no Attempt capable of starting;
- completion-deadline status (`met`, `missed`, `unknown`) from the execution outcome;
- `timed_out`, which requires enforced execution-timeout evidence.

TASK-REQ-159 through TASK-REQ-161 and TASK-CONF-105 through TASK-CONF-107 are directionally consistent. The late-success case must remain a positive fixture: successful execution after a completion deadline remains `succeeded` with deadline status `missed`, not `timed_out`.

### Node lifecycle and operational status

The Node contract separates lifecycle, role assignment, trust, authorization, and scoped operational observations. It also defines per-source/per-scope sequence ordering, buffering of missing predecessors, Unknown on unresolved source conflict, and invalidation of observations tied to an earlier lifecycle revision.

The review must still test the cross-product of lifecycle changes, role revisions, status-source disagreement, and stale observations. A single aggregate Ready/Unavailable flag cannot substitute for these independently observable decisions.

### Capability freshness and matching

The Capability contract provides deterministic freshness evaluation against a supplied decision instant, including:
- future-dated observations => indeterminate;
- `valid_until` equality => expired;
- `max_age_ms` equality => fresh;
- one unit beyond maximum age => indeterminate;
- missing required bounded freshness => indeterminate.

The review must still verify the exact composition truth table, typed numeric boundary behavior, definition-version mismatch outcomes, and visibility behavior against the full normative text and vectors.

## 5. Remaining work

- Complete individual L2 dispositions for all 117 Task scenarios and 84 Task vectors.
- Complete individual L2 dispositions for all 58 Node scenarios and 62 Node vectors.
- Complete individual L2 dispositions for all 55 Capability scenarios and 51 Capability vectors.
- Populate and review concrete observable predicates for the 364 Mandatory Requirements in these three specifications.
- Record every Blocker/Major with owner, normative location, required change, positive/negative fixture references, and closure evidence.
- Re-run cross-specification consistency after any normative candidate changes.

No L2, full-conformance, or interoperability claim is made by this progress report.


## 6. Superseding progress update — PR #20 conformance batch

- Updated: 2026-12-19
- Reviewed branch: `conformance/phase4-executable-baseline-v4`
- Current PR #20 head at update time: `29f8e26cb9a5c7357c61cba735548e008f3d7add`
- Status: **Task requirement mapping and fixture structure complete; protocol execution blocked; Node/Capability review remains next.**

The earlier statement in §3 that all 364 Task/Node/Capability `required_observables` arrays were empty is historical and is superseded for Task by the following completed batch:

| Task acceptance artifact | Current result |
|---|---:|
| Task Mandatory Requirements with candidate observables and fixture refs | 165/165 |
| Task fixture files / cases | 12 / 164 |
| Task Scenario and Vector individual review dispositions | 117/117 and 84/84 |
| Task fixture structural validation | Pass |
| Owner-approved Task criteria | 0 |
| Task protocol execution evidence | 0 |

The 165/165 result is candidate coverage only. It does not imply owner approval, normative closure of `TASK-L2-MAJOR-001` or F-005, or implementation conformance. The dedicated review package is a review profile, not the accepted MVP Profile 0.1.0.

Formal Task protocol execution was assessed separately in `docs/reviews/task-protocol-execution-readiness-01.md` and is **blocked before execution**. The current Reference Runtime lacks the accepted public discovery and protected-message bindings, TLS 1.3/mTLS, and Task/Security/Artifact operations. No protocol fixture was sent. Do not adapt the local compatibility routes or fake Adapter into claimed protocol evidence.

### Remaining Task/Node/Capability acceptance work

| Specification | Mandatory requirements | Scenarios | Vectors | Current disposition |
|---|---:|---:|---:|---|
| Task | 165 | 117 | 84 | Individual semantic review and candidate fixture mapping complete; approval/execution outstanding |
| Node | 102 | 58 | 62 | Scenario/Vector semantic review complete; requirement-level observables outstanding |
| Capability | 97 | 55 | 51 | Individual L2 review and concrete requirement observables outstanding |
| **Total** | **364** | **230** | **197** | **No L2 award** |

The next standards-only workstream is Node requirement acceptance: populate externally observable, authority-owned acceptance predicates for its 102 Mandatory Requirements; add positive/negative boundary fixtures; then continue with Capability's 55 Scenarios, 51 Vectors and 97 Mandatory Requirements, followed by cross-spec consistency checks. Preserve accepted normative baselines unless a demonstrated Blocker/Major requires a separately reviewed candidate amendment.

`TASK-L2-MAJOR-001` and F-005 remain Open pending owner acceptance, profile/schema binding, and execution against a conforming implementation. PR #20 remains Draft and unmerged. No Runtime implementation, production service, privileged execution, deployment, or infrastructure change is authorized by this update.


## 7. Node L2 review — Batch 01 (2026-12-19)

Review artifact: `docs/reviews/node-l2-scenario-vector-audit-01.md`.

- Individually reviewed `NODE-CONF-001` through `NODE-CONF-010`: **10/58**.
- Individually reviewed `NODE-V-001` through `NODE-V-040`: **40/62**.
- The batch preserves Node Specification v0.1.13 as the accepted normative baseline and does not modify it.
- Findings: two open Major acceptance/fixture-readiness findings and one Minor fixture-clarity finding. No normative defect has yet been proven that justifies amending the accepted Node Specification.
  - `NODE-L2-MAJOR-001`: heartbeat freshness equality is not represented; add 29,999 / 30,000 / 30,001 ms fixed-clock boundary cases, then verify against the normative rule.
  - `NODE-L2-MAJOR-002`: enrollment provenance needs an authority-owned externally observable acceptance predicate, not self-reported metadata or private test bookkeeping.
  - `NODE-L2-MINOR-001`: separate unchanged Node state from secret-free denied-operation audit evidence; denial must not be confused with absence of a security audit event.
- Cross-spec boundaries were checked: Security owns principals/credentials/authorization; Task and Execution own in-flight Attempt reconciliation; Capability owns capability evidence; Profile/Communication own wire-visible bindings and error mapping.
- Runtime protocol tests executed: **0**. No conformance claim or L2 award.

This batch is the first portion of the Node review only. Remaining: 48 scenarios and 22 vectors, followed by requirement-level observable predicates for 102 Mandatory Requirements and a cross-specification consistency pass.


## 8. Node L2 review — Batch 02 complete (2026-12-19)

Review artifact: `docs/reviews/node-l2-scenario-vector-audit-02.md`.

- Individually reviewed `NODE-CONF-011` through `NODE-CONF-058`: **48/48**.
- Individually reviewed `NODE-V-041` through `NODE-V-062`: **22/22**.
- Cumulative Node semantic review is now **58/58 Scenarios and 62/62 Vectors**.
- The accepted Node Specification v0.1.13 remains unchanged. The Draft Core Semantic Conformance Vectors v1.33.0 remains Draft.
- No additional normative defect was established in Batch 02. Composite-vector decomposition, concrete compatibility/error oracles, audit retention predicates and preservation of SHOULD strength are recorded as fixture-readiness follow-ups.
- The three Batch 01 findings remain Open: `NODE-L2-MAJOR-001` (heartbeat freshness equality), `NODE-L2-MAJOR-002` (authority-bound enrollment provenance), and `NODE-L2-MINOR-001` (separation of state mutation and denied-operation audit semantics).
- Runtime protocol tests executed by this semantic review: **0**. No Node L2 award or implementation-conformance claim.

Node Scenario/Vector semantic review is complete. The next Node work is requirement-level observable acceptance predicates for 102 Mandatory Requirements and corresponding executable fixtures; do not begin Capability review until this Node requirement workstream is addressed or explicitly reprioritized. PR #20 remains Open/Draft and unmerged.


## 9. Node Mandatory Requirement acceptance audit — candidate criteria complete (2026-12-19)

Index: `docs/reviews/node-l2-requirement-acceptance-index.md`.

Four review batches now define requirement-level candidate acceptance predicates for all **102/102 Node Mandatory Requirements**:

- Batch 01: NODE-REQ-001–025 (25 requirements).
- Batch 02: NODE-REQ-026–032, 034–044, 046–052 (25 requirements).
- Batch 03: NODE-REQ-053–075 excluding optional REQ-061 (22 requirements).
- Batch 04: NODE-REQ-076–077, 079–106 (30 requirements).

The audit reconciled the 106 numbered Node requirements with the 102 mandatory inventory. NODE-REQ-033, 045, 061 and 078 are optional and excluded. NODE-REQ-055 remains in the mandatory inventory because its second sentence is a MUST; its SHOULD recommendation is not upgraded. NODE-REQ-069 is mandatory for invalidation only; rotation remains SHOULD.

Each candidate criterion names the owning authority, externally observable evidence, expected result, negative/boundary behavior and applicable error/ordering semantics. Composite vectors V-041, V-042, V-043, V-045, V-046, V-050, V-051 and XSP-V-003 are decomposed into independently reportable assertions. Cross-spec ownership is explicit across Node, Security, Capability, Task, Execution, Communication/Profile and Common Error Model.

Three findings have candidate closure predicates but remain formally Open:
- `NODE-L2-MAJOR-001`: propose profile binding age `<= max_age` as fresh and `> max_age` as stale; fixed-clock 29,999 / 30,000 / 30,001 ms triad still needs machine fixture and Owner/profile acceptance.
- `NODE-L2-MAJOR-002`: authoritative control-plane admission result/event with exact NodeRef, enrollment method/action category and authority-assigned time; inventory/discovery/self-report negative cases still need machine fixture and Owner approval.
- `NODE-L2-MINOR-001`: separate authoritative state non-mutation from Security-required denied-operation audit event, using SEC-REQ-022/023/024 and declared retention; cross-spec fixture and Owner approval remain outstanding.

Current Node requirement status:
| Measure | Result |
|---|---:|
| Candidate acceptance criteria | 102/102 |
| Owner-approved criteria | 0/102 |
| Machine-readable Node requirement fixtures authored | 5 files / 144 candidate cases |
| Node protocol fixtures executed | 0 |
| Findings formally closed | 0/3 |
| Node L2 award | None |

The 102 criteria are now materialized as five machine-readable fixture files containing 154 candidate cases. Static JSON and traceability checks report 102/102 Node requirement coverage, 144 unique case IDs, and complete required fields. The consolidated acceptance JSON now has non-empty `required_observables` for all 102 Node requirements. A CI step has been added to run the harness package validator against this Node package; the latest run is pending. Next: resolve any CI validation failures, complete the cross-spec consistency review, and obtain Owner/profile acceptance before closing findings. Runtime protocol execution remains blocked by the absence of an implementation adapter exposing the accepted normative protocol surface. The Accepted Node Specification v0.1.13 remains unchanged. PR #20 remains Draft and unmerged.


## 10. Node acceptance findings closed; cross-spec review begins (2026-12-19)

Closure record: `docs/reviews/node-l2-findings-closure-01.md`.

All three original Node review findings are now **closed at acceptance-criteria and fixture-readiness level**:

- `NODE-L2-MAJOR-001`: resolved by Capability Specification §10.3 (maximum-age equality remains fresh) and MVP Profile's explicit Worker status boundary binding / MVP-CONF-011. Both generic 30-second and MVP 45-second fixed-clock triads are in the finding fixture.
- `NODE-L2-MAJOR-002`: resolved by an authority-owned control-plane admission result/event predicate bound to exact NodeRef, enrollment method/action category and authority-assigned time, plus discovery/inventory/self-report negative cases.
- `NODE-L2-MINOR-001`: resolved by separate state non-mutation and Security authorization-denial audit predicates. SEC-REQ-022/023/024 define audit authority/content/access/retention; MVP-CONF-012 supplies the 30-day retention and authorized-read boundary.

The five-file Node review package now contains **154 candidate cases** covering all **102/102 Node Mandatory Requirements**. Static traceability/schema checks pass. GitHub Actions run [50435164034](https://github.com/wangzhizhou/PACN/actions/runs/50435164034) succeeded, including the new Node package validator step. The accepted Node Specification v0.1.13 was not modified.

Closure is deliberately limited to the three acceptance/fixture-readiness findings. It does not imply Owner approval of all 102 candidate criteria, PACN protocol execution, interoperability, or an L2 award. The generated acceptance inventory still records 0/102 Owner-approved criteria and 0 Node protocol fixtures executed.

The Node cross-specification consistency audit is complete in `docs/reviews/node-l2-cross-spec-consistency-audit-01.md`. It found no cross-specification contradiction or new normative Blocker/Major. All accepted baselines remain unchanged. Remaining gates are Owner acceptance of candidate criteria, protocol execution against a real implementation, and subsequent L2 evidence review.


## 11. Node cross-specification consistency audit complete (2026-12-19)

Review artifact: `docs/reviews/node-l2-cross-spec-consistency-audit-01.md`.

The audit checked all 102 Node Mandatory Requirements against the accepted Capability, Task, Security, Execution, Communication and Common Error Model contracts, plus MVP Profile v0.1.0. It reviewed typed identity references, enrollment/credential authority, role/capability/authorization separation, host/process isolation, lifecycle/Task/Execution boundaries, scoped status and freshness, independent ordering domains, compatibility/error phase mapping, and audit/privacy/retention.

Result: **no cross-specification contradiction and no new normative Blocker/Major**. Accepted specifications remain unchanged. The audit explicitly distinguishes the MVP Profile's 45-second Worker status freshness threshold from its separate 30-second Capability resource-observation max age; the 45-second status equality rule follows Capability §10.3 as required by MVP-CONF-011.

Current Node review baseline:
| Measure | Result |
|---|---:|
| Scenario semantic review | 58/58 |
| Vector semantic review | 62/62 |
| Mandatory Requirement candidate criteria | 102/102 |
| Non-empty Node `required_observables` | 102/102 |
| Machine-readable fixture files | 5 |
| Candidate fixture cases | 154 |
| Mandatory Requirement fixture traceability | 102/102 |
| Three original acceptance/fixture findings | Closed 3/3 at design/fixture-readiness level |
| Cross-specification consistency | Complete; no new Blocker/Major |
| Owner-approved criteria | 0/102 |
| Node protocol fixtures executed against PACN implementation | 0 |
| Node L2 award | None |

The next gate is explicit Owner acceptance/rejection of the candidate criteria, followed by a real implementation adapter and execution of the required fixtures. The harness self-test and fake adapter validate the test tooling only. PR #20 remains Open/Draft and unmerged.
