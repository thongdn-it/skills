import importlib.util
import sys
from pathlib import Path

import pytest

path = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/reconcile_revenue.py"
sys.path.insert(0, str(path.parent))
spec = importlib.util.spec_from_file_location("reconcile_revenue", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_reconcile_revisions_and_states():
    row = dict(network="test", platform="web", market="VN", period="2026-12-01",
               currency="USD", state="estimated", source="network_report",
               revision=1, amount="10")
    result = module.reconcile([row, {**row, "revision": 2, "amount": "12"},
                               {**row, "source": "ad_paid"},
                               {**row, "state": "paid", "amount": "8"}])
    assert result["ignored_diagnostic_rows"] == 1
    assert result["totals"] == [{"currency": "USD", "state": "estimated", "amount": "12"},
                      {"currency": "USD", "state": "paid", "amount": "8"}]
    with pytest.raises(ValueError):
        module.reconcile([row, {**row, "amount": "11"}])
    normalized = module.reconcile([row, {**row, "network": " test ", "revision": 2,
                                         "amount": "12"}])
    assert normalized["totals"] == [{"currency": "USD", "state": "estimated", "amount": "12"}]
