"""Record contribution history and preserve first acceptance."""

from copy import deepcopy

from taskrudder_core.cohorts import instant


def handoff(
    history: list[dict], previous: str, next_actor: str, reason: str, at: str, evidence: str
) -> list[dict]:
    if not all((previous, next_actor, reason, at, evidence)) or previous == next_actor:
        raise ValueError("distinct actors, reason, time and evidence required")
    instant(at)
    return [
        *deepcopy(history),
        {
            "type": "handoff",
            "previous": previous,
            "next": next_actor,
            "reason": reason,
            "at": at,
            "evidence": evidence,
        },
    ]


def first_credit(events: list[dict]) -> str | None:
    accepted = [
        e
        for e in events
        if e.get("type") == "accepted" and e.get("verification") == "verified" and e.get("evidence")
    ]
    if not accepted:
        return None
    first = min(accepted, key=lambda e: (instant(e["at"]), e.get("id", "")))
    return first.get("primary") if first.get("primary_verified") is True else None
