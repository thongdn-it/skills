from taskrudder_core.handoffs import first_credit, handoff


def test_handoff_keeps_history_and_reopen_does_not_double_credit():
    history = handoff([], "a", "b", "coverage", "2026-01-01T00:00:00Z", "e")
    assert history[0]["previous"] == "a"
    events = [
        {
            "type": "accepted",
            "verification": "verified",
            "at": "2026-01-01T01:00:00Z",
            "primary": "a",
            "primary_verified": True,
            "evidence": "acceptance",
        },
        {
            "type": "accepted",
            "verification": "verified",
            "at": "2026-01-01T02:00:00Z",
            "primary": "b",
            "primary_verified": True,
            "evidence": "reopen",
        },
    ]
    assert first_credit(events) == "a"
    events[0]["primary_verified"] = False
    assert first_credit(events) is None


def test_first_credit_compares_instants():
    events = [
        {
            "type": "accepted",
            "verification": "verified",
            "at": "2026-01-01T08:00:00+07:00",
            "primary": "a",
            "primary_verified": True,
            "evidence": "acceptance",
        },
        {
            "type": "accepted",
            "verification": "verified",
            "at": "2026-01-01T02:00:00Z",
            "primary": "b",
            "primary_verified": True,
            "evidence": "acceptance",
        },
    ]
    assert first_credit(events) == "a"
