from datetime import UTC, datetime

from taskrudder_core.dora import dora_metrics


def test_dora_uses_production_evidence():
    start, end = (datetime(2026, 1, n, tzinfo=UTC) for n in (1, 3))
    d = {
        "id": "1",
        "service": "s",
        "environment": "production",
        "verification": "verified",
        "evidence": "e",
        "deployed_at": "2026-01-02T00:00:00Z",
        "committed_at": "2026-01-01T00:00:00Z",
        "failed": True,
        "incident_rework": False,
        "failure_at": "2026-01-02T00:00:00Z",
        "restored_at": "2026-01-02T02:00:00Z",
    }
    result = dora_metrics([d, {**d, "id": "2", "environment": "test"}], "s", start, end)
    assert result["change_lead_hours"] == 24
    assert result["failed_recovery_hours"] == 2
    assert result["change_fail_rate"]["value"] == 1
    assert result["deployment_rework_rate"]["value"] == 0
    assert result["deployment_frequency_per_day"] == 0.5
