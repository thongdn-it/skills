"""Plan Scrum work without changing a tracker."""

from copy import deepcopy
from datetime import datetime

from taskrudder_core.authorization import Grant, Mode, authorize


def plan_sprint(
    product_goal: str,
    backlog: list[str],
    sprint_goal: str,
    selected: list[str],
    definition_of_done: str,
) -> dict:
    if not all((product_goal, backlog, sprint_goal, selected, definition_of_done)):
        raise ValueError("Scrum goals, backlogs and definition of done are required")
    if len(set(backlog)) != len(backlog) or len(set(selected)) != len(selected):
        raise ValueError("duplicate backlog items")
    if not set(selected) <= set(backlog):
        raise ValueError("selected items must be in the product backlog")
    return {
        "state": "planned",
        "product_goal": product_goal,
        "product_backlog": backlog.copy(),
        "sprint_goal": sprint_goal,
        "baseline": selected.copy(),
        "current": selected.copy(),
        "definition_of_done": definition_of_done,
        "scope_changes": [],
    }


def change_sprint_state(
    sprint: dict, target: str, key: str, now: datetime, grant: Grant | None
) -> dict:
    action = {"active": "start_sprint", "closed": "close_sprint"}.get(target)
    expected = {"active": "planned", "closed": "active"}.get(target)
    if not action or sprint["state"] != expected:
        raise ValueError("invalid sprint transition")
    decision = authorize(Mode.HIGH_RISK, action, key, now, grant)
    if not decision.allowed:
        raise ValueError(decision.reason)
    return {**deepcopy(sprint), "state": target}


def change_scope(sprint: dict, item: str, add: bool, reason: str) -> dict:
    if sprint["state"] != "active" or not reason:
        raise ValueError("active sprint and reason required")
    result = deepcopy(sprint)
    if add and item not in result["current"]:
        result["current"].append(item)
    elif not add and item in result["current"]:
        result["current"].remove(item)
    else:
        raise ValueError("scope already has requested state")
    result["scope_changes"].append({"item": item, "added": add, "reason": reason})
    return result


def review_sprint(sprint: dict, accepted: set[str], retro_actions: list[str]) -> dict:
    return {
        "accepted": sorted(set(sprint["current"]) & accepted),
        "carryover": sorted(set(sprint["current"]) - accepted),
        "retrospective_actions": retro_actions.copy(),
    }
