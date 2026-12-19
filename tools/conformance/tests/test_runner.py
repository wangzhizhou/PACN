import json, sys, tempfile, unittest
from pathlib import Path
from pacn_conformance.runner import PackageError, load_package, digest_package, run_package

class RunnerTests(unittest.TestCase):
    def make_package(self, root):
        (root / "fixtures").mkdir()
        fixture = {"fixture_id":"PACN-TEST-001","requirement_refs":["CONF-REQ-001"],"scenario_refs":["CONF-CONF-001"],"deterministic_context":{"decision_time":"2026-12-18T00:00:00Z"},"preconditions":{},"input":{"sample":"value"},"expected":{"actual":{"accepted":True},"state_changes":[]}}
        (root / "fixtures" / "one.json").write_text(json.dumps(fixture), encoding="utf-8")
        manifest = {"package_format":"pacn-conformance-package","format_version":"1.0","package_id":"pacn:harness-self-test","revision":"0.1.0","profile":{"id":"pacn:harness-self-test-v1","version":"1.0"},"contract_versions":{"Conformance Harness":"0.1.4"},"required_requirement_ids":["CONF-REQ-001"],"fixtures":[{"fixture_id":"PACN-TEST-001","file":"fixtures/one.json","requirement_refs":["CONF-REQ-001"],"scenario_refs":["CONF-CONF-001"],"classification":"required"}]}
        (root / "package.json").write_text(json.dumps(manifest), encoding="utf-8")

    def test_valid_package_and_stable_digest(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); self.make_package(root); p=load_package(root)
            self.assertEqual(len(p[2]),1); self.assertEqual(digest_package(p[1],p[2]),digest_package(p[1],p[2]))

    def test_rejects_missing_profile_version(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); self.make_package(root); p=root/"package.json"; m=json.loads(p.read_text()); m["profile"].pop("version"); p.write_text(json.dumps(m))
            with self.assertRaises(PackageError): load_package(root)

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); self.make_package(root); p=root/"package.json"; m=json.loads(p.read_text()); m["fixtures"][0]["file"]="../outside.json"; p.write_text(json.dumps(m))
            with self.assertRaises(PackageError): load_package(root)

    def test_rejects_missing_deterministic_time(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); self.make_package(root); p=root/"fixtures/one.json"; f=json.loads(p.read_text()); f["deterministic_context"].pop("decision_time"); p.write_text(json.dumps(f))
            with self.assertRaises(PackageError): load_package(root)

    def test_rejects_traceability_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); self.make_package(root); p=root/"package.json"; m=json.loads(p.read_text()); m["fixtures"][0]["requirement_refs"]=["CONF-REQ-999"]; p.write_text(json.dumps(m))
            with self.assertRaises(PackageError): load_package(root)

    def test_jsonl_adapter_execution(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); self.make_package(root); fake=Path(__file__).with_name("fake_adapter.py")
            report=run_package(root,[sys.executable,str(fake)])
            self.assertEqual(report["overall_result"],"conformant"); self.assertEqual(report["executed_fixture_count"],1)

    def test_unsupported_is_non_conformant_even_with_missing_coverage(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); self.make_package(root)
            manifest_path=root/"package.json"; manifest=json.loads(manifest_path.read_text())
            manifest["required_requirement_ids"].append("CONF-REQ-002")
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            fake=Path(__file__).with_name("fake_adapter.py")
            report=run_package(root,[sys.executable,str(fake),"unsupported"])
            self.assertEqual(report["missing_requirement_ids"],["CONF-REQ-002"])
            self.assertEqual(report["overall_result"],"non_conformant")
            self.assertEqual(report["counts"]["unsupported"],1)

    def test_first_mvp_profile_fixture_batch_loads_with_exact_profile(self):
        package_root=Path(__file__).resolve().parents[3]/"fixtures"/"mvp-v1"
        root, manifest, fixtures=load_package(package_root)
        self.assertEqual(manifest["profile"],{"id":"pacn:mvp-protocol-v1","version":"0.1.0"})
        self.assertEqual(len(fixtures),4)
        self.assertEqual(len(manifest["required_requirement_ids"]),536)
        self.assertEqual({entry["fixture_id"] for entry,_ in fixtures},{
            "PACN-MVP-MVP-CONF-004","PACN-MVP-MVP-CONF-005",
            "PACN-MVP-MVP-CONF-011","PACN-MVP-MVP-CONF-015"
        })

    def test_partial_mvp_requirement_set_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); self.make_package(root); p=root/"package.json"; m=json.loads(p.read_text())
            m["profile"]={"id":"pacn:mvp-protocol-v1","version":"0.1.0"}
            m["contract_versions"]={"Node":"0.1.13"}
            p.write_text(json.dumps(m))
            with self.assertRaises(PackageError): load_package(root)

if __name__ == "__main__": unittest.main()
