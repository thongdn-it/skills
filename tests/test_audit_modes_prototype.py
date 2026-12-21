"""Modes never promote partial prototype checks to a completed audit."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "resources/prototypes/ads-audit/run_mode.py"
PROJECT = ROOT / "tests/fixtures/ads-audit/web-react"
METRICS = ROOT / "tests/fixtures/revenue/synthetic-day.json"


def invoke(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True, check=False
    )


@pytest.mark.parametrize(
    "mode", ["quick-audit", "full-audit", "pre-release", "ux-review", "placement-plan", "re-audit"]
)
def test_project_modes_return_static_evidence_and_explicit_gaps(mode):
    before = {p.name: p.read_bytes() for p in PROJECT.iterdir() if p.is_file()}
    result = invoke(mode, "--project", PROJECT)
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert data["mode"] == mode
    assert data["assessment"] == "INCOMPLETE" and data["compliance"] == "UNKNOWN"
    assert (
        data["not_run"] and data["external_writes"] is False and data["release_approved"] is False
    )
    assert {item["step"] for item in data["checks"]} == {"static_platform_hints", "static_ad_hints"}
    assert before == {p.name: p.read_bytes() for p in PROJECT.iterdir() if p.is_file()}


def test_revenue_requires_input_to_compute_and_never_forecasts():
    empty = json.loads(invoke("revenue-review").stdout)
    assert not empty["checks"] and "no input" in empty["not_run"][0]
    filled = json.loads(invoke("revenue-review", "--metrics", METRICS).stdout)
    assert filled["checks"][0]["result"]["forecast"] == "NOT_CALCULATED"
    assert filled["assessment"] == "INCOMPLETE"


def test_policy_mode_checks_structure_without_claiming_current_sources():
    data = json.loads(invoke("policy-update").stdout)
    assert data["checks"][0]["step"] == "draft_policy_structure_only"
    assert "fetch current sources" in data["not_run"]
    assert data["compliance"] == "UNKNOWN"


def test_invalid_or_misplaced_inputs_fail_without_echoing_contents(tmp_path):
    assert invoke("quick-audit").returncode == 2
    assert invoke("quick-audit", "--project", PROJECT, "--metrics", METRICS).returncode == 2
    bad = tmp_path / "bad.json"
    bad.write_text('{"secret":"PRIVATE_DO_NOT_ECHO"}')
    result = invoke("revenue-review", "--metrics", bad)
    assert result.returncode == 2
    assert "PRIVATE_DO_NOT_ECHO" not in result.stdout + result.stderr
