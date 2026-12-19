# PACN MVP v1 Profile Scenario Audit

- Audit ID: `pacn:mvp-v1-profile-scenario-audit`
- Revision: 0.1.0
- Profile: `pacn:mvp-protocol-v1/0.1.0`
- Baseline: owner-accepted 2026-12-18
- Scope: all 17 profile scenarios in Section 15 of the MVP Protocol Profile
- Status: P0 audit complete; first fixture batch authored; implementation execution pending

## Audit rules

Each scenario is reviewed for semantic completeness, authority ownership, externally observable outcomes, determinism and ability to execute through a black-box Adapter. A fixture marked `authored-awaiting-adapter` is a machine-readable test definition, not evidence that a PACN implementation has passed it. The fake Adapter used by the Runner self-test is never a PACN implementation.

## Scenario-by-scenario disposition

| Scenario | Review | Authority / observability | Disposition |
|---|---|---|---|
| MVP-CONF-001 | Covers valid Agent, Service and Worker certificates plus mismatched/unknown PrincipalRef and NodeRef. | Security + Node; requires real TLS 1.3/mTLS test PKI and SAN inspection. | Ready for fixture after test-PKI harness is available. |
| MVP-CONF-002 | Covers first enrollment, replay, expiry, wrong operation, same-key/same-CSR retry and same-key/different-CSR conflict. | Node + Security; certificate issuance and enrollment-record state must be observable. | Clarify retry lookup precedence: identical idempotent retry after bootstrap credential consumption must return the recorded result without treating it as a fresh credential use. The profile implies this, but the ordering should be explicit in the fixture contract. |
| MVP-CONF-003 | Covers valid, malformed, unknown-field, over-limit and expired envelopes. | Communication + Common Error Model; must prove invalid inputs do not reach application processing. | **Blocked on error binding:** exact core error category/validation phase for expired and oversized envelopes is not pinned. Keep these cases as rejection/no-processing assertions until the owning mapping is explicit; do not invent a category. |
| MVP-CONF-004 | Covers exact profile/contract match and unsupported/missing required versions. | Communication + Profile; discovery and protected-request behavior are externally observable. | First batch authored. Test sequence is discovery/version comparison followed by protected request; there is no separate negotiation operation. |
| MVP-CONF-005 | Covers exact redelivery, same Operation Key with same semantic content, and conflicting reuse. | Communication + owning operation authority; state transition count and returned prior outcome are observable. | First batch authored. The fixture binds TaskSubmit's envelope Operation Key to payload idempotency_key and includes concurrent identical/conflicting submissions. TASK-REQ-152 defines typed semantic equality; TASK-REQ-153 defines atomic key binding and linearization. |
| MVP-CONF-006 | Covers revocation on an already-open TLS connection and Security status outage. | Security Authority; requires controlled administrative revocation and fault injection, then a new protected request on the same connection. | Ready after the test environment exposes deterministic revoke/outage controls. Never substitute a cached-status mock as conformance evidence. |
| MVP-CONF-007 | Covers SHA-256, exact declared length, exact 1 GiB maximum and one byte over. | Artifact Authority; upload completion and published ArtifactRef are observable. | Ready with streamed test content. The over-limit case should be rejected from declared length before accepting the body; the exact-limit positive case requires a bounded integration environment and must not allocate an in-memory 1 GiB buffer. |
| MVP-CONF-008 | Covers interrupted upload, transfer-state query, confirmed abort, completed transfer and unknown state. | Artifact Authority; Transfer ID state and ArtifactRef are observable. | Ready. The profile disables resumable transfer: interruption aborts; confirmed-aborted retry uses new Transfer and Artifact IDs; unknown state blocks replacement. |
| MVP-CONF-009 | Covers strict FIFO, no head skipping, candidate filtering and deterministic tie-break. | Scheduling Authority + Task Authority; queue sequence, decision record and selected NodeRef are observable. | **Clarify comparator:** specify canonical NodeRef byte ordering as a tuple of canonical lowercase UUIDv7 bytes (administrative_domain_id, then node_id), rather than relying on an unspecified serialized-object ordering. |
| MVP-CONF-010 | Covers the two pinned Executors, unknown Executor and unavailable enforcement controls. | Execution Authority / Worker; pre-launch rejection and process-start evidence are observable. | Requires a controlled Worker test host. A JSON-only fake cannot prove OS isolation, resource enforcement, process-tree containment or network-egress denial. The fixture must require enforcement evidence or an explicit pre-launch rejection, not self-reported capability. |
| MVP-CONF-011 | Covers CPU/memory below/equal/above class budgets, Capability age 29,999/30,000/30,001 ms and Node status age 44,999/45,000/45,001 ms. | Capability + Node + Scheduling; deterministic authority time and eligibility decision are observable. | First batch authored. Boundary interpretation is pinned: Capability age equality is fresh; Node status is stale at 45,000 ms. |
| MVP-CONF-012 | Covers audit event attribution, secret minimization, authorized access and 30-day retention. | Security Authority; retention and authorization are observable only through an authorized audit administration interface. | Requires out-of-band administrative test adapter; ordinary profile operations must not expose audit inventory. |
| MVP-CONF-013 | Covers missing/expired/unauthorized/corrupt inputs at LaunchGate and output from a superseded Attempt. | Artifact + Security + Execution + Task; launch evidence and authoritative Task state are observable. | Clarify that a stale Attempt's bytes may exist as an unaccepted/orphan Artifact, but MUST NOT become the authoritative Task output or terminal Task result. Fixture must assert both separately. |
| MVP-CONF-014 | Covers unauthenticated discovery over TLS server authentication, server SAN equality, exact versions/endpoints and absence of protected disclosure. | Communication + Security; TLS handshake, discovery JSON and response data are observable. | Ready; requires a TLS test server and certificate SAN verifier. |
| MVP-CONF-015 | Covers poll retry, claim-accept retry, renewal, expiry equality and stale generation. | Task Authority; assignment/Claim identity, generation and authority timestamps are observable. | First batch authored. The exact expiry case is evaluated at 80,000 ms after a successful renewal at 20,000 ms (60-second renewed lease), not at the original lease expiry. |
| MVP-CONF-016 | Covers contiguous event sequences, identical redelivery, conflicting IDs/sequences, stale generation and append-only reconciliation heads. | Task Authority; accepted Task state, event sequence and reconciliation head are observable. | Ready. Include both identical and conflicting payload reuse for the same event_id and stale/branched expected_head_record_id. |
| MVP-CONF-017 | Covers idle, active, cancellation-pending and unresolved/lost Worker polls. | Task Authority + Execution; poll response and positive process-stop evidence are observable. | Ready. Cancellation completion must be tied to positive process-stop evidence; otherwise the state remains unknown/lost and no replacement assignment is issued. |

## P0 findings

1. **F-001 — Envelope expiry/size error mapping is underspecified.** MVP-CONF-003 names rejection outcomes but does not pin exact Common Error Model category/phase for expired and over-limit envelopes. Do not hard-code guessed categories in fixtures.
2. **F-002 — NodeRef tie-break encoding needs a canonical definition.** MVP-CONF-009 says canonical byte ordering but does not define the tuple/byte representation sufficiently for independent implementations.
3. **F-003 — Enrollment idempotency precedence should be explicit.** MVP-CONF-002 must make clear that a recorded identical retry is resolved before treating the bootstrap credential as a new use.
4. **F-004 — Security/Execution assertions need privileged evidence sources.** MVP-CONF-010 and MVP-CONF-012 cannot be proven by a fake protocol Adapter; they require isolated Worker and administrative test interfaces.
5. **F-005 — Stale Attempt output acceptance needs two separate assertions.** MVP-CONF-013 must distinguish Artifact object creation from acceptance as the authoritative Task output.

These findings are bounded profile/fixture clarifications. They do not justify adding new architecture or a new general-purpose specification. Resolve F-001/F-002/F-003/F-005 through targeted profile text/schema updates before claiming those scenarios fully audited. F-004 is a test-environment prerequisite.

## First executable-fixture batch

The following machine-readable fixtures are authored under `fixtures/mvp-v1/profile/` and included in `fixtures/mvp-v1/package.json`:

- MVP-CONF-004 — exact profile and contract negotiation.
- MVP-CONF-005 — duplicate request and Operation Key.
- MVP-CONF-011 — Capability and Node freshness boundaries.
- MVP-CONF-015 — Worker poll, Claim idempotency, renewal and expiry.

The package pins the full 536 mandatory requirement IDs and exact nine-contract set, but contains only four of the planned profile fixtures. The Runner must therefore report `incomplete`, never `conformant`, until all mandatory coverage is present. These fixtures are awaiting a real PACN black-box Adapter and have not been executed against an implementation.

## Exit criteria for P0

- [x] All 17 profile scenarios reviewed individually.
- [x] Authority and observable evidence identified for every scenario.
- [x] First four machine-readable profile fixtures authored.
- [ ] Resolve F-001, F-002, F-003 and F-005 with narrowly scoped normative changes.
- [ ] Define and validate the black-box fixture Adapter contract against a real PACN implementation.
- [ ] Run the first batch against an implementation; retain incomplete status for uncovered requirements.


## Candidate clarification revision — Profile 0.1.1 (Draft, not accepted)

The accepted Profile 0.1.0 and its schema remain unchanged. A separate candidate revision and schema have been added for review:

- `docs/specifications/mvp-protocol-profile-0.1.1-draft.md`
- `docs/schemas/mvp-protocol-v1-0.1.1.schema.json`
- `docs/conformance/mvp-v1-profile-0.1.1-case-matrix.json` (draft case matrix; not executable by the current harness)

Candidate disposition:

| Finding | Candidate clarification | Current status |
|---|---|---|
| F-001 | Exact malformed/expiry/size/unsupported/integrity/replay and Message ID collision outcomes | Drafted; schema references validated; executable fixture translation pending |
| F-002 | NodeRef tuple comparison over canonical UUIDv7 network-order octets | Drafted; comparator boundary cases recorded |
| F-003 | TLS peer validation, envelope/contract checks, current certificate status, idempotency lookup, then atomic one-time EnrollmentRef consumption | Drafted; concurrent race cases recorded |
| F-004 | Trusted OS/process/network evidence and independently read Security audit evidence | Still blocked on a controlled privileged test host and authoritative audit reader |
| F-005 | ArtifactReservation versus published ArtifactRef versus Task-Authority-accepted output | Drafted in Profile and candidate schema; two-stage race cases recorded |
| F-007 | Exact size, concurrency and transfer-duration reference/equality/release boundaries | Drafted; boundary cases recorded |

The candidate case matrix is explicitly marked `runner_compatible: false`; it is not execution evidence. The candidate Profile 0.1.1 has not been accepted and is not active protocol authority.
