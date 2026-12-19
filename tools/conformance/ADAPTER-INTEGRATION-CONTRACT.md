# PACN Implementation Adapter — integration contract (informative)

**Status:** Draft integration contract for conformance tooling. This document does not authorize or implement PACN Runtime behavior and does not change any normative PACN Specification.

## 1. Purpose and boundary

The Adapter is a test-side bridge between the Conformance Runner and one independently operated PACN implementation. It translates fixture cases into the implementation's externally observable protocol operations and translates observed responses/state into the Runner result format.

`Fixture → Runner → Adapter → PACN implementation → observed protocol evidence → Runner report`

The Adapter MUST NOT replace the implementation, emulate expected outcomes, call private implementation methods, write implementation databases directly, or infer success from a requested action. It MUST exercise the same public protocol surface used by an ordinary PACN client/Worker for the tested behavior.

The Adapter may provision an isolated test instance or namespace only when the implementation owner explicitly supplies that capability. It must not target production systems or real user data.

## 2. Existing process protocol

The current Runner starts the Adapter as a child process and exchanges one JSON object per line over stdin/stdout. Standard output is reserved for protocol responses; diagnostics belong on stderr.

Every request has:

- `protocol_version`: currently `1.0`
- `request_id`: unique request correlation identifier
- `operation`: operation name
- `arguments`: operation arguments

Every response MUST echo the exact `request_id` and contain exactly one of `result` or `error`. A response for another request, malformed JSON, timeout, process exit or ambiguous result is an Adapter error, not a fixture pass.

Supported operations:

### `describe`

Returns implementation identity and exact supported protocol profile:

```json
{
  "implementation_id": "vendor-or-project:implementation",
  "build": "immutable-build-or-commit-id",
  "profile": {"id": "pacn:mvp-protocol-v1", "version": "0.1.0"},
  "contract_versions": {
    "Node": "0.1.13",
    "Capability": "0.1.8",
    "Task": "0.1.22",
    "Common Error Model": "0.1.4",
    "Security": "0.1.0",
    "Scheduling": "0.1.0",
    "Execution": "0.1.0",
    "Communication": "0.1.0",
    "Artifact": "0.1.0"
  }
}
```

The profile and contract versions MUST describe the implementation under test, not the Adapter's own compatibility.

### `reset`

Arguments contain `fixture_id`, `deterministic_context` and fixture-specific `reset` data. The Adapter MUST establish a clean, isolated precondition for that fixture and make the fixture's decision time effective in the implementation through a supported test seam or controlled test environment.

A reset MUST NOT mutate production data. If a clean reset or deterministic time cannot be guaranteed, return an error and do not execute the fixture.

### `run_vector`

Arguments contain the complete fixture and the Runner-computed `package_digest`.

The Adapter MUST:
1. Execute each case in the fixture, in the declared order unless the case explicitly requires concurrency.
2. Send actual protocol requests through the implementation's public interface.
3. Preserve the fixture's message, correlation, operation and idempotency identities exactly where supplied.
4. For concurrent cases, issue the requests concurrently and collect all externally observable outcomes.
5. Observe authoritative state only through supported public protocol queries/events or a separately documented, read-only evidence interface. Private database inspection is not conformance evidence.
6. Return actual observations, not fixture expected values.

Successful result shape:

```json
{
  "fixture_id": "PACN-MVP-MVP-CONF-004",
  "status": "pass",
  "executed": true,
  "actual": {"case_results": []},
  "state_changes": []
}
```

`status` is one of `pass`, `fail`, `unsupported`, or `error`. `executed=true` means the implementation was actually exercised. A skipped case, unavailable endpoint or synthetic response MUST NOT be reported as executed.

The Runner compares `actual` and `state_changes` to the fixture's expected values. The Adapter must return canonical JSON-compatible values with stable identifiers and deterministic ordering where the protocol defines ordering.

### `shutdown`

Releases only test resources created by this Adapter invocation. It MUST NOT stop, reconfigure or clean up resources outside its explicitly created test boundary.

## 3. Fixture-to-protocol mapping

The first fixture batch requires these minimum mappings:

| Fixture | Required implementation interaction | Critical evidence |
|---|---|---|
| MVP-CONF-004 | Discovery and protected requests with supported/unsupported profile and contract sets | Advertised versions; acceptance/rejection; error category; proof that rejected requests were not processed |
| MVP-CONF-005 | Task submission, exact redelivery, same-key retry, conflicting-key retry and concurrent submissions | Recorded outcomes; stable TaskRef reuse; exactly one authoritative Task per idempotency key; conflict result |
| MVP-CONF-011 | Capability/Node observations evaluated at controlled decision times and resource budgets | Freshness boundary outcomes; eligibility decisions at CPU/memory equality and below-boundary cases |
| MVP-CONF-015 | Worker poll, Claim acceptance retry, renewal and stale-generation event | Stable assignment/Claim identity; generation transition; expiry decision; no state change for stale generation |

This table is an integration checklist, not an alternate protocol specification. Exact wire messages, authentication and endpoint selection MUST be derived from the accepted PACN Specifications and the implementation's declared transport profile. The Adapter must not invent protocol semantics to make a fixture pass.

## 4. Isolation, clock and concurrency

- Each fixture starts from a clean isolated state; fixture state MUST NOT leak to another fixture.
- Decision time is the fixture's explicit UTC `deterministic_context.decision_time`. Time-dependent cases additionally require a controllable test clock or a disposable environment whose clock is controlled safely.
- Concurrency cases must create genuine overlapping requests against the same implementation authority. Sequential replay is not equivalent.
- The Adapter must record whether the test clock, isolation and concurrency preconditions were actually established. If any required precondition is unavailable, the fixture is not executed and the run is incomplete.
- Do not weaken authentication, authorization, execution isolation or other security controls merely to make the Adapter convenient.

## 5. Evidence and trust model

The Adapter is test instrumentation and is not itself a trusted PACN authority. It reports observations; the Runner binds them to fixture identity, package digest and request lifecycle.

At minimum, retain:
- implementation ID and immutable build/commit identity from `describe`;
- exact profile and contract versions;
- fixture ID and package digest;
- whether reset and execution occurred;
- observed protocol outcomes and state changes;
- Adapter errors and relevant sanitized diagnostics.

Do not include credentials, private keys, bearer tokens, personal data or unrestricted host paths in reports. If security-sensitive fixtures need privileged OS evidence, that requires a separately authorized controlled test environment; ordinary Adapter output cannot prove OS isolation or audit retention.

## 6. Conformance interpretation

- Runner self-tests validate the Runner/Adapter process protocol only.
- Fixture package validation validates fixture structure only.
- A fixture execution is implementation evidence only when the Adapter exercised the named implementation and returned observations from its public protocol surface.
- A partial fixture batch cannot establish full MVP Profile conformance because the package pins 536 mandatory requirements while covering only a subset.
- No L2/L3, independent interoperability or full-profile claim follows from this first batch.

## 7. Current blocker and next gate

The owner-authorized Reference Runtime target now exists in [PACN-Reference-Runtime](https://github.com/wangzhizhou/PACN-Reference-Runtime), limited to the first `MVP-CONF-004` slice. The current implementation deliberately uses private loopback test endpoints (`/v1/discovery`, `/v1/protected`, and test-only evidence/reset routes). These endpoints are not the normative PACN public protocol surface and therefore do not satisfy this Adapter Contract's public-interface requirement. A passing run is harness-level semantic evidence only.

The next gate is review and acceptance of the current Draft Runtime PR, followed by a separate owner authorization for the smallest public-protocol increment. That increment must derive the Discovery and Message Envelope bindings, error mapping and transport/security behavior from the accepted Communication Specification and MVP Profile; it must not invent or weaken normative semantics. Until then, do not execute or report the private test endpoints as PACN protocol-conformance evidence. No production endpoint, home device or infrastructure change is an acceptable default.
