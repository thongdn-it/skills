from taskrudder_core.pilot import run_pilot


def test_synthetic_pilot():
    result = run_pilot()
    assert result == {
        "create": "verified",
        "update": "verified",
        "stale_update": "conflict",
        "page": "verified",
        "sprint_start_blocked": True,
        "qa_gate": True,
        "live_sandbox": "unverified",
    }
