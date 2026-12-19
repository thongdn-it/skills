from datetime import UTC, datetime

import pytest
from taskrudder_core.scrum import change_scope, change_sprint_state, plan_sprint, review_sprint


def test_sprint_baseline_and_approval():
    sprint = plan_sprint("Goal", ["a", "b"], "Sprint goal", ["a"], "DoD")
    with pytest.raises(ValueError):
        change_sprint_state(sprint, "active", "demo:sprint", datetime.now(UTC), None)
    active = {**sprint, "state": "active"}
    changed = change_scope(active, "b", True, "new priority")
    assert changed["baseline"] == ["a"]
    assert review_sprint(changed, {"a"}, ["Improve"])["carryover"] == ["b"]
