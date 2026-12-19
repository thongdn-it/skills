import pytest
from taskrudder_core.attribution import attribute


def test_primary_and_hybrid_attribution():
    actors = {
        "h": {"id": "h", "actor_type": "human"},
        "a": {"id": "a", "actor_type": "ai", "instance_verified": True},
    }
    assignments = [{"role": "primary", "actor_id": "a", "verification": "verified"}]
    contributions = [
        {"actor_id": actor, "verification": "verified", "evidence": "run:" + actor}
        for actor in ("h", "a")
    ]
    result = attribute({"assignee_id": "h"}, assignments, actors, contributions)
    assert result["primary_credit"] == "a"
    assert result["accountable"] == "h"
    assert result["execution_mode"] == "hybrid"
    with pytest.raises(ValueError):
        attribute({}, assignments * 2, actors, [])
    assert attribute({}, assignments, actors, [])["primary_credit"] is None
    assert attribute({}, assignments, actors, [{"actor_id": "a"}])["execution_mode"] == "unknown"
