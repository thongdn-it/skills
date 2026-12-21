"""Verify realized LTV only uses complete, observed net cohort revenue."""

import importlib.util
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
