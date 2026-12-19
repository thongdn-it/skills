from datetime import UTC, datetime, timedelta

import pytest
from taskrudder_core.authorization import Grant
from taskrudder_core.exports import export_report
from taskrudder_core.scheduling import plan_schedule, schedule_resource


def test_schedule_requires_scoped_opt_in_and_never_runs():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    resource = schedule_resource("bot", "demo:project")
    grant = Grant(resource, frozenset({"schedule"}), now, now + timedelta(hours=1), "owner", True)
    assert plan_schedule("bot", "demo:project", 60, now, False, None)["state"] == "disabled"
    with pytest.raises(PermissionError):
        plan_schedule("other", "demo:project", 60, now, True, grant)
    result = plan_schedule("bot", "demo:project", 60, now, True, grant)
    assert result["state"] == "proposed" and not result["background_started"]


def test_html_dashboard_escapes_values():
    report = {"report_id": "<script>", "complete": False, "totals": {"<b>": "<img>"}}
    html = export_report(report, "html")
    assert "<script>" not in html and "<img>" not in html
    assert "&lt;script&gt;" in html
