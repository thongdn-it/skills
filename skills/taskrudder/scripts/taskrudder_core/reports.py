"""Build reproducible reports from verified records."""

from datetime import datetime, time, timedelta
from hashlib import sha256
from zoneinfo import ZoneInfo

from taskrudder_core.cohorts import accepted_cohort


def period_for(day, cadence: str, timezone: str) -> tuple[datetime, datetime]:
    zone = ZoneInfo(timezone)
    start = day
    if cadence == "daily":
        end = start + timedelta(days=1)
    elif cadence == "weekly":
        start = day - timedelta(days=day.weekday())
        end = start + timedelta(days=7)
    else:
        raise ValueError("use explicit sprint dates for sprint reports")
    return (datetime.combine(start, time.min, zone), datetime.combine(end, time.min, zone))


def build_report(
    items: list[dict],
    events: list[dict],
    start: datetime,
    end: datetime,
    as_of: datetime,
    timezone: str,
    scope: str,
    sources: list[str],
    complete: bool,
    baseline: list[str] | None = None,
    current: list[str] | None = None,
    blockers: list[dict] | None = None,
    goal: str | None = None,
    actions: list[dict] | None = None,
    revision: int = 1,
) -> dict:
    if any(t.tzinfo is None or t.utcoffset() is None for t in (start, end, as_of)):
        raise ValueError("aware timestamps required")
    if not start < end or as_of < start:
        raise ValueError("positive period and as-of within or after period required")
    if type(revision) is not int or revision < 1:
        raise ValueError("positive report revision required")
    if baseline is not None or current is not None:
        scope_ids = set(baseline or []) | set(current or [])
        items = [item for item in items if item["id"] in scope_ids]
    observed_end = end if as_of >= end else as_of + timedelta(microseconds=1)
    cohort = accepted_cohort(items, events, start, observed_end)
    accepted = {row["item"]["id"] for row in cohort}
    base, scope_now = set(baseline or []), set(current or [])
    identity = "|".join((scope, start.isoformat(), end.isoformat(), timezone, as_of.isoformat()))
    return {
        "schema_version": "1.0",
        "revision": revision,
        "report_id": sha256(identity.encode()).hexdigest()[:16],
        "scope": scope,
        "start": start.isoformat(),
        "end": end.isoformat(),
        "as_of": as_of.isoformat(),
        "period_complete": as_of >= end,
        "goal": goal,
        "timezone": timezone,
        "sources": sorted(set(sources)),
        "complete": complete,
        "totals": {
            "accepted": len(accepted),
            "planned": len(base) if baseline is not None else None,
            "added": len(scope_now - base)
            if current is not None and baseline is not None
            else None,
            "removed": len(base - scope_now)
            if current is not None and baseline is not None
            else None,
            "accepted_planned": len(accepted & base) if baseline is not None else None,
        },
        "accepted": sorted(accepted),
        "carryover": sorted(scope_now - accepted) if current is not None else None,
        "blockers": blockers or [],
        "actions": actions or [],
        "missing": [
            name
            for name, value in (("baseline", baseline), ("current", current), ("goal", goal))
            if value is None
        ],
    }
