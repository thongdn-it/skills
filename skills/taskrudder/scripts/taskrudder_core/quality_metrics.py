"""Quality metrics with explicit coverage and observation windows."""

from datetime import date, datetime, timedelta

from taskrudder_core.cohorts import instant, unique_events
from taskrudder_core.deadlines import on_time


def ratio(n: int, d: int) -> dict:
    return {"numerator": n, "denominator": d, "value": n / d if d else None}


def quality_metrics(
    cohort: list[dict],
    events: list[dict],
    start: datetime,
    end: datetime,
    as_of: datetime,
    timezone: str,
    reopen_days: int = 14,
    open_items: list[dict] | None = None,
) -> dict:
    if reopen_days < 0 or not start < end <= as_of:
        raise ValueError("invalid period or observation window")
    events = [
        e
        for e in unique_events(events)
        if instant(e["at"]) <= as_of and e.get("verification") == "verified" and e.get("evidence")
    ]
    reviews = {}
    for e in sorted(events, key=lambda e: (instant(e["at"]), e["id"])):
        if e["type"] == "review":
            reviews.setdefault(e["item"], []).append(e)
    first = [r[0] for r in reviews.values() if start <= instant(r[0]["at"]) < end]
    rework = sum(
        any(e.get("verdict") == "changes_requested" for e in reviews[r["item"]]) for r in first
    )
    mature, reopened, original, current = 0, 0, [], []
    for row in cohort:
        event, item = row["event"], row["item"]
        at = instant(event["at"])
        if at + timedelta(days=reopen_days) <= as_of:
            mature += 1
            reopened += any(
                e["item"] == item["id"]
                and e["type"] == "reopened"
                and at < instant(e["at"]) <= at + timedelta(days=reopen_days)
                for e in events
            )
        for field, target in (("original_due", original), ("current_due", current)):
            due = item.get(field)
            if due:
                value = datetime.fromisoformat(due) if "T" in due else date.fromisoformat(due)
                target.append(on_time(at, value, timezone))
    overdue, due_known, due_unknown = 0, 0, 0
    for item in open_items or []:
        if item.get("status") in {"accepted_done", "done", "cancelled"}:
            continue
        due = item.get("current_due")
        if not due:
            due_unknown += 1
            continue
        value = datetime.fromisoformat(due) if "T" in due else date.fromisoformat(due)
        due_known += 1
        overdue += not on_time(as_of, value, timezone)
    return {
        "first_pass": ratio(sum(r.get("verdict") == "accepted" for r in first), len(first)),
        "rework": ratio(rework, len(first)),
        "reopen": ratio(reopened, mature),
        "original_on_time": ratio(sum(original), len(original)),
        "current_on_time": ratio(sum(current), len(current)),
        "acceptance_count": len(cohort),
        "observation_days": reopen_days,
        "overdue_open": ratio(overdue, due_known) if open_items is not None else None,
        "open_due_unknown": due_unknown if open_items is not None else None,
    }
