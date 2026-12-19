"""Synthetic in-memory host for an offline acceptance pilot."""

from datetime import UTC, datetime, timedelta

from taskrudder_core.authorization import Grant, Mode
from taskrudder_core.confluence import update_page
from taskrudder_core.contracts import ConflictError, Plan
from taskrudder_core.jira import JiraReader
from taskrudder_core.jira_write import JiraWriter
from taskrudder_core.quality import acceptance_gate
from taskrudder_core.recovery import apply_plan
from taskrudder_core.scrum import change_sprint_state, plan_sprint
from taskrudder_core.tracker import Capabilities, Host


class MemoryHost:
    def __init__(self):
        self.issues = {}
        self.pages = {
            "demo:home": {
                "key": "demo:home",
                "id": "page",
                "version": "1",
                "body": "draft",
                "url": "https://example.test/wiki/page",
            }
        }

    def invoke(self, op: str, args: dict):
        if op == "jira.find":
            key = args["key"]
            return {"complete": True, "issues": [self.issues[key]] if key in self.issues else []}
        if op == "jira.create_unique":
            key = args["key"]
            if key in self.issues:
                raise ConflictError("duplicate")
            self.issues[key] = {"key": key, "version": "1", "fields": args["fields"]}
            return {}
        if op == "jira.update_versioned":
            issue = self.issues[args["key"]]
            if issue["version"] != args["expected_version"]:
                raise ConflictError("version")
            issue["fields"].update(args["fields"])
            issue["version"] = str(int(issue["version"]) + 1)
            return {}
        if op == "confluence.find":
            page = self.pages.get(args["key"])
            return {"complete": True, "pages": [page.copy()] if page else []}
        if op == "confluence.update_versioned":
            page = next(p for p in self.pages.values() if p["id"] == args["page_id"])
            if page["version"] != args["expected_version"]:
                return {"conflict": True}
            page["body"] = args["body"]
            page["version"] = str(int(page["version"]) + 1)
            return {}
        raise NotImplementedError(op)


def run_pilot() -> dict:
    memory = MemoryHost()
    ops = frozenset(
        {
            "jira.find",
            "jira.create_unique",
            "jira.update_versioned",
            "confluence.find",
            "confluence.update_versioned",
        }
    )
    host = Host(Capabilities(ops, frozenset({"summary", "status"})), memory.invoke)
    writer = JiraWriter(JiraReader(host, {"title": "summary", "status": "status"}, {}))
    now = datetime(2026, 1, 1, tzinfo=UTC)

    def grant(key, actions):
        return Grant(key, frozenset(actions), now, now + timedelta(hours=1), "synthetic-owner")

    created = apply_plan(
        writer,
        Plan("create", "demo:item", {"title": "Example"}),
        Mode.BOUNDED_WRITE,
        now,
        grant("demo:item", ["create"]),
    )
    updated = apply_plan(
        writer,
        Plan("update", "demo:item", {"title": "Review"}, "1"),
        Mode.BOUNDED_WRITE,
        now,
        grant("demo:item", ["update"]),
    )
    conflict = apply_plan(
        writer,
        Plan("update", "demo:item", {"title": "Other"}, "1"),
        Mode.BOUNDED_WRITE,
        now,
        grant("demo:item", ["update"]),
    )
    page = update_page(host, "demo:home", "report", "1", now, grant("demo:home", ["update"]))
    sprint = plan_sprint("Goal", ["demo:item"], "Sprint goal", ["demo:item"], "DoD")
    try:
        change_sprint_state(sprint, "active", "demo:sprint", now, None)
        sprint_blocked = False
    except ValueError:
        sprint_blocked = True
    gate = acceptance_gate(
        ["check"], {"check": True}, "reviewer", ["evidence"], "test", "executor", independent=True
    )
    return {
        "create": created.outcome,
        "update": updated.outcome,
        "stale_update": conflict.outcome,
        "page": page["outcome"],
        "sprint_start_blocked": sprint_blocked,
        "qa_gate": gate["accepted"],
        "live_sandbox": "unverified",
    }
