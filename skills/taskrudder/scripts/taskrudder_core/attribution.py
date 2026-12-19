"""Attribute outcomes only to verified execution evidence."""

from taskrudder_core.registry import delivery_actor


def attribute(
    item: dict, assignments: list[dict], actors: dict[str, dict], contributions: list[dict]
) -> dict:
    primary = [a for a in assignments if a["role"] == "primary"]
    if len(primary) > 1:
        raise ValueError("multiple primary assignments")
    owner = actors.get(item.get("assignee_id"))
    if owner and owner["actor_type"] != "human":
        raise ValueError("tracker assignee must be human")
    selected = primary[0] if primary else None
    actor = actors.get(selected["actor_id"]) if selected else None
    observed = {
        c["actor_id"]
        for c in contributions
        if isinstance(c, dict)
        and c.get("verification") == "verified"
        and c.get("evidence")
        and c.get("actor_id") in actors
    }
    complete = all(
        isinstance(c, dict)
        and c.get("verification") == "verified"
        and c.get("evidence")
        and c.get("actor_id") in actors
        for c in contributions
    )
    credit = (
        delivery_actor(actor)
        if actor and selected.get("verification") == "verified" and actor["id"] in observed
        else None
    )
    kinds = {actors[a]["actor_type"] for a in observed}
    mode = (
        "hybrid"
        if complete and kinds == {"human", "ai"}
        else next(iter(kinds))
        if complete and len(kinds) == 1
        else "unknown"
    )
    return {
        "accountable": owner["id"] if owner else None,
        "primary_credit": credit,
        "execution_mode": mode,
        "assists": sorted(
            a["actor_id"]
            for a in assignments
            if a["role"] == "assist" and a["actor_id"] in observed
        ),
    }
