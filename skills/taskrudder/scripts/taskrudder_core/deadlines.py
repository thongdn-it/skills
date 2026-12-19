"""Deadline rules preserve observed starts and approved baselines."""

from datetime import date, datetime
from zoneinfo import ZoneInfo


def on_time(accepted: datetime, due: date | datetime, timezone: str) -> bool:
    if accepted.tzinfo is None or accepted.utcoffset() is None:
        raise ValueError("acceptance requires offset")
    if isinstance(due, datetime):
        if due.tzinfo is None or due.utcoffset() is None:
            raise ValueError("deadline requires offset")
        return accepted <= due
    return accepted.astimezone(ZoneInfo(timezone)).date() <= due


def observe_start(at: datetime, approved_due: str | None) -> dict:
    if at.tzinfo is None or at.utcoffset() is None:
        raise ValueError("actual start requires offset")
    return {
        "actual_start": at.isoformat(),
        "exception": None if approved_due else "missing approved due date",
    }


def change_due(baseline: str, current: str, new: str, approval: str | None) -> dict:
    if not approval:
        raise ValueError("deadline change requires approval")
    date.fromisoformat(new)
    return {
        "original_due": baseline,
        "previous_due": current,
        "current_due": new,
        "approval": approval,
    }
