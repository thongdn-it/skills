from datetime import UTC, date, datetime

import pytest
from taskrudder_core.deadlines import change_due, observe_start, on_time


def test_local_day_boundary_and_missing_due():
    at = datetime(2026, 1, 2, 1, tzinfo=UTC)
    assert on_time(at, date(2026, 1, 1), "America/New_York")
    assert not on_time(at, date(2026, 1, 1), "UTC")
    assert observe_start(at, None)["exception"]


def test_deadline_change_keeps_original():
    with pytest.raises(ValueError):
        change_due("2026-01-01", "2026-01-02", "2026-01-03", None)
    assert (
        change_due("2026-01-01", "2026-01-02", "2026-01-03", "demo:approval")["original_due"]
        == "2026-01-01"
    )
