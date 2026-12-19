from datetime import UTC, datetime, timedelta

from taskrudder_core.authorization import Grant, Mode
from taskrudder_core.contracts import ConflictError, Page, Plan, Record, Result, collect_pages
from taskrudder_core.recovery import apply_plan

NOW = datetime(2026, 1, 1, tzinfo=UTC)


class Fake:
    def __init__(self, failure=None):
        self.records = []
        self.writes = 0
        self.failure = failure

    def find(self, key):
        return Result("verified", tuple(r for r in self.records if r.key == key), True)

    def create(self, key, data):
        self.writes += 1
        self.records.append(Record(key, "fake:1", "1", data.copy()))
        if self.failure == "timeout":
            raise TimeoutError

    def update(self, locator, data, expected_version):
        self.writes += 1
        if self.failure == "conflict":
            raise ConflictError
        self.records[0] = Record(self.records[0].key, locator, "2", data.copy())


def grant(action):
    return Grant("demo:1", frozenset({action}), NOW, NOW + timedelta(hours=1), "owner")


def test_timeout_after_create_reconciles_without_retry():
    adapter = Fake("timeout")
    plan = Plan("create", "demo:1", {"title": "sample"})
    assert apply_plan(adapter, plan, Mode.BOUNDED_WRITE, NOW, grant("create")).outcome == "verified"
    assert adapter.writes == 1
    assert apply_plan(adapter, plan, Mode.BOUNDED_WRITE, NOW, grant("create")).outcome == "verified"
    assert adapter.writes == 1


def test_conflict_and_denied_do_not_blindly_write():
    adapter = Fake("conflict")
    adapter.records = [Record("demo:1", "fake:1", "1", {"title": "old"})]
    plan = Plan("update", "demo:1", {"title": "new"}, "1")
    assert apply_plan(adapter, plan, Mode.READ_ONLY, NOW, grant("update")).outcome == "failed"
    assert adapter.writes == 0
    assert apply_plan(adapter, plan, Mode.BOUNDED_WRITE, NOW, grant("update")).outcome == "conflict"
    assert adapter.writes == 1


def test_pagination_incomplete_and_loop():
    result = collect_pages(lambda cursor: Page(next_cursor="loop"))
    assert result.outcome == "partial"
    assert not result.complete
    assert collect_pages(lambda cursor: Page()).complete
