import importlib.util
from pathlib import Path

import pytest

path = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/forecast_revenue.py"
spec = importlib.util.spec_from_file_location("forecast_revenue", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_forecast():
    row = dict(daily_opportunities=10000, fill_rate="0.5", display_rate="0.8",
               ecpm="2", currency="USD")
    scenarios = dict.fromkeys(("conservative", "base", "optimistic"), row)
    result = module.forecast(scenarios)
    assert float(result["base"]["daily"]) == 8
    assert float(result["base"]["monthly_30_days"]) == 240
    with pytest.raises(ValueError):
        module.forecast({**scenarios, "base": {**row, "fill_rate": 2}})
