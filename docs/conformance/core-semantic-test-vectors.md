# PACN Core Semantic Conformance Vectors

- Document ID: PACN-CORE-VECTORS
- Version: 0.1.0
- Status: **Draft — review fixtures, not an accepted conformance suite**
- Date: 2026-12-16
- Applies to: Node v0.1.9, Capability v0.1.4, Task v0.1.3

## 1. Purpose

These language-neutral vectors translate selected normative rules into exact input/expected-outcome pairs. They are intended to be implemented independently in different languages and runtimes.

The notation below describes semantic values, not a PACN wire format. Implementations MAY encode the same values using different schemas and transports. A future Conformance Specification will define machine-readable fixture packaging, harness exchange, and version negotiation.

All timestamps are UTC instants. For freshness vectors, the evaluation receives the stated decision reference instant; it MUST NOT sample a local clock.

## 2. Shared identifier vectors

The same identifier grammar applies to Node roles, capability identifiers, task classes, and executor identifiers.

| Vector | Identifier | Expected |
|---|---|---|
| ID-001 | `pacn:worker` | Valid |
| ID-002 | `pacn:compute.cpu.arch` | Valid |
| ID-003 | `com.vendor:compute.cuda` | Valid if namespace authority is controlled/delegated |
| ID-004 | `Com.vendor:compute.cuda` | Invalid: uppercase |
| ID-005 | `com.vendor-:compute.cuda` | Invalid: reverse-domain label ends with hyphen |
| ID-006 | `com..vendor:compute.cuda` | Invalid: empty namespace label |
| ID-007 | `com.vendor:2cuda` | Invalid: local segment does not begin with a lowercase letter |
| ID-008 | `com.vendor:compute.cuda_` | Invalid: local segment ends with underscore |
| ID-009 | `com.vendor:compute.cuda` followed by whitespace | Invalid: whitespace |
| ID-010 | Any otherwise-valid identifier longer than 255 ASCII bytes | Invalid: length limit |

## 3. Capability matching vectors

Unless otherwise stated, the assertion is valid, supported, in scope, authorized for inspection, and has the required definition version.

| Vector | Evidence / requirement | Decision instant or context | Expected outcome |
|---|---|---|---|
| CAP-V-001 | String value `arm64`; operator `equals`; operand `arm64` | Same declared String type | `match` |
| CAP-V-002 | Byte quantity 8,589,934,592; operator `greater_than_or_equal`; operand 8,589,934,592 | Exact integer-byte comparison | `match` |
| CAP-V-003 | Byte quantity 4,294,967,295; operator `greater_than_or_equal`; operand 4,294,967,296 | Exact integer-byte comparison | `no_match` |
| CAP-V-004 | Observation at 11:59:50.000Z; `max_age_ms=10000` | Decision at 12:00:00.000Z | Fresh; predicate may match |
| CAP-V-005 | Observation at 11:59:49.999Z; `max_age_ms=10000` | Decision at 12:00:00.000Z | `indeterminate` due to stale evidence |
| CAP-V-006 | `valid_until=12:00:00.000Z` | Decision at 12:00:00.000Z | `indeterminate` because expiry is effective at equality |
| CAP-V-007 | Observation at 12:00:00.001Z | Decision at 12:00:00.000Z | `indeterminate` because observation is future-dated |
| CAP-V-008 | `and(match, indeterminate)` | Valid expression | `indeterminate` |
| CAP-V-009 | `and(no_match, not_authorized)` | Valid expression | `no_match` |
| CAP-V-010 | `or(no_match, not_authorized)` | Valid expression | `not_authorized` |
| CAP-V-011 | `or(match, not_authorized)` | Valid expression | `match` |
| CAP-V-012 | `not(indeterminate)` | Valid expression | `indeterminate` |
| CAP-V-013 | Unknown operator `approximately_equal` | Any evidence | `invalid_requirement` |
| CAP-V-014 | Numeric operator applied to String value | Any evidence | `invalid_requirement` |
| CAP-V-015 | Policy denial submitted as a capability assertion | Assertion validation | Invalid assertion; policy remains a separate decision |
| CAP-V-016 | Same stored assertion queried by requester A (authorized) and B (not authorized) | Same assertion identity and evidence | Stored state/provenance unchanged; A may receive evidence, B receives policy-governed access result |

## 4. Task attempt vectors

| Vector | Current state | Event / evidence | Expected outcome |
|---|---|---|---|
| TASK-V-001 | `claimed` | Cancel; Worker provides authoritative proof executor never started | Transition to `cancelled` is permitted |
| TASK-V-002 | `preparing` | Cancel; Worker provides authoritative proof executor never started | Transition to `cancelled` is permitted |
| TASK-V-003 | `claimed` or `preparing` | Cancel; only timeout or lost connection is known | Confirmed cancellation is not permitted; preserve uncertainty |
| TASK-V-004 | `lost` | Late event attempts transition to `running` | Reject; lost attempt is not silently restarted |
| TASK-V-005 | Any attempt | Result arrives with superseded claim generation | Retain as late evidence if appropriate; do not commit as authoritative current result |
| TASK-V-006 | Task class declares defaults | Submission omits those fields | Apply versioned defaults and expose effective values |
| TASK-V-007 | Task class requires explicit bounded fields | Submission omits a required resource/retry field | Reject before execution |
| TASK-V-008 | Attempt is uncertain and may have produced side effects | Automatic retry requested without a safe declaration or reconciliation | Deny or require reconciliation; no blind retry |

## 5. Vector governance

- Vector IDs are stable within this document. Changed expected outcomes require a reviewed vector revision.
- A vector MUST cite the normative requirement(s) it verifies when promoted into the accepted suite.
- Implementations MUST report pass/fail per vector and the exact specification versions used.
- A vector package MUST NOT require shared implementation code or a particular runtime.
- Passing this initial vector set is not full PACN conformance; it covers only the listed semantics.
