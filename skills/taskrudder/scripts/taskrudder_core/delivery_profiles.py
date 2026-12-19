"""Validate advanced delivery profiles and suggest SLA escalation."""

from datetime import datetime

from taskrudder_core.cohorts import instant

REQUIREMENTS = {
    "scrum": {
        "product_goal",
        "ordered_backlog",
        "sprint_goal",
        "sprint_backlog",
        "increment",
        "definition_of_done",
        "roles",
        "events",
    },
    "kanban": {"workflow", "pull_policy", "wip_limit", "service_expectation"},
    "scrumban": {"workflow", "pull_policy", "wip_limit", "planning_cadence", "service_expectation"},
    "waterfall": {"phases", "stage_gates", "planning_unit"},
    "hybrid": {"phases", "stage_gates", "planning_unit", "workflow", "pull_policy", "wip_limit"},
}


def validate_profile(name: str, settings: dict) -> dict:
    if name not in REQUIREMENTS:
        raise ValueError("unknown delivery profile")
    missing = sorted(key for key in REQUIREMENTS[name] if not settings.get(key))
    if missing:
        raise ValueError("missing profile elements " + ", ".join(missing))
    if "wip_limit" in settings and (
        type(settings["wip_limit"]) is not int or settings["wip_limit"] < 1
    ):
        raise ValueError("WIP limit must be positive")
    if "stage_gates" in settings:
        for gate in settings["stage_gates"]:
            if not isinstance(gate, dict) or not all(
                gate.get(k) for k in ("name", "owner", "evidence")
            ):
                raise ValueError("stage gate requires name, owner and evidence")
    return {"profile": name, "settings": settings.copy(), "automatic_transition": False}


def sla_escalation(start: str, now: datetime, hours: float, owner: str, next_action: str) -> dict:
    if now.tzinfo is None or hours <= 0 or not owner or not next_action:
        raise ValueError("aware time, positive SLA, owner and next action required")
    elapsed = (now - instant(start)).total_seconds() / 3600
    if elapsed < 0:
        raise ValueError("start is after cutoff")
    return {
        "elapsed_hours": elapsed,
        "breached": elapsed > hours,
        "owner": owner,
        "next_action": next_action,
        "automatic_escalation": False,
    }
