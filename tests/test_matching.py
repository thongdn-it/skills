import pytest
from taskrudder_core.matching import match_demand

START, END = "2026-01-01T09:00:00Z", "2026-01-01T17:00:00Z"


def test_matches_only_declared_evidence():
    demand = {"start": START, "end": END, "capabilities": ["review"]}
    actors = [
        {
            "id": "a",
            "capabilities": [{"name": "review", "evidence": "declaration"}],
            "availability": [{"start": START, "end": END}],
            "calendar_evidence": "calendar",
        },
        {"id": "b", "capabilities": [{"name": "review", "evidence": "declaration"}]},
        {
            "id": "c",
            "capabilities": [{"name": "build", "evidence": "declaration"}],
            "availability": [],
            "calendar_evidence": "calendar",
        },
    ]
    result = match_demand(demand, actors)
    assert [x["actor"] for x in result["candidates"]] == ["a"]
    assert result["unknown"] == ["b"]
    assert result["unavailable"] == ["c"]
    assert result["staffing_decision"] == "human_required"
    with pytest.raises(ValueError, match="duplicate"):
        match_demand(demand, actors + actors[:1])
