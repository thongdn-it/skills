"""Verify the standalone Ads Audit archive using synthetic local inputs."""

import argparse
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICIES = ROOT / "resources/policy/ads"
PACKAGED = ROOT / "skills/ads-audit/references/policies"
FILES = (
    "eu-review.md", "us-review.md", "uk-ch-review.md", "vietnam-review.md",
    "store-review.md", "network-review.md", "affiliate-review.md", "rules.json",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    for name in FILES:
        if (POLICIES / name).read_bytes() != (PACKAGED / name).read_bytes():
            raise ValueError(f"Policy copy differs: {name}")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        with zipfile.ZipFile(args.archive) as archive:
            for name in archive.namelist():
                path = (root / name).resolve()
                if not path.is_relative_to(root) or not name.startswith("ads-audit/"):
                    raise ValueError("Unsafe archive entry")
            if archive.testzip() is not None:
                raise ValueError("Corrupt archive")
            for name in FILES:
                member = f"ads-audit/references/policies/{name}"
                if member not in archive.namelist():
                    raise ValueError(f"Missing archived policy: {name}")
                if archive.read(member) != (POLICIES / name).read_bytes():
                    raise ValueError(f"Archived policy differs: {name}")
            archive.extractall(root)
        project = root / "project"
        project.mkdir()
        (project / "app.ts").write_text("const adUnitId = 'synthetic';\n")
        script = root / "ads-audit/scripts/audit.py"
        result = subprocess.run(
            [sys.executable, "-E", "-s", str(script), "quick-audit", "--project", str(project)],
            cwd=root, capture_output=True, text=True, check=True,
        )
        report = json.loads(result.stdout)
        if not report["hints"] or report["external_writes"] or report["compliance"] != "UNKNOWN":
            raise ValueError("Unexpected audit result")
        renderer = root / "ads-audit/scripts/render_report.py"
        example = root / "ads-audit/assets/report-example.json"
        for format_name in ("json", "markdown"):
            rendered = subprocess.run(
                [sys.executable, "-E", "-s", str(renderer), str(example), "--format", format_name],
                cwd=root, capture_output=True, text=True, check=True,
            )
            report = json.loads(example.read_text(encoding="utf-8"))
            if format_name == "json":
                if json.loads(rendered.stdout) != report:
                    raise ValueError("Unexpected JSON report")
            elif not all(
                marker in rendered.stdout
                for marker in (report["report_id"], "## Summary", "## Findings")
            ):
                raise ValueError("Unexpected Markdown report")
    print("Ads Audit archive and policy copies OK")


if __name__ == "__main__":
    main()
