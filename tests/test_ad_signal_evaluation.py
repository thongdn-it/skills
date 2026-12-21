"""The evaluator reports misses and extras, not just passing examples."""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "resources/prototypes/ads-audit/evaluate_signals.py"
SPEC = importlib.util.spec_from_file_location("evaluate_signals", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_counts_false_positive_and_false_negative_separately():
    expected = {("sdk_import", "fixture/a", 1), ("consent_hint", "fixture/a", 2)}
    actual = {("sdk_import", "fixture/a", 1), ("placement_hint", "fixture/b", 3)}
    assert MODULE.score(expected, actual) == {
        "consent_hint": {"tp": 0, "fp": 0, "fn": 1},
        "placement_hint": {"tp": 0, "fp": 1, "fn": 0},
        "sdk_import": {"tp": 1, "fp": 0, "fn": 0},
    }


def test_cli_reports_real_fixture_counts_without_source_contents():
    result = subprocess.run(
        [sys.executable, str(SCRIPT)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
    output = json.loads(result.stdout)
    assert output["cases"] == 6
    assert output["runtime"] == "UNKNOWN"
    assert output["groups"]["sdk_import"]["tp"] == 1
    assert "TEST_UNIT_PLACEHOLDER" not in result.stdout + result.stderr


def test_invalid_fixture_directory_fails(tmp_path):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path)], capture_output=True, check=False
    )
    assert result.returncode == 2
