# PACN Capability Specification

- Specification ID: PACN-CAPABILITY
- Version: 0.1.8
- Status: **Accepted — PACN MVP v1 baseline**
- Document class: Accepted normative specification
- Date: 2026-12-16
- Depends on: Design Foundation v1.0; Node Specification v0.1.13
- Related specifications: Task, Scheduling, Security, Communication, Execution, Artifact

> This accepted specification defines portable capability semantics, not a wire format or implementation. Implementations may use any language, database, schema language, transport, or collection mechanism if externally observable behavior conforms to this contract and the selected profile.

## 1. Purpose and scope

The Capability Specification defines how PACN describes, publishes, observes, queries, evaluates, and expires capabilities and resource observations associated with Nodes. In core v1, other subject identity kinds require a separately versioned extension contract.

A capability is a machine-readable statement about a Node's supported function, resource, property, or constraint. Capability information is evidence for compatibility and placement decisions. It is not an authorization grant, a trust assertion, or a promise that a resource will remain available. A capability's scope may identify a device, service, executor, or interaction within the Node; that scope does not create a new Node or principal identity.

### 1.1 In scope

- Capability identifiers and namespace ownership.
- Typed values, units, constraints, and extensibility.
- Separation of inventory facts, runtime observations, and execution policy.
- Provenance, authority, freshness, confidence, and observation scope.
- Capability state distinctions and absence semantics.
- Snapshot, update, withdrawal, conflict, and query behavior.
- Requirements matching semantics consumed by the Task and Scheduling specifications.
- Compatibility and conformance requirements.

### 1.2 Out of scope

- Node identity and administrative lifecycle (Node Specification).
- Whether a principal may use a capability or submit a task (Security Specification).
- Scheduling algorithms, scoring, placement fairness, and reservation strategy (Scheduling Specification).
- How a capability is measured on a particular OS or hardware platform.
- Transport, serialization, API routes, database layout, polling frequency, and telemetry vendor.
- Executor implementation, sandboxing, and task launch mechanics (Execution Specification).

## 2. Normative language and requirement identifiers

MUST, MUST NOT, REQUIRED, SHOULD, SHOULD NOT, and MAY are normative terms. Requirements use stable identifiers `CAP-REQ-nnn`. Conformance scenarios use `CAP-CONF-nnn`.

An implementation claiming conformance MUST state the exact specification version and any optional profile or extension it supports. A claim of support for an extension MUST identify its namespace and version.

## 3. Terminology

| Term | Definition |
|---|---|
| Subject | A Node identified by a NodeRef as defined by the Node Specification. Other subject kinds require an explicit extension contract. |
| NodeRef | The exact pair of Administrative Domain ID and Node ID defined by the Node Specification. |
| Scope | A subresource or interaction within the referenced Node; not a separate identity or principal. |
| Capability definition | The stable meaning and value contract associated with a capability identifier. |
| Capability assertion | A statement that a subject supports, has, or exposes a capability. |
| Observation | A time-bounded measurement or report about a dynamic property or resource. |
| Inventory fact | Administrator-maintained or imported information about an asset; not proof of current runtime state. |
| Policy | An authority-controlled decision about permitted use, quota, or exposure; not a capability assertion. |
| Provenance | The source and method by which a fact or observation was obtained. |
| Freshness | Whether an observation is recent enough for a declared purpose. |
| Confidence | A source's stated confidence or measurement quality, not an authorization level. |
| Capability requirement | A predicate a task or consumer needs a candidate subject to satisfy. |
| Extension namespace | A namespace controlled by a named authority or explicitly delegated by it. |

## 4. Capability model and separation of concerns

PACN MUST preserve three distinct information classes:

1. **Inventory facts** — relatively stable asset or administrator-maintained facts, such as a platform family, CPU architecture, installed device inventory, or an administrator label.
2. **Observed capabilities and resources** — runtime-reported facts such as free memory, current disk space, accelerator availability, toolchain version, health, load, and observation time.
3. **Execution policy** — authority-controlled decisions such as whether a principal may use a capability, allowed task classes, concurrency quotas, egress rules, and resource ceilings.

These classes may be stored together or separately, but their authority and semantics MUST remain distinguishable.

**CAP-REQ-001** An implementation MUST distinguish inventory facts, runtime observations, and execution policy.

**CAP-REQ-002** A capability assertion MUST identify its subject; for core v1 the subject kind MUST be `node` and the subject reference MUST be a NodeRef defined by the Node Specification.

**CAP-REQ-003** A capability assertion MUST NOT by itself establish trust, role assignment, authorization, or permission to execute a task.

**CAP-REQ-004** Imported inventory data MUST be identified as imported or externally sourced and MUST NOT be silently promoted to an authenticated runtime observation.

**CAP-REQ-005** A self-reported capability MUST be distinguishable from an administrator-authoritative policy decision.

**CAP-REQ-006** An implementation MUST permit a subject to publish no capability data, partial capability data, or only the capabilities relevant to an authorized audience.

**CAP-REQ-007** Capability publication MUST NOT require disclosure of unrelated personal inventory, private network topology, hardware serial numbers, or other sensitive identifiers.

## 5. Capability identifiers and namespaces

A capability identifier is a stable protocol key, not a display label. Identifiers are case-sensitive and MUST be compared exactly.

The base namespace is `pacn:`. The namespace authority reserves and controls identifiers in that namespace. Extensions MUST use a namespace controlled by their defining authority or explicitly delegated to it. A bare word or vendor-specific label without a namespace is not a portable capability identifier.

Examples (illustrative vocabulary; an identifier's presence does not mean every implementation supports it):

- `pacn:compute.cpu.arch`
- `pacn:compute.cpu.logical_count`
- `pacn:compute.memory.total_bytes`
- `pacn:compute.memory.available_bytes`
- `pacn:compute.gpu.vendor`
- `pacn:compute.gpu.vram_bytes`
- `pacn:media.decode.hevc`
- `pacn:media.encode.av1`
- `pacn:toolchain.xcode`
- `pacn:toolchain.python`
- `pacn:storage.artifact.read`
- `pacn:storage.artifact.write`

**CAP-REQ-008** Every capability assertion and requirement MUST use a fully qualified, namespaced identifier.

**CAP-REQ-009** Identifiers MUST be stable, case-sensitive, and independent of localized display names.

**CAP-REQ-010** The base `pacn:` namespace MUST be controlled by the PACN specification authority; implementations MUST NOT invent new base-namespace meanings.

**CAP-REQ-011** An extension capability MUST be defined by a versioned profile or extension specification that controls or is explicitly delegated the namespace.

**CAP-REQ-012** An unknown identifier MUST be preserved when safe to do so but MUST NOT be interpreted as a known capability or permission.

**CAP-REQ-013** A capability definition MUST specify its semantic type, value domain, unit where applicable, comparison behavior, and whether it represents a static fact, dynamic observation, or policy-controlled property.

**CAP-REQ-014** Implementations MUST NOT infer capability equivalence from similar names, vendor labels, or display text.

### 5.1 Identifier syntax

All PACN machine identifiers used for capability definitions, task classes, executors, and role extensions use this grammar:

```text
identifier  = namespace ":" local-name
namespace   = "pacn" / reverse-domain
reverse-domain = label "." label *("." label)
local-name  = segment *("." segment)
segment     = lowercase-letter / (lowercase-letter *(lowercase-letter / digit / "-" / "_") (lowercase-letter / digit))
label       = alnum / (alnum *(alnum / "-") alnum)
alnum       = lowercase-letter / digit
```

Identifiers MUST contain only lowercase ASCII characters, digits, dots, hyphens, underscores, and the single namespace separator colon; MUST NOT contain whitespace; and MUST NOT exceed 255 ASCII bytes. The `pacn` namespace is reserved to the PACN specification authority. Extension namespaces MUST use a reverse-domain name controlled by the defining authority (for example, `com.vendor:compute.cuda`) or explicitly delegated by that authority. Reverse-domain labels MUST begin and end with a lowercase letter or digit. Each local-name segment MUST begin with a lowercase letter and end with a lowercase letter or digit; hyphens and underscores MAY appear only internally. Implementations MUST compare identifiers exactly and MUST NOT lowercase, normalize, alias, or infer equivalence at runtime. Display labels are not identifiers.

### 5.2 Identifier and definition stability

A capability definition is immutable for a given capability identifier and definition version. Any change to value type, domain, unit, scope semantics, supported operators, freshness defaults, or matching behavior requires a new definition version. Display labels and descriptions MAY be localized without changing protocol identity.

### 5.3 Definition version identifiers and compatibility

A capability definition version is an opaque identity token, not an ordered version number. Its syntax is:

```text
definition-version = 1*128(ALPHA / DIGIT / "." / "_" / "-" / "+")
```

The token MUST contain 1–128 ASCII characters, MUST begin with an ASCII letter or digit, MUST contain no whitespace, and MUST be compared exactly and case-sensitively. A value such as `1.10` MUST NOT be assumed newer than `1.9`; lexical or numeric ordering MUST NOT be inferred.

Core v1 matching requires an exact definition-version match between the assertion and the requirement. If the required version is not supported by the evaluator, the requirement is `invalid_requirement`. If the required version is supported but the assertion carries a different definition version, the evidence is `indeterminate`; the evaluator MUST NOT silently convert, reinterpret, or fall back to another version.

A future compatibility extension MAY define compatibility for an exact pair of definition versions. It MUST identify both versions and define the value conversion, scope, operator, freshness, and matching semantics sufficiently for independent implementations. Compatibility MUST NOT be inferred from token shape, lexical order, shared prefix, or a major/minor convention. Core v1 defines no implicit cross-version compatibility.

## 6. Value model

The protocol defines semantic value types without requiring JSON, Protocol Buffers, CBOR, SQL, or another encoding.

Supported conceptual types:

| Type | Semantics | Example |
|---|---|---|
| Boolean | true/false property | hardware decode support |
| Integer | exact whole number | logical CPU count |
| Decimal | numeric quantity where fractional precision matters | utilization ratio |
| String | defined textual value | architecture name |
| Enumeration | one value from a declared set | OS family |
| Byte quantity | non-negative integer number of bytes | memory capacity |
| Version | structured version with declared comparison rules | toolchain version |
| Set | unordered collection of distinct typed values | supported codec profiles |
| Object | schema-defined structured value with named members | GPU device descriptor |
| Range | lower/upper bound with explicit inclusivity | supported resolution |
| Boolean feature | supported / not supported assertion with state semantics | media decoder feature |

**CAP-REQ-015** A capability definition MUST declare its value type and validation constraints.

**CAP-REQ-016** Quantities representing bytes MUST use bytes as the canonical semantic unit; display units MUST NOT alter the stored or compared value.

**CAP-REQ-017** Time values MUST identify an unambiguous instant and MUST be comparable across implementations; implementations SHOULD use UTC-based timestamps.

**CAP-REQ-018** Version comparisons MUST follow the version scheme declared by the capability definition; lexical string comparison MUST NOT be assumed.

**CAP-REQ-019** A consumer MUST reject or mark invalid a value that violates the declared type or constraints; it MUST NOT silently coerce an invalid value into a different meaning.

**CAP-REQ-020** An implementation MUST preserve the distinction between a missing field and an explicit zero, false, empty set, or null value where the encoding supports those distinctions.

**CAP-REQ-021** A structured capability value MUST define the meaning of each member that participates in matching; unspecified members MUST NOT be assigned guessed semantics.

## 7. Assertion and observation semantics

A capability assertion SHOULD be modeled conceptually with the following information. Implementations may represent these fields differently while preserving the semantics.

| Member | Required semantics |
|---|---|
| subject | Subject type and stable subject identifier |
| capability_id | Fully qualified capability identifier |
| definition_version | Version of the capability definition |
| value | Typed value conforming to the definition |
| information_class | inventory_fact or runtime_observation |
| state | One of the defined assertion states |
| source | Provenance category and source identity where disclosable |
| observed_at | Time the value was observed or established |
| valid_until / freshness | Explicit expiry or a declared freshness policy |
| scope | Function, device, service, or interaction scope to which it applies |
| confidence | Optional source quality indicator with defined semantics |
| revision | Monotonic or otherwise unambiguous assertion revision within its subject/key scope |

**CAP-REQ-022** A runtime observation MUST include an observation time and source or provenance reference.

**CAP-REQ-023** An implementation MUST distinguish when a value was observed from when it was received, stored, or last synchronized.

**CAP-REQ-024** A dynamic observation MUST have a freshness rule, explicit expiry, or an explicit declaration that freshness is implementation-defined and unsuitable for decisions requiring bounded freshness.

**CAP-REQ-025** A consumer MUST NOT treat a stale observation as current evidence for a decision that requires fresh evidence.

**CAP-REQ-026** A dynamic resource observation used for task placement MUST be revalidated by the Worker or execution authority before the task starts, unless a later accepted specification defines an equivalent reservation guarantee.

**CAP-REQ-027** An observation MUST identify its scope when a capability can differ by device, process, service, role, executor, or interaction.

**CAP-REQ-028** A consumer MUST NOT generalize a scoped observation to a broader scope without an explicit definition permitting that aggregation.

**CAP-REQ-029** Confidence MUST NOT be interpreted as authorization, trust, or a probability unless the capability definition explicitly defines the scale and semantics.

**CAP-REQ-030** Implementations MUST be able to identify the provenance class of inventory imports, administrator assertions, and subject-reported observations.

### 7.1 Provenance categories

The following provenance categories have shared semantics:

| Category | Meaning |
|---|---|
| administrator_asserted | Set or attested by an authorized domain administrator or policy authority |
| subject_reported | Reported by the subject's PACN component without independent measurement |
| host_measured | Measured by a component with direct access to the relevant host/device resource |
| inventory_imported | Imported from an external inventory source; not a runtime measurement |
| derived | Computed from other assertions using a declared derivation |

A source reference MAY be redacted from an unauthorized audience, but the effective provenance category MUST remain available to an authorized decision-maker. A derived assertion MUST identify its input assertions and derivation definition/version sufficiently to reproduce or audit the result.

## 8. Capability states and absence semantics

The following evidence states are distinct and MUST NOT be collapsed. They describe the assertion, not whether a particular requester may inspect it:

| State | Meaning | Matching consequence |
|---|---|---|
| supported | Subject asserts the capability with a valid value | May match if value, freshness, scope, and policy checks pass |
| unsupported | Subject explicitly reports that the capability is not supported | Does not match a positive requirement |
| unavailable | Capability exists but cannot currently be used or observed for the stated scope | Does not match a current availability requirement |
| unknown | No reliable conclusion is available | Does not satisfy a requirement that needs proof |
| invalid | Assertion violates its definition or integrity/provenance requirements | Must not be used for matching |

Absence of an assertion is not equivalent to unsupported. A consumer may have no data, insufficient permission to view it, or an implementation that does not collect it.

**CAP-REQ-031** Implementations MUST preserve the five evidence states above where applicable; requester-specific access decisions MUST NOT mutate or replace an assertion's evidence state.

**CAP-REQ-032** Missing capability data MUST be treated as unknown for matching unless an explicit definition specifies another safe interpretation.

**CAP-REQ-033** Not-authorized MUST remain distinguishable from unsupported and unavailable to the authorized decision-maker, without leaking protected capability details to the requester.

**CAP-REQ-034** Invalid assertions MUST NOT be used as positive matching evidence.

**CAP-REQ-035** An implementation MUST NOT infer support from a Node role, hardware model, inventory label, operating-system family, or another capability unless an explicit capability definition establishes that implication.

## 9. Capability inventory, updates, and withdrawal

An implementation MAY publish complete snapshots, incremental updates, or both. The method is implementation- and communication-profile-specific, but observable merge and deletion semantics MUST be unambiguous.

**CAP-REQ-036** A capability snapshot MUST identify the subject and the snapshot's revision or observation time.

**CAP-REQ-037** A consumer MUST be able to distinguish a complete snapshot from a partial update.

**CAP-REQ-038** Omission from a partial update MUST NOT be interpreted as withdrawal.

**CAP-REQ-039** Withdrawal MUST be explicit or result from an explicitly defined expiry rule.

**CAP-REQ-040** A newer accepted assertion MUST supersede an older assertion only within the same subject, capability identifier, definition version, and scope unless a definition specifies otherwise.

**CAP-REQ-041** Implementations MUST detect or explicitly surface conflicting assertions from sources with different authority or provenance; they MUST NOT silently select a value using an undocumented precedence rule.

**CAP-REQ-042** An implementation MUST retain enough revision or ordering information to prevent an older delayed update from silently overwriting a newer assertion.

**CAP-REQ-043** Node suspension, revocation, or retirement MUST prevent the Node's assertions from being treated as current eligible Worker evidence; historical assertions MAY be retained under policy for audit.

**CAP-REQ-044** Capability withdrawal or expiry MUST NOT be interpreted as Node identity deletion or Node lifecycle transition.

## 10. Matching requirements

A capability requirement is a typed predicate over one capability identifier and, where applicable, its value, scope, freshness, and provenance.

### 10.1 Base predicate operators

A capability definition MUST declare which operators are valid for its value type. The following semantic operators form the portable base vocabulary; a definition MAY support a subset but MUST NOT redefine an operator.

| Operator | Operand type | Meaning |
|---|---|---|
| `equals` | Same declared type | Exact semantic equality; no implicit coercion |
| `not_equals` | Same declared type | Logical inverse of exact semantic equality |
| `greater_than`, `greater_than_or_equal`, `less_than`, `less_than_or_equal` | Integer, Decimal, Byte quantity; Version only with a declared ordered version scheme | Exact typed ordering |
| `contains` | Set | The subject value contains the required member |
| `contains_all`, `contains_any` | Set | The subject value contains all / at least one member of the required set |
| `within` | Range-valued subject and point operand | The point is inside the subject range, respecting endpoint inclusivity |
| `overlaps` | Range | The subject range and required range share at least one point, respecting endpoint inclusivity |

String and enumeration values support exact equality unless their definition explicitly specifies another comparison rule. Version values MUST NOT be ordered unless their definition declares a comparison scheme. Object members participate in matching only when the capability definition explicitly identifies the member and its type/comparison semantics. No regular-expression, locale-sensitive, fuzzy, or implementation-defined operator is part of the base vocabulary.

Numeric comparisons MUST use exact semantic values, not binary floating-point approximations. Byte quantities use integer bytes. Decimal precision and scale MUST be defined by the capability definition; implementations MUST NOT silently round before comparison. Range endpoints MUST declare inclusive or exclusive behavior.

### 10.2 Predicate composition and evaluation

A requirement MAY be one predicate or a composition using `and`, `or`, and `not`. The expression is an abstract semantic structure; this specification does not prescribe its wire encoding.

- Every leaf MUST identify one capability definition/version, a supported operator, and a correctly typed operand.
- `and` and `or` MUST have at least two child predicates; `not` MUST have exactly one.
- An unknown operator, unsupported mandatory definition, malformed composition, or operand type mismatch produces `invalid_requirement`.
- Evaluation MUST NOT coerce values or treat missing values as false evidence; missing, stale, conflicting, or insufficient evidence produces `indeterminate`.
- For `and`: any `no_match` yields `no_match`; otherwise any `not_authorized` yields `not_authorized`; otherwise any `indeterminate` yields `indeterminate`; otherwise the result is `match`.
- For `or`: any `match` yields `match`; otherwise any `not_authorized` yields `not_authorized`; otherwise any `indeterminate` yields `indeterminate`; otherwise the result is `no_match`.
- For `not`: `match` and `no_match` are inverted; `indeterminate` and `not_authorized` remain unchanged. Invalid expressions are rejected before evaluation.

The evaluation input MUST include a decision reference instant. Implementations MUST NOT independently substitute their local wall-clock time when comparing the same conformance vector.

### 10.3 Deterministic freshness evaluation

A freshness requirement MAY declare `max_age_ms`, a non-negative integer maximum age in milliseconds. A capability definition MAY declare a default maximum age for a dynamic observation. The assertion MAY declare `valid_until`, an absolute expiry instant.

Given an assertion, its freshness policy, and a supplied decision reference instant:

1. If the assertion lacks a required observation time, freshness is `indeterminate`.
2. If `observed_at` is later than the decision reference instant, freshness is `indeterminate`; implementations MUST NOT silently clamp or reinterpret future-dated evidence.
3. If `valid_until` is present and the decision reference instant is greater than or equal to it, the assertion is expired and freshness is `indeterminate`.
4. If an applicable `max_age_ms` exists and the elapsed age is greater than that maximum, freshness is `indeterminate`. Equality with the maximum age remains fresh.
5. If a decision requires bounded freshness but neither the requirement nor the definition supplies an applicable maximum age or expiry, freshness is `indeterminate`.

If both maximum age and expiry are present, both MUST be satisfied. The decision reference instant and all assertion instants MUST be compared as unambiguous instants at the precision supplied; transport clock synchronization and timestamp encoding remain Communication/Profile concerns.

The base matching outcomes are:

- **match** — sufficient valid evidence satisfies the predicate.
- **no_match** — valid evidence proves the predicate is false.
- **indeterminate** — evidence is absent, stale, unknown, conflicting, or insufficient.
- **not_authorized** — the requester or decision-maker lacks permission to inspect or use the relevant information.
- **invalid_requirement** — the requirement is malformed, unsupported in a mandatory way, or internally contradictory.

A Task Specification MAY define a higher-level expression that combines predicates, but it MUST preserve these distinctions. `not_authorized` is an access/decision outcome, not an assertion state; it MUST be returned only according to the Security visibility contract and MUST NOT overwrite the stored evidence state.

**CAP-REQ-045** A requirement MUST identify the capability identifier and a typed predicate supported by that capability definition.

**CAP-REQ-046** A consumer MUST NOT treat indeterminate as match.

**CAP-REQ-047** Numeric comparisons MUST use canonical units and the declared numeric domain.

**CAP-REQ-048** Version, range, set, and structured-object comparisons MUST follow the capability definition rather than implementation-specific coercion.

**CAP-REQ-049** A matching decision MUST consider the observation's state, freshness, provenance requirements, and scope in addition to its value.

**CAP-REQ-050** Capability matching MUST NOT grant authorization to execute a task, access a resource, or use a credential.

**CAP-REQ-051** A Worker MUST revalidate volatile requirements immediately before execution and MUST reject or return an explicit unsatisfied-requirement outcome if they no longer hold.

**CAP-REQ-052** A scheduler or consumer MUST report whether a candidate was excluded because of no_match, indeterminate, not_authorized, invalid_requirement, or a separate Node/Task policy decision, subject to information-disclosure policy.

## 11. Resource observations

Resource values are observations, not reservations. CPU count, free memory, free disk, GPU memory, queue depth, thermal status, and current load can change between publication and task start.

**CAP-REQ-053** Resource observations MUST identify the resource scope and measurement time.

**CAP-REQ-054** A free/available resource value MUST NOT be interpreted as reserved capacity.

**CAP-REQ-055** A consumer MUST account for the possibility that multiple tasks observe the same free capacity concurrently.

**CAP-REQ-056** A Worker MUST perform a final resource check before launching a task when the task declares a minimum resource requirement or enforceable resource budget.

**CAP-REQ-057** If a resource limit cannot be enforced, the Worker MUST NOT claim that the limit was enforced; it MUST reject the task or report a defined enforcement limitation.

**CAP-REQ-058** Total capacity, currently available capacity, configured quota, and reserved capacity MUST be represented as different semantics.

**CAP-REQ-059** A measurement failure MUST produce unknown or invalid evidence, not a fabricated zero or a stale value presented as current.

## 12. Privacy, visibility, and authority

**CAP-REQ-060** Capability visibility MUST be subject to authorization and data-minimization policy.

**CAP-REQ-061** A requester MUST NOT receive protected capability values merely because those values influence an internal placement decision.

**CAP-REQ-062** Implementations MUST avoid publishing precise device identifiers, personal inventory, private network topology, or detailed telemetry unless necessary and authorized.

**CAP-REQ-063** Capability sources and authority MUST be explicit enough for a decision-maker to distinguish administrator policy from self-reported evidence.

**CAP-REQ-064** A Worker or Node MUST NOT gain additional authority by publishing a capability, changing a reported value, or claiming a capability namespace.

## 13. Compatibility and extension behavior

**CAP-REQ-065** Implementations MUST identify the Capability Specification version and supported capability definition versions relevant to an interaction.

**CAP-REQ-066** Unknown optional capability identifiers MAY be ignored for matching while being preserved for forwarding or diagnostics where safe.

**CAP-REQ-067** An unknown mandatory capability requirement MUST produce an explicit unsupported/invalid-requirement outcome; it MUST NOT be silently ignored.

**CAP-REQ-068** An implementation MUST NOT claim conformance to an extension it does not implement.

**CAP-REQ-069** A change to the meaning, type, unit, or comparison behavior of an existing capability definition MUST follow the versioning rules in Section 5.1.

**CAP-REQ-070** Capability identifiers MUST conform to the identifier syntax in Section 5.1; extensions MUST use a controlled or explicitly delegated reverse-domain namespace.

**CAP-REQ-071** A `supported` assertion MUST include a valid value; `unsupported`, `unavailable`, and `unknown` assertions MUST NOT fabricate a positive value.

**CAP-REQ-072** When assertions conflict, an implementation MUST apply only an explicitly defined authority rule; absent such a rule, the effective result MUST be indeterminate and the conflict MUST remain observable to an authorized decision-maker.

**CAP-REQ-073** Each assertion MUST be unambiguously ordered within its subject, capability identifier, definition version, and scope, using a revision, sequence, or equivalent ordering token.

**CAP-REQ-074** A complete snapshot MUST define whether it replaces all prior assertions in its declared subject/scope or only a named subset; consumers MUST NOT infer replacement scope.

**CAP-REQ-075** An assertion's freshness evaluation MUST use its observation time and the capability definition or declared policy's freshness rule, not its receive or cache time.

**CAP-REQ-076** Given the same accepted capability definition, assertion evidence, freshness policy, requirement predicate, and decision reference instant, conforming implementations MUST produce the same semantic matching outcome, even if their internal representations differ.

**CAP-REQ-077** An extension definition MUST publish sufficient machine-readable or unambiguous normative information for an independent implementation to validate values and evaluate predicates without relying on the extension author's private implementation.

**CAP-REQ-078** Every assertion MUST identify subject, capability identifier, definition version, information class, state, and provenance category; a supported assertion MUST also include a valid value.

**CAP-REQ-079** Provenance categories MUST use the shared values defined in Section 7.1; implementations MAY add private metadata but MUST preserve the shared category.

**CAP-REQ-080** A derived assertion MUST identify its source assertions and derivation definition/version sufficiently for an authorized consumer to audit the derivation.

**CAP-REQ-081** An implementation MUST distinguish administrator policy from capability evidence in storage, query results, and matching decisions; policy values MUST NOT be represented as subject capability assertions.

**CAP-REQ-082** Capability assertions MUST use only `inventory_fact` or `runtime_observation` as their information class. Policy decisions MUST be represented separately from subject assertions, even when a policy decision consumes capability evidence.


**CAP-REQ-083** A capability matching evaluation MUST include a decision reference instant; conforming implementations MUST evaluate freshness against that supplied instant rather than an independently sampled local clock.

**CAP-REQ-084** A freshness evaluation MUST apply the deterministic rules in Section 10.3, including maximum-age and explicit-expiry boundaries; future-dated observations MUST be indeterminate.

**CAP-REQ-085** Capability definitions MUST declare the supported base predicate operators for each value type; implementations MUST reject unsupported operators and MUST NOT invent comparison behavior.

**CAP-REQ-086** Predicate composition MUST follow the `and`, `or`, and `not` semantics in Section 10.2, including the defined propagation of no_match, indeterminate, not_authorized, and invalid_requirement.

**CAP-REQ-087** Numeric and range comparisons MUST use exact declared semantics, units, precision, and endpoint inclusivity; implementations MUST NOT apply implicit coercion or rounding that changes the result.

**CAP-REQ-088** A capability definition/version MUST define all value and comparison semantics needed by an independent implementation; an implementation-specific operator or comparison rule MUST NOT be treated as portable unless published by a controlled extension definition.

## 14. Cross-specification contract

Error categories, validation phases, and primary/secondary cause precedence are defined by the [Common Error Model](common-error-model.md). Capability outcomes such as match/no_match remain decision results; when they prevent a required operation, they map to the common capability error categories.

| Concern | Authority | Capability contract |
|---|---|---|
| Subject identity, Node lifecycle and roles | Node | Reference stable subject identity; do not redefine it |
| Capability names, values, provenance and freshness | Capability | Normative authority |
| Task requirements | Task | Express predicates using Capability semantics |
| Candidate ranking and placement | Scheduling | Consume match outcomes; do not reinterpret unknown as match |
| Trust, visibility and permission | Security | Capability assertions never grant authority |
| Measurement and enforcement | Execution / platform profile | Report what can actually be observed or enforced |
| Encoding, exchange and version negotiation | Communication | Preserve the semantics defined here |

Inventory facts, observed capabilities, and execution policy MUST remain separate even when exposed through a combined record. Node roles MUST NOT be encoded as capabilities, and capabilities MUST NOT be used as role assignments.

## 15. Conformance requirements and scenarios

A conforming implementation MUST implement all applicable normative requirements and demonstrate externally observable behavior. Tests MUST NOT depend on a particular programming language, database, schema language, transport, or hardware vendor.

| ID | Scenario | Expected result |
|---|---|---|
| CAP-CONF-001 | Publish a capability for an enrolled Node | Assertion is attributable to the exact Node identity and scope |
| CAP-CONF-002 | Import inventory data for a device | Data remains marked as inventory provenance and does not become an authenticated observation |
| CAP-CONF-003 | Publish a capability with an unqualified identifier | Assertion is rejected as non-portable |
| CAP-CONF-004 | Publish an extension identifier in an unauthorized namespace | Extension is rejected or retained as unknown; no authority is inferred |
| CAP-CONF-005 | Publish an unknown namespaced capability | Consumer does not guess its meaning or treat it as a known capability |
| CAP-CONF-006 | Submit a value with the wrong declared type or unit | Value is rejected or marked invalid; no silent coercion occurs |
| CAP-CONF-007 | Omit a capability from a partial update | Existing assertion is not withdrawn |
| CAP-CONF-008 | Withdraw a capability explicitly | Consumers stop treating it as current positive evidence |
| CAP-CONF-009 | Deliver an older update after a newer revision | Older data does not silently overwrite newer data |
| CAP-CONF-010 | Publish stale free-memory data for a task requiring current memory | Evidence is indeterminate and does not satisfy the requirement |
| CAP-CONF-011 | Report capability state unsupported | Positive requirement does not match |
| CAP-CONF-012 | Report capability state unavailable | Current-use requirement does not match; capability is not mislabeled unsupported |
| CAP-CONF-013 | Omit a capability assertion entirely | Consumer treats it as unknown, not unsupported or supported |
| CAP-CONF-014 | Hide a capability from an unauthorized requester | Requester does not learn the protected value; authorized decision remains not-authorized |
| CAP-CONF-015 | Publish a capability with a scoped observation for one device or service | It is not generalized to another scope |
| CAP-CONF-016 | Publish a self-reported capability that conflicts with an administrator assertion | Conflict and provenance are surfaced; undocumented precedence is not applied |
| CAP-CONF-017 | Publish a capability indicating a GPU or toolchain | Publication does not grant permission to use it |
| CAP-CONF-018 | Report free memory and configured memory quota | Values remain distinct and are not treated as reservations |
| CAP-CONF-019 | Resource changes between scheduling and launch | Worker revalidates and rejects or reports unsatisfied requirements |
| CAP-CONF-020 | Measurement fails | Result is unknown/invalid rather than fabricated zero or current stale data |
| CAP-CONF-021 | A Node is suspended or revoked while old capabilities remain stored | Old assertions are not used as current eligible Worker evidence |
| CAP-CONF-022 | Evaluate numeric, version, set, and range predicates | Results follow declared type, unit, and comparison semantics |
| CAP-CONF-023 | Evaluate a requirement with insufficient or conflicting evidence | Result is indeterminate, not match |
| CAP-CONF-024 | Evaluate a mandatory requirement containing an unknown capability identifier that the implementation does not define | Return `invalid_requirement`; do not silently ignore the unknown mandatory requirement. Unknown optional identifiers remain eligible for the separate CAP-REQ-066 behavior |
| CAP-CONF-025 | Publish private topology or hardware identifiers without authorization | Sensitive information is not exposed |
| CAP-CONF-026 | Claim a role by publishing a similarly named capability | Capability does not create or modify Node role assignment |


| CAP-CONF-027 | Submit identifiers with uppercase, whitespace, missing namespace, malformed reverse-domain namespace, or excessive length | Invalid identifiers are rejected; no normalization or aliasing changes their identity |
| CAP-CONF-028 | Two sources publish conflicting values with no declared authority precedence | Effective result is indeterminate and conflict is observable |
| CAP-CONF-029 | Publish supported without a value, or unsupported with a fabricated positive value | Assertion is rejected or marked invalid |
| CAP-CONF-030 | Deliver assertions with out-of-order revision tokens | Older assertion does not overwrite a newer accepted assertion |
| CAP-CONF-031 | Evaluate the same predicate and evidence in two independent implementations | Both produce the same semantic matching outcome |

 
| CAP-CONF-032 | Publish assertions using each defined provenance category | Category semantics are preserved and remain distinguishable |
| CAP-CONF-033 | Publish a derived capability without source or derivation information | Assertion is rejected or marked invalid for decisions requiring provenance |
| CAP-CONF-034 | Store a policy denial beside a supported capability assertion | Query and matching preserve policy and capability as separate facts |
| CAP-CONF-035 | Two requesters with different visibility permissions query the same stored assertion | Stored assertion state remains unchanged; disclosure/access outcome follows requester policy |
| CAP-CONF-036 | Attempt to publish a policy value as a capability assertion information class | Policy is rejected as an assertion class and remains a separate policy decision |
| CAP-CONF-037 | Evaluate numeric predicates at, below, and above a threshold using exact values | Both implementations return identical boundary outcomes without floating-point drift |
| CAP-CONF-038 | Evaluate `and`, `or`, and `not` over match, no_match, indeterminate, and not_authorized leaves | Outcomes follow the composition truth rules exactly |
| CAP-CONF-039 | Evaluate an unknown operator or a type-incompatible operand | Requirement is invalid; no coercion or guessed operator semantics occur |
| CAP-CONF-040 | Evaluate an observation exactly at max_age_ms and one unit beyond | Boundary equality is fresh; beyond-boundary evidence is indeterminate |
| CAP-CONF-041 | Evaluate evidence with valid_until equal to or earlier than decision time | Evidence is expired and indeterminate |
| CAP-CONF-042 | Evaluate evidence observed after the supplied decision reference instant | Evidence is indeterminate |
| CAP-CONF-043 | Evaluate range predicates with inclusive and exclusive endpoints | Boundary and overlap results follow declared endpoint semantics |
| CAP-CONF-044 | Two implementations evaluate the same predicate, evidence, freshness policy, and decision instant | Both return the same semantic outcome |

| CAP-CONF-045 | Publish a capability for a Node whose bare Node ID collides with a Node in another domain | NodeRef preserves both domain and Node ID; assertions are not conflated |
| CAP-CONF-046 | Publish a capability with an unknown non-Node subject kind without an extension contract | Core v1 rejects or reports unsupported subject semantics; it does not coerce the subject to a Node |
| CAP-CONF-047 | Publish a GPU/device-scoped capability under a Node subject | Scope remains a subresource of that Node and does not create a new principal or Node identity |

| CAP-CONF-048 | Definition version token is empty, contains whitespace, or exceeds 128 ASCII characters | Token is rejected; no normalization occurs |
| CAP-CONF-049 | Same capability ID and definition version are published with different value/operator semantics | Conflicting definition is rejected; semantic changes require a new version |
| CAP-CONF-050 | Requirement pins version 1.2 while assertion carries version 1.3 | Matching is indeterminate unless an explicit future compatibility extension applies |
| CAP-CONF-051 | A requirement pins definition version 1.2 while the evaluator supports only version 1.3 and would otherwise be able to use that newer version | Return `invalid_requirement` as required by CAP-REQ-094; do not silently substitute the supported version 1.3 |
| CAP-CONF-052 | Assertions for versions 1.2 and 1.3 coexist for the same Node and capability ID | They remain distinct and are not silently merged |
| CAP-CONF-053 | Two implementations compare opaque versions 1.10 and 1.9 | Neither infers ordering; exact identity and explicit compatibility rules govern |
| CAP-CONF-054 | An extension declares compatibility for one exact pair of versions | Only that pair and the declared semantics are accepted; no neighboring version is inferred |
| CAP-CONF-055 | Capability outcomes include no_match, indeterminate, not_authorized, or invalid_requirement | Each maps to its distinct Common Error Model meaning; stored evidence is not mutated |

### 15.1 Requirement traceability

| Requirement IDs | Conformance coverage |
|---|---|
| CAP-REQ-001–007 | CAP-CONF-001, 002, 014, 025 |
| CAP-REQ-008–014 | CAP-CONF-003, 004, 005, 026 |
| CAP-REQ-015–021 | CAP-CONF-006, 018, 022 |
| CAP-REQ-022–030 | CAP-CONF-009, 010, 015, 016, 020 |
| CAP-REQ-031–035 | CAP-CONF-011–014, 017, 023 |
| CAP-REQ-036–044 | CAP-CONF-007–009, 021 |
| CAP-REQ-045–052 | CAP-CONF-010, 011, 014, 019, 022–024 |
| CAP-REQ-053–059 | CAP-CONF-018–020 |
| CAP-REQ-060–064 | CAP-CONF-014, 017, 025, 026 |
| CAP-REQ-065–069 | CAP-CONF-004, 005, 024 |
| CAP-REQ-070–077 | CAP-CONF-027–031 |
| CAP-REQ-078–082 | CAP-CONF-032–036 |
| CAP-REQ-083–088 | CAP-CONF-037–044 |
| CAP-REQ-089–090 | CAP-CONF-045–047 |
| CAP-REQ-091–097 | CAP-CONF-048–054 |
| CAP-REQ-098 | CAP-CONF-055 |

**CAP-REQ-089** A core v1 capability assertion MUST identify its subject using a NodeRef containing both Administrative Domain ID and Node ID; a bare Node ID MUST NOT be used as a portable subject reference.

**CAP-REQ-090** A capability scope MAY identify a device, service, executor, or interaction within its Node subject, but MUST NOT implicitly create or identify a separate Node or Security principal. Any non-Node subject kind requires a separately versioned extension specification defining its identity and reference semantics.

**CAP-REQ-091** A capability definition version MUST use the opaque version-token syntax in Section 5.3 and MUST be compared exactly and case-sensitively.

**CAP-REQ-092** A capability identifier and definition-version pair MUST identify immutable semantic meaning; any normative semantic change MUST use a new definition version.

**CAP-REQ-093** Core v1 capability matching MUST require exact equality between the assertion definition version and the requirement definition version.

**CAP-REQ-094** If the evaluator does not support a required definition version, it MUST return `invalid_requirement`; if a supported requirement version is paired with evidence from a different version, the matching result MUST be `indeterminate`.

**CAP-REQ-095** Implementations MUST NOT infer definition-version ordering or compatibility through lexical comparison, numeric parsing, shared prefixes, or assumed semantic-version conventions.

**CAP-REQ-096** Assertions for different definition versions MUST remain distinct and MUST NOT be merged as one assertion merely because their capability identifiers and scopes match.

**CAP-REQ-097** Any future cross-version compatibility MUST be declared for an exact version pair by the definition authority and MUST specify deterministic value, scope, operator, freshness, and matching semantics; core v1 defines no implicit compatibility.

**CAP-REQ-098** When a Capability outcome is exposed as an operation failure, implementations MUST map it to the Common Error Model without conflating `no_match`, `indeterminate`, `not_authorized`, or `invalid_requirement`.

## 16. Open decisions and acceptance checklist

The following remain explicit review items, not implicit permissions to invent incompatible behavior:

- The initial PACN-owned capability catalogue and its definition versions.
- Whether a future common schema package will publish machine-readable definitions.
- Standard freshness classes for common resource observations.
- A canonical representation for compound device inventories and multi-device scopes.
- Extension namespace registration and delegation governance.
- Conformance harness bindings and cross-language test vectors.

The project owner accepted Capability v0.1.8 as part of the PACN MVP v1 design baseline. The open decisions above remain deferred and do not authorize implementations to invent incompatible behavior. Acceptance does not award L2/L3 or establish implementation conformance.

## 17. Change control

Changes to accepted capability semantics MUST update the relevant definitions, compatibility rules, conformance scenarios, and Task/Scheduling references. An implementation profile MUST NOT silently redefine a PACN capability identifier.
