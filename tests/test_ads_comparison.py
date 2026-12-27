import importlib.util
from pathlib import Path

import pytest

path = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/compare_audits.py"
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
