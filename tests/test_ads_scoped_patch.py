import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/apply_reviewed_patch.py"
AUDIT = SCRIPT.with_name("audit.py")


class ScopedPatchTests(unittest.TestCase):
    def test_sandbox_authorized_and_excluded(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            project = base / "project"
            project.mkdir()

            def git(*args):
                return subprocess.run(
                    ["git", *args], cwd=project, capture_output=True, check=True
                ).stdout

            git("init", "-q")
            git("checkout", "-q", "-b", "feature/audit")
            git("config", "user.name", "Synthetic")
            git("config", "user.email", "synthetic@example.invalid")
            source = project / "app.ts"
            source.write_text("const adUnitId = 'synthetic';\n")
            git("add", "app.ts")
            git("commit", "-qm", "baseline")
            commit = git("rev-parse", "HEAD").decode().strip()
            source.write_text("const value = 1;\n")
            patch = base / "change.patch"
            patch.write_bytes(git("diff", "--", "app.ts"))
            git("restore", "--", "app.ts")
            report = subprocess.run(
                [sys.executable, str(AUDIT), "quick-audit", "--project", str(project)],
                capture_output=True, text=True, check=True,
            )
            finding_id = json.loads(report.stdout)["hints"][0]["id"]
            self.assertRegex(finding_id, r"^HINT-[A-F0-9]{16}$")
            pair = {"finding_id": finding_id, "path": "app.ts"}
            spec = {
                "branch": "feature/audit", "base_commit": commit,
                "approved_ids": [finding_id], "excluded_ids": [],
                "approved_pairs": [pair], "edits": [pair],
            }
            scope = base / "scope.json"

            def run(*flags):
                scope.write_text(json.dumps(spec))
                return subprocess.run(
                    [sys.executable, str(SCRIPT), "--project", str(project),
                     "--scope", str(scope), "--patch", str(patch), *flags],
                    capture_output=True, text=True,
                )

            check = run()
            self.assertEqual(check.returncode, 0, check.stderr)
            self.assertFalse(json.loads(check.stdout)["applied"])
            self.assertEqual(git("status", "--porcelain"), b"")
            spec["excluded_ids"] = [finding_id]
            self.assertNotEqual(run("--apply").returncode, 0)
            self.assertEqual(git("status", "--porcelain"), b"")
            spec["excluded_ids"] = finding_id
            self.assertNotEqual(run("--apply").returncode, 0)
            self.assertEqual(git("status", "--porcelain"), b"")
            spec["excluded_ids"] = []
            for key, malformed in (
                ("approved_ids", finding_id),
                ("excluded_ids", [None]),
                ("excluded_ids", ["invalid id"]),
                ("approved_pairs", pair),
                ("approved_pairs", [{**pair, "path": "../app.ts"}]),
                ("edits", [None]),
                ("edits", [{**pair, "action": "delete"}]),
            ):
                with self.subTest(key=key, malformed=malformed):
                    original = spec[key]
                    spec[key] = malformed
                    self.assertNotEqual(run("--apply").returncode, 0)
                    self.assertEqual(git("status", "--porcelain"), b"")
                    spec[key] = original
            scope.write_text(json.dumps(spec)[:-1] + ', "excluded_ids": []}')
            duplicate = subprocess.run(
                [sys.executable, str(SCRIPT), "--project", str(project),
                 "--scope", str(scope), "--patch", str(patch), "--apply"],
                capture_output=True, text=True,
            )
            self.assertNotEqual(duplicate.returncode, 0)
            self.assertEqual(git("status", "--porcelain"), b"")
            spec["branch"] = "feature/other"
            self.assertNotEqual(run("--apply").returncode, 0)
            spec["branch"] = "feature/audit"
            applied = run("--apply")
            self.assertEqual(applied.returncode, 0, applied.stderr)
            result = json.loads(applied.stdout)
            self.assertTrue(result["applied"])
            self.assertEqual(result["reaudit"]["signals"], [])
            self.assertEqual(result["test_status"], "NOT_RUN")
            self.assertEqual(source.read_text(), "const value = 1;\n")
            self.assertNotEqual(run("--apply").returncode, 0)


if __name__ == "__main__":
    unittest.main()
