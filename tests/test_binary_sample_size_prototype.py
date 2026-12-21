"""Check the approximate formula and prevent unsupported inference."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = (
    Path(__file__).resolve().parents[1] / "resources/prototypes/ads-audit/binary_sample_size.py"
)
SPEC = importlib.util.spec_from_file_location("binary_sample_size", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def assumptions():
    return {
        "baseline_rate": 0.8,
        "variant_rate": 0.82,
        "alpha": 0.05,
        "power": 0.8,
        "loss_fraction": 0.1,
    }


def test_equal_arm_calculation_and_loss_allowance():
    result = MODULE.calculate(assumptions())
    assert result["analyzable_per_arm"] == 6039
    assert result["enroll_per_arm_after_loss_allowance"] == 6710
    assert result["total_enroll"] == 13420
    assert result["experiment_launched"] is False
    assert result["approval"] == "NOT_GRANTED"
    assert result["guaranteed_power"] is False


def test_published_example_approximately_matches():
    # NSW Health illustration uses rounded z values and reports ~137 per arm.
    data = {
        "baseline_rate": 0.02,
        "variant_rate": 0.1,
        "alpha": 0.05,
        "power": 0.8,
        "loss_fraction": 0,
    }
    output = MODULE.calculate(data)
    assert 136 <= output["analyzable_per_arm"] <= 139
    assert output["warnings"]


def test_symmetry_and_design_sensitivity():
    data = assumptions()
    first = MODULE.calculate(data)["analyzable_per_arm"]
    data["baseline_rate"], data["variant_rate"] = data["variant_rate"], data["baseline_rate"]
    assert MODULE.calculate(data)["analyzable_per_arm"] == first
    data = assumptions()
    data["variant_rate"] = 0.85
    assert MODULE.calculate(data)["analyzable_per_arm"] < first
    data = assumptions()
    data["alpha"] = 0.01
    assert MODULE.calculate(data)["analyzable_per_arm"] > first


@pytest.mark.parametrize(
    "field,value",
    [
        ("baseline_rate", 0),
        ("variant_rate", 1),
        ("alpha", 0),
        ("power", 1),
        ("loss_fraction", 0.9),
        ("baseline_rate", True),
        ("alpha", float("nan")),
    ],
)
def test_invalid_values_fail(field, value):
    data = assumptions()
    data[field] = value
    with pytest.raises(ValueError):
        MODULE.calculate(data)


def test_identical_rates_and_missing_fields_fail():
    data = assumptions()
    data["variant_rate"] = data["baseline_rate"]
    with pytest.raises(ValueError):
        MODULE.calculate(data)
    del data["power"]
    with pytest.raises(ValueError):
        MODULE.calculate(data)


def test_cli_rejects_duplicate_keys_and_does_not_echo_input(tmp_path):
    path = tmp_path / "input.json"
    path.write_text('{"private":"SECRET_NEVER_ECHO","private":"duplicate"}')
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 2
    assert "SECRET_NEVER_ECHO" not in result.stdout + result.stderr
