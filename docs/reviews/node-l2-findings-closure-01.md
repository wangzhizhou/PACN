# Node L2 Finding Closure — Acceptance and Fixture Readiness

- Audit ID: PACN-NODE-L2-FINDINGS-CLOSE-01
- Date: 2026-12-19
- Normative baselines: Node Specification v0.1.13, Capability Specification v0.1.8, Security Specification v0.1.0, Common Error Model v0.1.4, MVP Protocol Profile v0.1.0
- Closure scope: Requirement/fixture design findings from Node Scenario/Vector Batch 01
- Disposition: **All three findings closed at acceptance-criteria and fixture-readiness level.**
- Explicit limitation: This does not constitute implementation conformance, interoperability evidence, or an L2 award.

## 1. NODE-L2-MAJOR-001 — heartbeat freshness equality

**Disposition: Closed — deterministic boundary oracle and fixture companions are now defined.**

The Node Specification requires configurable heartbeat freshness thresholds and an Unknown status when evidence is stale; it does not mandate a universal duration. The cross-specification binding resolves the equality rule:

- Capability Specification §10.3 states that when an applicable `max_age_ms` exists, evidence is stale only when elapsed age is greater than the maximum; equality remains fresh.
- MVP Protocol Profile's Worker status binding sets a 45-second stale threshold.
- MVP-CONF-011 explicitly states that Node status boundary equality follows the Capability freshness rule.

The Node fixture now contains two independent fixed-clock triads:
- Generic Node vector boundary: 29,999 / 30,000 / 30,001 ms.
- MVP Worker status boundary: 44,999 / 45,000 / 45,001 ms.

Expected result for both triads: age at or below the configured maximum remains fresh; age above the maximum is stale and yields Unknown for the affected scope. Administrative lifecycle remains unchanged. No universal Node timeout is introduced.

Evidence:
- `fixtures/node-l2-review/finding-closure-candidates.json`
- Cases `node-major-001-freshness-29999ms`, `node-major-001-freshness-30000ms`, `node-major-001-freshness-30001ms`
- Cases `node-major-001-mvp-status-44999ms`, `node-major-001-mvp-status-45000ms`, `node-major-001-mvp-status-45001ms`
- Normative/profile sources: Capability §10.3; MVP Profile Worker status binding and MVP-CONF-011.

No Node Specification amendment is required.

## 2. NODE-L2-MAJOR-002 — enrollment provenance authority binding

**Disposition: Closed — authority-owned observable and positive/negative fixture cases are defined.**

The acceptance oracle is an authorized administrative read of the authoritative control-plane admission result/event, not a Node self-report, inventory adapter assertion, or fixture-local bookkeeping.

The positive case requires:
- exact NodeRef subject binding;
- enrollment method or administrative action category;
- authority-assigned event time;
- a control-plane admission event/result readable through an authorized administrative evidence path.

Negative cases cover discovery-only observation, inventory import, and self-asserted provenance. These cannot create authenticated Node identity or execution authority and cannot overwrite the authoritative admission provenance.

Evidence:
- Cases `node-major-002-authoritative-enrollment-provenance` and `node-major-002-reject-inventory-self-asserted-provenance` in `fixtures/node-l2-review/finding-closure-candidates.json`.
- Requirement criteria: NODE-REQ-010, NODE-REQ-011 and NODE-REQ-012 in Batch 01.

No new normative field or public disclosure requirement is added; the provenance read remains subject to authorized administrative access.

## 3. NODE-L2-MINOR-001 — denial and audit semantics

**Disposition: Closed — state and audit outcomes are separate assertions with Security-owned evidence.**

The denied administrative operation is tested in two independent dimensions:

1. Node authority: lifecycle and role projections remain unchanged after an authenticated but unauthorized actor attempts lifecycle suspension and Worker-role assignment.
2. Security/Audit authority: the authorization decision is recorded as denied, with actor/target/outcome/authority-order/time as required by SEC-REQ-022/023, and without credentials or secret values. Audit access remains authorized and retention follows SEC-REQ-024.

The selected MVP profile adds a concrete retention/readability boundary: authorized audit access can retrieve retained events for at least 30 days, while ordinary principals cannot inspect protected audit data or secrets (MVP-CONF-012).

Evidence:
- Case `node-minor-001-denial-state-and-audit-separated`.
- Case `node-minor-001-audit-access-and-30-day-retention`.
- Cross-spec sources: Security SEC-REQ-022/023/024 and MVP-CONF-012.

A denied request must never be represented as a successful mutation. Conversely, absence of a Node state mutation does not imply absence of the required Security audit event.

## 4. Fixture and validation evidence

- Package: `fixtures/node-l2-review/package.json`
- Fixture files: 5
- Candidate cases: 154
- Node Mandatory Requirement coverage: 102/102
- Case IDs: 148 unique
- Static JSON/traceability validation: pass
- GitHub Actions run: [50435164034](https://github.com/wangzhizhou/PACN/actions/runs/50435164034) — success; Node package validation step passed
- The successful run executed runner unit tests, validated the existing MVP package, validated the Node L2 review package, and executed the harness self-test package.

The Node fixture package is a semantic review package. Its actions are not protocol execution evidence; no PACN implementation adapter was invoked.

## 5. Closure boundary

The three original findings are closed as **acceptance-criteria and fixture-readiness findings**. The following are separate, still-open conformance gates:

- Owner approval of the 102 candidate acceptance criteria remains 0/102 in the generated acceptance inventory.
- Node protocol fixtures executed against a PACN implementation remain 0.
- No Node L2 award or interoperability claim is made.
- Cross-specification consistency review is complete; see `node-l2-cross-spec-consistency-audit-01.md`. No new normative Blocker/Major was found.

The Accepted Node Specification v0.1.13 remains unchanged. The review package and fixture profile remain Draft.
