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
