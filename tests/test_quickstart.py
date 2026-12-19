import json
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/taskrudder"


def test_report_example_cli():
    result = subprocess.run(
        [
            sys.executable,
            str(SKILL / "scripts/taskrudder.py"),
            "report",
            str(SKILL / "assets/report-example.json"),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert json.loads(result.stdout)["totals"]["accepted"] == 1
