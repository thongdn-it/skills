"""Canonical lifecycle transitions and tracker mappings."""

from copy import deepcopy
from datetime import datetime

TRANSITIONS = {
    "backlog": {"ready", "cancelled"},
    "ready": {"in_progress", "backlog", "cancelled"},
    "in_progress": {"review", "ready", "cancelled"},
    "review": {"accepted_done", "in_progress", "cancelled"},
    "accepted_done": {"in_progress"},
    "cancelled": {"backlog"},
}


def transition(
    item: dict, target: str, at: datetime, evidence: str | None = None, reviewer: str | None = None
) -> dict:
    if at.tzinfo is None or at.utcoffset() is None:
        raise ValueError("timestamp requires offset")
    current = item["status"]
    if target not in TRANSITIONS.get(current, set()):
        raise ValueError("invalid transition")
    if target == "accepted_done" and not (evidence and reviewer):
        raise ValueError("acceptance evidence and reviewer required")
    if target == "ready" and current == "backlog":
        from taskrudder_core.specification import check_spec

        if check_spec({**item, "status": "ready"}):
            raise ValueError("ready criteria incomplete")
    result = deepcopy(item)
    result["status"] = target
    result.setdefault("history", []).append(
        {
            "from": current,
            "to": target,
            "at": at.isoformat(),
            "evidence": evidence,
            "reviewer": reviewer,
        }
    )
    if current == "ready" and target == "in_progress":
        result.setdefault("actual_start", at.isoformat())
    if current == "accepted_done" and target == "in_progress":
        result["cycle"] = result.get("cycle", 1) + 1
    return result


def map_status(native: str, mapping: dict[str, str]) -> str:
    state = mapping.get(native)
    if state not in TRANSITIONS:
        raise ValueError("unmapped tracker status")
    return state
