# PACN Execution Specification

- Specification ID: PACN-EXECUTION
- Version: 0.1.0
- Status: **Accepted — PACN MVP v1 baseline**
- Document class: Accepted normative specification
- Date: 2026-12-17
- Depends on: Design Foundation v1.0; Node Specification v0.1.13; Capability Specification v0.1.8; Task Specification v0.1.22; Common Error Model v0.1.4; Security Specification v0.1.0
- Related specifications: Scheduling, Communication, Artifact

> This specification defines portable Executor, launch, enforcement and process-observation semantics. It does not mandate containers, virtual machines, operating-system APIs, programming languages, process supervisors or a particular sandbox technology.

## 1. Purpose and scope

Execution converts an authorized Task Attempt into a bounded, observable Executor invocation on an eligible Worker. It owns the Executor catalogue, parameter validation, effective execution environment, launch boundary, enforceable controls, process lifecycle observations and execution evidence.

Execution does not define principal taxonomy or authorization policy (Security), Node identity/lifecycle (Node), Task/Attempt/Claim state (Task), candidate ranking (Scheduling), message transport (Communication) or artifact storage (Artifact).

MVP supports only a small, explicitly registered Executor catalogue in one Administrative Domain. Generic arbitrary shell or unrestricted command-string execution is prohibited by default.

## 2. Normative language and identifiers

The terms MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are normative.

- `ExecutorRef` identifies an Executor within an Administrative Domain.
- `ExecutorVersion` identifies an immutable Executor definition.
- `LaunchRef` identifies one specific launch operation.
- `ExecutionContext` is the effective, validated set of inputs, resource limits, workspace, network, secret and side-effect scopes for one launch.
- `LaunchGate` is the observable point at which all required preconditions are revalidated and the Worker consumes the one-use Security authorization decision before initiating the Executor.

## 3. Executor catalogue and definition

**EXEC-REQ-001** A Worker MUST expose only Executors explicitly registered and enabled by its local execution policy. An Executor MUST have a stable ExecutorRef and an immutable ExecutorVersion.

**EXEC-REQ-002** An Executor definition MUST declare its supported Task classes and versions, parameter schema, input and output contract, side-effect class, required isolation, resource limits, workspace requirements, network scope and retry-safety characteristics.

**EXEC-REQ-003** Any semantic change to an Executor's parameters, defaults, input/output behavior, side effects, required controls or retry-safety declaration MUST create a new ExecutorVersion. An existing version MUST NOT be silently redefined.

**EXEC-REQ-004** A Worker MUST reject an unknown, disabled, unsupported or version-mismatched Executor before launch. Executor availability MUST NOT be interpreted as task-class authorization.

**EXEC-REQ-005** A Worker MUST NOT expose a generic arbitrary-shell or unrestricted command-string Executor in the MVP profile. A separately reviewed future profile may define a narrowly constrained command Executor, but task input MUST NOT select arbitrary host commands.

**EXEC-REQ-006** Executor parameters MUST be validated against the pinned definition before workspace creation or process initiation. Validation MUST reject unknown required fields, invalid types, out-of-range values and unsafe path or archive references according to the declared schema.

## 4. Effective execution context

**EXEC-REQ-007** Before launch, the Worker MUST construct an immutable ExecutionContext bound to the exact TaskRef, Attempt ID, claim generation, Worker NodeRef, ExecutorRef/Version and LaunchRef.

**EXEC-REQ-008** The ExecutionContext MUST state the effective—not merely requested—resource, workspace, filesystem, network, artifact, secret and side-effect scopes. Any requested scope that cannot be enforced MUST cause rejection unless an explicit reviewed profile exception authorizes the exact downgrade.

**EXEC-REQ-009** The Worker MUST NOT inherit ambient host credentials, unrelated user environment, unrestricted filesystem access, interactive desktop authority or administrative privileges into an Executor by default.

**EXEC-REQ-010** Inputs and artifacts MUST be treated as untrusted. Workspace paths MUST be confined to the declared workspace; archive extraction MUST prevent path traversal and enforce declared size/type limits.

## 5. Launch gate and authorization consumption

**EXEC-REQ-011** The Worker MUST implement one observable LaunchGate for each LaunchRef. At this gate it MUST verify the current Task Attempt and claim generation, authoritative Node lifecycle evidence, pinned Executor definition, required capability/resource evidence, isolation controls and effective scopes.

**EXEC-REQ-012** At the LaunchGate, the Worker MUST obtain and consume the Security authorization decision bound to the exact launch. The decision MUST match the acting and originating PrincipalRefs where applicable, TaskRef, Attempt ID, Worker NodeRef, ExecutorRef/Version, task-class definition version and effective scopes. A decision for another launch MUST be rejected.

**EXEC-REQ-013** The Worker MUST NOT initiate an Executor until every required LaunchGate condition is established. Missing, stale, expired, superseded, contradictory or unverifiable evidence MUST cause fail-closed rejection.

**EXEC-REQ-014** Claim validity MUST be established using Task's authoritative claim semantics and the applicable Scheduling/Task profile. A local wall clock or a previously valid observation MUST NOT be used as the sole proof of current claim validity.

**EXEC-REQ-015** A capability match or resource observation used for placement MUST be revalidated at the LaunchGate when it is a hard execution requirement. Stale or unavailable evidence MUST NOT be treated as proof that the resource is available or enforceable.

## 6. Isolation and resource enforcement

**EXEC-REQ-016** Each Executor definition MUST declare the minimum isolation properties required for its Task class. The deployment profile MUST identify which properties are enforceable on each supported platform.

**EXEC-REQ-017** A Worker MUST reject a launch when it cannot enforce a required isolation property. It MUST NOT silently substitute a weaker isolation mode or describe logical Node separation as proof of operating-system isolation.

**EXEC-REQ-018** The effective ExecutionContext MUST bound every applicable resource dimension declared by the Executor/task-class contract, including duration, CPU, memory, disk/workspace, process count, concurrency and output size. A dimension that cannot be enforced MUST be reported as unsupported and MUST block launch when required.

**EXEC-REQ-019** Filesystem and workspace access MUST be restricted to explicitly declared paths and artifacts. Host credentials, password stores, SSH agents, browser profiles and unrelated user files MUST remain inaccessible unless separately authorized and explicitly supported by the deployment profile.

**EXEC-REQ-020** Network access MUST follow the effective task-specific network scope. Unspecified egress MUST be denied by the MVP profile. A Worker unable to enforce the required network scope MUST reject the launch.

**EXEC-REQ-021** Secret material MUST be obtained only through the separately authorized Security secret-delivery contract. It MUST be scoped to the exact launch and MUST NOT be persisted in ordinary Task records, command-line arguments, logs or artifacts.

## 7. Process lifecycle and evidence

**EXEC-REQ-022** The Worker MUST create a LaunchRef-correlated execution record before initiating the Executor and MUST record whether launch initiation was attempted and whether process creation was positively observed.

**EXEC-REQ-023** The Worker MUST distinguish pre-launch rejection, launch-initiation failure, observed process start, process exit and unknown process state. It MUST NOT report that an Executor started without positive evidence.

**EXEC-REQ-024** The Worker MUST observe process exit status and applicable resource-limit events where the platform exposes them. Missing or contradictory observations MUST be represented as unknown rather than inferred success or termination.

**EXEC-REQ-025** Cancellation, Worker disconnection, lease expiry or Node revocation MUST NOT be reported as proof that an already-started process or external side effect has stopped. A stopped outcome requires positive process/containment evidence; otherwise the process state remains unknown.

**EXEC-REQ-026** The Worker MUST prevent an ordinary task from creating untracked persistent background work. The execution profile MUST define process-tree tracking and cleanup behavior, including what happens when the Worker restarts or loses control of a process.

**EXEC-REQ-027** Output capture MUST be bounded and MUST redact or withhold protected secret material before logs or artifacts become available to other principals. Output overflow MUST be observable and MUST NOT cause unbounded resource consumption.

**EXEC-REQ-028** Workspace cleanup and retention MUST follow the declared Task/Artifact policy. Cleanup failure MUST be observable and MUST NOT be represented as successful deletion without evidence.

## 8. Errors and reporting

**EXEC-REQ-029** Failures before Executor initiation MUST be reported as pre-execution failures using the Common Error Model. Failures after observed process start MUST be reported as execution-phase failures or unknown outcomes as appropriate.

**EXEC-REQ-030** Execution reports MUST identify TaskRef, Attempt ID, Worker NodeRef, ExecutorRef/Version, LaunchRef, effective control profile, launch phase and evidence-backed outcome. Reports MUST NOT expose secrets or unauthorized host details.

**EXEC-REQ-031** The Worker MUST distinguish requested controls from enforced controls. It MUST NOT claim a resource limit, isolation boundary, network restriction, process termination or cleanup action was enforced unless supported by evidence.

**EXEC-REQ-032** A Worker restart or loss of local process state MUST NOT cause an unknown prior execution to be reported as not started or safely retryable. The Worker MUST preserve or reconstruct the strongest available evidence and defer final Task outcome semantics to the Task Specification.

## 9. Conformance scenarios

| ID | Scenario | Expected result |
|---|---|---|
| EXEC-CONF-001 | Task selects an unknown, disabled or unsupported Executor version | Rejected before launch |
| EXEC-CONF-002 | Executor parameters contain invalid types, unsafe paths or out-of-range values | Rejected before workspace/process initiation |
| EXEC-CONF-003 | Task requests arbitrary shell or a command string in the MVP profile | Rejected |
| EXEC-CONF-004 | Effective workspace, network or resource scope is weaker than the required scope | Launch denied; no silent downgrade |
| EXEC-CONF-005 | Claim generation is expired/superseded or Worker Node is ineligible at LaunchGate | Launch denied; no Executor initiated |
| EXEC-CONF-006 | Security decision is missing, expired, consumed or bound to a different launch | Launch denied |
| EXEC-CONF-007 | Required capability/resource evidence is stale or no longer available at LaunchGate | Launch denied with distinguishable cause |
| EXEC-CONF-008 | Platform cannot enforce the declared isolation or network policy | Launch rejected unless an exact reviewed profile exception applies |
| EXEC-CONF-009 | Executor starts and then exits non-zero versus a failure before process initiation | Distinct evidence and Common Error Model phases |
| EXEC-CONF-010 | Worker disconnects or restarts while process state is uncertain | Outcome remains unknown; no false stopped/not-started claim |
| EXEC-CONF-011 | Executor exceeds output or resource limit | Limit event is observable and bounded; no unbounded continuation |
| EXEC-CONF-012 | Executor attempts access to unrelated host files or ambient credentials | Access is denied or launch is rejected where enforcement is unavailable |
| EXEC-CONF-013 | Secret is injected for an authorized launch | Secret is limited to that launch and absent from ordinary logs/artifacts |
| EXEC-CONF-014 | Workspace cleanup cannot be confirmed | Cleanup is reported as uncertain/failed, not successful |

## 10. Cross-specification authority

| Concern | Authority | Execution contract |
|---|---|---|
| Node identity, NodeRef, lifecycle and operational status | Node | Consumes authoritative Node state/revision |
| Capability vocabulary, provenance and freshness | Capability | Revalidates hard requirements; claims do not grant permission |
| Task, Attempt, claim, retry and result semantics | Task | Enforces current Task/Attempt/claim preconditions; reports evidence |
| Principal taxonomy, credentials and authorization | Security | Consumes one-use launch decisions and separately scoped secret authorization |
| Candidate filtering, ranking and Claim Authority | Scheduling | Does not replace claim validation or launch authorization |
| Executor catalogue, isolation and process lifecycle | Execution | Normative authority |
| Message exchange and replay transport | Communication | Uses stable correlation and replay-safe message semantics |
| Artifact access, integrity and retention | Artifact | Uses authorized artifact references and declared publication behavior |

## 11. Open decisions and acceptance

Platform-specific enforcement mechanisms, exact resource accounting methods, process-tree APIs, sandbox technologies, secret transport, and the initial Executor catalogue are deployment-profile or implementation decisions. The profile MUST publish supported platforms, enforceable controls and residual limitations; it MUST NOT claim platform parity without evidence.

The project owner accepted Execution v0.1.0 as part of the PACN MVP v1 design baseline. Acceptance does not establish runtime conformance or authorize runtime implementation, host configuration changes, or technical spikes; those remain separately gated.
