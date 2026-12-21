import importlib.util
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("package_skill", ROOT / "tools/package_skill.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_archive_is_self_contained_and_reproducible(tmp_path):
    first, second = tmp_path / "first.zip", tmp_path / "second.zip"
    assert module.package(first) == module.package(second)
    with ZipFile(first) as archive:
        names = set(archive.namelist())
        assert "taskrudder/SKILL.md" in names
        assert "taskrudder/LICENSE" in names
        assert "taskrudder/scripts/taskrudder_core/schemas/domain-v1.json" in names
        assert not any(".private." in name or "__pycache__" in name for name in names)


def test_ads_archive_is_independent_and_reproducible(tmp_path):
    first, second = tmp_path / "first.zip", tmp_path / "second.zip"
    assert module.package(first, "ads-audit") == module.package(second, "ads-audit")
    with ZipFile(first) as archive:
        names = set(archive.namelist())
        assert "ads-audit/SKILL.md" in names
        assert "ads-audit/scripts/report-schema.json" in names
        assert all(name.startswith("ads-audit/") for name in names)
