from datetime import UTC, datetime

import pytest
from taskrudder_core.cohorts import accepted_cohort


def test_first_acceptance_once_and_exclusions():
    items = [
        {"id": "a", "type": "task"},
        {"id": "b", "type": "task", "labels": ["legacy-import"]},
        {"id": "c", "type": "subtask"},
    ]
    events = [
        {
            "id": str(i),
            "item": item,
            "type": "accepted",
            "verification": "verified",
            "evidence": "e",
            "at": f"2026-01-0{day}T00:00:00Z",
        }
        for i, (item, day) in enumerate([("a", 1), ("a", 2), ("b", 1), ("c", 1)])
    ]
    result = accepted_cohort(
        items,
        events + [events[0]],
        datetime(2026, 1, 1, tzinfo=UTC),
        datetime(2026, 1, 3, tzinfo=UTC),
    )
    assert len(result) == 1
    assert result[0]["primary"] is None


def test_parent_child_not_double_counted_and_cycles_rejected():
    start, end = datetime(2026, 1, 1, tzinfo=UTC), datetime(2026, 1, 3, tzinfo=UTC)
    items = [{"id": "a", "type": "story"}, {"id": "b", "type": "task", "parent_id": "a"}]
    events = [
        {
            "id": i,
            "item": i,
            "type": "accepted",
            "verification": "verified",
            "evidence": "e",
            "at": "2026-01-02T00:00:00Z",
        }
        for i in ("a", "b")
    ]
    assert [r["item"]["id"] for r in accepted_cohort(items, events, start, end)] == ["a"]
    assert [
        r["item"]["id"] for r in accepted_cohort(items, events, start, end, counting_types={"task"})
    ] == ["b"]
    items[0]["parent_id"] = "b"
    with pytest.raises(ValueError, match="cycle"):
        accepted_cohort(items, events, start, end)
