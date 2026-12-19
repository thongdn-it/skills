from datetime import UTC, datetime

from taskrudder_core.dispatch import dispatch, dispatch_brief


def test_missing_tool_does_not_claim_dispatch():
    brief = dispatch_brief("demo:item", "demo:actor", "scope", "repo", "low", "report")
    result = dispatch(brief, None, datetime(2026, 1, 1, tzinfo=UTC), None)
    assert result["outcome"] == "unsupported"
    assert result["state"] == "intended"
    assert dispatch(brief, lambda _: "receipt", datetime.now(UTC), None)["outcome"] == "failed"
