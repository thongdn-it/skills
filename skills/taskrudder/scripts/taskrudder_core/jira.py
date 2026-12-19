"""Jira adapter over normalized host operations, without credentials or HTTP."""

from taskrudder_core.contracts import Page, Record, Result, collect_pages
from taskrudder_core.tracker import Host


class JiraReader:
    def __init__(self, host: Host, fields: dict[str, str], states: dict[str, str]):
        self.host, self.fields, self.states = host, fields, states

    def map_issue(self, issue: dict) -> Record:
        raw = issue["fields"]
        data = {name: raw.get(field) for name, field in self.fields.items()}
        if "status" in data:
            native = data["status"]
            native = native.get("name") if isinstance(native, dict) else native
            data["status"] = self.states.get(native, "unknown")
        if data.get("assignee") is not None:
            native = data["assignee"]
            account = native.get("accountId") if isinstance(native, dict) else native
            actor = (
                self.host.call("jira.resolve_account", account_id=account)
                if account and "jira.resolve_account" in self.host.capabilities.operations
                else {}
            )
            data["assignee"] = (
                actor.get("actor_id")
                if actor.get("verified") is True and actor.get("actor_type") == "human"
                else None
            )
        return Record(
            issue.get("canonical_key", issue["key"]),
            issue["key"],
            str(issue.get("version", "")),
            data,
        )

    def get_item(self, key: str) -> Result:
        missing = self.host.capabilities.require("jira.get")
        if missing:
            return missing
        try:
            issue = self.host.call("jira.get", key=key, fields=list(self.fields.values()))
            if key not in (issue["key"], issue.get("canonical_key")):
                return Result("unknown", errors=("issue identity mismatch",))
            return Result("verified", (self.map_issue(issue),), True, sources=(key,))
        except (TimeoutError, PermissionError, OSError, KeyError) as exc:
            return Result("unknown", errors=(type(exc).__name__,))

    def read_pages(self, operation: str, query: str) -> Result:
        missing = self.host.capabilities.require(operation)
        if missing:
            return missing

        def fetch(cursor):
            page = self.host.call(
                operation, query=query, cursor=cursor, fields=list(self.fields.values())
            )
            rows = tuple(self.map_issue(i) for i in page["issues"])
            next_cursor = page.get("next_cursor")
            complete = page.get("complete") is True
            return Page(rows, next_cursor, complete, sources=tuple(page.get("sources", ())))

        return collect_pages(fetch)

    def discover_fields(self, issue_type: str) -> dict:
        fields = self.host.call("jira.fields", issue_type=issue_type)
        absent = sorted(set(self.fields.values()) - set(fields))
        if absent:
            raise ValueError("unavailable Jira fields " + ", ".join(absent))
        return fields
