"""Exercise the catalog validator through its public command-line interface."""

import subprocess
import sys
from pathlib import Path

import pytest

VALIDATOR = Path(__file__).resolve().parents[1] / "tools" / "validate_skills.py"


def run(catalog):
    return subprocess.run(
        [sys.executable, str(VALIDATOR), str(catalog)], capture_output=True, text=True, check=False
    )


def make_skill(catalog, directory="alpha", frontmatter=None, body=""):
    skill = catalog / directory
    skill.mkdir(parents=True)
    if frontmatter is None:
        frontmatter = f"name: {directory}\ndescription: A valid description"
    (skill / "SKILL.md").write_text(f"---\n{frontmatter}\n---\n\n{body}\n", encoding="utf-8")
    return skill


def test_catalog_accepts_valid_skills_and_markdown(tmp_path):
    skill = make_skill(
        tmp_path, body="[guide](references/guide.md#section)\n\n```md\n[example](missing.md)\n```"
    )
    (skill / "references").mkdir()
    (skill / "references" / "guide.md").write_text("# Guide\n", encoding="utf-8")
    make_skill(tmp_path, "beta", 'name: beta\ndescription: "A description: with punctuation"')
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert "Skill catalog OK" in result.stdout


@pytest.mark.parametrize(
    ("frontmatter", "message"),
    [
        ("name: alpha\ndescription: [bad", "invalid YAML"),
        ("name: alpha\nname: alpha\ndescription: okay", "duplicate key"),
        ("name: Alpha\ndescription: okay", "name must"),
        ("name: alpha\ndescription: ''", "description must"),
        ("name: alpha\ndescription: [not, text]", "description must"),
        ("name: other\ndescription: okay", "must match directory"),
    ],
)
def test_bad_frontmatter_fails(tmp_path, frontmatter, message):
    make_skill(tmp_path, frontmatter=frontmatter)
    result = run(tmp_path)
    assert result.returncode == 1
    assert message in result.stderr


def test_duplicate_name_and_missing_skill_file_fail(tmp_path):
    make_skill(tmp_path)
    make_skill(tmp_path, "beta", "name: alpha\ndescription: okay")
    (tmp_path / "gamma").mkdir()
    result = run(tmp_path)
    assert result.returncode == 1
    assert "duplicate name" in result.stderr
    assert "SKILL.md missing" in result.stderr


@pytest.mark.parametrize(
    "link",
    [
        "missing.md",
        "../outside.md",
        "%2e%2e/outside.md",
        "/tmp/outside.md",
        "file:///tmp/outside.md",
    ],
)
def test_missing_and_escape_links_fail(tmp_path, link):
    make_skill(tmp_path / "catalog", body=f"[bad]({link})")
    (tmp_path / "outside.md").write_text("outside", encoding="utf-8")
    result = run(tmp_path / "catalog")
    assert result.returncode == 1
    assert "missing or outside skill" in result.stderr or "invalid local link" in result.stderr


def test_symlink_escape_fails(tmp_path):
    catalog = tmp_path / "catalog"
    skill = make_skill(catalog, body="[bad](escape.md)")
    outside = tmp_path / "outside.md"
    outside.write_text("outside", encoding="utf-8")
    (skill / "escape.md").symlink_to(outside)
    result = run(catalog)
    assert result.returncode == 1
    assert "outside skill" in result.stderr


def test_invalid_catalog_exit_code(tmp_path):
    result = run(tmp_path / "absent")
    assert result.returncode == 2
    assert "not a directory" in result.stderr
