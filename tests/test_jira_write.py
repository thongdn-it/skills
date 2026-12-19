import pytest
from taskrudder_core.contracts import ConflictError
from taskrudder_core.jira import JiraReader
from taskrudder_core.jira_write import JiraWriter, normalize_write_error
from taskrudder_core.tracker import Capabilities, Host


def test_field_allowlist_and_conflict():
    calls = []
    host = Host(
        Capabilities(frozenset({"jira.create_unique"}), frozenset({"summary", "status"})),
        lambda op, args: calls.append((op, args)),
    )
    writer = JiraWriter(JiraReader(host, {"title": "summary", "status": "status"}, {}))
    writer.create("demo:1", {"title": "Example"})
    assert calls[0][1]["fields"] == {"summary": "Example"}
    with pytest.raises(PermissionError):
        writer.create("demo:1", {"status": "done"})
    with pytest.raises(ConflictError):
        normalize_write_error({"conflict": True})
