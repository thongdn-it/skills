import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills" / "taskrudder"
spec = importlib.util.spec_from_file_location("check_skill", ROOT / "scripts" / "check_skill.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_skill_discovery():
    assert module.check_skill(ROOT) == []


def test_mismatched_name_rejected(tmp_path):
    root = tmp_path / "other"
    root.mkdir()
    (root / "SKILL.md").write_text("---\nname: taskrudder\ndescription: Example skill\n---\n")
    assert module.check_skill(root)
