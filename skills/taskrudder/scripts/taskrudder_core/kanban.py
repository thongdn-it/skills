"""Measure a pull workflow from observed events."""

from datetime import datetime
from statistics import median

from taskrudder_core.cohorts import accepted_cohort, instant, unique_events


def flow_snapshot(
    items: list[dict], as_of: datetime, wip_limit: int, service_hours: float | None = None
) -> dict:
    if as_of.tzinfo is None or wip_limit < 1:
        raise ValueError("aware cutoff and positive WIP limit required")
    active = [item for item in items if item["state"] == "active"]
    rows = []
    for item in active:
        started = item.get("started_at")
        age = (as_of - datetime.fromisoformat(started)).total_seconds() / 3600 if started else None
        blocked_at = item.get("blocked_at")
        blocked = (
            (as_of - datetime.fromisoformat(blocked_at)).total_seconds() / 3600
            if blocked_at
            else None
        )
        if (age is not None and age < 0) or (blocked is not None and blocked < 0):
            raise ValueError("event after cutoff")
        rows.append(
            {
                "id": item["id"],
                "age_hours": age,
                "blocked_hours": blocked,
                "service_breached": age > service_hours
                if age is not None and service_hours is not None
                else None,
            }
        )
    return {"wip": len(active), "overflow": len(active) > wip_limit, "items": rows}


def operations_task(title: str, procedure: str, evidence_required: list[str]) -> dict:
    if not title or not procedure or not evidence_required:
        raise ValueError("title, procedure and evidence requirements required")
    return {
        "title": title,
        "procedure": procedure,
        "evidence_required": evidence_required,
        "approval": None,
    }


def flow_metrics(items: list[dict], events: list[dict], start: datetime, end: datetime) -> dict:
    cohort = accepted_cohort(items, events, start, end)
    starts = {}
    for event in unique_events(events):
        if (
            event.get("type") == "started"
            and event.get("verification") == "verified"
            and event.get("evidence")
        ):
            key = (event["item"], event.get("cycle", 1))
            at = instant(event["at"])
            starts[key] = min(starts.get(key, at), at)
    cycles = []
    for row in cohort:
        accepted = row["event"]
        key = (row["item"]["id"], accepted.get("cycle", 1))
        at = instant(accepted["at"])
        if key in starts and starts[key] <= at:
            cycles.append((at - starts[key]).total_seconds() / 3600)
    return {
        "throughput": len(cohort),
        "throughput_per_day": len(cohort) / ((end - start).total_seconds() / 86400),
        "cycle_hours": median(cycles) if cycles else None,
        "cycle_coverage": {"known": len(cycles), "denominator": len(cohort)},
    }
