# PACN Conformance Runner — initial executable baseline

This is conformance tooling only; it does not implement PACN runtime behavior.

Run from this directory:

```sh
python -m unittest discover -s tests -v
python -m pacn_conformance.runner validate path/to/package
python -m pacn_conformance.runner run path/to/package --adapter ./adapter --output report.json
```

The JSON Lines adapter is a separate process. It must implement describe, reset, run_vector and shutdown; responses echo request_id and contain exactly one of result or error. Standard output is reserved for protocol responses; diagnostics go to stderr. See [Implementation Adapter integration contract](ADAPTER-INTEGRATION-CONTRACT.md) for the implementation-facing boundary, fixture mapping, isolation, clock, concurrency and evidence requirements.

The runner pins exact profile/contract versions, checks fixture IDs and requirement/scenario traceability, rejects path traversal and missing deterministic UTC decision times, calculates a canonical SHA-256 package digest, and records pass/fail/unsupported/error. It never infers execution from a missing result. Missing requirement coverage or execution errors yield incomplete; failed or unsupported mandatory fixtures yield non_conformant.

The bundled MVP profile registry contains all 536 mandatory requirement IDs for pacn:mvp-protocol-v1/0.1.0 and its exact nine-contract version set. A partial fixture package cannot claim that full profile. The test-only package and fake adapter exercise the harness itself; they are not PACN conformance evidence.

This first cut is deliberately a runner/package-contract bootstrap. It does not claim executed coverage of any PACN requirement and does not provide a PACN implementation adapter.
