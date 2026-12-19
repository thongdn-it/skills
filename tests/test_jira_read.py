from taskrudder_core.jira import JiraReader
from taskrudder_core.tracker import Capabilities, Host


def test_mapping_and_pagination():
    def invoke(op, args):
        if op == "jira.fields":
            return ["summary", "status"]
        cursor = args["cursor"]
        return {
            "issues": [
                {
                    "key": "DEMO-2" if cursor else "DEMO-1",
                    "fields": {"summary": "Sample", "status": {"name": "Doing"}},
                }
            ],
            "next_cursor": None if cursor else "2",
            "complete": True,
        }

    host = Host(Capabilities(frozenset({"jira.search", "jira.fields"})), invoke)
    reader = JiraReader(host, {"title": "summary", "status": "status"}, {"Doing": "in_progress"})
    assert reader.discover_fields("Task") == ["summary", "status"]
    result = reader.read_pages("jira.search", "project = DEMO")
    assert result.complete and len(result.records) == 2
    assert result.records[0].data["status"] == "in_progress"
    assert reader.get_item("DEMO-1").outcome == "unsupported"


def test_canonical_key_is_distinct_from_jira_locator():
    reader = JiraReader(Host(Capabilities(frozenset()), lambda *_: None), {"title": "summary"}, {})
    row = reader.map_issue(
        {"key": "DEMO-1", "canonical_key": "demo:item", "fields": {"summary": "Example"}}
    )
    assert (row.key, row.locator) == ("demo:item", "DEMO-1")
