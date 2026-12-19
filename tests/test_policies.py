from copy import deepcopy

import pytest
from taskrudder_core.policies import migrate_policy, resolve_policy


def test_department_profiles_inherit_and_cannot_grant_rights():
    policy = {
        "version": 1,
        "defaults": {"version": 1, "timezone": "UTC", "fields": {"title": "summary"}},
        "departments": {
            "operations": {"methodology": "kanban"},
            "software": {"methodology": "scrum", "fields": {"status": "status"}},
        },
    }
    assert resolve_policy(policy, "operations").methodology == "kanban"
    software = resolve_policy(policy, "software")
    assert software.fields == {"title": "summary", "status": "status"}
    policy["departments"]["operations"]["allow_writes"] = True
    with pytest.raises(ValueError, match="security"):
        resolve_policy(policy, "operations")


def test_migration_preserves_evidence_and_is_idempotent():
    old = {
        "version": 0,
        "workspace": {"version": 1, "timezone": "UTC"},
        "department_overrides": {"operations": {"methodology": "kanban"}},
        "evidence": [{"id": "review", "source": "synthetic"}],
    }
    snapshot = deepcopy(old)
    current = migrate_policy(old)
    assert old == snapshot
    assert current["evidence"] == old["evidence"]
    assert current["history"][0]["source"] == old
    assert migrate_policy(current) == current
    assert resolve_policy(current, "operations").methodology == "kanban"
