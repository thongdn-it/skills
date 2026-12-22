"""Check the installed coordinator carries the current installer and catalog."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/frontend/scripts"


def test_bundle_matches_sources():
    assert (BUNDLE / "install_frontend_skills.py").read_bytes() == (
        ROOT / "tools/install_frontend_skills.py"
    ).read_bytes()
    assert (BUNDLE / "frontend-sources.json").read_bytes() == (
        ROOT / "catalog/frontend-sources.json"
    ).read_bytes()


def test_installed_coordinator_works_without_checkout(tmp_path):
    scripts = tmp_path / "frontend/scripts"
    shutil.copytree(BUNDLE, scripts)
    project = tmp_path / "app"
    project.mkdir()
    result = subprocess.run(
        [
            sys.executable,
            str(scripts / "install_frontend_skills.py"),
            "--mode",
            "bundle",
            "--dry-run",
            "--json",
            "--project",
            str(project),
        ],
        cwd=project,
        capture_output=True,
        text=True,
        check=True,
    )
    plan = json.loads(result.stdout)
    assert plan["frameworks"] == ["react", "nextjs"]
    assert "seo-audit" in plan["skills"]
    assert not (project / ".agents").exists()
