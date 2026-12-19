from datetime import date

from taskrudder_core.calendar import aggregate_events, aggregate_ratio, window


def test_fiscal_quarter_and_weighted_ratios():
    start, end = window(date(2026, 1, 10), "quarter", "UTC", 4)
    assert start.date() == date(2026, 1, 1)
    assert end.date() == date(2026, 4, 1)
    assert aggregate_ratio([(1, 2), (1, 8)]) == 0.2
    assert len(aggregate_events([[{"id": "a"}], [{"id": "a"}]])) == 1
