import importlib.util
import sys
from pathlib import Path

import pytest

path = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/compare_audits.py"
sys.path.insert(0, str(path.parent))
spec = importlib.util.spec_from_file_location("compare_audits", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_guardrail():
    before = dict(scope="exam", currency="USD", period_days=7, metrics={"completion": 0.85})
    after = {**before, "metrics": {"completion": 0.72}}
    rules = {"completion": {"direction": "decrease", "max_change": 0.05}}
    assert module.compare(before, after, rules)["alerts"][0]["status"] == "breach"
    with pytest.raises(ValueError):
        module.compare(before, {**after, "scope": "other"}, rules)


def test_missing_and_invalid_metrics():
    before = dict(scope="exam", currency="USD", period_days=7, metrics={"completion": 1})
    rules = {"completion": {"direction": "decrease", "max_change": 0.05}}
    assert module.compare(before, {**before, "metrics": {}}, rules)["incomplete"]
    with pytest.raises(ValueError):
        module.compare(before, {**before, "metrics": {"completion": True}}, rules)


@pytest.mark.parametrize(("field", "value"), [
    ("scope", ""), ("scope", None), ("currency", ""), ("currency", "usd"),
    ("period_days", -5), ("period_days", 0), ("period_days", True), ("period_days", 1.0),
])
def test_invalid_comparison_metadata(field, value):
    audit = dict(scope="exam", currency="USD", period_days=1, metrics={})
    with pytest.raises(ValueError):
        module.compare({**audit, field: value}, audit, {})
    with pytest.raises(ValueError):
        module.compare(audit, {**audit, field: value}, {})
