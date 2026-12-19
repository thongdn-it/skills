from datetime import UTC, datetime, timedelta

import pytest
from taskrudder_core.authorization import Grant, Mode
from taskrudder_core.contracts import ConflictError, Plan
from taskrudder_core.github_projects import GitHubProjects
from taskrudder_core.local_tracker import LocalTracker
from taskrudder_core.recovery import apply_plan
from taskrudder_core.tracker import Capabilities, Host

NOW = datetime(2026, 1, 1, tzinfo=UTC)


def test_local_tracker_guarded_idempotent_and_versioned(tmp_path):
    tracker = LocalTracker(tmp_path)
    grant = Grant("demo:1", frozenset({"create", "update"}), NOW, NOW + timedelta(hours=1), "owner")
    create = Plan("create", "demo:1", {"title": "first", "status": "ready"})
    assert apply_plan(tracker, create, Mode.READ_ONLY, NOW, grant).outcome == "failed"
    assert apply_plan(tracker, create, Mode.BOUNDED_WRITE, NOW, grant).outcome == "verified"
    assert apply_plan(tracker, create, Mode.BOUNDED_WRITE, NOW, grant).outcome == "verified"
    assert (
        apply_plan(
            tracker,
            Plan("update", "demo:1", {"title": "second"}, "1"),
            Mode.BOUNDED_WRITE,
            NOW,
            grant,
        ).outcome
        == "verified"
    )
    assert tracker.find("demo:1").records[0].data["status"] == "ready"
    with pytest.raises(ConflictError):
        tracker.update("demo:1", {"title": "stale"}, "1")


def test_local_tracker_rejects_symlink(tmp_path):
    tracker = LocalTracker(tmp_path)
    target = tmp_path / "target"
    target.write_text("untrusted", encoding="utf-8")
    tracker._path("demo:1").symlink_to(target)
    assert tracker.find("demo:1").outcome == "unknown"


def test_github_requires_explicit_guarded_host_operations():
    def invoke(op, args):
        assert op == "github.project.find"
        return {"complete": True, "records": []}

    host = Host(Capabilities(frozenset({"github.project.find"})), invoke)
    tracker = GitHubProjects(host)
    assert tracker.find("demo:1").complete
    with pytest.raises(PermissionError, match="guarded"):
        tracker.create("demo:1", {"title": "sample"})


def test_github_guarded_contract_reconciles():
    records = {}

    def invoke(op, args):
        if op == "github.project.find":
            return {
                "complete": True,
                "records": [records[args["key"]]] if args["key"] in records else [],
            }
        if op == "github.project.create_unique":
            key = args["key"]
            if key in records:
                return {"conflict": True}
            records[key] = {"key": key, "locator": key, "version": "1", "data": args["data"].copy()}
            return {}
        if op == "github.project.update_versioned":
            row = records[args["locator"]]
            if row["version"] != args["expected_version"]:
                return {"conflict": True}
            row["data"].update(args["data"])
            row["version"] = str(int(row["version"]) + 1)
            return {}
        raise AssertionError(op)

    operations = frozenset(
        {"github.project.find", "github.project.create_unique", "github.project.update_versioned"}
    )
    tracker = GitHubProjects(Host(Capabilities(operations, frozenset({"title"})), invoke))
    grant = Grant("demo:1", frozenset({"create", "update"}), NOW, NOW + timedelta(hours=1), "owner")
    assert (
        apply_plan(
            tracker, Plan("create", "demo:1", {"title": "first"}), Mode.BOUNDED_WRITE, NOW, grant
        ).outcome
        == "verified"
    )
    assert (
        apply_plan(
            tracker,
            Plan("update", "demo:1", {"title": "second"}, "1"),
            Mode.BOUNDED_WRITE,
            NOW,
            grant,
        ).outcome
        == "verified"
    )
    assert tracker.find("demo:1").records[0].version == "2"
