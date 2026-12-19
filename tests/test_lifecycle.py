from datetime import UTC, datetime

import pytest
from taskrudder_core.lifecycle import map_status, transition

NOW = datetime(2026, 1, 1, tzinfo=UTC)


def test_acceptance_and_reopen_preserve_history():
    item = {"status": "review", "history": [], "cycle": 1}
    with pytest.raises(ValueError):
        transition(item, "accepted_done", NOW)
    accepted = transition(item, "accepted_done", NOW, "demo:e1", "demo:reviewer")
    reopened = transition(accepted, "in_progress", NOW)
    assert reopened["cycle"] == 2
    assert reopened["history"][0]["evidence"] == "demo:e1"
    assert item["history"] == []


def test_mapping_does_not_start_assigned_work():
    assert map_status("Doing", {"Doing": "in_progress"}) == "in_progress"
    with pytest.raises(ValueError):
        transition({"status": "backlog"}, "in_progress", NOW)
