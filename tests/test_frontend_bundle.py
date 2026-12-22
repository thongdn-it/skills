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


def test_global_link_reuses_pinned_skills(tmp_path, monkeypatch):
    from tools import install_frontend_skills as installer

    home = tmp_path / "home"
    first = tmp_path / "first"
    second = tmp_path / "second"
    for directory in (home, first, second):
        directory.mkdir()
    calls = []

    def fake_download(commands, stage):
        calls.append(commands)
        for _, names in commands:
            for name in names:
                skill = stage / ".agents/skills" / name
                skill.mkdir(parents=True)
                (skill / "SKILL.md").write_text(name, encoding="utf-8")

    monkeypatch.setattr(installer, "_download", fake_download)
    command = ["npx", "--yes", "skills@1.11.0", "add", "https://example.com/pinned"]
    commands = [(command, ["example"])]
    installer.install_global_link(commands, first, home)
    installer.install_global_link(commands, second, home)
    shared = home / ".agents/skills/example"
    for project in (first, second):
        link = project / ".agents/skills/example"
        assert link.is_symlink()
        assert link.resolve() == shared
        assert (link / "SKILL.md").read_text(encoding="utf-8") == "example"
    assert len(calls) == 1
    installer.install_global_link(commands, first, home)
    assert len(calls) == 1


def test_global_link_refuses_unknown_and_conflicting_skills(tmp_path, monkeypatch):
    import pytest

    from tools import install_frontend_skills as installer

    home = tmp_path / "home"
    project = tmp_path / "project"
    shared = home / ".agents/skills/example"
    shared.mkdir(parents=True)
    (shared / "SKILL.md").write_text("existing", encoding="utf-8")
    project.mkdir()
    command = ["npx", "--yes", "skills@1.11.0", "add", "https://example.com/pinned"]
    monkeypatch.setattr(installer, "_download", lambda *_: pytest.fail("unexpected download"))
    with pytest.raises(ValueError, match="unknown or different source"):
        installer.install_global_link([(command, ["example"])], project, home)
    assert (shared / "SKILL.md").read_text(encoding="utf-8") == "existing"
    assert not (home / ".agents/frontend-skills-install.lock").exists()


def test_global_link_preview_does_not_write(tmp_path):
    home = tmp_path / "home"
    project = tmp_path / "project"
    home.mkdir()
    project.mkdir()
    import os

    result = subprocess.run(
        [
            sys.executable, str(BUNDLE / "install_frontend_skills.py"),
            "--mode", "bundle", "--global-link", "--dry-run", "--json",
            "--project", str(project),
        ],
        env={**os.environ, "HOME": str(home), "USERPROFILE": str(home)},
        capture_output=True, text=True, check=True,
    )
    info = json.loads(result.stdout)["installation"]
    assert info["mode"] == "global-link"
    assert info["global_skills"] == str(home / ".agents/skills")
    assert not (home / ".agents").exists()
    assert not (project / ".agents").exists()


def test_global_link_rejects_home_alias(tmp_path):
    import pytest

    from tools import install_frontend_skills as installer

    home = tmp_path / "home"
    home.mkdir()
    alias = tmp_path / "alias"
    alias.symlink_to(home, target_is_directory=True)
    with pytest.raises(ValueError, match="must be different"):
        installer.install_global_link([], home, alias)
    assert not (home / ".agents").exists()


def test_legacy_global_link_preview_shows_destination(tmp_path):
    result = subprocess.run(
        [
            sys.executable, str(BUNDLE / "install_frontend_skills.py"),
            "--profile", "core", "--global-link", "--dry-run", "--project", str(tmp_path),
        ],
        capture_output=True, text=True, check=True,
    )
    assert "Installation: global-link" in result.stdout
    assert "Global skills:" in result.stdout
