# PACN Threat Model and Safe Task Execution Policy

- Document ID: PACN-SECURITY-THREAT-MODEL
- Version: 0.1.0
- Status: **Draft — not accepted**
- Document class: Cross-cutting security design
- Date: 2026-12-16
- Inputs: Design Foundation v1.0; Common Error Model v0.1.2 Draft; Node Specification v0.1.13 Draft; Capability Specification v0.1.8 Draft; Task Specification v0.1.10 Draft; Issue #4; ADR 0004 (Proposed)

> This document is a reviewable threat-model and policy draft. It does not authorize runtime implementation, remote execution, credential distribution, host configuration changes, or a technical spike. Proposed controls become normative only through owner acceptance and the applicable Specifications.

## 1. Purpose and decision boundary

PACN coordinates heterogeneous compute participants across administrative and host boundaries. A Worker that accepts remotely submitted work is a security boundary: a compromised client, malicious task input, or compromised Worker must not obtain unrestricted authority over the administrative domain or other Nodes.

This document identifies assets, actors, trust boundaries, abuse cases, baseline mitigations, and a conservative initial task-execution policy. It informs Node, Capability, Task, Security, Execution, Communication, and Artifact specifications; it does not replace them.

The document is product-level security design. It does not mandate a programming language, database, transport, operating system, container runtime, or deployment topology.

## 2. Security objectives

PACN SHOULD be designed to preserve:

1. **Identity integrity** — a participant cannot impersonate another Node, Service Principal, or Agent Principal.
2. **Authorization integrity** — authentication, network reachability, role assignment, capability advertisement, and task submission do not independently grant execution authority.
3. **Execution containment** — a task receives only the executor, inputs, resources, filesystem access, and network access explicitly authorized for it.
4. **Credential confidentiality** — credentials and secrets are not exposed through task inputs, process arguments, logs, artifacts, or diagnostic output.
5. **Cross-Node isolation** — compromise of one Node or task does not silently confer authority over co-resident Nodes or the administrative domain.
6. **Availability protection** — resource exhaustion, oversized output, task floods, and retry storms are bounded.
7. **Outcome integrity** — replay, duplicate claims, disconnection, and uncertain completion cannot silently cause unsafe duplicate side effects.
8. **Auditability and privacy** — security-relevant administrative actions are attributable while audit data is minimized and retained under an explicit policy.

## 3. Assets and security impact

| Asset | Examples | Security impact if compromised |
|---|---|---|
| Node identity | Node ID, enrollment provenance, identity credentials | Impersonation, unauthorized participation, policy bypass |
| Principal identities | Agent/client and service principals | Unauthorized task submission or administrative action |
| Administrative policy | Role assignments, trust decisions, executor permissions, quotas | Domain-wide privilege escalation |
| Task data | Task definition, parameters, source repository, inputs and outputs | Code execution, data disclosure, integrity loss |
| Worker host | OS account, processes, workspace, local files and devices | Host compromise, persistence, lateral movement |
| Credentials and secrets | API tokens, signing keys, repository credentials | Account takeover, supply-chain compromise |
| Artifacts | Build outputs, logs, caches, intermediate files | Data exfiltration, malicious content propagation |
| Availability | CPU, memory, disk, process slots, network and control-plane capacity | Denial of service and operational instability |
| Audit records | Enrollment, authorization, execution and administrative events | Loss of accountability or privacy exposure |

## 4. Threat actors and untrusted inputs

Threat actors include:

- A malicious or compromised Agent/client principal.
- A legitimate Agent manipulated by prompt injection or malicious instructions.
- A malicious task submitter with limited but valid permissions.
- A malicious repository, build script, dependency, plugin, archive, or generated artifact.
- A compromised or malicious Worker.
- An attacker who has stolen, replayed, or incorrectly obtained credentials.
- A malicious or compromised co-resident process or Node.
- An external network attacker able to observe, modify, replay, or disrupt traffic.
- An administrator or automation identity acting outside its intended scope.

The following MUST be treated as untrusted unless independently validated and authorized: task descriptions, parameters, repository contents, dependency metadata, scripts, filenames, archive paths, environment values, artifacts, capability advertisements, Node self-reported metadata, and Agent-generated instructions.

## 5. Trust boundaries

| Boundary | Trust rule | Required security consequence |
|---|---|---|
| Agent/client → PACN control plane | Client identity is not Node identity | Authenticate the client principal and authorize each requested action |
| Control plane → Node | Registration and network reachability are not execution permission | Bind messages to the intended Node and enforce lifecycle/trust policy |
| Control plane → Worker executor | A Worker role is not unrestricted code execution | Authorize task class, executor, inputs, resource limits and scope separately |
| Task → host OS | Task content is untrusted | Use an approved executor and a constrained execution context |
| Task → filesystem/workspace | Paths and archives are attacker-controlled | Enforce workspace boundaries, safe path handling and cleanup |
| Task → network | Egress can expose secrets or enable lateral movement | Default-deny or narrowly allowlist egress according to task policy |
| Worker → co-resident Node | Same host does not imply shared authority | Separate credentials, processes, OS permissions and policy; assess host-level compromise |
| Worker → artifact store | Artifacts may contain secrets or malicious content | Authorize reads/writes and apply size, type, retention and access controls |
| Logs/telemetry → operators or clients | Logs may contain sensitive data | Redact secrets and restrict access and retention |

A Node is an independent PACN participation and authorization boundary as defined by the Node Specification. That logical boundary does not, by itself, prove operating-system isolation between co-resident Nodes. A deployment MUST document the actual isolation strength and residual shared-host risk.

## 6. Threat analysis and baseline mitigations

| ID | Threat / abuse case | Impact | Baseline mitigation | Owning specification |
|---|---|---|---|---|
| SEC-THR-001 | Forged or substituted Node identity | Impersonation and unauthorized Worker admission | Enrollment provenance; credential-to-Node binding; reject identity substitution; explicit recovery and revocation | Node, Security |
| SEC-THR-002 | Stolen, leaked or replayed credentials | Unauthorized access and persistence | Credential protection, scoped credentials, rotation/invalidation, replay-resistant authentication, secret redaction | Security, Communication |
| SEC-THR-003 | Compromised Agent submits privileged work | Remote code execution or data access | Distinct Agent Principal; per-action and per-task authorization; no implicit admin or Node authority | Security, Task |
| SEC-THR-004 | Prompt injection or malicious task instructions | Policy bypass through Agent-generated task content | Treat generated content as untrusted; policy enforcement outside the model; executor allowlist and explicit parameter validation | Security, Task, Execution |
| SEC-THR-005 | Malicious repository/build script/dependency hook | Arbitrary code execution and supply-chain compromise | No arbitrary-shell default; isolated workspace; approved executor; dependency and source trust policy; no ambient credentials | Execution |
| SEC-THR-006 | Worker compromise or malicious Worker | Host compromise, false reports, lateral movement | Least privilege, short-lived scoped credentials, independent authorization, monitoring and revocation; treat Worker reports as untrusted observations | Security, Execution |
| SEC-THR-007 | Lateral movement between co-resident Nodes | Cross-Node data and authority compromise | Separate Node credentials and OS principals; isolate workspaces and IPC; do not treat process separation alone as sufficient | Security, Deployment Profile |
| SEC-THR-008 | Credential exposure through environment, arguments, logs or artifacts | Credential theft and downstream compromise | Avoid secrets in command-line arguments; controlled secret injection; redaction; output and artifact scanning; scoped access | Security, Execution, Artifact |
| SEC-THR-009 | Resource exhaustion or task flood | Worker or control-plane denial of service | Per-principal and per-task quotas; bounded concurrency, time, memory, disk, process count and output; admission control | Task, Scheduling, Execution |
| SEC-THR-010 | Network egress abuse or data exfiltration | Secret leakage and lateral movement | Deny-by-default or task-specific egress policy; no assumption that private-network membership is sufficient | Security, Execution |
| SEC-THR-011 | Duplicate delivery, replay or duplicate task claim | Repeated side effects | Task identity, claim/lease rules, replay protection, idempotency or explicit no-retry policy | Task, Communication |
| SEC-THR-012 | Worker disconnects during side effects | Unknown completion and unsafe retry | Represent uncertain outcome; reconcile before retry; do not promise exactly-once execution without a defined mechanism | Task |
| SEC-THR-013 | Malicious artifact, archive traversal or oversized output | Workspace escape, data overwrite, storage exhaustion | Safe extraction, path normalization, type/size limits, immutable references and access checks | Artifact, Execution |
| SEC-THR-014 | Unauthorized role/capability self-advertisement | Privilege escalation or false scheduling decisions | Policy-controlled role assignment; capability provenance; advertisement never grants authority | Node, Capability, Security |
| SEC-THR-015 | Audit tampering or excessive audit collection | Loss of accountability or privacy exposure | Restricted append-oriented audit access where supported; event attribution; data minimization and retention policy | Security, Observability |

No threat is considered mitigated merely because a private overlay network, authenticated connection, container, or trusted Agent is present. Controls must be applied at the relevant identity, authorization, execution, resource, and data boundaries.

## 7. Conservative initial task-execution policy (proposal)

The following is a proposed V1 baseline for review, not an accepted task catalogue.

### 7.1 Permitted by default

- Non-executing discovery and status queries within authorized visibility.
- Read-only capability and resource observations from authenticated Nodes.
- Bounded metadata operations explicitly authorized by policy.
- Task types handled by a specifically registered, allowlisted executor whose inputs and side effects are defined.
- Build, test, media, or other compute tasks only when their executor, source/input trust assumptions, filesystem scope, network access, resource limits, and output behavior have been explicitly reviewed for the deployment profile.

### 7.2 Prohibited by default

- Generic arbitrary shell, command-string, or unrestricted script execution.
- Privileged OS operations, administrator/root access, or modification of host security settings.
- Access to host credentials, browser profiles, password stores, SSH agents, signing keys, or unrelated user files.
- Unrestricted filesystem access outside the task workspace and explicitly authorized resources.
- Unrestricted network egress, port scanning, lateral movement, or access to control-plane administration endpoints from task sandboxes.
- Persistent background processes, startup hooks, scheduled tasks, or self-installing agents created by an ordinary task.
- Unbounded process creation, resource consumption, output, artifact size, or task duration.
- Distribution of real long-lived credentials to untrusted tasks.
- Automatic retry of non-idempotent side effects after uncertain completion.

An explicit future policy may permit a restricted form of a currently prohibited task class, but it must define the authorization, executor, isolation, audit, limits and failure semantics. A task prompt or Agent instruction cannot override this policy.

## 8. Execution isolation requirements

The security contract must distinguish logical Node boundaries from actual execution isolation.

A conforming execution design SHOULD define, for each executor and platform:

- The OS principal and effective privileges used.
- Whether execution is native, sandboxed, virtualized, or containerized.
- Workspace creation, mount/access boundaries and cleanup behavior.
- Process-tree tracking, termination and orphan handling.
- CPU, memory, disk, process-count, duration and output limits.
- Environment-variable inheritance and secret injection rules.
- Network egress and local-network access.
- Artifact input validation and output publication.
- Residual risks when the platform cannot enforce a requested control.

A container is not a universal security guarantee. Container availability, kernel sharing, privilege configuration, filesystem mounts, device access and network policy affect isolation. Native macOS, Windows and Linux execution have different controls and must not be described as equivalent without evidence.

If a platform cannot enforce the isolation level required by a task class, the implementation MUST reject that task class on that platform or require a separately reviewed deployment exception. It MUST NOT silently downgrade isolation.

## 9. Platform-specific design questions

These questions require explicit answers in an Execution Specification or deployment profile; this document does not claim platform parity.

| Platform | Design concern to resolve |
|---|---|
| Linux | User namespaces, cgroups, namespaces, seccomp/LSM availability, container privilege and filesystem/network restrictions |
| Windows | Restricted tokens or service accounts, Job Objects, filesystem ACLs, process-tree control, and the selected sandbox/container model |
| macOS | App Sandbox and entitlement constraints, service-account limitations, native developer-tool requirements, and the absence of a universal container-equivalent boundary for arbitrary native workloads |

The exact mechanism is implementation/profile-specific. The required observable security properties and failure behavior belong in normative Security and Execution contracts.

## 10. Credential and secret handling

The Security Specification SHOULD define:

- Separate principals for Nodes, services and Agent/client applications.
- Credentials scoped to principal, audience, action and lifetime.
- Explicit credential issuance, rotation, invalidation, revocation and recovery.
- No use of a client credential as proof of Node identity without a separately authorized binding.
- No long-lived secret in task payloads, source repositories, command-line arguments, ordinary environment dumps, logs or artifacts.
- Secret injection only for explicitly authorized tasks, with least privilege and bounded lifetime.
- Redaction before logs or outputs become visible to other principals.
- A response process for suspected credential exposure, including revocation and audit.

## 11. Authorization model

Authentication answers which principal is making a request. Authorization decides whether that principal may perform a specific action on a specific resource in a specific scope.

At minimum, authorization decisions SHOULD consider:

- Principal identity and credential validity.
- Administrative domain and target Node identity.
- Node lifecycle and trust state.
- Assigned Node role, where relevant.
- Task class and executor identity.
- Capability and operational observations, as scheduling evidence rather than grants of authority.
- Resource, filesystem, artifact and network scopes.
- Requested side effects and resource limits.
- Applicable policy version and decision provenance.

Unknown, stale, missing, or contradictory security evidence MUST NOT become an implicit allow. Denials caused by identity, lifecycle, role, task policy, resource scope, or operational availability should remain distinguishable.

## 12. Audit, privacy and incident response

Security-relevant events SHOULD include enrollment and recovery, credential changes, role changes, authorization decisions, task admission and rejection, executor selection, isolation mode, resource-limit violations, secret-redaction events, revocation and uncertain outcomes.

Audit records SHOULD identify the responsible principal, target resource, decision, time, policy reference and outcome without recording secret values or unnecessary personal inventory.

The Security Specification must define access controls, integrity expectations, retention, export and deletion behavior. Incident response should support credential revocation, Node suspension, executor disablement, artifact quarantine, and preservation of relevant audit evidence without requiring the affected Node to be online.

## 13. Relationship to PACN specifications

| Specification | Security responsibility |
|---|---|
| Node | Stable identity, provenance, lifecycle, role assignment and independent participation boundary |
| Capability | Namespaced identifiers, typed values, provenance, freshness, matching and visibility; capability claims do not grant authority |
| Task | Submitter identity reference, task/attempt lifecycle, claim fencing, idempotency, retry, cancellation, side-effect certainty and uncertain outcome |
| Security and Trust | Principal model, authentication, credential lifecycle, authorization policy and audit requirements |
| Execution | Executor catalog, input validation, isolation, resource limits, secrets and process/workspace lifecycle |
| Communication | Authenticated exchanges, integrity, replay protection, compatibility and failure semantics |
| Artifact | Access control, integrity, validation, size limits, retention and provenance |
| Scheduling | Treat capability/status as placement evidence, not authorization; enforce policy before assignment |

## 14. Open decisions and acceptance blockers

The following are not silently accepted by this draft:

1. Principal taxonomy and exact authorization decision model.
2. Required isolation levels per task class and platform.
3. Initial executor/task-class catalogue.
4. Default network egress policy and exception process.
5. Credential issuance, lifetime, rotation and recovery details.
6. Resource-limit minimums and enforcement failure behavior.
7. Artifact scanning, provenance and retention requirements.
8. Audit integrity and retention requirements.
9. Which risks, if any, the owner explicitly accepts for a first deployment profile.

A risk without a mitigation must be recorded with its impact, likelihood rationale, affected profile, compensating controls, owner and explicit acceptance status. No critical risk is accepted by silence.

## 15. Initial conformance scenarios

| ID | Scenario | Expected result |
|---|---|---|
| SEC-CONF-001 | Submit a task using an authenticated client without task permission | Request is denied; authentication is not treated as authorization |
| SEC-CONF-002 | Attempt to use a client credential as a Node credential | Rejected unless an explicit authorized identity binding exists |
| SEC-CONF-003 | Submit an unregistered executor or arbitrary shell command | Rejected by default |
| SEC-CONF-004 | Submit malformed or out-of-policy executor parameters | Rejected before execution |
| SEC-CONF-005 | Exceed task time, memory, process, disk or output limit | Execution is bounded or rejected; the limit event is observable |
| SEC-CONF-006 | Attempt to read a host secret or file outside the authorized workspace | Access is denied or the task class is rejected where enforcement is unavailable |
| SEC-CONF-007 | Attempt task network egress outside the declared policy | Egress is denied or the task is rejected if the policy cannot be enforced |
| SEC-CONF-008 | Place a secret in task output or logs | Secret is not disclosed to unauthorized readers; redaction behavior is observable |
| SEC-CONF-009 | Deliver the same task claim or side-effecting request more than once | Duplicate/replay behavior follows the Task contract; side effects are not silently duplicated |
| SEC-CONF-010 | Disconnect a Worker after a side effect may have started | Outcome is marked uncertain and is not blindly retried |
| SEC-CONF-011 | Attempt to use one co-resident Node's credentials or authority from another Node | Access is denied; co-residence does not grant authority |
| SEC-CONF-012 | Run a task on a platform that cannot enforce its required isolation level | Task is rejected or requires an explicit reviewed profile exception; no silent downgrade |
| SEC-CONF-013 | Submit a malicious archive with traversal paths or oversized content | Extraction/publication is rejected or safely bounded |
| SEC-CONF-014 | Advertise a capability or role as proof of permission | Advertisement does not grant authorization |
| SEC-CONF-015 | Revoke a compromised principal while its Node is offline | Revocation takes effect for subsequent authorization; reconnecting with invalidated credentials does not restore trust |

These are behavioral scenario definitions, not a binding test harness or wire protocol. Their test bindings belong to the Conformance and Communication work.

## 16. Change control

This document MUST remain Draft until explicitly accepted by the project owner. Changes to accepted security behavior require reviewed revisions and corresponding conformance updates. Platform-specific mechanisms belong in deployment profiles or implementation ADRs and MUST NOT silently weaken the portable security contract.
