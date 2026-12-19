"""Smoke-test a local skill archive in a fresh temporary directory."""

import argparse
import json
import os
import stat
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath


def smoke(archive: Path) -> dict:
    with tempfile.TemporaryDirectory(prefix="taskrudder-smoke-") as tmp:
        root = Path(tmp)
        with zipfile.ZipFile(archive) as package:
            for entry in package.infolist():
                path = PurePosixPath(entry.filename)
                if (
                    path.is_absolute()
                    or ".." in path.parts
                    or not path.parts
                    or path.parts[0] != "taskrudder"
                    or stat.S_ISLNK(entry.external_attr >> 16)
                ):
                    raise ValueError("unsafe archive entry")
            package.extractall(root)
        skill = root / "taskrudder"
        if not (skill / "LICENSE").is_file():
            raise ValueError("missing skill license")
        env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME")}
        env["PYTHONNOUSERSITE"] = "1"

        def run(*args):
            return subprocess.run(
                [sys.executable, *args],
                cwd=skill,
                env=env,
                check=True,
                capture_output=True,
                text=True,
            ).stdout

        run("scripts/check_skill.py", str(skill))
        validation = json.loads(run("scripts/taskrudder.py", "validate", "assets/example.json"))
        if not validation.get("valid"):
            raise ValueError("bundled validation failed")
        reports = {
            fmt: run(
                "scripts/taskrudder.py", "report", "assets/report-example.json", "--format", fmt
            )
            for fmt in ("json", "markdown", "csv", "html")
        }
        if not json.loads(reports["json"]).get("report_id") or not all(reports.values()):
            raise ValueError("bundled report failed")
        return {"discovery": "passed", "validation": "passed", "formats": sorted(reports)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    print(json.dumps(smoke(args.archive), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
