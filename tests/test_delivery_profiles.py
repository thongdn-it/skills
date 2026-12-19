from datetime import UTC, datetime

import pytest
from taskrudder_core.delivery_profiles import sla_escalation, validate_profile


def test_distinct_profile_requirements():
    with pytest.raises(ValueError, match="missing"):
        validate_profile("scrum", {"sprint_goal": "goal"})
    gates = [{"name": "release", "owner": "lead", "evidence": "review"}]
    profile = validate_profile(
        "waterfall", {"phases": ["build"], "stage_gates": gates, "planning_unit": "phase"}
    )
    assert profile["profile"] == "waterfall"
    assert not profile["automatic_transition"]
    with pytest.raises(ValueError, match="missing"):
        validate_profile(
            "hybrid", {"phases": ["build"], "stage_gates": gates, "planning_unit": "phase"}
        )


def test_sla_only_recommends():
    result = sla_escalation(
        "2026-01-01T00:00:00Z", datetime(2026, 1, 2, tzinfo=UTC), 8, "lead", "Review"
    )
    assert result["breached"] and not result["automatic_escalation"]
