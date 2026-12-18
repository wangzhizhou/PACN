# PACN MVP v1 L2 Semantic Audit Method and Findings

- Audit ID: `PACN-MVP-V1-L2-SEMANTIC-AUDIT`
- Revision: 0.1.0
- Date: 2026-12-19
- Status: **In progress — no L2 award**
- Normative baseline: `0f8bee1ab17f47143dbddb62bc92f35e90875902`
- Accepted profile baseline: `pacn:mvp-protocol-v1/0.1.0`
- Candidate profile: `pacn:mvp-protocol-v1/0.1.1` (Draft; not accepted)
- Scope: 9 normative specifications, 303 specification scenarios, 17 Profile scenarios, 379 semantic vectors, 536 Mandatory Requirements.

## 1. Decision rule

This audit evaluates whether an independent implementer can derive one interoperable externally observable behavior from the normative contract without relying on author intent, private implementation details, or unstated assumptions.

No L2 claim is made until every in-scope scenario and vector has an individual disposition, every Mandatory Requirement has a deterministic acceptance criterion, and all Blocker/Major findings are closed against a pinned accepted baseline. A structurally complete traceability graph is necessary but not sufficient.

## 2. L2 review dimensions

Each Scenario and Vector is reviewed against the dimensions below. A dimension may be marked `N/A` only with a short reason tied to the scenario's scope.

| Dimension | Required review question |
|---|---|
| Actor and authority | Is the acting principal/Node and the state authority explicit? Are ownership boundaries preserved? |
| Preconditions | Are initial states, required evidence and relevant versions explicit? |
| Trigger and action | Is the input/event sequence precise enough to reproduce? |
| Linearization and concurrency | Is the authoritative commit point identified where operations can race? Are duplicate/concurrent requests deterministic? |
| State transition | Are permitted and forbidden transitions explicit, including stale/superseded generations? |
| Observable outcome | Can a black-box test distinguish pass, reject, incomplete, and uncertain outcomes without private state? |
| Error semantics | Is the exact core category, phase, detail binding and profile HTTP status determinable where an error is observable? |
| Time and boundaries | Are clock source, interval inclusivity, equality behavior, expiry, timeout and ordering rules explicit? |
| Retry and idempotency | Are key scope, semantic equality, retention, replay order and uncertain-result handling explicit? |
| Security and disclosure | Are authentication, authorization, revocation ordering, audience, secret handling and non-disclosure boundaries testable? |
| Extension behavior | Are unknown required/optional fields and unsupported versions handled deterministically? |
| Evidence quality | Does the proposed evidence come from the authority that owns the fact, rather than a fake Adapter or self-reported assertion? |
| Traceability | Does the Scenario/Vector exercise the linked Requirement statement, and does the planned fixture assert its actual normative outcome? |

## 3. Severity and closure rules

- **Blocker:** two independent implementations can reasonably produce different externally observable behavior, or the required authority/security boundary cannot be verified.
- **Major:** a required input, state transition, error, timing/retry boundary, or observable result is underspecified enough to cause incompatible behavior or an untestable Mandatory Requirement.
- **Minor:** ambiguity is bounded and does not alter protocol behavior or the ability to determine conformance; it still receives a documented disposition.
- **Editorial:** wording/structure only; no semantic change.

A Blocker or Major closes only when:
1. the owning normative document or profile contains the precise rule;
2. the schema is consistent where the rule is wire-visible;
3. the Scenario and Vector specify positive and negative/boundary cases;
4. the Requirement acceptance criterion and traceability links are updated;
5. a machine-readable fixture is authored where the harness can represent the behavior; and
6. the change is reviewed under the correct version/acceptance process.

A test-environment prerequisite is not closed by replacing real evidence with a fake. If the required trusted environment is unavailable, the finding remains open and the related scenario remains blocked.

## 4. Mandatory Requirement acceptance standard

Each of the 536 Mandatory Requirements must have a requirement-level acceptance record with:

- the exact normative statement and source version;
- one or more observable acceptance predicates;
- the actor and authority whose behavior is being tested;
- explicit preconditions and relevant state;
- exact expected state/result/error, including phase and profile HTTP mapping when applicable;
- applicable time, concurrency, retry, revocation, and boundary conditions;
- evidence source and why that source is authoritative;
- positive and negative fixture case references;
- an explicit N/A reason for any non-applicable dimension.

A Requirement is not objectively accepted merely because it has a Scenario ID, Vector ID, or planned fixture ID. The acceptance predicate must distinguish a conforming result from at least one plausible non-conforming implementation.

## 5. Verified inventory

| Item | Count | Current meaning |
|---|---:|---|
| Normative Requirements | 544 | 536 Mandatory + 8 Optional |
| Mandatory Requirements | 536 | Full required conformance set |
| Specification Scenarios | 303 | Unique IDs across nine specifications |
| Profile Scenarios | 17 | MVP Profile binding cases |
| Semantic Vectors | 379 | Human-readable vector inventory in the fixture plan |
| Planned fixtures | 320 | 303 specification + 17 Profile scenario records |

The inventory was cross-checked against the nine specification files, `core-semantic-test-vectors.md`, and `mvp-v1-fixture-plan.json`. This is an inventory check, not a semantic pass.

## 6. Initial confirmed findings

The five Profile P0 findings remain the initial Blocker/Major closure queue. The first full scenario/vector review batch also found one cross-specification status contradiction:

| Finding | Scenario | Required closure | Status |
|---|---|---|---|
| F-001 | MVP-CONF-003 | Exact malformed/expiry/size/unsupported/integrity/replay and Message ID collision outcomes, including pre-HTTP TLS failure | Draft clarification in Profile/schema 0.1.1; consistency checks passed; executable fixture translation pending |
| F-002 | MVP-CONF-009 | Canonical NodeRef comparator defined over two 16-octet UUIDv7 values | Draft clarification in Profile 0.1.1; boundary vectors pending |
| F-003 | MVP-CONF-002 | Certificate authentication/revocation before idempotency lookup; same-key retry before consumed-credential rejection; atomic consume/result record | Draft clarification in Profile 0.1.1; concurrency fixture pending |
| F-004 | MVP-CONF-010 / 012 | Trusted external OS/process/network enforcement and authoritative audit evidence | **Open — requires controlled privileged test environment** |
| F-005 | MVP-CONF-013 | Separate Artifact object/transfer/publication state from Task Authority accepted-output state | Draft clarification in Profile/schema 0.1.1; ArtifactReservation split added; race fixture translation pending |
| F-006 | COMM specification status | Header marked Accepted while final Change Control text called the specification Draft | Corrected on the review branch; editorial/status contradiction only |
| F-007 | MVP-CONF-007 / ART-CONF-005 | Artifact transfer size, concurrency and duration limits lacked exact active interval, duration origin and equality/release rules | Clarified in Profile 0.1.1 Draft; boundary case matrix added; not yet accepted or executed |
| F-008 | Nine-specification status text | Seven accepted specifications retained contradictory Draft status/acceptance statements; Communication and Artifact had related stale text | Corrected on review branch against the explicit 2026-12-18 owner acceptance record; no normative version change |
| F-009 | TASK-REQ-023 / TASK-V-036 | Task idempotency expiry behavior was not explicit after the Profile's 24-hour minimum retention window | Clarified in Profile 0.1.1 Draft and TASK-V-036; case matrix added; not yet accepted or executed |

### F-001 — error binding

The current accepted 0.1.0 Profile does not bind expiry and generic control-message size excess to exact Common Error Model outcomes. The draft 0.1.1 proposal distinguishes malformed input, expired message, message-size limit, and unsupported required semantics. The 0.1.0 accepted baseline remains unchanged.

### F-002 — deterministic NodeRef order

The draft 0.1.1 proposal compares the tuple of canonical UUIDv7 octets in network order: Administrative Domain ID first, then Node ID, lexicographically as unsigned bytes. JSON serialization, display text, locale and host endianness are excluded.

### F-003 — enrollment authorization/idempotency race

The draft 0.1.1 proposal revalidates the presented certificate and current revocation state on every delivery, then checks the recorded operation outcome before treating the single-use EnrollmentRef as unused. Same key/same semantic request returns one recorded result; same key/different semantic request conflicts; a new key cannot reuse a consumed EnrollmentRef. The envelope freshness check still precedes idempotency lookup.

### F-004 — evidence provenance

The protocol Adapter cannot be the authority for OS enforcement, process-start/stop evidence, network-egress policy, or audit-store contents. The fixture requires an independently controlled test controller and an independently authenticated audit reader. Until that environment exists, F-004 remains open.

### F-005 — Artifact versus Task authority

The draft 0.1.1 proposal separates Artifact creation/transfer/publication from Task Authority acceptance of output references. Only Task-Authority-accepted references may appear as authoritative Task outputs or satisfy Task success. A stored immutable Artifact may remain orphaned after its Attempt is superseded, but it cannot become the Task result.

## 7. First completed L2 review batch — Communication

- 10/10 Communication scenarios individually reviewed.
- 26/26 Communication vectors individually reviewed.
- Review artifact: `docs/reviews/communication-l2-scenario-vector-audit.md`.
- The review identified explicit Message ID collision and TLS integrity/replay mapping gaps; these are proposed in Profile 0.1.1 Draft and are not yet active protocol authority.
- The Communication specification's contradictory final Draft-status sentence was corrected on this branch to match its Accepted header. This does not alter protocol semantics.

## 8. Version governance

The accepted `pacn:mvp-protocol-v1/0.1.0` Profile and `mvp-protocol-v1.schema.json` are not modified by this audit. The clarification candidate is a separate Draft document and schema:

- `docs/specifications/mvp-protocol-profile-0.1.1-draft.md`
- `docs/schemas/mvp-protocol-v1-0.1.1.schema.json`

The candidate is not active protocol authority. Its schema, Profile text, fixture package, and all 17 Profile scenarios must be cross-checked before owner acceptance. If any proposal changes accepted semantics rather than constraining ambiguity, it requires an explicit semantic revision decision; it must not be silently backported.



## 9. Second completed L2 review batch — Artifact

- 13/13 Artifact scenarios individually reviewed.
- 40/40 Artifact vectors individually reviewed.
- Review artifact: `docs/reviews/artifact-l2-scenario-vector-audit.md`.
- F-005 now distinguishes ArtifactReservation, published ArtifactRef, and Task-Authority-accepted output in the candidate schema/profile.
- New Major finding F-007 covers exact Artifact size, concurrency and transfer-duration boundaries; candidate profile and case matrix updated.

## 10. Third targeted review — Task idempotency expiry

- Reviewed TASK-REQ-021–024, TASK-REQ-152–153, TASK-CONF-002/003, and TASK-V-036.
- Found F-009: the Profile guaranteed at least 24 hours of idempotency retention but did not state client behavior after that minimum window.
- Profile 0.1.1 now defines the guaranteed window, behavior while a record remains retained, and prohibits automatic retry of an uncertain submission after the window. A new logical submission requires an explicit submitter decision and a new Operation Key.
- Updated TASK-V-036 and added cross-specification case definitions. This targeted review is not a complete Task L2 audit.

## 11. Full audit progress

| Workstream | Status |
|---|---|
| Structural inventory of 303 Scenarios / 379 Vectors | Verified |
| Individual L2 review of 303 Scenarios | 23 reviewed (Communication 10 + Artifact 13); 280 remaining |
| Individual L2 review of 379 Vectors | 66 reviewed (Communication 26 + Artifact 40); 313 remaining |
| Profile P0 review | F-001–F-003 and F-005 have draft clarifications; F-004 remains environment-blocked; F-007/F-009 are additional Major findings with draft clarifications |
| Requirement-level acceptance criteria for 536 Mandatory Requirements | Inventory created; 536/536 have vector-derived candidate predicates; 72 reviewed candidates, 464 pending; 0 owner-approved |
| Blocker/Major closure across all nine specifications | Not complete; F-004 remains environment-blocked; F-007 and F-009 added |
| Formal protocol-surface CONF-004 implementation evidence | 0 |
| Second independent implementation | Not started |
| Bidirectional interoperability evidence | 0 |

No L2, full conformance, or L3 claim is made by this audit.


## 7. Task / Node / Capability review progress (2026-12-19)

A dedicated progress record was added at [Task / Node / Capability L2 review progress](task-node-capability-l2-review-progress.md), based on branch head `17955cf73f9e63827708d0f089e9b361aed3a73c`.

The inventory cross-check covers:
- Task: 117 scenarios, 84 vectors, 165 Mandatory Requirements.
- Node: 58 scenarios, 62 vectors, 102 Mandatory Requirements.
- Capability: 55 scenarios, 51 vectors, 97 Mandatory Requirements.

The eight requirement IDs absent from the Mandatory acceptance-criteria inventory are all Optional and correctly marked `optional_not_required` in the execution traceability record; they are not missing Mandatory criteria.

A confirmed acceptance-readiness gap remains: all 364 Mandatory Requirement records across these three specifications have empty `required_observables` arrays. Candidate vector-derived predicates therefore cannot yet be treated as executable acceptance criteria. This is tracked as a Major acceptance-readiness gap, with no claim that the normative requirements themselves are all defective.

The inventory/cross-reference pass is complete; the individual semantic L2 dispositions for all 230 scenarios and 197 vectors remain in progress. No L2 award is made.


## 8. Task focused semantic review batch 1 (2026-12-19)

See [Task L2 focused semantic review 01](task-l2-focused-semantic-review-01.md).

The Task Specification inventory contains 117 scenarios and 84 Task semantic vectors. The first focused fixture batch represents 62 scenarios and 37 vectors across Attempt aggregation, retry/reconciliation/idempotency, deadline/lease, launch authorization and Artifact/Task authority boundaries. Five machine-readable fixture files contain 52 cases and reference 77 Mandatory Task Requirements.

The Requirement Execution Traceability artifact now records the five new fixture files as authored but not executed. Current totals across review packages:
- 9 authored machine-readable fixture files;
- 99 Mandatory Requirements linked to authored fixtures;
- 94 authored but not executed;
- 5 local harness semantic passes (not protocol-surface evidence);
- 437 Mandatory Requirements still planned only;
- 0 Mandatory Requirements with normative protocol-surface implementation evidence.

The acceptance-criteria inventory now has candidate observable definitions for 77 Task Mandatory Requirements; none is owner-approved. A Major cross-authority ordering issue remains open for Node lifecycle changes racing the Execution LaunchGate. F-005 remains open pending Profile 0.1.1 acceptance and execution of the Artifact/Task authority fixture.

This is focused progress only. The remaining 55 Task scenarios and 47 Task vectors are not yet covered by this batch. No Task L2 award, full-conformance claim, or L3 interoperability claim is made.
