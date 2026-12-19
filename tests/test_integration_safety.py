from datetime import UTC, datetime, timedelta

import pytest
from taskrudder_core.authorization import Grant, Mode
from taskrudder_core.confluence import create_page, update_page
from taskrudder_core.contracts import Plan, Record, Result
from taskrudder_core.jira import JiraReader
from taskrudder_core.jira_write import JiraWriter
from taskrudder_core.recovery import apply_plan
from taskrudder_core.tracker import Capabilities, Host

NOW = datetime(2026, 1, 1, tzinfo=UTC)


def grant(key, action):
    return Grant(key, frozenset({action}), NOW, NOW + timedelta(hours=1), "owner")


def test_wrong_target_cannot_be_updated_even_with_matching_version():
    class WrongTarget:
        def find(self, key):
            return Result("verified", (Record("other:1", "OTHER-1", "1", {"title": "old"}),), True)

        def update(self, *args):
            pytest.fail("wrong issue must not be updated")

    result = apply_plan(
        WrongTarget(),
        Plan("update", "demo:1", {"title": "new"}, "1"),
        Mode.BOUNDED_WRITE,
        NOW,
        grant("demo:1", "update"),
    )
    assert result.outcome == "conflict"


@pytest.mark.parametrize("status", ["done", "accepted_done", "Done", "Done ", "Accepted Done"])
def test_generic_plans_cannot_mark_done(status):
    class NeverWrite:
        def find(self, key):
            pytest.fail("acceptance must be recorded by a human")

    result = apply_plan(
        NeverWrite(),
        Plan("update", "demo:1", {"status": status}, "1"),
        Mode.BOUNDED_WRITE,
        NOW,
        grant("demo:1", "update"),
    )
    assert result.outcome == "failed"


def test_assignee_requires_verified_human_and_roundtrips():
    issues = {}

    def invoke(op, args):
        if op == "jira.resolve_actor":
            actor = args["actor_id"]
            return {
                "actor_id": actor,
                "account_id": "acct:" + actor,
                "actor_type": "human" if actor == "human:1" else "ai",
                "verified": True,
            }
        if op == "jira.resolve_account":
            return {"actor_id": "human:1", "actor_type": "human", "verified": True}
        if op == "jira.find":
            key = args["key"]
            return {"complete": True, "issues": [issues[key]] if key in issues else []}
        if op == "jira.create_unique":
            key = args["key"]
            issues[key] = {
                "key": "DEMO-1",
                "canonical_key": key,
                "version": "1",
                "fields": args["fields"],
            }
            return {}
        raise AssertionError(op)

    ops = frozenset(
        {"jira.find", "jira.create_unique", "jira.resolve_actor", "jira.resolve_account"}
    )
    writer = JiraWriter(
        JiraReader(
            Host(Capabilities(ops, frozenset({"assignee"})), invoke), {"assignee": "assignee"}, {}
        )
    )
    result = apply_plan(
        writer,
        Plan("create", "demo:1", {"assignee": "human:1"}),
        Mode.BOUNDED_WRITE,
        NOW,
        Grant(
            "demo:1",
            frozenset({"create"}),
            NOW,
            NOW + timedelta(hours=1),
            "owner",
            targets=frozenset({"human:1"}),
        ),
    )
    assert result.outcome == "verified"
    result = apply_plan(
        writer,
        Plan("create", "demo:2", {"assignee": "codex:1"}),
        Mode.BOUNDED_WRITE,
        NOW,
        Grant(
            "demo:2",
            frozenset({"create"}),
            NOW,
            NOW + timedelta(hours=1),
            "owner",
            targets=frozenset({"codex:1"}),
        ),
    )
    assert result.outcome == "failed" and "demo:2" not in issues


def test_date_plan_falls_back_without_writing_system_fields():
    writer = JiraWriter(
        JiraReader(
            Host(
                Capabilities(frozenset(), frozenset({"resolutiondate", "duedate"})), lambda *_: {}
            ),
            {"actual_end": "resolutiondate", "due_date": "duedate"},
            {},
        )
    )
    plan = writer.plan_dates(
        {"actual_end": "2026-01-01T00:00:00Z", "due_date": "2026-01-03"}, "observed", "approval"
    )
    assert plan["fields"] == {"due_date": "2026-01-03"}
    assert plan["audit_fallback"]["dates"] == {"actual_end": "2026-01-01T00:00:00Z"}
    with pytest.raises(ValueError):
        writer.plan_dates({"due_date": "2026-01-03"}, "observed")
    with pytest.raises(ValueError):
        writer.plan_dates({"actual_end": "2026-01-01"}, "observed")


def test_confluence_wrong_target_and_timeout_reconciliation():
    page = {
        "key": "other:page",
        "id": "p",
        "version": "1",
        "body": "old",
        "url": "https://example.test/wiki/page",
    }
    writes = []

    def invoke(op, args):
        if op == "confluence.find":
            return {"complete": True, "pages": [page.copy()]}
        writes.append(args)
        page.update(body=args["body"], version="2")
        raise TimeoutError

    host = Host(Capabilities(frozenset({"confluence.find", "confluence.update_versioned"})), invoke)
    assert (
        update_page(host, "demo:page", "new", "1", NOW, grant("demo:page", "update"))["outcome"]
        == "conflict"
    )
    assert not writes
    page["key"] = "demo:page"
    assert (
        update_page(host, "demo:page", "new", "1", NOW, grant("demo:page", "update"))["outcome"]
        == "verified"
    )
    assert len(writes) == 1


def test_unguarded_jira_write_is_unsupported():
    host = Host(
        Capabilities(frozenset({"jira.find", "jira.create"})),
        lambda *_: {"complete": True, "issues": []},
    )
    writer = JiraWriter(JiraReader(host, {"title": "summary"}, {}))
    result = apply_plan(
        writer,
        Plan("create", "demo:1", {"title": "x"}),
        Mode.BOUNDED_WRITE,
        NOW,
        grant("demo:1", "create"),
    )
    assert result.outcome == "unsupported"


def test_confluence_create_reconciles_without_overwriting():
    pages, writes = {}, []

    def invoke(op, args):
        if op == "confluence.find":
            return {"complete": True, "pages": [pages[args["key"]]] if args["key"] in pages else []}
        writes.append(args)
        pages[args["key"]] = {
            "key": args["key"],
            "id": "p",
            "version": "1",
            "body": args["body"],
            "url": "https://example.test/wiki/page",
        }
        raise TimeoutError

    host = Host(Capabilities(frozenset({"confluence.find", "confluence.create_unique"})), invoke)
    approval = grant("demo:page", "create")
    assert create_page(host, "demo:page", "first", NOW, approval)["outcome"] == "verified"
    assert create_page(host, "demo:page", "first", NOW, approval)["outcome"] == "verified"
    assert create_page(host, "demo:page", "other", NOW, approval)["outcome"] == "conflict"
    assert len(writes) == 1


def test_secondary_targets_require_explicit_scope():
    writer = JiraWriter(JiraReader(Host(Capabilities(frozenset()), lambda *_: {}), {}, {}))
    approval = grant("demo:1", "update")
    with pytest.raises(PermissionError, match="target"):
        writer.operation("sprint_membership", "demo:1", {"sprint_id": "other"}, "op", NOW, approval)


def test_date_changes_require_evidence_and_due_approval():
    class NeverWrite:
        def find(self, key):
            pytest.fail("invalid dates must fail before lookup")

    approval = grant("demo:1", "update")
    assert (
        apply_plan(
            NeverWrite(),
            Plan("update", "demo:1", {"actual_start": "2026-01-01T00:00:00Z"}, "1"),
            Mode.BOUNDED_WRITE,
            NOW,
            approval,
        ).outcome
        == "failed"
    )
    assert (
        apply_plan(
            NeverWrite(),
            Plan("update", "demo:1", {"due_date": "2026-01-03"}, "1", "evidence"),
            Mode.BOUNDED_WRITE,
            NOW,
            approval,
        ).outcome
        == "failed"
    )


def test_transition_checks_current_state_and_start_evidence():
    issue = {"key": "DEMO-1", "canonical_key": "demo:1", "fields": {"status": "Ready"}}
    operations = {}

    def invoke(op, args):
        if op == "jira.find_operation":
            return {
                "complete": True,
                "exists": args["operation_id"] in operations,
                "matches": operations.get(args["operation_id"]) == args["payload"],
            }
        if op == "jira.get":
            return issue
        if op == "jira.transition":
            issue["fields"]["status"] = args["payload"]["status_name"]
            operations[args["operation_id"]] = args["payload"]
            return {}
        if op == "jira.verify_operation":
            return {"matches": operations.get(args["operation_id"]) == args["payload"]}
        raise AssertionError(op)

    ops = frozenset({"jira.find_operation", "jira.get", "jira.transition", "jira.verify_operation"})
    writer = JiraWriter(
        JiraReader(
            Host(Capabilities(ops), invoke),
            {"status": "status"},
            {"Ready": "ready", "Doing": "in_progress", "Review": "review"},
        )
    )
    approval = grant("demo:1", "update")
    with pytest.raises(PermissionError):
        writer.operation("transition", "demo:1", {"status_name": "Doing"}, "op:1", NOW, approval)
    payload = {"status_name": "Doing", "evidence": "session:1"}
    assert (
        writer.operation("transition", "demo:1", payload, "op:1", NOW, approval)["outcome"]
        == "verified"
    )
    assert (
        writer.operation("transition", "demo:1", payload, "op:1", NOW, approval)["outcome"]
        == "verified"
    )
    issue["fields"]["status"] = "Ready"
    assert (
        writer.operation("transition", "demo:1", {"status_name": "Review"}, "op:2", NOW, approval)[
            "outcome"
        ]
        == "conflict"
    )
