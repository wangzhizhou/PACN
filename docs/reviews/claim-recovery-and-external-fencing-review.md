# PACN Claim, Worker Recovery, and External Resource Fencing Review

- Document ID: PACN-REVIEW-CLAIM-RECOVERY-FENCING
- Version: 0.1.0
- Status: **Draft — adversarial design review**
- Date: 2026-12-17
- Applies to: Node v0.1.13, Task v0.1.10, Common Error Model v0.1.2
- Related: Scheduling, Security, Execution, Communication, Artifact, and future Federation / Resource Access contracts

## 1. Purpose

This review examines three failure boundaries that become important once PACN executes work across administrative domains or performs externally visible side effects:

1. Cross-domain Claim Authority and delegated authorization.
2. Worker partition, lease expiry, and recovery of an old execution environment.
3. Fencing of external resources that may continue accepting operations from a stale Worker.

The goal is to preserve implementation independence while identifying the minimum externally observable guarantees required for safe independent implementations.

This document is not a new normative specification. It does not change Task lease semantics, authorize runtime implementation, or prescribe a consensus system, database, transport, process supervisor, or resource protocol.

## 2. Existing contract baseline

The current core contracts already establish:

- Task and Node references are domain-scoped; bare IDs are not globally unique.
- One profile-designated Claim Authority serializes claim operations per Attempt.
- A claim lease is valid on the half-open interval [start, expiry); equality with expiry is expired.
- Renewal, revocation, and supersession are ordered by the Claim Authority, not intermediary arrival time.
- Claim expiry, Node revocation, and cancellation do not prove that a process stopped or that side effects were rolled back.
- A lost Attempt remains an immutable historical record. Reconciliation appends an authority-attributed record with evidence and side-effect certainty.
- A stale Claim Generation cannot directly commit current authoritative Attempt or Task state.

These rules protect PACN's own authoritative lifecycle. They do not, by themselves, stop a disconnected process or constrain a resource outside PACN.

## 3. Finding A — Cross-domain Claim Authority and delegation

### 3.1 Failure model

A Task is admitted in a home Administrative Domain. The home domain delegates work to a Worker administered by another domain. The domains can be partitioned, independently revoke credentials, disagree about current policy, or recover in different orders.

A single Attempt cannot safely acquire two independent authorities that can each issue or renew claims. Nor can a remote domain be assumed to observe home-domain revocation immediately.

### 3.2 Required authority separation

The design should distinguish:

- **Home Task Authority:** owns the logical Task and its externally visible aggregate state.
- **Delegating authority:** authorizes a bounded delegation from the home domain to a named target domain or a constrained target-domain selection policy.
- **Target-domain admission authority:** decides whether the remote domain accepts the delegated work under its own policy.
- **Per-Attempt Claim Authority:** the one authority designated by the applicable Scheduling profile for a particular Attempt.
- **Target Worker:** executes only under target-domain authorization and the exact accepted claim.

No role in this list is implied by possession of another role. A target domain's acceptance does not grant it authority to rewrite the home Task record.

### 3.3 Safe v1 boundary

Until a Federation / Delegation contract exists:

- Cross-domain execution MUST NOT be inferred from a NodeRef, TaskRef, capability match, network reachability, or a local Worker role.
- An implementation without an explicitly accepted federation profile should reject or hold cross-domain dispatch rather than silently treating two domains as one trust domain.
- A remote execution, if later supported, should be represented as an explicitly delegated operation with immutable references to the home Task/Attempt and the target-domain execution record.
- The contract must define which domain owns the delegated Attempt's Claim Authority. It must not permit two independent Claim Authorities to issue competing generations for the same Attempt.
- Delegation must be bounded by target domain, task class/version, executor, inputs, resource budgets, side-effect scopes, expiry, and permitted onward delegation. Onward delegation should be denied unless explicitly authorized.
- Revocation propagation delay must be modeled. A disconnected target domain cannot be assumed to have received a revocation; the protocol must define what can continue locally and what must fail closed when authorization freshness cannot be established.

### 3.4 Open design decisions

- Is a remote execution a delegated Attempt under one Task, or a child Task in the target domain correlated to a home Task?
- Which authority serializes the claim for the remote execution?
- What is the revocation freshness / partition policy?
- Which evidence is required before the home domain accepts a remote result?
- How are retries and duplicate delegation requests made idempotent across domains?

**Disposition:** Federation / Delegation specification and Security + Scheduling profiles. Do not broaden Node or Task identity semantics prematurely.

## 4. Finding B — Worker partition and stale execution recovery

### 4.1 Failure model

A Worker loses connectivity after claiming an Attempt. The Claim Authority's lease expires and the home domain issues a later generation or reassigns work. The old Worker process may still be running, may have buffered writes, or may reconnect after the new Worker has started.

Lease expiry is a control-plane decision. It is not a remote kill signal and cannot establish process termination.

### 4.2 Required distinctions

The system must represent at least four independent facts:

1. **Claim validity:** whether the old generation is currently authorized by the Claim Authority.
2. **Worker connectivity:** whether the Worker can currently exchange messages.
3. **Executor liveness:** whether the process or execution environment is still running.
4. **Side-effect status:** whether externally visible operations occurred, may still occur, or are known not to have occurred.

One fact must not be used as a proxy for another. In particular, offline, lease_expired, revoked, or cancel_requested cannot be normalized to process_stopped.

### 4.3 Recovery contract recommendations

The Execution specification should define:

- An execution-instance identity distinct from the stable Node identity and Attempt identity.
- A launch record binding TaskRef, AttemptRef, Worker NodeRef, Claim Generation, executor identity/version, and execution-instance identity.
- A local containment authority that can stop or quarantine an execution instance even while the control plane is unreachable, subject to the declared isolation profile.
- A termination result that distinguishes confirmed termination, termination requested, termination unverified, and containment failure.
- Recovery behavior for a Worker restart: it must not resume an old execution under a superseded generation; it must prove claim validity and execution-instance continuity before any permitted continuation.
- Reconnection behavior: old-generation events remain evidence for reconciliation and cannot become authoritative merely because the Worker is online again.
- A policy for quarantining stale workspaces, credentials, temporary artifacts, and open resource sessions until old execution is confirmed stopped or otherwise rendered harmless.

A process supervisor or operating-system kill primitive is an implementation choice. The observable guarantee and evidence categories are the contract.

### 4.4 Retry implications

A new Attempt may run while an old process is still executing unless the profile prevents it. For tasks with external side effects, this creates concurrent duplicate execution even if PACN correctly rejects the old Worker's state updates.

Therefore, retry after an uncertain Attempt must remain blocked unless at least one of the following is established by the task-class contract:

- the prior execution is confirmed unable to produce further effects;
- the relevant effects are protected by resource-enforced fencing;
- operations are idempotent under a stable operation key and the resource contract guarantees deduplication;
- a transaction or equivalent atomic protocol makes duplicate execution safe; or
- an authorized reconciliation decision explicitly accepts the residual risk.

Compensation is not equivalent to rollback and must not be treated as proof that the original effect never occurred.

**Disposition:** Execution specification, coordinated with Task reconciliation and Scheduling retry policy.

## 5. Finding C — Fencing external resources

### 5.1 Failure model

PACN issues Claim Generation 7, later supersedes it with Generation 8, and correctly rejects Generation 7's result at the control plane. However, the old Worker still sends a write to an external database, storage service, device, deployment target, or other resource. If that resource does not know the current generation, it may accept the stale write.

Control-plane fencing does not automatically fence a downstream resource.

### 5.2 Fencing token requirements

A resource-level fencing contract should require:

- A fencing value ordered within a clearly defined resource-authority scope. A per-Attempt generation alone is insufficient when multiple Attempts or Tasks can mutate the same resource.
- Binding between the fencing value and the authorized Task/Attempt, Worker or delegated principal, resource scope, and authority epoch.
- Validation at the resource's enforcement point, not only at a PACN gateway or Worker.
- Atomic comparison and update of the resource's highest accepted fencing value with the protected operation, so a stale operation cannot pass a check and then race with a newer one.
- Persistence of the accepted high-water mark across resource restarts and failover, or an explicitly defined recovery protocol that prevents rollback to an older accepted value.
- Rejection of stale, unknown-authority, wrong-scope, or invalid-epoch operations.
- Explicit semantics for resource replacement, authority migration, token exhaustion, and recovery after loss of the high-water mark.

The mechanism may be a monotonic integer, an epoch-plus-sequence tuple, or another profile-defined ordered value. Its wire representation is not prescribed here.

### 5.3 Important limitation

A token is not a fencing mechanism merely because PACN attaches it to a request. The external resource must validate it and atomically enforce the ordering rule.

A PACN Gateway that checks the token and then forwards an ordinary write is not sufficient if an old Worker can bypass the Gateway or if the check and resource operation are not atomic. If the resource cannot enforce fencing, the profile must state that end-to-end fencing is unavailable.

### 5.4 Alternatives when resource fencing is unavailable

The Resource Access / Artifact / task-class profile should explicitly select applicable safety controls:

- stable idempotency keys with resource-enforced deduplication;
- conditional writes / compare-and-swap against a resource version;
- transactional commit or an outbox/inbox protocol with defined atomicity;
- resource-specific ownership/session revocation;
- compensating actions with declared limits; or
- manual reconciliation and no automatic retry.

These mechanisms are not interchangeable. Idempotency prevents duplicate application of the same logical operation only when the resource honors the key. Compensation may create a second side effect and does not erase history. A best-effort cancellation request is not fencing.

### 5.5 Multi-resource operations

A single fencing value does not create an atomic transaction across independent resources. If a task mutates several resources, the task-class contract must declare whether partial effects are possible and how they are reconciled. Cross-resource atomicity requires a separately defined transaction or saga contract; it must not be implied by PACN Task success.

**Disposition:** Resource Access / Artifact contracts and Execution side-effect profiles, with Security-defined authority binding.

## 6. Cross-boundary model

| Boundary | Authority / enforcement point | What it can guarantee | What it cannot imply |
|---|---|---|---|
| Task lifecycle | Home Task Authority | Authoritative Task and Attempt state | Process termination or external rollback |
| Claim lifecycle | Per-Attempt Claim Authority | Which claim generation is current | Old Worker has stopped |
| Worker containment | Execution-local containment authority | Termination/quarantine evidence within its declared profile | External resource rejected buffered or bypass writes |
| External resource | Resource enforcement point | Reject stale operations if it atomically enforces fencing | Atomicity across unrelated resources |
| Federation | Explicit home/target delegation contract | Bounded authority transfer and result evidence | Shared trust or instantaneous revocation by default |

## 7. Proposed adversarial scenarios

These are review scenarios, not normative conformance vectors yet:

| ID | Scenario | Required observable outcome |
|---|---|---|
| CRF-001 | Home domain revokes delegation while target domain is partitioned | Target behavior follows an explicit revocation-freshness policy; no assumption of instantaneous propagation |
| CRF-002 | Two domains independently attempt to renew claims for the same delegated Attempt | Only the designated Claim Authority can establish the authoritative generation |
| CRF-003 | Old Worker continues running after lease expiry and reassignment | Old generation cannot mutate Task state; process liveness remains distinct and retry is blocked unless side-effect safety is established |
| CRF-004 | Old Worker reconnects after a newer generation starts | Old events are evidence only; old execution is not resumed under stale authority |
| CRF-005 | Old Worker writes to a resource after a newer fencing value was accepted | Resource enforcement point rejects the stale operation atomically |
| CRF-006 | Resource restarts and loses its fencing high-water mark | Resource fails closed or completes a defined recovery protocol; it must not silently accept an old token |
| CRF-007 | Worker bypasses a PACN Gateway and writes directly to a resource | Profile cannot claim fencing unless the resource itself or an unavoidable enforcement point rejects the stale operation |
| CRF-008 | Task partially updates two independent resources | Partial effects remain explicit; no implied cross-resource atomicity or automatic rollback |
| CRF-009 | Resource lacks fencing and an Attempt outcome is uncertain | Automatic retry is denied unless a declared idempotency/transaction/reconciliation rule proves it safe |

## 8. Specification ownership and sequencing

| Topic | Primary owner | Supporting contracts |
|---|---|---|
| Cross-domain identity and delegation | Federation / Delegation | Security, Communication, Scheduling |
| Target-domain admission and per-Attempt Claim Authority | Scheduling | Security, Task |
| Worker process identity, containment, termination, quarantine | Execution | Node, Task, Security |
| Side-effect declarations and retry safety | Task class / Execution profile | Task, Artifact |
| Resource-scoped fencing and conditional mutation | Resource Access / Artifact | Security, Execution |
| Cross-resource atomicity / compensation | Task-class transaction or saga profile | Resource Access, Task |

Recommended sequence:

1. Define the Security principal/delegation and authority vocabulary.
2. Define Federation / Delegation boundaries, or explicitly freeze cross-domain execution as unsupported in the initial profile.
3. Define Execution-instance lifecycle and partition recovery.
4. Define resource-level fencing and non-fencing fallback contracts.
5. Add executable fixtures only after these contracts have stable, testable semantics.

## 9. Review conclusions

1. Existing Task claim generations protect PACN's authoritative Task/Attempt state, not arbitrary downstream systems.
2. Claim expiry is not process termination. Worker disconnection and Node revocation are not evidence that an executor stopped.
3. A stale Worker can be harmless to Task state and still dangerous to an external resource.
4. Cross-domain execution requires explicit delegation and one unambiguous Claim Authority per Attempt; domain identity alone does not create federation.
5. End-to-end fencing may be claimed only when the protected resource or an unavoidable enforcement point validates and atomically enforces the resource-scoped fencing order.
6. Where external fencing is unavailable, the system must expose that limitation and use task-class-specific idempotency, transactions, compensation, reconciliation, or manual review. It must not silently promise exactly-once effects.

No normative core requirement is added by this review. The current Node, Capability, Task, and Common Error Model drafts remain Draft. No Runtime, Runner, Adapter, deployment, service, device, or network changes are authorized or performed.