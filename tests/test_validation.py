import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

from taskrudder_core.validation import validate_bundle

SKILL = Path(__file__).resolve().parents[1] / "skills/taskrudder"
EXAMPLE = SKILL / "assets/example.json"


def test_example_and_cli():
    assert validate_bundle(json.loads(EXAMPLE.read_text())) == []
    result = subprocess.run(
        [sys.executable, str(SKILL / "scripts/taskrudder.py"), "validate", str(EXAMPLE)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert json.loads(result.stdout)["valid"]


def test_cross_field_errors():
    records = json.loads(EXAMPLE.read_text())
    broken = deepcopy(records)
    broken[0]["instance"] = "other-laptop"
    broken[1]["acceptance_criteria"] = []
    broken[1]["commitment"] = "committed"
    broken.append({**broken[2], "id": "demo:assignment-2"})
    errors = " ".join(validate_bundle(broken))
    assert "instance" in errors
    assert "acceptance" in errors
    assert "due date" in errors
    assert "primary" in errors


def test_invalid_date_and_missing_reference():
    records = json.loads(EXAMPLE.read_text())
    records[2]["started_at"] = "2026-02-30T12:00:00Z"
    records[2]["actor_id"] = "demo:missing"
    assert validate_bundle(records)
