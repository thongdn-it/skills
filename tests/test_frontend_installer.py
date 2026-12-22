from pathlib import Path

import pytest

from tools.install_frontend_skills import install, load_catalog, plan


def test_catalog_profiles_and_pins():
    catalog = load_catalog()
    core = plan(catalog, ["core"], ["codex"])
    all_skills = plan(catalog, ["all"], ["codex", "antigravity"])
    assert sum(len(names) for _, names in core) == 4
    assert sum(len(names) for _, names in all_skills) == 10
    assert len(all_skills) == 3
    for command, names in all_skills:
        assert command[:4] == ["npx", "--yes", "skills@1.11.0", "add"]
        assert "/tree/" in command[4]
        assert all(name in command for name in names)


def test_profiles_combine_without_duplicates():
    commands = plan(load_catalog(), ["core", "cloudflare", "core"], ["codex"])
    names = [name for _, group in commands for name in group]
    assert len(names) == len(set(names)) == 7


def test_existing_skill_is_preserved(tmp_path: Path, monkeypatch):
    target = tmp_path / ".agents/skills/example"
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text("existing", encoding="utf-8")
    monkeypatch.setattr("subprocess.run", lambda *a, **kw: pytest.fail("unexpected download"))
    with pytest.raises(ValueError, match="already exists"):
        install([(["npx"], ["example"])], tmp_path)
    assert (target / "SKILL.md").read_text(encoding="utf-8") == "existing"


def test_failed_download_leaves_project_untouched(tmp_path: Path, monkeypatch):
    def fail(*args, **kwargs):
        raise OSError("download failed")

    monkeypatch.setattr("subprocess.run", fail)
    with pytest.raises(OSError, match="download failed"):
        install([(["npx"], ["example"])], tmp_path)
    assert not (tmp_path / ".agents").exists()


def test_symlink_destination_is_rejected(tmp_path: Path):
    other = tmp_path / "other"
    other.mkdir()
    (tmp_path / ".agents").symlink_to(other, target_is_directory=True)
    with pytest.raises(ValueError, match="symlink"):
        install([(["npx"], ["example"])], tmp_path)


def test_staged_skills_are_copied(tmp_path: Path, monkeypatch):
    def download(command, *, cwd, check):
        assert check
        skill = cwd / ".agents/skills/example"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("upstream", encoding="utf-8")

    monkeypatch.setattr("subprocess.run", download)
    install([(["npx"], ["example"])], tmp_path)
    assert (tmp_path / ".agents/skills/example/SKILL.md").read_text(encoding="utf-8") == "upstream"


def test_staged_skill_symlink_is_rejected(tmp_path: Path, monkeypatch):
    def download(command, *, cwd, check):
        base = cwd / ".agents/skills"
        base.mkdir(parents=True)
        other = cwd / "outside"
        other.mkdir()
        (other / "SKILL.md").write_text("outside", encoding="utf-8")
        (base / "example").symlink_to(other, target_is_directory=True)

    monkeypatch.setattr("subprocess.run", download)
    with pytest.raises(ValueError, match="unsafe staged skill"):
        install([(["npx"], ["example"])], tmp_path)
    assert not (tmp_path / ".agents").exists()


def test_missing_staged_skill_is_rejected(tmp_path: Path, monkeypatch):
    monkeypatch.setattr("subprocess.run", lambda *args, **kwargs: None)
    with pytest.raises(ValueError, match="Missing or unsafe staged skill"):
        install([(["npx"], ["example"])], tmp_path)
    assert not (tmp_path / ".agents").exists()
