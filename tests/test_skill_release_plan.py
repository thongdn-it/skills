"""Independent release plans are read-only and reject invalid inputs."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "plan_skill_release.py"


def create_skill(catalog, name, version):
    root = catalog / name
    root.mkdir(parents=True)
    (root / "SKILL.md").write_text(f"---\nname: {name}\ndescription: test\n---\n")
    (root / "version.json").write_text(json.dumps({"version": version}))
    (root / "CHANGELOG.md").write_text(f"# {name}\n")


def run(catalog, name="alpha", version="0.2.0"):
    return subprocess.run(
        [sys.executable, str(SCRIPT), name, version, "--catalog", str(catalog)],
        capture_output=True,
        text=True,
        check=False,
    )


def test_plan_one_skill_keeps_both_skills_unchanged(tmp_path):
    create_skill(tmp_path, "alpha", "0.1.0")
    create_skill(tmp_path, "beta", "3.1.0")
    before = {p.relative_to(tmp_path): p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    plan = json.loads(result.stdout)
    assert plan["proposed_tag"] == "alpha-v0.2.0"
    assert plan["current_version"] == "0.1.0"
    assert plan["changes_made"] is False
    assert plan["release_approved"] is False
    after = {p.relative_to(tmp_path): p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    assert before == after


@pytest.mark.parametrize("version", ["1.0", "v1.0.0", "01.0.0", "1.0.0-01", "1.0.0/foo"])
def test_invalid_candidate_fails_without_writing(tmp_path, version):
    create_skill(tmp_path, "alpha", "0.1.0")
    assert run(tmp_path, version=version).returncode == 1
    assert json.loads((tmp_path / "alpha/version.json").read_text())["version"] == "0.1.0"


def test_prerelease_and_missing_or_escaped_skills(tmp_path):
    create_skill(tmp_path, "alpha", "0.1.0")
    assert (
        json.loads(run(tmp_path, version="1.0.0-rc.1").stdout)["proposed_tag"]
        == "alpha-v1.0.0-rc.1"
    )
    assert run(tmp_path, name="../alpha").returncode == 1
    assert run(tmp_path, name="missing").returncode == 1
    (tmp_path / "alpha/CHANGELOG.md").unlink()
    assert run(tmp_path).returncode == 1


def test_corrupt_version_file_fails(tmp_path):
    create_skill(tmp_path, "alpha", "0.1.0")
    (tmp_path / "alpha/version.json").write_text('{"version": "bad"}')
    assert run(tmp_path).returncode == 1
