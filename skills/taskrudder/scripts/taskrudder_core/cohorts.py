"""Deterministic delivery cohorts from verified event evidence."""

from datetime import datetime

EXCLUDED = frozenset(
    {"legacy-import", "duplicate-import", "system-setup", "agent-registry", "exclude-agent-kpi"}
)


def instant(value: str) -> datetime:
    at = datetime.fromisoformat(value)
    if at.tzinfo is None or at.utcoffset() is None:
        raise ValueError("timestamp requires offset")
    return at


def unique_events(events: list[dict]) -> list[dict]:
    seen = {}
    for event in events:
        key = event["id"]
        if key in seen and seen[key] != event:
            raise ValueError("conflicting event ID " + key)
        seen[key] = event
    return list(seen.values())


def accepted_cohort(
    items: list[dict],
    events: list[dict],
    start: datetime,
    end: datetime,
    excluded: set[str] | None = None,
    counting_types: set[str] | None = None,
) -> list[dict]:
    if start.tzinfo is None or end.tzinfo is None or start >= end:
        raise ValueError("aware positive period required")
    labels = EXCLUDED | (excluded or set())
    by_id = {}
    for item in items:
        if item["id"] in by_id and by_id[item["id"]] != item:
            raise ValueError("conflicting item ID " + item["id"])
        by_id[item["id"]] = item
    eligible = {
        i["id"]: i
        for i in by_id.values()
        if i["type"] in (counting_types if counting_types is not None else {"story", "task", "bug"})
        and not labels.intersection(i.get("labels", []))
    }
    roots = {}
    for key, item in eligible.items():
        parent, seen, has_ancestor = item.get("parent_id"), {key}, False
        while parent in by_id:
            if parent in seen:
                raise ValueError("parent cycle at " + key)
            seen.add(parent)
            has_ancestor |= parent in eligible
            parent = by_id[parent].get("parent_id")
        if not has_ancestor:
            roots[key] = item
    eligible = roots
    first = {}
    for event in unique_events(events):
        if (
            event["type"] != "accepted"
            or event.get("verification") != "verified"
            or not event.get("evidence")
            or event["item"] not in eligible
        ):
            continue
        at = instant(event["at"])
        key = event["item"]
        if key not in first or (at, event["id"]) < (instant(first[key]["at"]), first[key]["id"]):
            first[key] = event
    return [
        {
            "item": eligible[key],
            "event": event,
            "primary": event.get("primary") if event.get("primary_verified") else None,
        }
        for key, event in sorted(first.items())
        if start <= instant(event["at"]) < end
    ]
