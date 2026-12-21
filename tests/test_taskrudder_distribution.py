"""Keep the standalone skill and Python distribution metadata consistent."""

import json
import subprocess
import sys
import tomllib
from pathlib import Path

from packaging.requirements import Requirement

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "taskrudder"


def canonical(requirement):
    item = Requirement(requirement)
    return (item.name.lower(), str(item.specifier), str(item.marker or ""))


def test_standalone_requirements_match_package_runtime_dependencies():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    requirements = (SKILL / "scripts/requirements.txt").read_text(encoding="utf-8").splitlines()
    standalone = {
        canonical(line) for line in requirements if line.strip() and not line.startswith("#")
    }
    assert standalone == {canonical(line) for line in project["dependencies"]}


def test_skill_and_python_package_versions_agree():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    version = json.loads((SKILL / "version.json").read_text(encoding="utf-8"))["version"]
    assert project["version"] == version


def test_discovery_works_from_skill_directory():
    result = subprocess.run(
        [sys.executable, "scripts/check_skill.py", "."],
        cwd=SKILL,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Skill discovery OK" in result.stdout
