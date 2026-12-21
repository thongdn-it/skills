import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/ads-audit/scripts/audit.py"


class AdsAuditSkillTests(unittest.TestCase):
    def call(self, *args, ok=True):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True
        )
        if not ok:
            self.assertNotEqual(result.returncode, 0)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_modes_and_read_only_comparison(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            project = root / "project"
            project.mkdir()
            source = project / "app.ts"
            source.write_text("const adUnitId = 'synthetic';\n")
            for mode in ("quick-audit", "full-audit", "pre-release", "ux-review",
                         "placement-plan", "re-audit"):
                report = self.call(mode, "--project", project)
                self.assertEqual(report["assessment"], "INCOMPLETE")
                self.assertFalse(report["external_writes"])
                self.assertTrue(report["hints"])
            previous = root / "previous.json"
            previous.write_text(json.dumps(report))
            comparison = self.call("re-audit", "--project", project, "--previous", previous)
            self.assertTrue(comparison["comparison"]["still_observed"])
            source.write_text("const value = 1;\n")
            comparison = self.call("re-audit", "--project", project, "--previous", previous)
            self.assertTrue(comparison["comparison"]["no_longer_observed"])
            self.assertEqual(comparison["comparison"]["fix_status"], "UNVERIFIED")
            self.assertEqual(list(project.iterdir()), [source])

    def test_non_project_modes_and_invalid_inputs(self):
        self.assertEqual(self.call("policy-update")["compliance"], "UNKNOWN")
        self.assertIn("Supply", self.call("revenue-review")["review_required"][-1])
        self.call("quick-audit", ok=False)
        self.call("policy-update", "--metrics", "missing.json", ok=False)
        self.call("policy-update", "--previous", "missing.json", ok=False)

    def test_network_and_consent_hints(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.ts").write_text(
                "const adsterra = true;\n"
                "const consent = __tcfapi;\n"
                "const adsEnabled = false;\n"
                "const adapter = 'com.google.ads.mediation';\n"
            )
            report = self.call("quick-audit", "--project", root)
            kinds = {hint["kind"] for hint in report["hints"]}
            self.assertTrue({"network_sdk", "consent_hint", "dynamic_flag",
                             "mediation_adapter"}.issubset(kinds))

    def test_web_manifest_without_start_url(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "manifest.webmanifest"
            manifest.write_text(json.dumps({"name": "App", "display": "standalone"}))
            report = self.call("quick-audit", "--project", root)
            self.assertIn("PWA", {p["framework"] for p in report["platforms"]})
            manifest.unlink()
            (root / "manifest.json").write_text(json.dumps({"name": "Extension", "display": []}))
            report = self.call("quick-audit", "--project", root)
            self.assertNotIn("PWA", {p["framework"] for p in report["platforms"]})


if __name__ == "__main__":
    unittest.main()
