from datetime import UTC, datetime

from taskrudder_core.runs import redact, run_evidence


def test_missing_measurements_and_redaction():
    run = run_evidence("a", "s", datetime(2026, 1, 1, tzinfo=UTC), "synthetic")
    assert run["cost"] is None and run["human_minutes"] is None
    assert "secret-value" not in redact("token=secret-value")
    assert "@" not in redact("example@example.com")
