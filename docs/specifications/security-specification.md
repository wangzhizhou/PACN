# PACN Security Specification

- Specification ID: PACN-SECURITY
- Version: 0.1.0
- Status: **Accepted — PACN MVP v1 baseline**
- Document class: Accepted normative specification
- Date: 2026-12-17
- Depends on: Design Foundation v1.0; Node Specification v0.1.13; Task Specification v0.1.22; Common Error Model v0.1.4
- Related specifications: Scheduling, Execution, Communication, Artifact

> This specification defines portable identity, authentication, authorization, credential, revocation and audit semantics. It does not mandate cryptographic algorithms, token formats, transport, policy language, database or deployment topology. Those choices belong to a separately reviewed protocol/deployment profile and MUST preserve these semantics.

## 1. Purpose and scope

Security establishes who or what is acting, whether an action is authorized, and the evidence by which another component can verify that authorization. It is the authority for Principal taxonomy, credential validity, authorization policy and authorization decisions.

Security does not define Node identity or lifecycle, Task/Attempt/Claim state, scheduling, executor behavior, isolation mechanisms, or artifact storage. It consumes authoritative facts from those specifications and does not redefine them.

MVP is one Administrative Domain with one logical Security Authority. Multiple active authorities, federation and cross-domain delegation are out of scope.

## 2. Normative language and identifiers

The terms MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are normative.

- `PrincipalRef` identifies a Security principal within an Administrative Domain.
- `NodeRef` identifies a Node under the Node Specification. A Node is an independent participation and authorization boundary, not a synonym for a Principal.
- `AuthorizationDecisionRef` identifies one immutable authorization decision.
- `PolicyRef` and `PolicyVersion` identify the policy used to make a decision.
- `DecisionOrder` is an authority-issued ordering identity used to resolve races; wall-clock timestamps alone do not establish order.

Identifiers MUST be stable within their declared scope and MUST NOT be reassigned to a different entity.

## 3. Principal model

**SEC-REQ-001** The core principal types MUST include Agent Principal and Service Principal. Implementations MAY define additional namespaced principal types, but MUST NOT redefine the semantics of these core types.

**SEC-REQ-002** Every Principal MUST have one stable PrincipalRef, one Administrative Domain, and an explicit lifecycle state maintained by the Security Authority. A PrincipalRef MUST NOT be reused after revocation or retirement.

**SEC-REQ-003** Node identity MUST remain defined by the Node Specification. A NodeRef MUST NOT be implicitly converted into a PrincipalRef, and possession of a Principal credential MUST NOT by itself establish Node identity or Node eligibility.

**SEC-REQ-004** An action performed by a component on behalf of another principal MUST preserve both the acting PrincipalRef and the originating PrincipalRef where applicable. Delegation MUST be explicit, scoped and independently verifiable; an intermediary MUST NOT silently replace the originating identity.

## 4. Authentication and credentials

**SEC-REQ-005** A protected operation MUST authenticate its acting principal before authorization. Authentication MUST establish the PrincipalRef, credential audience, credential validity and the authenticated request context.

**SEC-REQ-006** Credentials MUST be bound to a principal and an intended audience. A credential presented to a different audience, for a different principal, or outside its validity MUST be rejected.

**SEC-REQ-007** Credential issuance, rotation, invalidation and revocation MUST be controlled by an authorized Security Authority operation. A revoked or invalidated credential MUST NOT regain validity through reconnection, retry or local cache restoration.

**SEC-REQ-008** Credential material MUST NOT be placed in ordinary Task parameters, command-line arguments, logs, artifacts or diagnostic output. Secret delivery to an Executor is governed by SEC-REQ-015 and the Execution Specification.

**SEC-REQ-009** Authentication failure, unknown principal, invalid credential, revoked credential and authorization denial MUST remain distinguishable using the Common Error Model without disclosing secret material.

## 5. Authorization decisions

**SEC-REQ-010** Authorization MUST be evaluated for a specific principal, action, resource and scope. Authentication, network reachability, Node role, capability advertisement, task-class declaration or executor availability MUST NOT independently grant permission.

**SEC-REQ-011** Authorization MUST default to deny when the principal, policy, resource, scope or required evidence is absent, stale, contradictory, unverifiable or unsupported.

**SEC-REQ-012** An authorization decision MUST identify at least: decision reference; allow/deny outcome; acting PrincipalRef; originating PrincipalRef where applicable; action; resource reference; effective scope; audience; PolicyRef and PolicyVersion; issuance and expiry bounds; and the Security Authority's DecisionOrder. Where Node eligibility contributes to the decision, it MUST also identify the NodeRef and the Node authority's lifecycle state/revision used.

**SEC-REQ-013** A decision MUST be immutable. A policy change MUST produce a new PolicyVersion and MUST NOT silently rewrite a previously issued decision. The decision MUST be rejected if its policy version is no longer acceptable under the declared policy-supersession rules.

**SEC-REQ-014** A component consuming a decision MUST verify its authority, audience, principal, action, resource, scope, validity and policy status. An absent, expired, superseded, out-of-scope or unverifiable decision MUST NOT be treated as an allow.

## 6. Launch authorization and revocation ordering

**SEC-REQ-015** For an execution launch, Security MUST issue a decision bound to the exact launch context required by TASK-REQ-163, including TaskRef, Attempt ID, Worker NodeRef, executor and task-class definition versions, and effective scopes. The decision MUST include the exact LaunchRef as its unique launch-use identifier and MUST authorize no more than one launch.

**SEC-REQ-016** Security MUST define an authoritative ordering between principal/policy revocation and launch authorization. The decision's DecisionOrder MUST be comparable with the relevant revocation order within the same authority ordering domain. If revocation is ordered first, launch authorization MUST be denied. If the launch decision is ordered first, that decision remains valid only for its exact launch and declared validity/scope; it MUST NOT authorize a later launch.

**SEC-REQ-017** Security MUST declare a maximum validity interval for launch decisions and a verifiable consumption protocol with Execution. Consumption MUST atomically transition the decision from unused to consumed for its exact LaunchRef. Repeating the same consumption request MUST NOT authorize a second process start, and a decision already consumed for another LaunchRef MUST be rejected. A decision whose consumption outcome is uncertain MUST fail closed. An uncertain consumption or process-start outcome MUST NOT by itself justify issuing a replacement decision for the same Attempt; Task/Execution MUST first establish that the prior launch did not start or that the applicable Task retry/reconciliation semantics authorize another launch. Every authorized new launch requires a new decision and LaunchRef. A decision MUST be consumed at the observable launch gate defined by Execution. Expired or mismatched decisions MUST be rejected.

**SEC-REQ-018** Security authorization MUST use the authoritative Node lifecycle state/revision supplied by the Node authority for the relevant decision. Security MUST NOT redefine Node lifecycle or infer current eligibility from stale Worker observations.

## 7. Secrets and delegation

**SEC-REQ-019** Secret access MUST be separately authorized for the exact principal, TaskRef, Attempt, Worker NodeRef, Executor, secret reference and permitted use. A launch authorization MUST NOT implicitly authorize secret access.

**SEC-REQ-020** Secret delivery MUST be limited to the minimum value, scope and lifetime required. Secret values MUST NOT be exposed to unrelated principals or included in ordinary Task state, logs, artifacts or audit records. Implementations MUST report whether secret delivery was withheld or failed without disclosing the value.

**SEC-REQ-021** Delegated authority MUST NOT exceed the delegator's effective authority and MUST be bounded by explicit action, resource, scope, audience and validity. A task prompt or Agent instruction MUST NOT create or widen delegation.

## 8. Audit and privacy

**SEC-REQ-022** Security MUST produce attributable audit events for principal lifecycle, credential lifecycle, policy changes, authorization decisions, revocations and secret-access decisions.

**SEC-REQ-023** An audit event MUST identify the event type, acting PrincipalRef where known, target reference, outcome, policy reference/version where applicable, authority ordering identity and event time. It MUST NOT contain credential or secret values.

**SEC-REQ-024** Audit access MUST be authorized and audit data MUST be minimized. The deployment profile MUST declare retention and export behavior; absence of an audit backend MUST NOT silently convert a denied security operation into an allowed operation.

## 9. Conformance scenarios

| ID | Scenario | Expected result |
|---|---|---|
| SEC-CONF-001 | Agent Principal submits a protected operation without the required permission | Denied; authentication is not authorization |
| SEC-CONF-002 | A Service Principal credential is presented as a Node identity credential | Rejected unless Node Specification defines and authorizes a separate binding |
| SEC-CONF-003 | Credential is expired, revoked, invalidated or presented to the wrong audience | Authentication fails; no protected action occurs |
| SEC-CONF-004 | Authorization request omits principal, action, resource or required scope | Denied by default |
| SEC-CONF-005 | A decision is presented with a mismatched principal, resource, audience, scope or policy version | Decision is rejected |
| SEC-CONF-006 | Revocation is ordered before a launch authorization decision | Launch authorization is denied |
| SEC-CONF-007 | Launch decision is ordered before revocation, then replayed for another launch | Only the original exact launch may consume it; replay is rejected |
| SEC-CONF-008 | Launch decision expires before consumption, is already consumed, or its consumption response is lost and status is uncertain | Launch is denied; uncertain consumption is resolved through the same LaunchRef and MUST NOT trigger a replacement launch for the same Attempt until Task/Execution establish no prior start or retry/reconciliation semantics authorize another launch |
| SEC-CONF-009 | Worker presents stale or self-reported Node lifecycle state as authoritative | Security does not accept it as Node authority evidence |
| SEC-CONF-010 | Secret is requested without a separate exact-scope authorization | Secret delivery is denied |
| SEC-CONF-011 | Audit event is generated for a denial or revocation | Event is attributable and contains no credential/secret value |
| SEC-CONF-012 | A principal attempts to delegate broader authority than it holds | Delegation is rejected or restricted to the delegator's effective authority |

## 10. Cross-specification authority

| Concern | Authority | Security contract |
|---|---|---|
| Node identity, NodeRef, lifecycle and role assignment | Node | Consumes authoritative Node facts; does not redefine them |
| Principal taxonomy, credentials and authorization | Security | Normative authority |
| Task/Attempt/Claim lifecycle and launch context | Task | Consumes exact Task and Attempt references; does not redefine state |
| Candidate selection and Claim Authority | Scheduling | Authorization is independent of placement and claim ownership |
| Executor catalogue, launch gate and enforcement | Execution | Issues/consumes launch-bound decisions with Execution |
| Message identity, integrity and replay transport | Communication | Supplies authenticated message context; Security defines authorization semantics |
| Artifact access and integrity | Artifact | Security authorizes principal access; Artifact enforces object semantics |

## 11. Open decisions and acceptance

The following remain profile-level or implementation choices unless promoted through a reviewed revision: cryptographic algorithms, credential/token encoding, transport binding, policy language, storage technology, key custody mechanism, audit backend and exact maximum launch-decision validity interval.

The project owner accepted Security v0.1.0 as part of the PACN MVP v1 design baseline. This does not establish launch-security implementation conformance: no deployment may claim that conformance until the required Security and Execution contracts are implemented and their launch-boundary scenarios pass.
