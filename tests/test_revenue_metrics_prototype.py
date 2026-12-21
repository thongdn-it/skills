"""Check formulas, dimensions, missing data and currency isolation."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "resources/prototypes/ads-audit/revenue_metrics.py"
SPEC = importlib.util.spec_from_file_location("revenue_metrics", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def sample():
    return {
        "period_type": "day",
        "ad_revenue": {"amount": "180", "currency": "USD"},
        "requests": 60000,
        "matched_requests": 50000,
        "impressions": 45000,
        "pageviews": 90000,
        "active_users": 3000,
        "measurable_impressions": 20000,
        "viewable_impressions": 10000,
        "affiliate_revenue": {"amount": "12.50", "currency": "EUR"},
        "affiliate_clicks": 50,
        "affiliate_conversions": 5,
        "cohort_revenue": {"amount": "120", "currency": "USD"},
        "cohort_users": 40,
        "cohort_observed_days": 30,
    }


def test_observed_metrics_have_expected_denominators_and_separate_currencies():
    output = MODULE.calculate(sample())
    metrics = output["metrics"]
    expected = {
        "ecpm": "4.000000",
        "match_rate_percent": "83.333333",
        "show_rate_percent": "90.000000",
        "page_rpm": "2.000000",
        "ad_arpdau": "0.060000",
        "viewability_percent": "50.000000",
        "affiliate_epc": "0.250000",
        "affiliate_conversion_percent": "10.000000",
        "observed_cohort_revenue_per_user": "3.000000",
    }
    assert {key: value["value"] for key, value in metrics.items()} == expected
    assert metrics["ecpm"]["currency"] == "USD"
    assert metrics["affiliate_epc"]["currency"] == "EUR"
    assert output["currency_conversion"] == output["forecast"] == "NOT_CALCULATED"
    assert output["cohort_observed_days"] == 30


def test_missing_zero_daily_scope_and_observed_window_are_explicit():
    data = sample()
    data.update(requests=0, impressions=0, active_users=0, affiliate_clicks=0, cohort_users=0)
    metrics = MODULE.calculate(data)["metrics"]
    assert metrics["match_rate_percent"]["reason"] == "zero_denominator"
    assert metrics["ecpm"]["reason"] == "zero_denominator"
    assert metrics["ad_arpdau"]["reason"] == "zero_denominator"
    assert metrics["affiliate_epc"]["reason"] == "zero_denominator"
    assert metrics["observed_cohort_revenue_per_user"]["reason"] == "zero_denominator"
    data = {"period_type": "other", "active_users": 4}
    metrics = MODULE.calculate(data)["metrics"]
    assert metrics["ad_arpdau"]["reason"] == "requires_daily_period"
    assert metrics["ecpm"]["reason"] == "missing_data"
    assert (
        metrics["observed_cohort_revenue_per_user"]["reason"] == "requires_observed_cohort_window"
    )


@pytest.mark.parametrize(
    "field,value",
    [
        ("requests", -1),
        ("requests", True),
        ("pageviews", 1.5),
        ("ad_revenue", {"amount": "NaN", "currency": "USD"}),
        ("ad_revenue", {"amount": "1", "currency": "usd"}),
        ("ad_revenue", {"amount": 1.2, "currency": "USD"}),
    ],
)
def test_invalid_inputs_rejected(field, value):
    data = sample()
    data[field] = value
    with pytest.raises(ValueError):
        MODULE.calculate(data)


def test_unusual_ratios_are_not_clamped_and_are_flagged():
    data = sample()
    data.update(requests=1, matched_requests=2, measurable_impressions=1, viewable_impressions=2)
    output = MODULE.calculate(data)
    assert output["metrics"]["match_rate_percent"]["value"] == "200.000000"
    assert len(output["warnings"]) == 2


def test_cli_reports_invalid_input_without_echoing_contents(tmp_path):
    path = tmp_path / "input.json"
    path.write_text('{"secret":"PRIVATE_VALUE_MUST_NOT_ECHO"}')
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 2
    assert "PRIVATE_VALUE_MUST_NOT_ECHO" not in result.stdout + result.stderr
