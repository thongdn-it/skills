"""Exercise the review fixture in an isolated copy with the stale guard removed."""

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "tests/fixtures/frontend"


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="frontend-review-") as temp:
        root = Path(temp) / "fixture"
        shutil.copytree(
            ROOT, root,
            ignore=shutil.ignore_patterns("node_modules", ".next", "dist", "test-results"),
        )
        (root / "node_modules").symlink_to(ROOT / "node_modules", target_is_directory=True)
        (root / "playwright.react.config.ts").write_text(
            "import { defineConfig } from '@playwright/test';\n"
            "export default defineConfig({ testDir: './tests', testMatch: '**/*.spec.ts', "
            "use: { baseURL: 'http://127.0.0.1:4173', browserName: 'chromium' }, "
            "webServer: { command: 'npm run dev:react', url: 'http://127.0.0.1:4173', "
            "reuseExistingServer: false, timeout: 30000 } });\n"
        )
        source = root / "shared/FilterPanel.tsx"
        original = source.read_text()
        subprocess.run(
            ["git", "apply", "review/defective.patch"], cwd=root, check=True, capture_output=True,
        )
        command = [
            "npx", "playwright", "test", "--config=playwright.react.config.ts",
            "--grep", "transport that does not cancel",
        ]
        failed = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=120)
        output = failed.stdout + failed.stderr
        assert failed.returncode != 0 and "1 failed" in output and "toBeVisible" in output
        source.write_text(original)
        subprocess.run(command, cwd=root, check=True, capture_output=True, timeout=120)
        print("review: stale response defect detected; clean control PASS")


if __name__ == "__main__":
    main()
