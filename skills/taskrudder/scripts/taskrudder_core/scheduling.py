"""Prepare opt-in schedules without starting background work."""

from datetime import datetime

from taskrudder_core.authorization import Grant, Mode, authorize


def schedule_resource(identity: str, scope: str) -> str:
    if not identity or ":" in identity or not scope or "*" in scope or "*" in identity:
        raise ValueError("specific identity and scope required")
    return "schedule:" + identity + ":" + scope


def plan_schedule(
    identity: str,
    scope: str,
    interval_seconds: int,
    now: datetime,
    opt_in: bool,
    grant: Grant | None,
) -> dict:
    resource = schedule_resource(identity, scope)
    if type(interval_seconds) is not int or interval_seconds <= 0:
        raise ValueError("positive interval required")
    if opt_in is not True:
        return {"state": "disabled", "background_started": False}
    decision = authorize(Mode.HIGH_RISK, "schedule", resource, now, grant)
    if not decision.allowed:
        raise PermissionError(decision.reason)
    return {
        "state": "proposed",
        "identity": identity,
        "scope": scope,
        "interval_seconds": interval_seconds,
        "actions": ["read", "search", "verify"],
        "background_started": False,
    }
