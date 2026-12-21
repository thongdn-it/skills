"""Check the standalone CLI when its optional Python environment is absent."""

import json
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/taskrudder"


def run_without_site(*args):
    return subprocess.run(
        [sys.executable, "-S", "-B", str(SKILL / "scripts/taskrudder.py"), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_missing_schema_dependency_is_not_a_validation_pass():
    result = run_without_site("validate", str(SKILL / "assets/example.json"))
    assert result.returncode == 2
    body = json.loads(result.stdout)
    assert body["validation"] == "NOT_RUN"
    assert "jsonschema" in body["errors"][0]
    assert "Traceback" not in result.stderr


def test_help_and_report_do_not_require_schema_dependency():
    assert run_without_site("--help").returncode == 0
    result = run_without_site(
        "report", str(SKILL / "assets/report-example.json"), "--format", "markdown"
    )
    assert result.returncode == 0
    assert "# Report" in result.stdout
