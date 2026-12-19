from datetime import UTC, date, datetime

import pytest
from taskrudder_core.reports import build_report, period_for


def test_sprint_scope_and_period():
    start, end = period_for(date(2026, 1, 7), "weekly", "UTC")
    now = datetime(2026, 1, 13, tzinfo=UTC)
    items = [{"id": "a", "type": "task"}, {"id": "b", "type": "task"}]
    events = [
        {
            "id": "e",
            "type": "accepted",
            "item": "a",
            "at": "2026-01-07T00:00:00Z",
            "verification": "verified",
            "evidence": "proof",
        }
    ]
    report = build_report(
        items, events, start, end, now, "UTC", "demo", ["source"], True, ["a"], ["a", "b"]
    )
    assert report["totals"]["accepted_planned"] == 1
    assert report["totals"]["added"] == 1
    assert report["totals"]["removed"] == 0
    assert report["carryover"] == ["b"]


def test_active_report_excludes_future_events():
    start, end = period_for(date(2026, 1, 7), "daily", "UTC")
    now = datetime(2026, 1, 7, 12, tzinfo=UTC)
    items = [{"id": i, "type": "task"} for i in ("a", "b")]
    events = [
        {
            "id": i,
            "type": "accepted",
            "item": i,
            "at": at,
            "verification": "verified",
            "evidence": "e",
        }
        for i, at in (("a", "2026-01-07T12:00:00Z"), ("b", "2026-01-07T13:00:00Z"))
    ]
    report = build_report(
        items,
        events,
        start,
        end,
        now,
        "UTC",
        "demo",
        ["source"],
        True,
        goal="Ship",
        actions=[{"owner": "lead", "next": "Review"}],
    )
    assert not report["period_complete"]
    assert report["accepted"] == ["a"]
    assert report["goal"] == "Ship"
    assert report["actions"][0]["owner"] == "lead"


def test_report_excludes_out_of_scope_acceptance_and_tracks_revision():
    start, end = period_for(date(2026, 1, 7), "daily", "UTC")
    items = [{"id": i, "type": "task"} for i in ("in", "out")]
    events = [
        {
            "id": i,
            "type": "accepted",
            "item": i,
            "at": "2026-01-07T01:00:00Z",
            "verification": "verified",
            "evidence": "proof",
        }
        for i in ("in", "out")
    ]
    report = build_report(
        items,
        events,
        start,
        end,
        end,
        "UTC",
        "sprint",
        ["source"],
        True,
        ["in"],
        ["in"],
        revision=2,
    )
    assert report["accepted"] == ["in"] and report["revision"] == 2
    with pytest.raises(ValueError, match="revision"):
        build_report(items, events, start, end, end, "UTC", "sprint", ["source"], True, revision=0)
