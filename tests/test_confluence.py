from datetime import UTC, datetime, timedelta

from taskrudder_core.authorization import Grant
from taskrudder_core.confluence import update_page
from taskrudder_core.tracker import Capabilities, Host


def test_version_conflict_and_readback():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    grant = Grant("demo:page", frozenset({"update"}), now, now + timedelta(hours=1), "owner")
    page = {
        "key": "demo:page",
        "id": "p",
        "version": "1",
        "body": "old",
        "url": "https://example.test/wiki/page",
    }

    def invoke(op, args):
        if op == "confluence.find":
            return {"complete": True, "pages": [page.copy()]}
        page.update(body=args["body"], version="2")
        return {}

    host = Host(Capabilities(frozenset({"confluence.find", "confluence.update_versioned"})), invoke)
    assert update_page(host, "demo:page", "new", "0", now, grant)["outcome"] == "conflict"
    assert update_page(host, "demo:page", "new", "1", now, grant)["outcome"] == "verified"
