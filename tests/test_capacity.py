from taskrudder_core.capacity import capacity_report


def test_unknown_capacity_and_overlap():
    items = [
        {
            "actor": "a",
            "item": "1",
            "start": "2026-01-01T00:00:00Z",
            "end": "2026-01-03T00:00:00Z",
            "hours": None,
        },
        {
            "actor": "a",
            "item": "2",
            "start": "2026-01-02T00:00:00Z",
            "end": "2026-01-04T00:00:00Z",
            "hours": 2,
        },
    ]
    row = capacity_report(items, {})["a"]
    assert row["overlaps"] == [["1", "2"]]
    assert row["planned"] is None and row["over_capacity"] is None
