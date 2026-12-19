from datetime import UTC, datetime

from taskrudder_core.kanban import flow_metrics, flow_snapshot, operations_task


def test_flow_without_sprint():
    now = datetime(2026, 1, 2, tzinfo=UTC)
    result = flow_snapshot(
        [
            {
                "id": "a",
                "state": "active",
                "started_at": "2026-01-01T00:00:00Z",
                "blocked_at": "2026-01-01T12:00:00Z",
            },
            {"id": "b", "state": "active"},
        ],
        now,
        1,
        12,
    )
    assert result["overflow"]
    assert result["items"][0]["blocked_hours"] == 12
    assert result["items"][1]["age_hours"] is None
    assert operations_task("Check", "SOP", ["receipt"])["approval"] is None


def test_throughput_and_cycle_use_verified_events():
    start, end = datetime(2026, 1, 1, tzinfo=UTC), datetime(2026, 1, 3, tzinfo=UTC)
    events = [
        {
            "id": "s",
            "type": "started",
            "item": "a",
            "at": "2026-01-01T00:00:00Z",
            "verification": "verified",
            "evidence": "s",
        },
        {
            "id": "a",
            "type": "accepted",
            "item": "a",
            "at": "2026-01-02T00:00:00Z",
            "verification": "verified",
            "evidence": "a",
        },
    ]
    result = flow_metrics([{"id": "a", "type": "task"}], events, start, end)
    assert result["throughput_per_day"] == 0.5
    assert result["cycle_hours"] == 24
