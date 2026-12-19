from datetime import UTC, datetime

from taskrudder_core.quality_metrics import quality_metrics, ratio


def test_quality_denominators_and_maturity():
    start, end, now = (datetime(2026, 1, n, tzinfo=UTC) for n in (1, 3, 20))
    row = {
        "item": {"id": "a", "original_due": "2026-01-01", "current_due": "2026-01-02"},
        "event": {"at": "2026-01-02T00:00:00Z"},
    }
    events = [
        {
            "id": "r",
            "type": "reopened",
            "item": "a",
            "at": "2026-01-03T00:00:00Z",
            "verification": "verified",
            "evidence": "e",
        }
    ]
    result = quality_metrics([row], events, start, end, now, "UTC")
    assert result["reopen"]["value"] == 1
    assert result["original_on_time"]["value"] == 0
    assert result["current_on_time"]["value"] == 1
    assert ratio(0, 0)["value"] is None


def test_overdue_open_is_separate_and_unknown_is_not_zero():
    start, end, now = (datetime(2026, 1, n, tzinfo=UTC) for n in (1, 3, 20))
    items = [
        {"status": "in_progress", "current_due": "2026-01-19"},
        {"status": "ready", "current_due": "2026-01-20"},
        {"status": "ready"},
        {"status": "cancelled", "current_due": "2026-01-01"},
    ]
    result = quality_metrics([], [], start, end, now, "UTC", open_items=items)
    assert result["overdue_open"] == {"numerator": 1, "denominator": 2, "value": 0.5}
    assert result["open_due_unknown"] == 1
