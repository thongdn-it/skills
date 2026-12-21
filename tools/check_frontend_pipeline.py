"""Rehearse installation, checks and local staging from one committed candidate."""

import argparse
import json
import os
import subprocess
import tarfile
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "react-engineering", "nextjs-engineering", "frontend-ui", "frontend-testing",
    "frontend-review", "frontend-ci", "frontend-preview", "frontend-container",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vercel", action="store_true", help="Also run the local Vercel CLI")
    parser.add_argument("--report", type=Path, help="Write a JSON result to this path")
    args = parser.parse_args()
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    cache = Path.home() / ".npm"
    browsers = os.environ.get("PLAYWRIGHT_BROWSERS_PATH")
    if not browsers:
        default = Path.home() / (
            "Library/Caches/ms-playwright" if os.uname().sysname == "Darwin"
            else ".cache/ms-playwright"
        )
        if default.is_dir():
            browsers = str(default)

    results = []
    with tempfile.TemporaryDirectory(prefix="frontend-pipeline-") as temp:
        base = Path(temp)
        checkout, home, project = base / "checkout", base / "home", base / "project"
        for path in (checkout, home, project):
            path.mkdir()
        archive = subprocess.Popen(
            ["git", "archive", sha, "skills", "tools", "tests/fixtures/frontend"],
            cwd=ROOT, stdout=subprocess.PIPE,
        )
        try:
            with tarfile.open(fileobj=archive.stdout, mode="r|") as contents:
                contents.extractall(checkout, filter="data")
        finally:
            archive.stdout.close()
        if archive.wait() != 0:
            raise RuntimeError("git archive failed")
        env = {
            "PATH": os.environ["PATH"], "HOME": str(home), "CODEX_HOME": str(home / "codex"),
            "XDG_CONFIG_HOME": str(home / "config"), "CI": "1", "DISABLE_TELEMETRY": "1",
            "npm_config_cache": str(cache), "WRANGLER_SEND_METRICS": "false",
            "VERCEL_TELEMETRY_DISABLED": "1",
        }
        if browsers:
            env["PLAYWRIGHT_BROWSERS_PATH"] = browsers

        def run(label: str, command: list[str], cwd: Path) -> None:
            start = time.monotonic()
            result = subprocess.run(command, cwd=cwd, env=env, capture_output=True, text=True)
            results.append({"step": label, "exit": result.returncode,
                            "seconds": round(time.monotonic() - start, 1)})
            if result.returncode:
                raise RuntimeError(label + " failed:\n" + (result.stdout + result.stderr)[-2500:])
            print(label + ": PASS", flush=True)

        install = [
            "npx", "--offline", "--yes", "skills@1.11.0", "add", str(checkout),
            "-p", "--agent", "antigravity", "--copy", "-y", "--no-config", "--no-telemetry",
        ]
        for skill in SKILLS:
            install.extend(["--skill", skill])
        run("install for Antigravity", install, project)
        installed = project / ".agents/skills"
        if {p.name for p in installed.iterdir()} != set(SKILLS):
            raise RuntimeError("Unexpected installed skills")
        fixture = checkout / "tests/fixtures/frontend"
        run("frozen dependencies", ["npm", "ci"], fixture)
        for script in ("lint", "typecheck", "test", "build", "test:e2e"):
            run(script, ["npm", "run", script], fixture)
        run("Cloudflare local staging", [
            "python3", "tools/check_frontend_providers.py", "--provider", "cloudflare",
        ], checkout)
        if args.vercel:
            run("Vercel local staging", [
                "python3", "tools/check_frontend_providers.py", "--provider", "vercel",
            ], checkout)
    report = {"commit": sha, "scope": "local staging", "steps": results,
              "automatic_skill_activation": "unverified"}
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
