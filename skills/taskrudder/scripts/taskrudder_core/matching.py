"""Recommend only from declared capabilities and evidenced availability."""

from taskrudder_core.cohorts import instant


def match_demand(demand: dict, actors: list[dict]) -> dict:
    start, end = instant(demand["start"]), instant(demand["end"])
    required = set(demand.get("capabilities", []))
    if start >= end or not required:
        raise ValueError("positive demand window and capabilities required")
    candidates, unknown, unavailable = [], [], []
    seen = set()
    for actor in actors:
        key = actor["id"]
        if key in seen:
            raise ValueError("duplicate actor")
        seen.add(key)
        declared = {
            c["name"]: c["evidence"]
            for c in actor.get("capabilities", [])
            if c.get("name") and c.get("evidence")
        }
        calendar = actor.get("availability")
        if not declared or calendar is None or not actor.get("calendar_evidence"):
            unknown.append(key)
            continue
        if not required <= declared.keys():
            unavailable.append(key)
            continue
        windows = sorted((instant(w["start"]), instant(w["end"])) for w in calendar)
        covered = start
        for left, right in windows:
            if left >= right:
                raise ValueError("invalid availability window")
            if left <= covered < right:
                covered = right
        if covered < end:
            unavailable.append(key)
            continue
        candidates.append(
            {
                "actor": key,
                "capability_evidence": [declared[k] for k in sorted(required)],
                "availability_evidence": actor["calendar_evidence"],
            }
        )
    return {
        "candidates": candidates,
        "unknown": unknown,
        "unavailable": unavailable,
        "staffing_decision": "human_required",
    }
