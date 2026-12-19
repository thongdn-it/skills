from datetime import UTC, datetime, timedelta

import pytest
from taskrudder_core.authorization import Grant, Mode, authorize

NOW = datetime(2026, 12, 17, 12, tzinfo=UTC)


def grant(**overrides):
    values = {
        "resource": "tracker:sample",
        "actions": frozenset({"update", "delete"}),
        "issued_at": NOW - timedelta(minutes=1),
        "expires_at": NOW + timedelta(minutes=1),
        "approved_by": "owner",
    }
    return Grant(**(values | overrides))


def test_read_only_and_bounded_write():
    assert authorize(Mode.READ_ONLY, "read", "tracker:sample", NOW).allowed
    assert not authorize(Mode.READ_ONLY, "update", "tracker:sample", NOW, grant()).allowed
    assert authorize(Mode.BOUNDED_WRITE, "update", "tracker:sample", NOW, grant()).allowed
    assert not authorize(Mode.BOUNDED_WRITE, "delete", "tracker:sample", NOW, grant()).allowed


@pytest.mark.parametrize(
    "bad",
    [
        {"resource": "tracker:other"},
        {"expires_at": NOW},
        {"issued_at": NOW + timedelta(seconds=1)},
        {"approved_by": ""},
        {"issued_at": NOW.replace(tzinfo=None)},
        {"actions": frozenset({"comment"})},
    ],
)
def test_invalid_grants_deny(bad):
    assert not authorize(Mode.BOUNDED_WRITE, "update", "tracker:sample", NOW, grant(**bad)).allowed


def test_high_risk_requires_explicit_grant():
    assert not authorize(Mode.HIGH_RISK, "delete", "tracker:sample", NOW, grant()).allowed
    assert authorize(Mode.HIGH_RISK, "delete", "tracker:sample", NOW, grant(high_risk=True)).allowed
    assert not authorize(Mode.HIGH_RISK, "unknown", "tracker:sample", NOW, grant()).allowed
