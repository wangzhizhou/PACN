# PACN Core Requirement Coverage Matrix

- Document ID: PACN-REQUIREMENT-COVERAGE
- Version: 0.1.48
- Status: **Draft — generated review artifact**
- Date: 2026-12-19
- Source contracts: Node v0.1.13, Capability v0.1.8, Task v0.1.22, Security v0.1.0, Scheduling v0.1.0, Execution v0.1.0, Communication v0.1.0, Artifact v0.1.0, Common Error Model v0.1.4
- Related: [Core Semantic Test Vectors](core-semantic-test-vectors.md), [Conformance Harness Specification](conformance-harness-specification.md)

## 1. Purpose

This matrix joins normative requirement IDs to their specification conformance scenarios and the current human-readable semantic vectors. It makes coverage gaps explicit for independent implementers and conformance-suite development.

This matrix is generated from the current specification traceability tables and vector requirement references. It is not itself proof that a requirement is fully tested or that an implementation conforms.

## 2. Coverage summary

| Measure | Current value |
|---|---:|
| Normative requirements | 544 |
| Requirements with at least one conformance scenario | 544 |
| Requirements referenced by at least one semantic vector | 544 |
| Requirements without a current semantic vector | 0 |
| Semantic vector reference coverage | 100.0% |
| Specification conformance scenarios | 303 |
| Human-readable semantic vectors | 379 |

A requirement marked **Scenario only** has a normative conformance scenario in its owning specification but is not yet referenced by a vector in the current semantic vector package. A **Human-readable vector** is not yet a machine-executable fixture unless it has been materialized in the fixture package format defined by the Conformance Harness Specification.


## 2.1 Executable coverage status (2026-12-19)

| Measure | Current value |
|---|---:|
| Mandatory requirements | 536 |
| Mandatory requirements with authored fixture references | 184 |
| Mandatory requirements exercised by local semantic harness | 5 |
| Mandatory requirements with normative protocol-surface evidence | 0 |
| Mandatory requirements in authored fixtures but not yet executed | 179 |
| Mandatory requirements with planned fixtures only | 352 |
| Planned fixture records | 320 |
| Authored machine-readable fixtures across review packages | 16 |
| Planned fixtures not yet authored | 316 |

A machine-readable fixture is not automatically an executed test. Only PACN-MVP-MVP-CONF-004 currently passes in the local semantic harness; it is not normative protocol-surface implementation evidence. The other three first-batch fixtures are deliberately reported as unexecuted errors by the current Adapter. The overall Profile result remains incomplete.

## 2.2 Task L2 focused review package (2026-12-19)\n\nFive Task state-machine fixture files now cover 77 Mandatory Task Requirement IDs and 62 of 117 Task scenarios / 37 of 84 Task vectors. The package is structurally validated but not executed. See [Task L2 focused semantic review](../reviews/task-l2-focused-semantic-review-01.md) and `fixtures/task-l2-review/package.json`.\n\n## 2.3 Task requirement and fixture completion (2026-12-19)

All **165/165 Mandatory Task Requirements** now have requirement-level candidate observables and authored machine-readable fixture references. The 88 requirements left unreviewed after the first semantic pass have been mapped into 88 requirement-linked cases; seven previously reviewed Task requirements that lacked package fixture references were also added, closing the Task package's reference gap.

The Task review package now contains 12 fixture files and 164 cases. It includes focused fixtures for cancellation/terminal races, event sequence continuity, typed identity/version compatibility, resource constraints, Common Error Model semantics, Node lifecycle ordering at LaunchGate, and Artifact Output Reservation/Task Authority acceptance. All Task Scenario and Vector review inventories remain 117/117 and 84/84 respectively.

Structural validation confirms valid JSON, fixture format, required top-level sections, case/result count parity, unique requirement refs per fixture, and complete coverage of all 165 Task Mandatory Requirement IDs. All Task Scenario refs resolve to the Task Specification. Cross-spec vector refs are retained where a Task requirement explicitly depends on Artifact, Identifier, or cross-spec vectors.

These fixtures are **authored but not executed**. They are candidate semantic vectors under the dedicated review profile, not formal protocol-surface evidence. TASK-L2-MAJOR-001 and F-005 remain Open until the candidate authority-boundary wording is accepted and verified against a conforming protocol implementation. Task L2 is not declared complete.

## 3. Requirement-level matrix

| Requirement | Conformance scenarios | Semantic vectors | Current fixture status |
|---|---|---|---|
| CAP-REQ-001 | CAP-CONF-001 | CAP-V-034 | Planned fixture only |
| CAP-REQ-002 | CAP-CONF-001 | CAP-V-026 | Planned fixture only |
| CAP-REQ-003 | CAP-CONF-001, CAP-CONF-017, CAP-CONF-026 | CAP-V-034 | Planned fixture only |
| CAP-REQ-004 | CAP-CONF-001, CAP-CONF-002 | CAP-V-034 | Planned fixture only |
| CAP-REQ-005 | CAP-CONF-001 | CAP-V-034 | Planned fixture only |
| CAP-REQ-006 | CAP-CONF-001 | CAP-V-034 | Planned fixture only |
| CAP-REQ-007 | CAP-CONF-001, CAP-CONF-025 | CAP-V-034 | Planned fixture only |
| CAP-REQ-008 | CAP-CONF-003 | CAP-V-035 | Planned fixture only |
| CAP-REQ-009 | CAP-CONF-003 | CAP-V-035 | Planned fixture only |
| CAP-REQ-010 | CAP-CONF-003 | CAP-V-035 | Planned fixture only |
| CAP-REQ-011 | CAP-CONF-003 | CAP-V-035 | Planned fixture only |
| CAP-REQ-012 | CAP-CONF-003, CAP-CONF-005, CAP-CONF-024 | CAP-V-035 | Planned fixture only |
| CAP-REQ-013 | CAP-CONF-003 | CAP-V-035 | Planned fixture only |
| CAP-REQ-014 | CAP-CONF-003 | CAP-V-035 | Planned fixture only |
| CAP-REQ-015 | CAP-CONF-006 | CAP-V-001, CAP-V-021 | Planned fixture only |
| CAP-REQ-016 | CAP-CONF-006 | CAP-V-002, CAP-V-003 | Planned fixture only |
| CAP-REQ-017 | CAP-CONF-006 | CAP-V-036 | Planned fixture only |
| CAP-REQ-018 | CAP-CONF-006 | CAP-V-036 | Planned fixture only |
| CAP-REQ-019 | CAP-CONF-006 | CAP-V-014 | Planned fixture only |
| CAP-REQ-020 | CAP-CONF-006 | CAP-V-036 | Planned fixture only |
| CAP-REQ-021 | CAP-CONF-006 | CAP-V-036 | Planned fixture only |
| CAP-REQ-022 | CAP-CONF-009 | CAP-V-037 | Planned fixture only |
| CAP-REQ-023 | CAP-CONF-009 | CAP-V-037 | Planned fixture only |
| CAP-REQ-024 | CAP-CONF-009 | CAP-V-037 | Authored fixture; not executed |
| CAP-REQ-025 | CAP-CONF-009 | CAP-V-037 | Authored fixture; not executed |
| CAP-REQ-026 | CAP-CONF-009 | CAP-V-037, XSP-V-002 | Authored fixture; not executed |
| CAP-REQ-027 | CAP-CONF-009, CAP-CONF-015 | CAP-V-037 | Planned fixture only |
| CAP-REQ-028 | CAP-CONF-009, CAP-CONF-015 | CAP-V-037 | Planned fixture only |
| CAP-REQ-029 | CAP-CONF-009 | CAP-V-037 | Planned fixture only |
| CAP-REQ-030 | CAP-CONF-009, CAP-CONF-002 | CAP-V-034 | Planned fixture only |
| CAP-REQ-031 | CAP-CONF-011, CAP-CONF-012, CAP-CONF-013, CAP-CONF-014 | CAP-V-016, CAP-V-017 | Planned fixture only |
| CAP-REQ-032 | CAP-CONF-011, CAP-CONF-012, CAP-CONF-013, CAP-CONF-014 | CAP-V-018 | Planned fixture only |
| CAP-REQ-033 | CAP-CONF-011, CAP-CONF-012, CAP-CONF-013, CAP-CONF-014 | CAP-V-038 | Planned fixture only |
| CAP-REQ-034 | CAP-CONF-011, CAP-CONF-012, CAP-CONF-013, CAP-CONF-014 | CAP-V-038 | Planned fixture only |
| CAP-REQ-035 | CAP-CONF-011, CAP-CONF-012, CAP-CONF-013, CAP-CONF-014, CAP-CONF-026 | CAP-V-038 | Planned fixture only |
| CAP-REQ-036 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009 | CAP-V-039 | Planned fixture only |
| CAP-REQ-037 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009 | CAP-V-039 | Planned fixture only |
| CAP-REQ-038 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009 | CAP-V-039 | Planned fixture only |
| CAP-REQ-039 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009 | CAP-V-039 | Planned fixture only |
| CAP-REQ-040 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009 | CAP-V-020, XSP-V-003 | Planned fixture only |
| CAP-REQ-041 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009, CAP-CONF-016 | CAP-V-019 | Planned fixture only |
| CAP-REQ-042 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009, CAP-CONF-016 | CAP-V-040, XSP-V-003 | Planned fixture only |
| CAP-REQ-043 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009, CAP-CONF-021 | CAP-V-040, XSP-V-001, XSP-V-005 | Planned fixture only |
| CAP-REQ-044 | CAP-CONF-007, CAP-CONF-008, CAP-CONF-009 | CAP-V-040 | Planned fixture only |
| CAP-REQ-045 | CAP-CONF-010, CAP-CONF-022 | CAP-V-041 | Authored fixture; not executed |
| CAP-REQ-046 | CAP-CONF-010, CAP-CONF-023 | CAP-V-041 | Planned fixture only |
| CAP-REQ-047 | CAP-CONF-010, CAP-CONF-022 | CAP-V-041 | Authored fixture; not executed |
| CAP-REQ-048 | CAP-CONF-010, CAP-CONF-022 | CAP-V-022, CAP-V-023, CAP-V-024 | Authored fixture; not executed |
| CAP-REQ-049 | CAP-CONF-010, CAP-CONF-023 | CAP-V-041 | Authored fixture; not executed |
| CAP-REQ-050 | CAP-CONF-010, CAP-CONF-017, CAP-CONF-026 | CAP-V-041 | Planned fixture only |
| CAP-REQ-051 | CAP-CONF-010 | CAP-V-041 | Planned fixture only |
| CAP-REQ-052 | CAP-CONF-010, CAP-CONF-023 | CAP-V-041 | Authored fixture; not executed |
| CAP-REQ-053 | CAP-CONF-018, CAP-CONF-019, CAP-CONF-020 | CAP-V-042 | Planned fixture only |
| CAP-REQ-054 | CAP-CONF-018, CAP-CONF-019, CAP-CONF-020 | CAP-V-042 | Planned fixture only |
| CAP-REQ-055 | CAP-CONF-018, CAP-CONF-019, CAP-CONF-020 | CAP-V-042 | Planned fixture only |
| CAP-REQ-056 | CAP-CONF-018, CAP-CONF-019, CAP-CONF-020 | CAP-V-042 | Planned fixture only |
| CAP-REQ-057 | CAP-CONF-018, CAP-CONF-019, CAP-CONF-020 | CAP-V-042 | Planned fixture only |
| CAP-REQ-058 | CAP-CONF-018, CAP-CONF-019, CAP-CONF-020 | CAP-V-042 | Planned fixture only |
| CAP-REQ-059 | CAP-CONF-018, CAP-CONF-019, CAP-CONF-020 | CAP-V-042 | Planned fixture only |
| CAP-REQ-060 | CAP-CONF-014 | CAP-V-043 | Planned fixture only |
| CAP-REQ-061 | CAP-CONF-014 | CAP-V-043 | Planned fixture only |
| CAP-REQ-062 | CAP-CONF-014 | CAP-V-043 | Planned fixture only |
| CAP-REQ-063 | CAP-CONF-014 | CAP-V-038 | Planned fixture only |
| CAP-REQ-064 | CAP-CONF-014 | CAP-V-038 | Planned fixture only |
| CAP-REQ-065 | CAP-CONF-004 | CAP-V-044 | Planned fixture only |
| CAP-REQ-066 | CAP-CONF-004, CAP-CONF-024 | CAP-V-044 | Optional; not required |
| CAP-REQ-067 | CAP-CONF-004 | CAP-V-044 | Planned fixture only |
| CAP-REQ-068 | CAP-CONF-004 | CAP-V-044 | Planned fixture only |
| CAP-REQ-069 | CAP-CONF-004 | CAP-V-044 | Planned fixture only |
| CAP-REQ-070 | CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031 | ID-002, ID-003, ID-004, ID-005, ID-006, ID-007, ID-008, ID-009, ID-010 | Planned fixture only |
| CAP-REQ-071 | CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031 | CAP-V-038 | Planned fixture only |
| CAP-REQ-072 | CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031 | CAP-V-040 | Planned fixture only |
| CAP-REQ-073 | CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031 | CAP-V-040, XSP-V-003 | Planned fixture only |
| CAP-REQ-074 | CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031 | CAP-V-039 | Planned fixture only |
| CAP-REQ-075 | CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031 | CAP-V-037, XSP-V-002 | Planned fixture only |
| CAP-REQ-076 | CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031 | CAP-V-025, XSP-V-002 | Planned fixture only |
| CAP-REQ-077 | CAP-CONF-027, CAP-CONF-028, CAP-CONF-029, CAP-CONF-030, CAP-CONF-031 | CAP-V-035 | Planned fixture only |
| CAP-REQ-078 | CAP-CONF-032, CAP-CONF-033, CAP-CONF-034, CAP-CONF-035, CAP-CONF-036 | CAP-V-038 | Planned fixture only |
| CAP-REQ-079 | CAP-CONF-032, CAP-CONF-033, CAP-CONF-034, CAP-CONF-035, CAP-CONF-036 | CAP-V-038 | Planned fixture only |
| CAP-REQ-080 | CAP-CONF-032, CAP-CONF-033, CAP-CONF-034, CAP-CONF-035, CAP-CONF-036 | CAP-V-038 | Planned fixture only |
| CAP-REQ-081 | CAP-CONF-032, CAP-CONF-033, CAP-CONF-034, CAP-CONF-035, CAP-CONF-036 | CAP-V-015 | Planned fixture only |
| CAP-REQ-082 | CAP-CONF-032, CAP-CONF-033, CAP-CONF-034, CAP-CONF-035, CAP-CONF-036 | CAP-V-034 | Planned fixture only |
| CAP-REQ-083 | CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044 | CAP-V-004, CAP-V-005, CAP-V-006, CAP-V-007, CAP-V-050, XSP-V-002 | Planned fixture only |
| CAP-REQ-084 | CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044 | CAP-V-037, CAP-V-045, CAP-V-050, XSP-V-002 | Planned fixture only |
| CAP-REQ-085 | CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044 | CAP-V-013, CAP-V-051 | Planned fixture only |
| CAP-REQ-086 | CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044 | CAP-V-008, CAP-V-009, CAP-V-010, CAP-V-011, CAP-V-012, CAP-V-049 | Planned fixture only |
| CAP-REQ-087 | CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044 | CAP-V-045, CAP-V-051 | Planned fixture only |
| CAP-REQ-088 | CAP-CONF-037, CAP-CONF-038, CAP-CONF-039, CAP-CONF-040, CAP-CONF-041, CAP-CONF-042, CAP-CONF-043, CAP-CONF-044 | CAP-V-035, CAP-V-051 | Planned fixture only |
| CAP-REQ-089 | CAP-CONF-045, CAP-CONF-046, CAP-CONF-047 | CAP-V-046 | Planned fixture only |
| CAP-REQ-090 | CAP-CONF-045, CAP-CONF-046, CAP-CONF-047 | CAP-V-027 | Planned fixture only |
| CAP-REQ-091 | CAP-CONF-048, CAP-CONF-049, CAP-CONF-050, CAP-CONF-051, CAP-CONF-052, CAP-CONF-053, CAP-CONF-054 | CAP-V-028, CAP-V-032 | Planned fixture only |
| CAP-REQ-092 | CAP-CONF-048, CAP-CONF-049, CAP-CONF-050, CAP-CONF-051, CAP-CONF-052, CAP-CONF-053, CAP-CONF-054 | CAP-V-031 | Planned fixture only |
| CAP-REQ-093 | CAP-CONF-048, CAP-CONF-049, CAP-CONF-050, CAP-CONF-051, CAP-CONF-052, CAP-CONF-053, CAP-CONF-054 | CAP-V-029 | Planned fixture only |
| CAP-REQ-094 | CAP-CONF-048, CAP-CONF-049, CAP-CONF-050, CAP-CONF-051, CAP-CONF-052, CAP-CONF-053, CAP-CONF-054 | CAP-V-030, ERR-V-017 | Planned fixture only |
| CAP-REQ-095 | CAP-CONF-048, CAP-CONF-049, CAP-CONF-050, CAP-CONF-051, CAP-CONF-052, CAP-CONF-053, CAP-CONF-054 | CAP-V-047 | Planned fixture only |
| CAP-REQ-096 | CAP-CONF-048, CAP-CONF-049, CAP-CONF-050, CAP-CONF-051, CAP-CONF-052, CAP-CONF-053, CAP-CONF-054 | CAP-V-047 | Planned fixture only |
| CAP-REQ-097 | CAP-CONF-048, CAP-CONF-049, CAP-CONF-050, CAP-CONF-051, CAP-CONF-052, CAP-CONF-053, CAP-CONF-054 | CAP-V-033 | Planned fixture only |
| CAP-REQ-098 | CAP-CONF-055 | CAP-V-048 | Planned fixture only |
| ERR-REQ-001 | ERR-CONF-009 | ERR-V-012 | Planned fixture only |
| ERR-REQ-002 | ERR-CONF-009 | ERR-V-013 | Planned fixture only |
| ERR-REQ-003 | ERR-CONF-005, ERR-CONF-006, ERR-CONF-007, ERR-CONF-008, ERR-CONF-009 | ERR-V-001 | Planned fixture only |
| ERR-REQ-004 | ERR-CONF-005, ERR-CONF-006, ERR-CONF-007, ERR-CONF-008, ERR-CONF-009 | ERR-V-013 | Planned fixture only |
| ERR-REQ-005 | ERR-CONF-005, ERR-CONF-006, ERR-CONF-007, ERR-CONF-008, ERR-CONF-009 | ERR-V-002, ERR-V-003, XSP-V-004 | Planned fixture only |
| ERR-REQ-006 | ERR-CONF-005, ERR-CONF-006, ERR-CONF-007, ERR-CONF-008, ERR-CONF-009 | ERR-V-004, ERR-V-005 | Planned fixture only |
| ERR-REQ-007 | ERR-CONF-005, ERR-CONF-006, ERR-CONF-007, ERR-CONF-008, ERR-CONF-009 | ERR-V-006 | Planned fixture only |
| ERR-REQ-008 | ERR-CONF-005, ERR-CONF-006, ERR-CONF-007, ERR-CONF-008, ERR-CONF-009 | ERR-V-007, XSP-V-002 | Planned fixture only |
| ERR-REQ-009 | ERR-CONF-003, ERR-CONF-004, ERR-CONF-005, ERR-CONF-006, ERR-CONF-010 | ERR-V-009, XSP-V-004 | Planned fixture only |
| ERR-REQ-010 | ERR-CONF-003, ERR-CONF-004, ERR-CONF-005, ERR-CONF-006, ERR-CONF-010 | ERR-V-014, XSP-V-004 | Planned fixture only |
| ERR-REQ-011 | ERR-CONF-003, ERR-CONF-004, ERR-CONF-005, ERR-CONF-006, ERR-CONF-011, ERR-CONF-010 | ERR-V-010, ERR-V-016, XSP-V-004 | Planned fixture only |
| ERR-REQ-012 | ERR-CONF-003, ERR-CONF-004, ERR-CONF-005, ERR-CONF-006, ERR-CONF-010 | ERR-V-014, XSP-V-004 | Planned fixture only |
| ERR-REQ-013 | ERR-CONF-007 | ERR-V-014 | Planned fixture only |
| ERR-REQ-014 | ERR-CONF-007 | ERR-V-014 | Planned fixture only |
| ERR-REQ-015 | ERR-CONF-002, ERR-CONF-007 | ERR-V-014, ERR-V-017 | Planned fixture only |
| ERR-REQ-016 | ERR-CONF-001, ERR-CONF-002, ERR-CONF-003, ERR-CONF-004 | ERR-V-013 | Planned fixture only |
| ERR-REQ-017 | ERR-CONF-001, ERR-CONF-002, ERR-CONF-003, ERR-CONF-004 | ERR-V-013 | Planned fixture only |
| ERR-REQ-018 | ERR-CONF-009 | ERR-V-008 | Planned fixture only |
| ERR-REQ-019 | ERR-CONF-009 | ERR-V-015, XSP-V-005 | Planned fixture only |
| ERR-REQ-020 | ERR-CONF-009 | ERR-V-015, XSP-V-004 | Planned fixture only |
| ERR-REQ-021 | ERR-CONF-012 | ERR-V-011 | Planned fixture only |
| ERR-REQ-022 | ERR-CONF-012 | ERR-V-013 | Planned fixture only |
| NODE-REQ-001 | NODE-CONF-001 | NODE-V-001 | Planned fixture only |
| NODE-REQ-002 | NODE-CONF-001 | NODE-V-017 | Planned fixture only |
| NODE-REQ-003 | NODE-CONF-001 | NODE-V-007 | Planned fixture only |
| NODE-REQ-004 | NODE-CONF-001 | NODE-V-018 | Planned fixture only |
| NODE-REQ-005 | NODE-CONF-001, NODE-CONF-017 | NODE-V-019 | Planned fixture only |
| NODE-REQ-006 | NODE-CONF-001 | NODE-V-020 | Planned fixture only |
| NODE-REQ-007 | NODE-CONF-005 | NODE-V-021 | Planned fixture only |
| NODE-REQ-008 | NODE-CONF-005 | NODE-V-002 | Planned fixture only |
| NODE-REQ-009 | NODE-CONF-005 | NODE-V-022 | Planned fixture only |
| NODE-REQ-010 | NODE-CONF-001, NODE-CONF-003, NODE-CONF-033 | NODE-V-003 | Planned fixture only |
| NODE-REQ-011 | NODE-CONF-001, NODE-CONF-033 | NODE-V-023 | Planned fixture only |
| NODE-REQ-012 | NODE-CONF-001, NODE-CONF-003, NODE-CONF-033 | NODE-V-024 | Planned fixture only |
| NODE-REQ-013 | NODE-CONF-016 | NODE-V-025 | Planned fixture only |
| NODE-REQ-014 | NODE-CONF-016, NODE-CONF-017 | NODE-V-025 | Planned fixture only |
| NODE-REQ-015 | NODE-CONF-016, NODE-CONF-029 | NODE-V-026 | Planned fixture only |
| NODE-REQ-016 | NODE-CONF-016, NODE-CONF-029 | NODE-V-026 | Planned fixture only |
| NODE-REQ-017 | NODE-CONF-002 | NODE-V-027 | Planned fixture only |
| NODE-REQ-018 | NODE-CONF-002 | NODE-V-027 | Planned fixture only |
| NODE-REQ-019 | NODE-CONF-002 | NODE-V-027 | Planned fixture only |
| NODE-REQ-020 | NODE-CONF-002 | NODE-V-027 | Planned fixture only |
| NODE-REQ-021 | NODE-CONF-002 | NODE-V-028 | Planned fixture only |
| NODE-REQ-022 | NODE-CONF-002 | NODE-V-029 | Planned fixture only |
| NODE-REQ-023 | NODE-CONF-002, NODE-CONF-023 | NODE-V-029 | Planned fixture only |
| NODE-REQ-024 | NODE-CONF-002, NODE-CONF-007 | NODE-V-029 | Planned fixture only |
| NODE-REQ-025 | NODE-CONF-002, NODE-CONF-007 | NODE-V-029 | Planned fixture only |
| NODE-REQ-026 | NODE-CONF-008, NODE-CONF-014 | NODE-V-030, NODE-V-061 | Planned fixture only |
| NODE-REQ-027 | NODE-CONF-008, NODE-CONF-027 | NODE-V-030, NODE-V-062 | Planned fixture only |
| NODE-REQ-028 | NODE-CONF-008 | NODE-V-006, NODE-V-031, XSP-V-001, XSP-V-005 | Planned fixture only |
| NODE-REQ-029 | NODE-CONF-008 | NODE-V-031, XSP-V-001, XSP-V-005 | Planned fixture only |
| NODE-REQ-030 | NODE-CONF-008 | NODE-V-032 | Planned fixture only |
| NODE-REQ-031 | NODE-CONF-008 | NODE-V-032 | Planned fixture only |
| NODE-REQ-032 | NODE-CONF-008, NODE-CONF-014 | NODE-V-032, NODE-V-061 | Planned fixture only |
| NODE-REQ-033 | NODE-CONF-006 | NODE-V-033 | Optional; not required |
| NODE-REQ-034 | NODE-CONF-006 | NODE-V-033 | Planned fixture only |
| NODE-REQ-035 | NODE-CONF-006, NODE-CONF-017 | NODE-V-033 | Planned fixture only |
| NODE-REQ-036 | NODE-CONF-009, NODE-CONF-021 | NODE-V-034 | Planned fixture only |
| NODE-REQ-037 | NODE-CONF-009 | NODE-V-034 | Planned fixture only |
| NODE-REQ-038 | NODE-CONF-009 | NODE-V-035 | Planned fixture only |
| NODE-REQ-039 | NODE-CONF-009 | NODE-V-035 | Planned fixture only |
| NODE-REQ-040 | NODE-CONF-009, NODE-CONF-021 | NODE-V-004 | Planned fixture only |
| NODE-REQ-041 | NODE-CONF-009, NODE-CONF-039 | NODE-V-005 | Planned fixture only |
| NODE-REQ-042 | NODE-CONF-009 | NODE-V-036 | Authored fixture; not executed |
| NODE-REQ-043 | NODE-CONF-009 | NODE-V-037 | Planned fixture only |
| NODE-REQ-044 | NODE-CONF-009 | NODE-V-037 | Planned fixture only |
| NODE-REQ-045 | NODE-CONF-004, NODE-CONF-012 | NODE-V-009, NODE-V-060 | Optional; not required |
| NODE-REQ-046 | NODE-CONF-004, NODE-CONF-010, NODE-CONF-027 | NODE-V-038, NODE-V-062 | Planned fixture only |
| NODE-REQ-047 | NODE-CONF-004, NODE-CONF-030 | NODE-V-038 | Planned fixture only |
| NODE-REQ-048 | NODE-CONF-004 | NODE-V-039 | Planned fixture only |
| NODE-REQ-049 | NODE-CONF-004 | NODE-V-039 | Planned fixture only |
| NODE-REQ-050 | NODE-CONF-004 | NODE-V-040 | Planned fixture only |
| NODE-REQ-051 | NODE-CONF-004, NODE-CONF-013 | NODE-V-040, NODE-V-060 | Planned fixture only |
| NODE-REQ-052 | NODE-CONF-004, NODE-CONF-012, NODE-CONF-013 | NODE-V-040, NODE-V-060 | Planned fixture only |
| NODE-REQ-053 | NODE-CONF-019 | NODE-V-041 | Planned fixture only |
| NODE-REQ-054 | NODE-CONF-019 | NODE-V-041 | Planned fixture only |
| NODE-REQ-055 | NODE-CONF-019, NODE-CONF-020, NODE-CONF-025 | NODE-V-041 | Planned fixture only |
| NODE-REQ-056 | NODE-CONF-019, NODE-CONF-003 | NODE-V-041 | Planned fixture only |
| NODE-REQ-057 | NODE-CONF-019, NODE-CONF-032 | NODE-V-041 | Planned fixture only |
| NODE-REQ-058 | NODE-CONF-015, NODE-CONF-034 | NODE-V-042 | Harness pass; not protocol evidence |
| NODE-REQ-059 | NODE-CONF-015 | NODE-V-042 | Planned fixture only |
| NODE-REQ-060 | NODE-CONF-015, NODE-CONF-034 | NODE-V-042 | Harness pass; not protocol evidence |
| NODE-REQ-061 | NODE-CONF-015 | NODE-V-042 | Optional; not required |
| NODE-REQ-062 | NODE-CONF-015, NODE-CONF-026, NODE-CONF-034 | NODE-V-042 | Planned fixture only |
| NODE-REQ-063 | NODE-CONF-015, NODE-CONF-026, NODE-CONF-034 | NODE-V-042 | Planned fixture only |
| NODE-REQ-064 | NODE-CONF-016, NODE-CONF-029 | NODE-V-043 | Planned fixture only |
| NODE-REQ-065 | NODE-CONF-016 | NODE-V-043 | Planned fixture only |
| NODE-REQ-066 | NODE-CONF-016, NODE-CONF-028 | NODE-V-043 | Planned fixture only |
| NODE-REQ-067 | NODE-CONF-016, NODE-CONF-021, NODE-CONF-028 | NODE-V-043 | Planned fixture only |
| NODE-REQ-068 | NODE-CONF-024 | NODE-V-044 | Planned fixture only |
| NODE-REQ-069 | NODE-CONF-024 | NODE-V-044 | Planned fixture only |
| NODE-REQ-070 | NODE-CONF-024, NODE-CONF-029 | NODE-V-045 | Planned fixture only |
| NODE-REQ-071 | NODE-CONF-024 | NODE-V-045 | Planned fixture only |
| NODE-REQ-072 | NODE-CONF-024 | NODE-V-045 | Planned fixture only |
| NODE-REQ-073 | NODE-CONF-024, NODE-CONF-029 | NODE-V-046 | Planned fixture only |
| NODE-REQ-074 | NODE-CONF-024, NODE-CONF-029 | NODE-V-046 | Planned fixture only |
| NODE-REQ-075 | NODE-CONF-024, NODE-CONF-030 | NODE-V-047 | Planned fixture only |
| NODE-REQ-076 | NODE-CONF-019 | NODE-V-008 | Planned fixture only |
| NODE-REQ-077 | NODE-CONF-019 | NODE-V-041 | Planned fixture only |
| NODE-REQ-078 | NODE-CONF-019, NODE-CONF-020, NODE-CONF-025 | NODE-V-041 | Optional; not required |
| NODE-REQ-079 | NODE-CONF-019 | NODE-V-041 | Planned fixture only |
| NODE-REQ-080 | NODE-CONF-009, NODE-CONF-039 | NODE-V-048 | Planned fixture only |
| NODE-REQ-081 | NODE-CONF-009, NODE-CONF-039 | NODE-V-048 | Planned fixture only |
| NODE-REQ-082 | NODE-CONF-009, NODE-CONF-039 | NODE-V-048 | Planned fixture only |
| NODE-REQ-083 | NODE-CONF-022, NODE-CONF-023 | NODE-V-049 | Planned fixture only |
| NODE-REQ-084 | NODE-CONF-022, NODE-CONF-023 | NODE-V-049 | Planned fixture only |
| NODE-REQ-085 | NODE-CONF-018, NODE-CONF-035 | NODE-V-050 | Planned fixture only |
| NODE-REQ-086 | NODE-CONF-011, NODE-CONF-036 | NODE-V-050 | Planned fixture only |
| NODE-REQ-087 | NODE-CONF-011, NODE-CONF-037 | NODE-V-050 | Planned fixture only |
| NODE-REQ-088 | NODE-CONF-041, NODE-CONF-031 | NODE-V-051 | Planned fixture only |
| NODE-REQ-089 | NODE-CONF-042 | NODE-V-051 | Planned fixture only |
| NODE-REQ-090 | NODE-CONF-043 | NODE-V-051 | Planned fixture only |
| NODE-REQ-091 | NODE-CONF-044 | NODE-V-051 | Planned fixture only |
| NODE-REQ-092 | NODE-CONF-045 | NODE-V-051 | Planned fixture only |
| NODE-REQ-093 | NODE-CONF-040, NODE-CONF-021 | NODE-V-051 | Planned fixture only |
| NODE-REQ-094 | NODE-CONF-046 | NODE-V-051 | Planned fixture only |
| NODE-REQ-095 | NODE-CONF-038, NODE-CONF-036, NODE-CONF-047 | ID-001, ID-004, ID-005, ID-006, ID-007, ID-008, ID-009, ID-010 | Planned fixture only |
| NODE-REQ-096 | NODE-CONF-048, NODE-CONF-049, NODE-CONF-050, NODE-CONF-051 | NODE-V-010 | Planned fixture only |
| NODE-REQ-097 | NODE-CONF-048, NODE-CONF-049, NODE-CONF-050, NODE-CONF-051, NODE-CONF-031 | NODE-V-052 | Planned fixture only |
| NODE-REQ-098 | NODE-CONF-048, NODE-CONF-049, NODE-CONF-050, NODE-CONF-051, NODE-CONF-031 | NODE-V-052 | Planned fixture only |
| NODE-REQ-099 | NODE-CONF-048, NODE-CONF-049, NODE-CONF-050, NODE-CONF-051, NODE-CONF-031 | NODE-V-052 | Planned fixture only |
| NODE-REQ-100 | NODE-CONF-052, NODE-CONF-028 | NODE-V-043 | Planned fixture only |
| NODE-REQ-101 | NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-056, NODE-CONF-057, NODE-CONF-058 | NODE-V-011, NODE-V-054, XSP-V-001, XSP-V-003 | Planned fixture only |
| NODE-REQ-102 | NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-056, NODE-CONF-057, NODE-CONF-058 | NODE-V-012, NODE-V-013, NODE-V-055, NODE-V-056, XSP-V-001, XSP-V-003 | Planned fixture only |
| NODE-REQ-103 | NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-056, NODE-CONF-057, NODE-CONF-058 | NODE-V-014, NODE-V-057, XSP-V-003 | Authored fixture; not executed |
| NODE-REQ-104 | NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-056, NODE-CONF-057, NODE-CONF-058 | NODE-V-015, NODE-V-058, XSP-V-003 | Planned fixture only |
| NODE-REQ-105 | NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-056, NODE-CONF-057, NODE-CONF-058 | NODE-V-016, NODE-V-059, XSP-V-001, XSP-V-003 | Planned fixture only |
| NODE-REQ-106 | NODE-CONF-053, NODE-CONF-054, NODE-CONF-055, NODE-CONF-056, NODE-CONF-057, NODE-CONF-058 | NODE-V-053, NODE-V-056, XSP-V-001, XSP-V-003 | Planned fixture only |
| TASK-REQ-001 | TASK-CONF-001 | TASK-V-034 | Planned fixture only |
| TASK-REQ-002 | TASK-CONF-001 | TASK-V-025 | Planned fixture only |
| TASK-REQ-003 | TASK-CONF-001 | TASK-V-026 | Planned fixture only |
| TASK-REQ-004 | TASK-CONF-001 | TASK-V-034 | Planned fixture only |
| TASK-REQ-005 | TASK-CONF-001 | TASK-V-027 | Planned fixture only |
| TASK-REQ-006 | TASK-CONF-001 | TASK-V-034 | Planned fixture only |
| TASK-REQ-007 | TASK-CONF-001 | TASK-V-034 | Planned fixture only |
| TASK-REQ-008 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-009 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-010 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-011 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-012 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-013 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-014 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-015 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-016 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-017 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-035 | Planned fixture only |
| TASK-REQ-018 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007, TASK-CONF-039 | TASK-V-035 | Planned fixture only |
| TASK-REQ-019 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007 | TASK-V-036 | Authored fixture; not executed |
| TASK-REQ-020 | TASK-CONF-004, TASK-CONF-005, TASK-CONF-006, TASK-CONF-007, TASK-CONF-035 | TASK-V-036 | Authored fixture; not executed |
| TASK-REQ-021 | TASK-CONF-002 | TASK-V-036 | Authored fixture; not executed |
| TASK-REQ-022 | TASK-CONF-002, TASK-CONF-042 | TASK-V-036 | Authored fixture; not executed |
| TASK-REQ-023 | TASK-CONF-002 | TASK-V-036 | Planned fixture only |
| TASK-REQ-024 | TASK-CONF-002 | TASK-V-036 | Authored fixture; not executed |
| TASK-REQ-025 | TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013 | TASK-V-036 | Planned fixture only |
| TASK-REQ-026 | TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013 | TASK-V-037 | Authored fixture; not executed |
| TASK-REQ-027 | TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013 | TASK-V-037 | Authored fixture; not executed |
| TASK-REQ-028 | TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013, TASK-CONF-033 | TASK-V-037 | Planned fixture only |
| TASK-REQ-029 | TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013 | TASK-V-037 | Planned fixture only |
| TASK-REQ-030 | TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013 | TASK-V-037 | Planned fixture only |
| TASK-REQ-031 | TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013 | TASK-V-037 | Authored fixture; not executed |
| TASK-REQ-032 | TASK-CONF-008, TASK-CONF-009, TASK-CONF-010, TASK-CONF-011, TASK-CONF-012, TASK-CONF-013 | TASK-V-037 | Authored fixture; not executed |
| TASK-REQ-033 | TASK-CONF-009, TASK-CONF-095 | TASK-V-038, TASK-V-063 | Planned fixture only |
| TASK-REQ-034 | TASK-CONF-009 | TASK-V-038 | Planned fixture only |
| TASK-REQ-035 | TASK-CONF-009, TASK-CONF-036 | TASK-V-038 | Planned fixture only |
| TASK-REQ-036 | TASK-CONF-009 | TASK-V-038 | Planned fixture only |
| TASK-REQ-037 | TASK-CONF-009 | TASK-V-038 | Planned fixture only |
| TASK-REQ-038 | TASK-CONF-009 | TASK-V-038 | Planned fixture only |
| TASK-REQ-039 | TASK-CONF-009, TASK-CONF-037 | TASK-V-038 | Planned fixture only |
| TASK-REQ-040 | TASK-CONF-009 | TASK-V-038 | Planned fixture only |
| TASK-REQ-041 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019, TASK-CONF-020, TASK-CONF-021, TASK-CONF-022 | TASK-V-039 | Planned fixture only |
| TASK-REQ-042 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019, TASK-CONF-020, TASK-CONF-021, TASK-CONF-022 | TASK-V-039 | Planned fixture only |
| TASK-REQ-043 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019, TASK-CONF-020, TASK-CONF-021, TASK-CONF-022 | TASK-V-039 | Planned fixture only |
| TASK-REQ-044 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019, TASK-CONF-020, TASK-CONF-021, TASK-CONF-022 | TASK-V-039 | Planned fixture only |
| TASK-REQ-045 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040 | Planned fixture only |
| TASK-REQ-046 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040 | Planned fixture only |
| TASK-REQ-047 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019, TASK-CONF-040 | TASK-V-040, XSP-V-002 | Authored fixture; not executed |
| TASK-REQ-048 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040 | Planned fixture only |
| TASK-REQ-049 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040 | Planned fixture only |
| TASK-REQ-050 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040 | Planned fixture only |
| TASK-REQ-051 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040, XSP-V-005 | Planned fixture only |
| TASK-REQ-052 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040, XSP-V-001, XSP-V-002, XSP-V-005 | Authored fixture; not executed |
| TASK-REQ-053 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040 | Optional; not required |
| TASK-REQ-054 | TASK-CONF-014, TASK-CONF-015, TASK-CONF-016, TASK-CONF-017, TASK-CONF-018, TASK-CONF-019 | TASK-V-040 | Authored fixture; not executed |
| TASK-REQ-055 | TASK-CONF-016 | TASK-V-041 | Authored fixture; not executed |
| TASK-REQ-056 | TASK-CONF-016 | TASK-V-041 | Authored fixture; not executed |
| TASK-REQ-057 | TASK-CONF-016 | TASK-V-041 | Planned fixture only |
| TASK-REQ-058 | TASK-CONF-016 | TASK-V-041 | Authored fixture; not executed |
| TASK-REQ-059 | TASK-CONF-016, TASK-CONF-062 | TASK-V-008 | Authored fixture; not executed |
| TASK-REQ-060 | TASK-CONF-016, TASK-CONF-062 | TASK-V-042 | Authored fixture; not executed |
| TASK-REQ-061 | TASK-CONF-016 | TASK-V-042 | Authored fixture; not executed |
| TASK-REQ-062 | TASK-CONF-016, TASK-CONF-034 | TASK-V-042 | Authored fixture; not executed |
| TASK-REQ-063 | TASK-CONF-016, TASK-CONF-062 | TASK-V-042 | Authored fixture; not executed |
| TASK-REQ-064 | TASK-CONF-016 | TASK-V-042 | Authored fixture; not executed |
| TASK-REQ-065 | TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028 | TASK-V-043 | Planned fixture only |
| TASK-REQ-066 | TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028 | TASK-V-043 | Planned fixture only |
| TASK-REQ-067 | TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028 | TASK-V-043 | Planned fixture only |
| TASK-REQ-068 | TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028 | TASK-V-043 | Planned fixture only |
| TASK-REQ-069 | TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028 | TASK-V-043 | Planned fixture only |
| TASK-REQ-070 | TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028 | TASK-V-044 | Authored fixture; not executed |
| TASK-REQ-071 | TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028 | TASK-V-044 | Authored fixture; not executed |
| TASK-REQ-072 | TASK-CONF-023, TASK-CONF-024, TASK-CONF-025, TASK-CONF-026, TASK-CONF-027, TASK-CONF-028 | TASK-V-044 | Authored fixture; not executed |
| TASK-REQ-073 | TASK-CONF-022, TASK-CONF-045 | TASK-V-039 | Planned fixture only |
| TASK-REQ-074 | TASK-CONF-022, TASK-CONF-024, TASK-CONF-027, TASK-CONF-082, TASK-CONF-110 | TASK-V-039, TASK-V-078 | Authored fixture; not executed |
| TASK-REQ-075 | TASK-CONF-029 | TASK-V-039 | Planned fixture only |
| TASK-REQ-076 | TASK-CONF-031, TASK-CONF-110 | TASK-V-039, TASK-V-078 | Authored fixture; not executed |
| TASK-REQ-077 | TASK-CONF-030, TASK-CONF-110 | TASK-V-039, TASK-V-078 | Authored fixture; not executed |
| TASK-REQ-078 | TASK-CONF-022 | TASK-V-039 | Authored fixture; not executed |
| TASK-REQ-079 | TASK-CONF-019, TASK-CONF-021, TASK-CONF-109 | TASK-V-039, TASK-V-077 | Authored fixture; not executed |
| TASK-REQ-080 | TASK-CONF-006, TASK-CONF-038 | TASK-V-045 | Planned fixture only |
| TASK-REQ-081 | TASK-CONF-006, TASK-CONF-038 | TASK-V-045 | Planned fixture only |
| TASK-REQ-082 | TASK-CONF-006 | TASK-V-045 | Planned fixture only |
| TASK-REQ-083 | TASK-CONF-006 | TASK-V-045 | Planned fixture only |
| TASK-REQ-084 | TASK-CONF-005 | TASK-V-046 | Planned fixture only |
| TASK-REQ-085 | TASK-CONF-005 | TASK-V-046 | Planned fixture only |
| TASK-REQ-086 | TASK-CONF-005, TASK-CONF-040 | TASK-V-046 | Authored fixture; not executed |
| TASK-REQ-087 | TASK-CONF-005, TASK-CONF-032 | TASK-V-046 | Planned fixture only |
| TASK-REQ-088 | TASK-CONF-005, TASK-CONF-032 | TASK-V-046 | Planned fixture only |
| TASK-REQ-089 | TASK-CONF-005 | TASK-V-046 | Planned fixture only |
| TASK-REQ-090 | TASK-CONF-005, TASK-CONF-032 | TASK-V-046 | Planned fixture only |
| TASK-REQ-091 | TASK-CONF-005, TASK-CONF-033 | TASK-V-046 | Planned fixture only |
| TASK-REQ-092 | TASK-CONF-004 | TASK-V-047 | Planned fixture only |
| TASK-REQ-093 | TASK-CONF-004 | TASK-V-047 | Optional; not required |
| TASK-REQ-094 | TASK-CONF-004, TASK-CONF-033 | TASK-V-047 | Planned fixture only |
| TASK-REQ-095 | TASK-CONF-004, TASK-CONF-035 | TASK-V-047 | Planned fixture only |
| TASK-REQ-096 | TASK-CONF-004 | TASK-V-047 | Planned fixture only |
| TASK-REQ-097 | TASK-CONF-004 | TASK-V-047 | Planned fixture only |
| TASK-REQ-098 | TASK-CONF-041 | ID-003, ID-004, ID-005, ID-006, ID-007, ID-008, ID-009, ID-010 | Planned fixture only |
| TASK-REQ-099 | TASK-CONF-041 | TASK-V-047 | Planned fixture only |
| TASK-REQ-100 | TASK-CONF-041 | TASK-V-047 | Planned fixture only |
| TASK-REQ-101 | TASK-CONF-043 | TASK-V-001, TASK-V-002, TASK-V-003, TASK-V-004 | Authored fixture; not executed |
| TASK-REQ-102 | TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047 | TASK-V-005, XSP-V-001 | Planned fixture only |
| TASK-REQ-103 | TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047, TASK-CONF-036, TASK-CONF-070 | TASK-V-022, TASK-V-024, XSP-V-003 | Authored fixture; not executed |
| TASK-REQ-104 | TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047 | TASK-V-039, XSP-V-001 | Authored fixture; not executed |
| TASK-REQ-105 | TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047, TASK-CONF-042 | TASK-V-036 | Authored fixture; not executed |
| TASK-REQ-106 | TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047, TASK-CONF-034 | TASK-V-037, XSP-V-001, XSP-V-005 | Authored fixture; not executed |
| TASK-REQ-107 | TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047 | TASK-V-019 | Authored fixture; not executed |
| TASK-REQ-108 | TASK-CONF-044, TASK-CONF-045, TASK-CONF-046, TASK-CONF-047 | TASK-V-048, XSP-V-002 | Authored fixture; not executed |
| TASK-REQ-109 | TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054 | TASK-V-006, TASK-V-007 | Planned fixture only |
| TASK-REQ-110 | TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054 | TASK-V-036 | Authored fixture; not executed |
| TASK-REQ-111 | TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054 | TASK-V-043, XSP-V-005 | Optional; not required |
| TASK-REQ-112 | TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054, TASK-CONF-036, TASK-CONF-070 | TASK-V-038, XSP-V-003 | Planned fixture only |
| TASK-REQ-113 | TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054 | TASK-V-040 | Authored fixture; not executed |
| TASK-REQ-114 | TASK-CONF-048, TASK-CONF-049, TASK-CONF-050, TASK-CONF-051, TASK-CONF-052, TASK-CONF-053, TASK-CONF-054 | TASK-V-048 | Authored fixture; not executed |
| TASK-REQ-115 | TASK-CONF-055, TASK-CONF-056, TASK-CONF-057 | TASK-V-009, TASK-V-016 | Authored fixture; not executed |
| TASK-REQ-116 | TASK-CONF-055, TASK-CONF-056, TASK-CONF-057 | TASK-V-010 | Authored fixture; not executed |
| TASK-REQ-117 | TASK-CONF-055, TASK-CONF-056, TASK-CONF-057, TASK-CONF-092, TASK-CONF-097, TASK-CONF-062 | TASK-V-011, TASK-V-017, TASK-V-060, TASK-V-065 | Authored fixture; not executed |
| TASK-REQ-118 | TASK-CONF-055, TASK-CONF-056, TASK-CONF-057, TASK-CONF-062 | TASK-V-018, TASK-V-020 | Authored fixture; not executed |
| TASK-REQ-119 | TASK-CONF-058, TASK-CONF-059, TASK-CONF-060, TASK-CONF-061 | TASK-V-012, TASK-V-013 | Authored fixture; not executed |
| TASK-REQ-120 | TASK-CONF-058, TASK-CONF-059, TASK-CONF-060, TASK-CONF-061, TASK-CONF-089, TASK-CONF-090, TASK-CONF-091, TASK-CONF-092 | TASK-V-014, TASK-V-015, TASK-V-057, TASK-V-058, TASK-V-059, TASK-V-060 | Authored fixture; not executed |
| TASK-REQ-121 | TASK-CONF-058, TASK-CONF-059, TASK-CONF-060, TASK-CONF-061, TASK-CONF-096 | TASK-V-049, TASK-V-064 | Authored fixture; not executed |
| TASK-REQ-122 | TASK-CONF-058, TASK-CONF-059, TASK-CONF-060, TASK-CONF-061, TASK-CONF-089, TASK-CONF-090, TASK-CONF-091, TASK-CONF-092 | TASK-V-049, TASK-V-057, TASK-V-058, TASK-V-059, TASK-V-060 | Authored fixture; not executed |
| TASK-REQ-123 | TASK-CONF-058, TASK-CONF-059, TASK-CONF-060, TASK-CONF-061 | TASK-V-049 | Authored fixture; not executed |
| TASK-REQ-124 | TASK-CONF-063, TASK-CONF-094, TASK-CONF-095, TASK-CONF-096, TASK-CONF-097 | TASK-V-038, TASK-V-049, TASK-V-062, TASK-V-063, TASK-V-064, TASK-V-065 | Authored fixture; not executed |
| TASK-REQ-125 | TASK-CONF-065, TASK-CONF-066, TASK-CONF-067, TASK-CONF-068 | TASK-V-021, TASK-V-023, XSP-V-003 | Planned fixture only |
| TASK-REQ-126 | TASK-CONF-065, TASK-CONF-066, TASK-CONF-067, TASK-CONF-068 | TASK-V-050 | Planned fixture only |
| TASK-REQ-127 | TASK-CONF-065, TASK-CONF-066, TASK-CONF-067, TASK-CONF-068 | TASK-V-043, TASK-V-050, XSP-V-005 | Authored fixture; not executed |
| TASK-REQ-128 | TASK-CONF-065, TASK-CONF-066, TASK-CONF-067, TASK-CONF-068 | TASK-V-050, XSP-V-001 | Authored fixture; not executed |
| TASK-REQ-129 | TASK-CONF-069 | TASK-V-050, XSP-V-003 | Planned fixture only |
| TASK-REQ-130 | TASK-CONF-069 | TASK-V-050 | Planned fixture only |
| TASK-REQ-131 | TASK-CONF-071, TASK-CONF-072, TASK-CONF-073, TASK-CONF-074 | TASK-V-034 | Planned fixture only |
| TASK-REQ-132 | TASK-CONF-071, TASK-CONF-072, TASK-CONF-073, TASK-CONF-074 | TASK-V-034 | Planned fixture only |
| TASK-REQ-133 | TASK-CONF-071, TASK-CONF-072, TASK-CONF-073, TASK-CONF-074 | TASK-V-034 | Planned fixture only |
| TASK-REQ-134 | TASK-CONF-071, TASK-CONF-072, TASK-CONF-073, TASK-CONF-074 | TASK-V-034 | Planned fixture only |
| TASK-REQ-135 | TASK-CONF-075, TASK-CONF-076, TASK-CONF-077, TASK-CONF-078, TASK-CONF-079, TASK-CONF-080 | TASK-V-028, TASK-V-029, TASK-V-030 | Planned fixture only |
| TASK-REQ-136 | TASK-CONF-075, TASK-CONF-076, TASK-CONF-077, TASK-CONF-078, TASK-CONF-079, TASK-CONF-080 | TASK-V-033 | Planned fixture only |
| TASK-REQ-137 | TASK-CONF-075, TASK-CONF-076, TASK-CONF-077, TASK-CONF-078, TASK-CONF-079, TASK-CONF-080 | TASK-V-031 | Planned fixture only |
| TASK-REQ-138 | TASK-CONF-075, TASK-CONF-076, TASK-CONF-077, TASK-CONF-078, TASK-CONF-079, TASK-CONF-080 | TASK-V-047 | Planned fixture only |
| TASK-REQ-139 | TASK-CONF-075, TASK-CONF-076, TASK-CONF-077, TASK-CONF-078, TASK-CONF-079, TASK-CONF-080 | TASK-V-032 | Planned fixture only |
| TASK-REQ-140 | TASK-CONF-081 | TASK-V-045 | Planned fixture only |
| TASK-REQ-141 | TASK-CONF-083, TASK-CONF-084, TASK-CONF-085, TASK-CONF-088 | TASK-V-051, TASK-V-052, TASK-V-054 | Authored fixture; not executed |
| TASK-REQ-142 | TASK-CONF-083, TASK-CONF-086, TASK-CONF-087 | TASK-V-051, TASK-V-053, TASK-V-055, TASK-V-056 | Authored fixture; not executed |
| TASK-REQ-143 | TASK-CONF-084, TASK-CONF-085, TASK-CONF-088 | TASK-V-052, TASK-V-053, TASK-V-054 | Authored fixture; not executed |
| TASK-REQ-144 | TASK-CONF-085, TASK-CONF-088 | TASK-V-054 | Authored fixture; not executed |
| TASK-REQ-145 | TASK-CONF-086 | TASK-V-055 | Authored fixture; not executed |
| TASK-REQ-146 | TASK-CONF-087 | TASK-V-056 | Authored fixture; not executed |
| TASK-REQ-147 | TASK-CONF-058, TASK-CONF-089 | TASK-V-057 | Authored fixture; not executed |
| TASK-REQ-148 | TASK-CONF-060, TASK-CONF-061, TASK-CONF-090 | TASK-V-058 | Authored fixture; not executed |
| TASK-REQ-149 | TASK-CONF-060, TASK-CONF-091 | TASK-V-059 | Authored fixture; not executed |
| TASK-REQ-150 | TASK-CONF-059, TASK-CONF-067, TASK-CONF-092, TASK-CONF-037 | TASK-V-060 | Authored fixture; not executed |
| TASK-REQ-151 | TASK-CONF-055, TASK-CONF-093 | TASK-V-061 | Authored fixture; not executed |
| TASK-REQ-152 | TASK-CONF-002, TASK-CONF-098 | TASK-V-036, TASK-V-066 | Authored fixture; not executed |
| TASK-REQ-153 | TASK-CONF-002, TASK-CONF-003, TASK-CONF-099, TASK-CONF-042 | TASK-V-036, TASK-V-067 | Authored fixture; not executed |
| TASK-REQ-154 | TASK-CONF-100 | TASK-V-068 | Authored fixture; not executed |
| TASK-REQ-155 | TASK-CONF-101 | TASK-V-069 | Authored fixture; not executed |
| TASK-REQ-156 | TASK-CONF-102 | TASK-V-070 | Authored fixture; not executed |
| TASK-REQ-157 | TASK-CONF-020, TASK-CONF-058, TASK-CONF-103 | TASK-V-071 | Authored fixture; not executed |
| TASK-REQ-158 | TASK-CONF-104 | TASK-V-072 | Authored fixture; not executed |
| TASK-REQ-159 | TASK-CONF-105 | TASK-V-073 | Authored fixture; not executed |
| TASK-REQ-160 | TASK-CONF-026, TASK-CONF-106 | TASK-V-074 | Authored fixture; not executed |
| TASK-REQ-161 | TASK-CONF-027, TASK-CONF-064, TASK-CONF-107 | TASK-V-075 | Authored fixture; not executed |
| TASK-REQ-162 | TASK-CONF-023, TASK-CONF-108 | TASK-V-076 | Authored fixture; not executed |
| TASK-REQ-163 | TASK-CONF-111, TASK-CONF-040 | TASK-V-079 | Authored fixture; not executed |
| TASK-REQ-164 | TASK-CONF-112, TASK-CONF-114 | TASK-V-080 | Authored fixture; not executed |
| TASK-REQ-165 | TASK-CONF-112–114, TASK-CONF-113 | TASK-V-081 | Authored fixture; not executed |
| TASK-REQ-166 | TASK-CONF-116 | TASK-V-082 | Authored fixture; not executed |
| TASK-REQ-167 | TASK-CONF-115, TASK-CONF-040 | TASK-V-083 | Authored fixture; not executed |
| TASK-REQ-168 | TASK-CONF-117 | TASK-V-084 | Authored fixture; not executed |
| SEC-REQ-001 | SEC-CONF-001, SEC-CONF-002 | SEC-V-001 | Planned fixture only |
| SEC-REQ-002 | SEC-CONF-001, SEC-CONF-003 | SEC-V-002 | Planned fixture only |
| SEC-REQ-003 | SEC-CONF-002, SEC-CONF-009 | SEC-V-003 | Planned fixture only |
| SEC-REQ-004 | SEC-CONF-001, SEC-CONF-012 | SEC-V-004 | Planned fixture only |
| SEC-REQ-005 | SEC-CONF-001, SEC-CONF-003 | SEC-V-005 | Planned fixture only |
| SEC-REQ-006 | SEC-CONF-003 | SEC-V-006 | Planned fixture only |
| SEC-REQ-007 | SEC-CONF-003 | SEC-V-007 | Planned fixture only |
| SEC-REQ-008 | SEC-CONF-010, SEC-CONF-011 | SEC-V-008 | Planned fixture only |
| SEC-REQ-009 | SEC-CONF-001, SEC-CONF-003 | SEC-V-009 | Planned fixture only |
| SEC-REQ-010 | SEC-CONF-001, SEC-CONF-004, SEC-CONF-005 | SEC-V-010 | Planned fixture only |
| SEC-REQ-011 | SEC-CONF-004 | SEC-V-011 | Planned fixture only |
| SEC-REQ-012 | SEC-CONF-005, SEC-CONF-006, SEC-CONF-007, SEC-CONF-008 | SEC-V-012 | Planned fixture only |
| SEC-REQ-013 | SEC-CONF-005, SEC-CONF-006, SEC-CONF-007, SEC-CONF-008 | SEC-V-013 | Planned fixture only |
| SEC-REQ-014 | SEC-CONF-005, SEC-CONF-006, SEC-CONF-007, SEC-CONF-008, SEC-CONF-009 | SEC-V-014 | Planned fixture only |
| SEC-REQ-015 | SEC-CONF-005, SEC-CONF-006, SEC-CONF-007, SEC-CONF-008 | SEC-V-015 | Planned fixture only |
| SEC-REQ-016 | SEC-CONF-006, SEC-CONF-007 | SEC-V-016 | Planned fixture only |
| SEC-REQ-017 | SEC-CONF-007, SEC-CONF-008 | SEC-V-017 | Planned fixture only |
| SEC-REQ-018 | SEC-CONF-009 | SEC-V-018 | Planned fixture only |
| SEC-REQ-019 | SEC-CONF-010 | SEC-V-019 | Planned fixture only |
| SEC-REQ-020 | SEC-CONF-010 | SEC-V-020 | Planned fixture only |
| SEC-REQ-021 | SEC-CONF-012 | SEC-V-021 | Planned fixture only |
| SEC-REQ-022 | SEC-CONF-011 | SEC-V-022 | Planned fixture only |
| SEC-REQ-023 | SEC-CONF-011 | SEC-V-023 | Planned fixture only |
| SEC-REQ-024 | SEC-CONF-011 | SEC-V-024 | Planned fixture only |
| EXEC-REQ-001 | EXEC-CONF-001, EXEC-CONF-003 | EXEC-V-001 | Planned fixture only |
| EXEC-REQ-002 | EXEC-CONF-001, EXEC-CONF-002 | EXEC-V-002 | Planned fixture only |
| EXEC-REQ-003 | EXEC-CONF-001 | EXEC-V-003 | Planned fixture only |
| EXEC-REQ-004 | EXEC-CONF-001 | EXEC-V-004 | Planned fixture only |
| EXEC-REQ-005 | EXEC-CONF-003 | EXEC-V-005 | Planned fixture only |
| EXEC-REQ-006 | EXEC-CONF-002 | EXEC-V-006 | Planned fixture only |
| EXEC-REQ-007 | EXEC-CONF-004, EXEC-CONF-005, EXEC-CONF-006, EXEC-CONF-007, EXEC-CONF-008 | EXEC-V-007 | Planned fixture only |
| EXEC-REQ-008 | EXEC-CONF-004, EXEC-CONF-008 | EXEC-V-008 | Planned fixture only |
| EXEC-REQ-009 | EXEC-CONF-012 | EXEC-V-009 | Planned fixture only |
| EXEC-REQ-010 | EXEC-CONF-002, EXEC-CONF-012 | EXEC-V-010 | Planned fixture only |
| EXEC-REQ-011 | EXEC-CONF-005, EXEC-CONF-006, EXEC-CONF-007, EXEC-CONF-008 | EXEC-V-011 | Planned fixture only |
| EXEC-REQ-012 | EXEC-CONF-006 | EXEC-V-012 | Planned fixture only |
| EXEC-REQ-013 | EXEC-CONF-004, EXEC-CONF-005, EXEC-CONF-006, EXEC-CONF-007, EXEC-CONF-008 | EXEC-V-013 | Planned fixture only |
| EXEC-REQ-014 | EXEC-CONF-005 | EXEC-V-014 | Planned fixture only |
| EXEC-REQ-015 | EXEC-CONF-007 | EXEC-V-015 | Planned fixture only |
| EXEC-REQ-016 | EXEC-CONF-008 | EXEC-V-016 | Planned fixture only |
| EXEC-REQ-017 | EXEC-CONF-004, EXEC-CONF-008 | EXEC-V-017 | Planned fixture only |
| EXEC-REQ-018 | EXEC-CONF-004, EXEC-CONF-011 | EXEC-V-018 | Planned fixture only |
| EXEC-REQ-019 | EXEC-CONF-012 | EXEC-V-019 | Planned fixture only |
| EXEC-REQ-020 | EXEC-CONF-004, EXEC-CONF-008 | EXEC-V-020 | Planned fixture only |
| EXEC-REQ-021 | EXEC-CONF-013 | EXEC-V-021 | Planned fixture only |
| EXEC-REQ-022 | EXEC-CONF-009, EXEC-CONF-010 | EXEC-V-022 | Planned fixture only |
| EXEC-REQ-023 | EXEC-CONF-009, EXEC-CONF-010 | EXEC-V-023 | Planned fixture only |
| EXEC-REQ-024 | EXEC-CONF-011 | EXEC-V-024 | Planned fixture only |
| EXEC-REQ-025 | EXEC-CONF-010 | EXEC-V-025 | Planned fixture only |
| EXEC-REQ-026 | EXEC-CONF-010 | EXEC-V-026 | Planned fixture only |
| EXEC-REQ-027 | EXEC-CONF-011, EXEC-CONF-013 | EXEC-V-027 | Planned fixture only |
| EXEC-REQ-028 | EXEC-CONF-014 | EXEC-V-028 | Planned fixture only |
| EXEC-REQ-029 | EXEC-CONF-009 | EXEC-V-029 | Planned fixture only |
| EXEC-REQ-030 | EXEC-CONF-009, EXEC-CONF-010 | EXEC-V-030 | Planned fixture only |
| EXEC-REQ-031 | EXEC-CONF-004, EXEC-CONF-008, EXEC-CONF-011, EXEC-CONF-014 | EXEC-V-031 | Planned fixture only |
| EXEC-REQ-032 | EXEC-CONF-010 | EXEC-V-032 | Planned fixture only |

| SCHED-REQ-001 | SCHED-CONF-001, SCHED-CONF-010 | SCHED-V-001 | Planned fixture only |
| SCHED-REQ-002 | SCHED-CONF-002 | SCHED-V-002 | Planned fixture only |
| SCHED-REQ-003 | SCHED-CONF-001, SCHED-CONF-002 | SCHED-V-003 | Planned fixture only |
| SCHED-REQ-004 | SCHED-CONF-001, SCHED-CONF-010 | SCHED-V-004 | Planned fixture only |
| SCHED-REQ-005 | SCHED-CONF-002 | SCHED-V-005 | Planned fixture only |
| SCHED-REQ-006 | SCHED-CONF-003 | SCHED-V-006 | Planned fixture only |
| SCHED-REQ-007 | SCHED-CONF-003 | SCHED-V-007 | Planned fixture only |
| SCHED-REQ-008 | SCHED-CONF-002, SCHED-CONF-003 | SCHED-V-008 | Planned fixture only |
| SCHED-REQ-009 | SCHED-CONF-004 | SCHED-V-009 | Planned fixture only |
| SCHED-REQ-010 | SCHED-CONF-005 | SCHED-V-010 | Planned fixture only |
| SCHED-REQ-011 | SCHED-CONF-012 | SCHED-V-011 | Planned fixture only |
| SCHED-REQ-012 | SCHED-CONF-006 | SCHED-V-012 | Planned fixture only |
| SCHED-REQ-013 | SCHED-CONF-006 | SCHED-V-013 | Planned fixture only |
| SCHED-REQ-014 | SCHED-CONF-007 | SCHED-V-014 | Planned fixture only |
| SCHED-REQ-015 | SCHED-CONF-007 | SCHED-V-015 | Planned fixture only |
| SCHED-REQ-016 | SCHED-CONF-008 | SCHED-V-016 | Planned fixture only |
| SCHED-REQ-017 | SCHED-CONF-008 | SCHED-V-017 | Planned fixture only |
| SCHED-REQ-018 | SCHED-CONF-009 | SCHED-V-018 | Planned fixture only |
| SCHED-REQ-019 | SCHED-CONF-008 | SCHED-V-019 | Planned fixture only |
| SCHED-REQ-020 | SCHED-CONF-010 | SCHED-V-020 | Planned fixture only |
| SCHED-REQ-021 | SCHED-CONF-010, SCHED-CONF-011 | SCHED-V-021 | Planned fixture only |
| SCHED-REQ-022 | SCHED-CONF-011 | SCHED-V-022 | Planned fixture only |
| SCHED-REQ-023 | SCHED-CONF-010 | SCHED-V-023 | Planned fixture only |
| SCHED-REQ-024 | SCHED-CONF-010, SCHED-CONF-012 | SCHED-V-024 | Planned fixture only |
| SCHED-REQ-025 | SCHED-CONF-012 | SCHED-V-025 | Planned fixture only |
| SCHED-REQ-026 | SCHED-CONF-001, SCHED-CONF-002, SCHED-CONF-003 | SCHED-V-026 | Planned fixture only |
| SCHED-REQ-027 | SCHED-CONF-002, SCHED-CONF-003, SCHED-CONF-004, SCHED-CONF-008, SCHED-CONF-010 | SCHED-V-027 | Planned fixture only |
| SCHED-REQ-028 | SCHED-CONF-001 | SCHED-V-028 | Planned fixture only |

| COMM-REQ-001 | COMM-CONF-001 | COMM-V-001 | Planned fixture only |
| COMM-REQ-002 | COMM-CONF-001 | COMM-V-002 | Planned fixture only |
| COMM-REQ-003 | COMM-CONF-002 | COMM-V-003 | Planned fixture only |
| COMM-REQ-004 | COMM-CONF-002 | COMM-V-004 | Planned fixture only |
| COMM-REQ-005 | COMM-CONF-002 | COMM-V-005 | Planned fixture only |
| COMM-REQ-006 | COMM-CONF-003 | COMM-V-006 | Planned fixture only |
| COMM-REQ-007 | COMM-CONF-003 | COMM-V-007 | Planned fixture only |
| COMM-REQ-008 | COMM-CONF-003 | COMM-V-008 | Planned fixture only |
| COMM-REQ-009 | COMM-CONF-005 | COMM-V-009 | Authored fixture; not executed |
| COMM-REQ-010 | COMM-CONF-004 | COMM-V-010 | Authored fixture; not executed |
| COMM-REQ-011 | COMM-CONF-007 | COMM-V-011 | Authored fixture; not executed |
| COMM-REQ-012 | COMM-CONF-006 | COMM-V-012 | Planned fixture only |
| COMM-REQ-013 | COMM-CONF-006 | COMM-V-013 | Planned fixture only |
| COMM-REQ-014 | COMM-CONF-010 | COMM-V-014 | Planned fixture only |
| COMM-REQ-015 | COMM-CONF-007 | COMM-V-015 | Planned fixture only |
| COMM-REQ-016 | COMM-CONF-007 | COMM-V-016 | Planned fixture only |
| COMM-REQ-017 | COMM-CONF-008 | COMM-V-017 | Harness pass; not protocol evidence |
| COMM-REQ-018 | COMM-CONF-008 | COMM-V-018 | Harness pass; not protocol evidence |
| COMM-REQ-019 | COMM-CONF-008 | COMM-V-019 | Harness pass; not protocol evidence |
| COMM-REQ-020 | COMM-CONF-009 | COMM-V-020 | Planned fixture only |
| COMM-REQ-021 | COMM-CONF-009 | COMM-V-021 | Planned fixture only |
| COMM-REQ-022 | COMM-CONF-009 | COMM-V-022 | Planned fixture only |
| COMM-REQ-023 | COMM-CONF-010 | COMM-V-023 | Planned fixture only |
| COMM-REQ-024 | COMM-CONF-010 | COMM-V-024 | Planned fixture only |
| COMM-REQ-025 | COMM-CONF-010 | COMM-V-025 | Planned fixture only |
| COMM-REQ-026 | COMM-CONF-010 | COMM-V-026 | Planned fixture only |

| ART-REQ-001 | ART-CONF-001 | ART-V-001 | Planned fixture only |
| ART-REQ-002 | ART-CONF-001 | ART-V-002 | Planned fixture only |
| ART-REQ-003 | ART-CONF-001 | ART-V-003 | Planned fixture only |
| ART-REQ-004 | ART-CONF-002 | ART-V-004 | Planned fixture only |
| ART-REQ-005 | ART-CONF-002 | ART-V-005 | Planned fixture only |
| ART-REQ-006 | ART-CONF-001 | ART-V-006 | Planned fixture only |
| ART-REQ-007 | ART-CONF-007 | ART-V-007 | Planned fixture only |
| ART-REQ-008 | ART-CONF-012 | ART-V-008 | Planned fixture only |
| ART-REQ-009 | ART-CONF-003 | ART-V-009 | Planned fixture only |
| ART-REQ-010 | ART-CONF-003 | ART-V-010 | Planned fixture only |
| ART-REQ-011 | ART-CONF-003 | ART-V-011 | Planned fixture only |
| ART-REQ-012 | ART-CONF-002 | ART-V-012 | Planned fixture only |
| ART-REQ-013 | ART-CONF-012 | ART-V-013 | Planned fixture only |
| ART-REQ-014 | ART-CONF-004 | ART-V-014 | Planned fixture only |
| ART-REQ-015 | ART-CONF-004 | ART-V-015 | Planned fixture only |
| ART-REQ-016 | ART-CONF-004 | ART-V-016 | Planned fixture only |
| ART-REQ-017 | ART-CONF-012 | ART-V-017 | Planned fixture only |
| ART-REQ-018 | ART-CONF-004 | ART-V-018 | Planned fixture only |
| ART-REQ-019 | ART-CONF-004 | ART-V-019 | Planned fixture only |
| ART-REQ-020 | ART-CONF-005 | ART-V-020 | Planned fixture only |
| ART-REQ-021 | ART-CONF-005 | ART-V-021 | Planned fixture only |
| ART-REQ-022 | ART-CONF-006 | ART-V-022 | Planned fixture only |
| ART-REQ-023 | ART-CONF-002 | ART-V-023 | Planned fixture only |
| ART-REQ-024 | ART-CONF-006 | ART-V-024 | Planned fixture only |
| ART-REQ-025 | ART-CONF-006 | ART-V-025 | Authored fixture; not executed |
| ART-REQ-026 | ART-CONF-011 | ART-V-026 | Planned fixture only |
| ART-REQ-027 | ART-CONF-007 | ART-V-027 | Planned fixture only |
| ART-REQ-028 | ART-CONF-007 | ART-V-028 | Planned fixture only |
| ART-REQ-029 | ART-CONF-007 | ART-V-029 | Planned fixture only |
| ART-REQ-030 | ART-CONF-007 | ART-V-030 | Planned fixture only |
| ART-REQ-031 | ART-CONF-008 | ART-V-031 | Planned fixture only |
| ART-REQ-032 | ART-CONF-009 | ART-V-032 | Planned fixture only |
| ART-REQ-033 | ART-CONF-009 | ART-V-033 | Planned fixture only |
| ART-REQ-034 | ART-CONF-009 | ART-V-034 | Planned fixture only |
| ART-REQ-035 | ART-CONF-009 | ART-V-035 | Planned fixture only |
| ART-REQ-036 | ART-CONF-009 | ART-V-036 | Planned fixture only |
| ART-REQ-037 | ART-CONF-010 | ART-V-037 | Planned fixture only |
| ART-REQ-038 | ART-CONF-010 | ART-V-038 | Planned fixture only |
| ART-REQ-039 | ART-CONF-012 | ART-V-039 | Planned fixture only |

| ART-REQ-040 | ART-CONF-013 | ART-V-040 | Planned fixture only |

## 4. Completion criteria

- Every normative requirement MUST retain at least one conformance scenario.
- Every mandatory requirement in a claimed conformance profile MUST have at least one executable fixture.
- A human-readable vector MUST NOT be counted as an executed fixture.
- Missing vector or fixture coverage MUST be reported as incomplete, never as pass.
- Regenerate and review this matrix whenever a specification requirement, scenario, or semantic vector changes.


## Requirement-level acceptance criteria inventory

A companion machine-readable inventory now contains one record for each of the 536 Mandatory Requirements:

- `docs/conformance/requirement-acceptance-criteria.json`
- Every Mandatory Requirement carries its exact statement, source, Scenario/Vector/Fixture references, and candidate predicates extracted from all 379 semantic vectors.
- 536/536 Mandatory Requirements have at least one linked vector-derived candidate predicate.
- 72 records are marked `reviewed_candidate_not_approved` (Communication 26 Requirements, Artifact 40 Requirements, and six targeted Task idempotency Requirements).
- 464 remain `draft_from_vector_not_reviewed`.
- 0 criteria are owner-approved; required observable evidence fields still need requirement-by-requirement review.

Vector-derived predicates are not automatically accepted criteria, executable fixtures, or conformance evidence. This inventory does not change the existing Requirement → Fixture → Runtime → Evidence status counts.


## 2.3 Task L2 semantic review inventory (2026-12-19)

The Task review has now individually reviewed all 117/117 Task Scenarios and 84/84 Task Vectors across two review batches. This is a document-level semantic review only. The existing Task review fixture package still represents 62/117 Scenarios and 37/84 Vectors, is structurally validated, and has not been executed. See [Batch 1](../reviews/task-l2-focused-semantic-review-01.md), [Batch 2](../reviews/task-l2-focused-semantic-review-02.md), and [the minimal authority-boundary candidate](../reviews/task-authority-boundary-candidate-01.md).

TASK-L2-MAJOR-001 and F-005 remain Open. The candidate text does not modify accepted Task v0.1.22 or accepted Profile 0.1.0 and is not normative until explicitly accepted.


## 2.4 Formal protocol execution readiness (2026-12-19)

The Task fixture package is structurally valid, but formal protocol execution is currently blocked. The existing PACN Reference Runtime exposes only its local `/v1/discovery` and `/v1/protected` HTTP test routes; it does not expose the accepted Profile's `GET /.well-known/pacn` and `POST /pacn/v1/messages` TLS 1.3/mTLS surface or the Task/Security/Artifact operations. Its current adapter also expects a different fixture input shape. No Task protocol request was sent and no Task fixture was executed. See [Formal Protocol-Surface Execution Readiness](../reviews/task-protocol-execution-readiness-01.md).
