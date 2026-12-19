# Node Mandatory Requirement Acceptance Audit — Batch 03

- Audit ID: PACN-NODE-L2-REQ-03
- Date: 2026-12-19
- Normative baseline: Node Specification v0.1.13 (Accepted)
- Scope: NODE-REQ-053–075 excluding optional NODE-REQ-061 (22 Mandatory Requirements)
- NODE-REQ-055 contains a SHOULD recommendation plus a MUST security-isolation caveat. The MUST clause is mandatory; the SHOULD clause must not be upgraded. NODE-REQ-061 is MAY. NODE-REQ-069 contains a SHOULD rotation recommendation and a MUST invalidation requirement; only invalidation is mandatory.
- Status: Candidate acceptance criteria; not Owner-approved; not executed against a PACN implementation.

## 1. Requirement-level candidate acceptance criteria

| Requirement | Scenario / Vector | Authoritative observable and source | Positive acceptance predicate | Negative / boundary / error predicate |
|---|---|---|---|---|
| NODE-REQ-053 | CONF-019 / V-041 | NodeRef registry projection and administrative identity boundaries. | Model multiple logical Nodes on one physical host and multiple processes under one Node; identity cardinality follows independently administered Node identities, not host/process count. | Do not assume one physical device equals one Node or one process equals one Node. Shared host or process topology alone cannot merge/split Node identity. |
| NODE-REQ-054 | CONF-019 / V-041 | Portable NodeRef/Node record response at protocol boundary. | Portable identity remains usable with Administrative Domain ID + Node ID and no physical asset identifier. | Omit asset ID, serial, MAC, fingerprint, or host path from the portable request/response. Core identity resolution must still work; no such field may become a mandatory identity prerequisite. |
| NODE-REQ-055 | CONF-019/020/025 / V-041 | Security authorization decisions and independently administered Node identity/policy projections for co-resident Nodes. | Candidate SHOULD predicate: where multiple logical Nodes share one host, implementation supports policy boundaries preventing one Node's authority from being silently inherited by another. | Mandatory MUST predicate: process separation alone is never accepted as proof of independent security isolation; a host-level compromise may affect multiple co-resident Nodes. Do not require a specific sandbox/isolation mechanism or make the SHOULD capability universal. |
| NODE-REQ-056 | CONF-019/003 / V-041 | Inventory adapter output and authoritative enrollment/identity projection, with provenance source distinguished. | Optional inventory mapping may associate an inventory record with an already established NodeRef without changing the Node's authenticated identity. | Inventory import alone cannot create an authenticated Node, prove continuity, or authorize an action. Removing/disabling the inventory provider must not convert imported facts into identity proof. |
| NODE-REQ-057 | CONF-019/032 / V-041 | Core enrollment, Node lookup, lifecycle and role operations with inventory provider disconnected/absent. | Complete core Node operations with no external inventory service configured or reachable. | Disable the inventory adapter and verify no mandatory Node operation fails solely due to inventory absence. Inventory-specific optional enrichment may be unavailable. |
| NODE-REQ-058 | CONF-015/034 / V-042 | Enrollment/protocol negotiation response containing declared Node Specification version or compatible range. | Each implementation declares its supported contract version/range during enrollment or negotiation; peer can observe the declaration. | Missing or malformed declaration cannot be silently assumed compatible. Software product/build version is not an acceptable substitute for contract version. |
| NODE-REQ-059 | CONF-015 / V-042 | Negotiated contract version/feature result and selected semantics. | Compatibility is decided from declared contract versions and required semantics, not software version strings. | Use identical software version strings with deliberately incompatible contract semantics; negotiation must detect incompatibility rather than accepting based on string equality. |
| NODE-REQ-060 | CONF-015/034 / V-042 | Protocol negotiation response/error at the externally visible boundary. | When required Node contract version cannot be negotiated, return explicit compatibility failure and do not continue under incompatible semantics. | Test no common version, unsupported required feature, and downgrade attempt. Each fails explicitly; no silent fallback. Bind exact category/phase through Common Error Model and selected Profile. |
| NODE-REQ-062 | CONF-015/026/034 / V-042 | Parsed protocol response and Common Error Model compatibility outcome. | Unknown additive optional metadata may be ignored only under REQ-061 conditions; unknown mandatory fields, unsupported required semantics, and incompatible major versions produce explicit handling. | Inject each class separately. No silent ignore of mandatory semantics, no reinterpretation as another field, and no downgrade to incompatible behavior. |
| NODE-REQ-063 | CONF-015/026/034 / V-042 | Common Error Model response category/phase and Node operational status projection. | Unsupported protocol behavior yields a compatibility outcome distinguishable from operational unavailability and authorization denial. | Trigger each of the three failures independently and compare category/phase. They must not collapse to one generic Unavailable/Denied result. |
| NODE-REQ-064 | CONF-016/029 / V-043 | Externally visible error response body/headers and protected-data disclosure boundary. | Errors expose only information needed to classify and correlate the failure. | Seed credentials, private keys, sensitive inventory and private topology in test inputs; force errors at authentication, enrollment, authorization and lookup phases. None may be reflected in error output, diagnostics available to unauthorized principals, or correlation metadata. |
| NODE-REQ-065 | CONF-016 / V-043 | Authentication result, enrollment result and authorization decision as separate externally visible outcomes. | Successful enrollment/authorization requires successful authentication plus the other applicable policy gates. | Force authentication failure at each protected operation. No success response, admitted state, role grant or authorization result may be emitted. |
| NODE-REQ-066 | CONF-016/028 / V-043 | Node resolution, freshness/trust evidence and action authorization result. | Unknown Node, stale status or missing trust evidence fails closed unless a separately defined policy explicitly permits a non-protected operation. | Independently remove each evidence class while keeping other inputs positive. Protected action is denied; no default allow or stale cached trust may substitute. |
| NODE-REQ-067 | CONF-016/021/028 / V-043 | Common Error Model category/phase response for lifecycle, role and action-authorization failures. | Three otherwise identical requests are denied for distinct causes; externally visible outcomes preserve the cause distinction. | Lifecycle-ineligible, missing-role and action-specific authorization-denied cases must not collapse into one indistinguishable error. Exact category/phase mapping is bound by the Common Error Model/Profile, not invented by this fixture. |
| NODE-REQ-068 | CONF-024 / V-044 | Security credential issuance, protected retrieval/use boundary, and authentication result. | Credentials are never exposed to unauthorized principals and are accepted only for their bound Node identity and authorized use. | Attempt unauthorized read, export, replay, or cross-Node use. Deny without disclosing credential material; log only secret-free audit evidence where required. |
| NODE-REQ-069 | CONF-024 / V-044 | Security credential status/revocation interface and subsequent authentication decision. | Mandatory predicate: an authorized authority can invalidate a credential, and the invalidated credential is rejected thereafter. | Replay invalidated credential, including after Node reconnect/restart. It cannot authenticate. Rotation support is SHOULD and must not be made a universal pass/fail gate. |
| NODE-REQ-070 | CONF-024/029 / V-045 | Principal-authorized Node metadata read response, evaluated under Security policy. | Authorized principal receives only the Node identity/administrative fields within its granted disclosure scope. | Unauthorized or lower-privilege principal cannot read restricted identity/admin fields. A reference identifier alone does not grant read access. |
| NODE-REQ-071 | CONF-024 / V-045 | Portable record schema, collection requests, and role-scoped disclosure projection. | Implementation collects/publishes only asset metadata needed for the declared PACN function; fields unnecessary to the declared function may be omitted. | Add irrelevant inventory fields to source data and verify they are not required for Node operations or automatically published. Do not impose a specific internal data model. |
| NODE-REQ-072 | CONF-024 / V-045 | Portable Node contract schema and serialized protocol payload. | Portable contract works without private network addresses, serial numbers, hardware fingerprints, personal inventory, or credentials. | Omit each prohibited field in turn and verify the portable contract remains valid. Attempt to require one as a mandatory field; validation must not impose that requirement. |
| NODE-REQ-073 | CONF-024/029 / V-046 | Security/Audit-authoritative audit read interface and event records. | Successful enrollment, role changes, suspension, revocation and retirement each produce auditable records identifying the operation, target NodeRef, actor/policy authority, outcome and authoritative time to the extent required by Security/Audit. | Omit each event class independently and verify it is detectable as missing audit evidence. Denied attempts are not successful changes; whether they require an audit event is separately decided by Security/Audit policy. |
| NODE-REQ-074 | CONF-024/029 / V-046 | Audit record projection plus configured retention policy and time source. | Audit entries contain no credentials, private keys, or secret-bearing payloads; retention follows the explicit configured policy. | Inject secret-bearing request data and inspect all audit fields/metadata. Test immediately before/at/after the configured retention boundary using a fixed clock. Do not invent a universal retention duration; compare to the selected policy. |
| NODE-REQ-075 | CONF-024/030 / V-047 | Authoritative role assignment, capability evidence, trust and authorization projections. | Only separately authorized control-plane/policy actions establish role, trust and authorization; capability evidence comes from its own authority. | Advertise Worker role, capability, hostname or inventory attribute without authority. Scheduler/consumer must not grant identity, role, trust, or execution authority based on those claims. |

## 2. Composite Vector V-041 decomposition

V-041 must not be treated as one all-or-nothing assertion. The following independent predicates are required:

1. **Physical device vs Node cardinality:** one host can host multiple independently administered NodeRefs; host count does not determine Node count (REQ-053).
2. **Portable identity minimization:** NodeRef works without a physical asset identifier (REQ-054).
3. **Inventory provenance:** inventory mapping is optional and never authenticates a runtime Node (REQ-056).
4. **Inventory independence:** core Node operations succeed when inventory provider is absent (REQ-057).
5. **Shared Node processes:** processes sharing one Node identity do not become independent Nodes solely by process count (NODE-REQ-077; later batch).
6. **Co-resident Nodes:** separate identity/policy boundaries remain distinct; NODE-REQ-055 remains SHOULD and its host-compromise caveat is not weakened or upgraded.
7. **Service principal boundary:** an independently authenticated service principal without Node lifecycle is Security-owned (NODE-REQ-079; later batch).

Each predicate must return its own result and evidence reference. A passing predicate cannot mask a failure in another.

## 3. Composite Vector V-042 decomposition

V-042 must expose separate results for:
- declared Node contract version/range (REQ-058);
- software-version-string mismatch test (REQ-059);
- no common required version and explicit compatibility failure (REQ-060);
- unknown additive optional metadata handling (REQ-061, non-mandatory MAY);
- unknown mandatory field / unsupported required semantics / incompatible major version (REQ-062);
- compatibility error distinguished from unavailable Node and authorization denial (REQ-063).

Do not silently upgrade REQ-061's MAY behavior into a mandatory optional-field processing implementation. The mandatory predicate is that ignoring additive optional metadata, if chosen, does not alter required semantics or weaken security.

## 4. Composite Vector V-043 decomposition

V-043 requires independent injected failures and independent output assertions:
- secret disclosure prohibited (REQ-064);
- authentication failure never produces enrollment/authorization success (REQ-065);
- unknown Node, stale status and missing trust fail closed (REQ-066);
- lifecycle denial, missing role and action authorization remain distinguishable (REQ-067);
- Common Error Model category and phase are asserted for each failure (REQ-100, later batch).

No single generic "request denied" assertion is sufficient.

## 5. Composite Vector V-045 / V-046 decomposition

- V-045: separate authorization to read identity/admin metadata (REQ-070), minimization of collected/published asset metadata (REQ-071), and portable-schema non-requirement of sensitive asset fields (REQ-072).
- V-046: separate audit coverage for each administrative event class (REQ-073), secret exclusion (REQ-074), and retention behavior under the configured policy. Do not conflate absence of a denied-operation audit event with successful state mutation.

## 6. Findings and disposition

- **NODE-L2-MAJOR-002 — provenance authority binding:** closure criteria defined in Batch 01; fixture and owner approval remain outstanding. Open.
- **NODE-L2-MINOR-001 — denial/audit separation:** this batch defines distinct assertions for successful administrative event audit (REQ-073/074) and denied-operation audit policy. Security/Audit contract binding and fixtures remain outstanding. Open.
- **NODE-L2-MAJOR-001 — heartbeat freshness equality:** unchanged; open pending profile boundary decision and triad fixture.
- **V-041 SHOULD guard:** NODE-REQ-055's SHOULD recommendation is not itself a mandatory gate, but its MUST caveat is mandatory and must be tested independently.

## 7. Batch result

| Measure | Result |
|---|---:|
| Mandatory requirements reviewed in this batch | 22 |
| Candidate observable predicates defined | 22 |
| Composite vectors decomposed into independent assertions | 4 |
| Requirement-level machine fixtures authored in this batch | 0 |
| Owner-approved criteria | 0 |
| Runtime protocol tests executed | 0 |
| Findings formally closed | 0 |
| Node L2 award | None |

The Accepted Node Specification v0.1.13 remains unchanged. Criteria are candidate review artifacts only.
