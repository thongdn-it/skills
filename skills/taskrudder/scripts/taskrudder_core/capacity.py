"""Compare planned assignments without inferring effort from status."""

from datetime import datetime


def capacity_report(assignments: list[dict], available: dict[str, float | None]) -> dict:
    by_actor = {}
    for a in assignments:
        by_actor.setdefault(a["actor"], []).append(a)
    result = {}
    for actor, work in sorted(by_actor.items()):
        overlaps = []
        for i, first in enumerate(work):
            for second in work[i + 1 :]:
                a, b = first.get("start"), first.get("end")
                c, d = second.get("start"), second.get("end")
                if (
                    all((a, b, c, d))
                    and datetime.fromisoformat(a) < datetime.fromisoformat(d)
                    and datetime.fromisoformat(c) < datetime.fromisoformat(b)
                ):
                    overlaps.append([first["item"], second["item"]])
        hours = [w.get("hours") for w in work]
        planned = sum(hours) if all(h is not None for h in hours) else None
        capacity = available.get(actor)
        result[actor] = {
            "capacity": capacity,
            "planned": planned,
            "overlaps": overlaps,
            "over_capacity": planned > capacity
            if planned is not None and capacity is not None
            else None,
        }
    return result
