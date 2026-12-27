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

    def test_ad_report_hints_do_not_claim_delivery(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "banner.tsx").write_text(
                "await submitAdViolationReport(payload);\n"
                "fetch('/api/ads/report', options);\n"
                "// reportAd(payload);\n"
                "const status = 'success'; // reportAd(payload);\n"
                "fetch('https://example.invalid/api/ads/report', options); // reportAd();\n"
            )
            report = self.call("quick-audit", "--project", root)
            hints = [h for h in report["hints"] if h["kind"] == "ad_report_hint"]
            self.assertEqual({h["line"] for h in hints}, {1, 2, 5})
            self.assertEqual(report["assessment"], "INCOMPLETE")
            self.assertEqual(report["compliance"], "UNKNOWN")

    def test_report_hint_js_extensions_and_quoted_comments(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            lines = [
                "fetch('https://example.invalid/ok'); // reportAd();",
                'fetch("https://example.invalid/ok"); // reportAd();',
                "fetch(`https://example.invalid/ok`); // reportAd();",
                r"""const label = "escaped \" quote"; // reportAd();""",
                "fetch('https://example.invalid/api/ads/report'); // reportAd();",
                'fetch("https://example.invalid/api/ads/report");',
                "fetch(`https://example.invalid/api/ads/report`);",
            ]
            extensions = ("js", "jsx", "ts", "tsx", "mjs", "cjs")
            for extension in extensions:
                (root / f"banner.{extension}").write_text("\n".join(lines))
            report = self.call("quick-audit", "--project", root)
            hints = [h for h in report["hints"] if h["kind"] == "ad_report_hint"]
            for extension in extensions:
                with self.subTest(extension=extension):
                    self.assertEqual(
                        {h["line"] for h in hints if h["file"] == f"banner.{extension}"},
                        {5, 6, 7},
                    )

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

    def test_consent_and_script_lifecycle_hints_are_only_leads(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.ts").write_text(
                "const allowed = consent.canRequestAds;\n"
                "await consent.gatherConsent();\n"
                "await mobileAds().initialize();\n"
                "const render = canRenderAds;\n"
                "const options = {requestNonPersonalizedAdsOnly: true};\n"
                "const src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js';\n"
                "// initializeAds();\n"
            )
            report = self.call("quick-audit", "--project", root)
            by_kind = {}
            for hint in report["hints"]:
                by_kind.setdefault(hint["kind"], set()).add(hint["line"])
            self.assertEqual(by_kind["consent_state_hint"], {1, 4, 5})
            self.assertIn(2, by_kind["consent_hint"])
            self.assertEqual(by_kind["ad_initialization_hint"], {3})
            self.assertEqual(by_kind["ad_script_hint"], {6})
            self.assertEqual(report["compliance"], "UNKNOWN")
            self.assertFalse(report["release_approved"])


if __name__ == "__main__":
    unittest.main()


class AdsRoutingTests(unittest.TestCase):
    def test_all_existing_modes_have_documented_routes(self):
        references = ROOT / "skills/ads-audit/references"
        routing = (references / "routing.md").read_text()
        for mode in (
            "quick-audit", "full-audit", "pre-release", "revenue-review",
            "ux-review", "placement-plan", "re-audit", "policy-update",
        ):
            self.assertIn(mode, routing)
        self.assertIn("Read-only requests never", routing)
        self.assertIn("routing.md", (references.parent / "SKILL.md").read_text())

    def test_strategy_covers_journeys_and_confirmation(self):
        refs = ROOT / "skills/ads-audit/references"
        self.assertIn("strategy.md", (refs / "routing.md").read_text())
        strategy = (refs / "strategy.md").read_text()
        for term in ("markets", "frequency", "rollback", "confirm", "Exam practice",
                     "Calendar", "five-minute"):
            self.assertIn(term, strategy)

