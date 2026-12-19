#!/usr/bin/env python3
"""Minimal PACN conformance package runner; standard library only."""
from __future__ import annotations
import argparse, hashlib, json, selectors, subprocess, sys, uuid
from datetime import datetime
from pathlib import Path, PurePosixPath

PACKAGE_FORMAT = "pacn-conformance-package"
FORMAT_VERSION = "1.0"
ADAPTER_PROTOCOL_VERSION = "1.0"
VALID_STATUSES = {"pass", "fail", "unsupported", "error"}
MVP_PROFILE_ID = "pacn:mvp-protocol-v1"
REGISTRY_DIR = Path(__file__).resolve().parent.parent / "profiles"

class PackageError(ValueError): pass
class AdapterError(RuntimeError): pass

def canonical_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")

def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"), parse_constant=lambda x: (_ for _ in ()).throw(ValueError("invalid JSON constant: " + x)))
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        raise PackageError("cannot read valid UTF-8 JSON from " + str(path) + ": " + str(exc)) from exc

def validate_registered_profile(profile, versions, required_ids):
    if profile["id"] != MVP_PROFILE_ID:
        return
    path = REGISTRY_DIR / (MVP_PROFILE_ID.replace(":", "-") + "-" + profile["version"] + "-required-requirements.json")
    registry = read_json(path)
    if registry.get("profile") != profile or registry.get("contract_versions") != versions:
        raise PackageError("MVP profile or contract versions differ from the runner's pinned registry")
    if registry.get("required_requirement_ids") != required_ids:
        raise PackageError("partial or altered requirement sets cannot claim MVP profile conformance")

def safe_path(root, relative):
    if not isinstance(relative, str) or not relative:
        raise PackageError("fixture path must be a non-empty string")
    p = PurePosixPath(relative)
    if p.is_absolute() or ".." in p.parts or "\\" in relative:
        raise PackageError("unsafe fixture path: " + relative)
    target = (root / Path(*p.parts)).resolve()
    try: target.relative_to(root.resolve())
    except ValueError as exc: raise PackageError("fixture path escapes package: " + relative) from exc
    return target

def load_package(package_dir):
    root = Path(package_dir).resolve()
    manifest = read_json(root / "package.json")
    if not isinstance(manifest, dict) or manifest.get("package_format") != PACKAGE_FORMAT or manifest.get("format_version") != FORMAT_VERSION:
        raise PackageError("unsupported package format")
    for key in ("package_id", "revision"):
        if not isinstance(manifest.get(key), str) or not manifest[key]: raise PackageError(key + " must be non-empty")
    profile = manifest.get("profile")
    if not isinstance(profile, dict) or any(not isinstance(profile.get(k), str) or not profile[k] for k in ("id", "version")):
        raise PackageError("profile must pin exact id and version")
    versions = manifest.get("contract_versions")
    if not isinstance(versions, dict) or not versions or any(not isinstance(k, str) or not isinstance(v, str) or not k or not v for k, v in versions.items()):
        raise PackageError("contract_versions must contain exact version strings")
    required = manifest.get("required_requirement_ids")
    if not isinstance(required, list) or not required or any(not isinstance(x, str) or not x for x in required) or len(set(required)) != len(required):
        raise PackageError("required_requirement_ids must be a non-empty unique array")
    validate_registered_profile(profile, versions, required)
    entries = manifest.get("fixtures")
    if not isinstance(entries, list) or not entries: raise PackageError("fixtures must be a non-empty array")
    seen, loaded = set(), []
    for entry in entries:
        if not isinstance(entry, dict): raise PackageError("fixture entry must be an object")
        fid = entry.get("fixture_id")
        if not isinstance(fid, str) or not fid or fid in seen: raise PackageError("missing or duplicate fixture_id: " + str(fid))
        seen.add(fid)
        reqs, scenarios = entry.get("requirement_refs"), entry.get("scenario_refs")
        if not isinstance(reqs, list) or not reqs or len(set(reqs)) != len(reqs) or not set(reqs).issubset(set(required)):
            raise PackageError(fid + ": invalid or undeclared requirement references")
        if not isinstance(scenarios, list) or not scenarios or len(set(scenarios)) != len(scenarios):
            raise PackageError(fid + ": scenario_refs must be non-empty and unique")
        if entry.get("classification") != "required": raise PackageError(fid + ": only required fixtures are supported in this runner version")
        fixture = read_json(safe_path(root, entry.get("file")))
        if not isinstance(fixture, dict) or fixture.get("fixture_id") != fid: raise PackageError(fid + ": fixture identity mismatch")
        if fixture.get("requirement_refs") != reqs or fixture.get("scenario_refs") != scenarios:
            raise PackageError(fid + ": manifest and fixture traceability differ")
        ctx = fixture.get("deterministic_context")
        instant = ctx.get("decision_time") if isinstance(ctx, dict) else None
        if not isinstance(instant, str) or not instant.endswith("Z"): raise PackageError(fid + ": decision_time must be explicit UTC")
        try: datetime.fromisoformat(instant[:-1] + "+00:00")
        except ValueError as exc: raise PackageError(fid + ": invalid UTC decision_time") from exc
        if "input" not in fixture or not isinstance(fixture.get("expected"), dict): raise PackageError(fid + ": input and expected object are required")
        loaded.append((entry, fixture))
    return root, manifest, loaded

def digest_package(manifest, fixtures):
    value = {"manifest": manifest, "fixtures": [{"fixture_id": e["fixture_id"], "fixture": f} for e, f in fixtures]}
    return "sha256:" + hashlib.sha256(canonical_json(value)).hexdigest()

class JsonLinesAdapter:
    def __init__(self, command, timeout):
        if not command: raise AdapterError("empty adapter command")
        self.timeout = timeout
        self.proc = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=None, text=True, encoding="utf-8", bufsize=1)
        self.selector = selectors.DefaultSelector()
        self.selector.register(self.proc.stdout, selectors.EVENT_READ)

    def request(self, operation, arguments):
        if self.proc.poll() is not None: raise AdapterError("adapter exited: " + str(self.proc.returncode))
        rid = str(uuid.uuid4())
        request = {"protocol_version": ADAPTER_PROTOCOL_VERSION, "request_id": rid, "operation": operation, "arguments": arguments}
        try:
            self.proc.stdin.write(json.dumps(request, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n")
            self.proc.stdin.flush()
        except (BrokenPipeError, OSError) as exc: raise AdapterError("adapter input failed: " + str(exc)) from exc
        if not self.selector.select(self.timeout): raise AdapterError("adapter timeout during " + operation)
        line = self.proc.stdout.readline()
        try: response = json.loads(line)
        except (json.JSONDecodeError, TypeError) as exc: raise AdapterError("adapter returned invalid JSON during " + operation) from exc
        if not isinstance(response, dict) or response.get("request_id") != rid: raise AdapterError("adapter request_id mismatch")
        if ("result" in response) == ("error" in response): raise AdapterError("adapter response must contain exactly one of result or error")
        if "error" in response: raise AdapterError("adapter error: " + str(response["error"]))
        if not isinstance(response["result"], dict): raise AdapterError("adapter result must be an object")
        return response["result"]

    def close(self):
        try:
            if self.proc.poll() is None: self.request("shutdown", {})
        except Exception: pass
        if self.proc.stdin: self.proc.stdin.close()
        try: self.proc.wait(timeout=min(self.timeout, 2.0))
        except subprocess.TimeoutExpired: self.proc.kill(); self.proc.wait()
        if self.proc.stdout: self.proc.stdout.close()
        self.selector.close()

def run_package(package_dir, adapter_command, timeout=10.0):
    root, manifest, fixtures = load_package(package_dir)
    digest = digest_package(manifest, fixtures)
    results, covered, description, adapter = [], set(), {}, None
    try:
        adapter = JsonLinesAdapter(adapter_command, timeout)
        description = adapter.request("describe", {})
        if description.get("profile") != manifest["profile"] or description.get("contract_versions") != manifest["contract_versions"]:
            raise AdapterError("adapter profile/contract versions do not exactly match package")
        for entry, fixture in fixtures:
            fid = entry["fixture_id"]
            covered.update(entry["requirement_refs"])
            try:
                adapter.request("reset", {"fixture_id": fid, "deterministic_context": fixture["deterministic_context"], "reset": fixture.get("reset", {})})
                observed = adapter.request("run_vector", {"fixture": fixture, "package_digest": digest})
                status = observed.get("status")
                if observed.get("fixture_id") != fid or status not in VALID_STATUSES or observed.get("executed") is not True:
                    raise AdapterError("run_vector did not prove execution or returned invalid identity/status")
                expected = fixture["expected"]
                matched = status == expected.get("status", "pass") and observed.get("actual") == expected.get("actual") and observed.get("state_changes", []) == expected.get("state_changes", [])
                if status == "pass" and not matched: status = "fail"
                results.append({"fixture_id": fid, "status": status, "executed": True, "matched": matched, "requirement_refs": entry["requirement_refs"], "scenario_refs": entry["scenario_refs"], "actual": observed.get("actual"), "state_changes": observed.get("state_changes", [])})
            except AdapterError as exc:
                results.append({"fixture_id": fid, "status": "error", "executed": False, "matched": False, "requirement_refs": entry["requirement_refs"], "scenario_refs": entry["scenario_refs"], "error": str(exc)})
    except (AdapterError, OSError) as exc:
        results.append({"fixture_id": None, "status": "error", "executed": False, "matched": False, "error": str(exc)})
    finally:
        if adapter is not None: adapter.close()
    missing = sorted(set(manifest["required_requirement_ids"]) - covered)
    statuses = [r["status"] for r in results]
    if any(s in {"fail", "unsupported"} for s in statuses):
        overall = "non_conformant"
    elif missing or any(s == "error" for s in statuses) or sum(bool(r.get("fixture_id")) for r in results) != len(fixtures):
        overall = "incomplete"
    else: overall = "conformant"
    return {
        "report_format_version": "1.0", "package_id": manifest["package_id"], "package_revision": manifest["revision"],
        "package_digest": digest, "profile": manifest["profile"], "contract_versions": manifest["contract_versions"],
        "implementation": description, "required_fixture_count": len(fixtures),
        "executed_fixture_count": sum(bool(r.get("executed")) for r in results),
        "counts": {s: sum(r["status"] == s for r in results) for s in sorted(VALID_STATUSES)},
        "required_requirement_count": len(manifest["required_requirement_ids"]),
        "covered_requirement_count": len(set(manifest["required_requirement_ids"]) & covered),
        "missing_requirement_ids": missing, "fixture_results": results, "overall_result": overall
    }

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    check = subs.add_parser("validate")
    check.add_argument("package_dir")
    run = subs.add_parser("run")
    run.add_argument("package_dir")
    run.add_argument("--adapter", nargs="+", required=True)
    run.add_argument("--timeout", type=float, default=10.0)
    run.add_argument("--output", default="-")
    args = parser.parse_args(argv)
    try:
        if args.command == "validate":
            root, manifest, fixtures = load_package(args.package_dir)
            result = {"valid": True, "package_id": manifest["package_id"], "fixture_count": len(fixtures), "package_digest": digest_package(manifest, fixtures)}
            code = 0
        else:
            result = run_package(args.package_dir, args.adapter, args.timeout)
            code = 0 if result["overall_result"] == "conformant" else 1
        rendered = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)
        if args.command == "run" and args.output != "-": Path(args.output).write_text(rendered + "\n", encoding="utf-8")
        else: print(rendered)
        return code
    except PackageError as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2

if __name__ == "__main__": raise SystemExit(main())
