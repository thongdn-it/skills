import importlib.util
import sys
from pathlib import Path

import pytest

path = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/forecast_revenue.py"
sys.path.insert(0, str(path.parent))
spec = importlib.util.spec_from_file_location("forecast_revenue", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_forecast():
    row = dict(daily_opportunities=10000, fill_rate="0.5", display_rate="0.8",
               ecpm="2", currency="USD", source="synthetic", confidence="low")
    scenarios = dict.fromkeys(("conservative", "base", "optimistic"), row)
    result = module.forecast(scenarios)
    assert float(result["base"]["daily"]) == 8
    assert float(result["base"]["monthly_30_days"]) == 240
    with pytest.raises(ValueError):
        module.forecast({**scenarios, "base": {**row, "fill_rate": 2}})


def test_impressions_not_filled_twice():
    row = dict(daily_opportunities=10000, fill_rate=1, display_rate=1,
               ecpm=2, currency="USD", source="synthetic", confidence="low")
    scenarios = dict.fromkeys(("conservative", "base", "optimistic"), row)
    assert float(module.forecast(scenarios)["base"]["daily"]) == 20
    with pytest.raises(ValueError):
        module.forecast({**scenarios, "base": {**row, "ecpm": True}})
