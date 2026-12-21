"""Verify realized LTV only uses complete, observed net cohort revenue."""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/revenue_metrics.py"
SPEC = importlib.util.spec_from_file_location("ads_revenue_metrics", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_realized_ltv_requires_complete_observed_lifetime():
    data = {
        "cohort_users": 20,
        "cohort_observed_days": 365,
        "cohort_net_revenue": {"amount": "100", "currency": "USD"},
    }
    assert MODULE.calculate(data)["metrics"]["realized_ltv"]["value"] is None
    data["cohort_lifetime_complete"] = True
    result = MODULE.calculate(data)
    assert result["metrics"]["realized_ltv"] == {
        "value": "5.000000", "reason": None, "currency": "USD"
    }
    assert result["forecast"] == "NOT_CALCULATED"
    data["cohort_users"] = 0
    assert MODULE.calculate(data)["metrics"]["realized_ltv"]["reason"] == "zero_denominator"
    data["cohort_observed_days"] = 0
    assert MODULE.calculate(data)["metrics"]["realized_ltv"]["value"] is None


def test_realized_ltv_can_be_negative_after_refunds():
    data = {
        "cohort_users": 10,
        "cohort_observed_days": 30,
        "cohort_lifetime_complete": True,
        "cohort_net_revenue": {"amount": "-25", "currency": "USD"},
    }
    assert MODULE.calculate(data)["metrics"]["realized_ltv"]["value"] == "-2.500000"


@pytest.mark.parametrize("value", [1, "true", [], {}])
def test_lifetime_complete_must_be_boolean(value):
    with pytest.raises(ValueError):
        MODULE.calculate({"cohort_lifetime_complete": value})


def test_installed_revenue_review_uses_scoped_metrics():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [
            sys.executable,
            str(root / "skills/ads-audit/scripts/audit.py"),
            "revenue-review",
            "--metrics",
            str(root / "tests/fixtures/revenue/synthetic-day.json"),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    report = json.loads(result.stdout)
    metrics = report["metrics"]["metrics"]
    assert report["compliance"] == "UNKNOWN"
    assert report["external_writes"] is False
    expected = {
        "ecpm": ("4.000000", "USD"),
        "match_rate_percent": ("83.333333", None),
        "show_rate_percent": ("90.000000", None),
        "page_rpm": ("2.000000", "USD"),
        "ad_arpdau": ("0.060000", "USD"),
        "viewability_percent": ("50.000000", None),
        "affiliate_epc": ("0.250000", "EUR"),
        "affiliate_conversion_percent": ("10.000000", None),
        "observed_cohort_revenue_per_user": ("3.000000", "USD"),
    }
    for name, (value, currency) in expected.items():
        assert metrics[name] == {"value": value, "reason": None, "currency": currency}
    assert metrics["realized_ltv"]["reason"] == "requires_complete_observed_lifetime"
    assert report["metrics"]["forecast"] == "NOT_CALCULATED"


def test_installed_revenue_rounding_and_missing_denominators():
    metrics = MODULE.calculate(
        {
            "period_type": "day",
            "ad_revenue": {"amount": "0.0000005", "currency": "USD"},
            "active_users": 1,
            "requests": 0,
            "matched_requests": 0,
        }
    )["metrics"]
    assert metrics["ad_arpdau"]["value"] == "0.000001"
    assert metrics["match_rate_percent"]["reason"] == "zero_denominator"
    assert metrics["ecpm"]["reason"] == "missing_data"


@pytest.mark.parametrize(
    "content",
    [
        '{"requests": 100, "requests": 200}',
        '{"ad_revenue": {"amount": "10", "currency": "USD", "currency": "EUR"}}',
    ],
)
def test_revenue_cli_rejects_duplicate_keys(tmp_path, content):
    source = tmp_path / "metrics.json"
    source.write_text(content, encoding="utf-8")
    for args in (
        [str(SCRIPT), str(source)],
        [str(SCRIPT.with_name("audit.py")), "revenue-review", "--metrics", str(source)],
    ):
        result = subprocess.run([sys.executable, *args], capture_output=True, text=True)
        assert result.returncode == 2
        assert result.stdout == ""


def test_reaudit_rejects_duplicate_report_keys(tmp_path):
    project = tmp_path / "project"
    project.mkdir()
    previous = tmp_path / "previous.json"
    previous.write_text(
        '{"schema_version": 1, "hints": [], "hints": [{"id": "HINT-ABC"}]}',
        encoding="utf-8",
    )
    result = subprocess.run(
        [
            sys.executable, str(SCRIPT.with_name("audit.py")), "re-audit",
            "--project", str(project), "--previous", str(previous),
        ],
        capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert result.stdout == ""
