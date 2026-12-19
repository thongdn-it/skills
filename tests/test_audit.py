from copy import deepcopy

import pytest
from taskrudder_core.audit import event_history


def event(event_id="test:e1", **overrides):
    return {
        "schema_version": "1.0",
        "kind": "event",
        "id": event_id,
        "entity_id": "test:item1",
        "type": "updated",
        "occurred_at": "2026-12-17T10:00:00Z",
        "recorded_at": "2026-12-17T10:01:00Z",
        "source": "synthetic",
        "actor_id": None,
        "payload": {"changes": [{"field": "status", "before": None, "after": "ready"}]},
        "verification": "reported",
        "correction_of": None,
    } | overrides


def test_deduplication_and_correction_preserve_original():
    first = event()
    correction = event("test:e2", correction_of="test:e1", verification="verified")
    result = event_history([first, deepcopy(first), correction])
    assert result == [first, correction]
    result[0]["payload"]["changes"].clear()
    assert first["payload"]["changes"]


@pytest.mark.parametrize(
    "changes",
    [
        {"source": None},
        {"verification": None},
        {"occurred_at": "2026-12-17T10:00:00"},
        {"payload": {"changes": [{"field": "status"}]}},
        {"correction_of": "test:missing"},
    ],
)
def test_invalid_events(changes):
    with pytest.raises(ValueError):
        event_history([event(**changes)])


def test_conflicts_and_cross_entity_corrections():
    with pytest.raises(ValueError, match="conflicting"):
        event_history([event(), event(source="other")])
    with pytest.raises(ValueError, match="same entity"):
        event_history([event(), event("test:e2", entity_id="test:other", correction_of="test:e1")])
