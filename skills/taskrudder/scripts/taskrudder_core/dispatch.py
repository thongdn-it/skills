"""Prepare a dispatch brief and use a host action only when available."""

from datetime import datetime

from taskrudder_core.authorization import Grant, Mode, authorize


def dispatch_brief(
    item: str, actor: str, scope: str, context: str, risk: str, expected: str
) -> dict:
    if not all((item, actor, scope, context, risk, expected)):
        raise ValueError("complete dispatch brief required")
    return {
        "item": item,
        "target": actor,
        "scope": scope,
        "context": context,
        "risk": risk,
        "expected": expected,
        "state": "intended",
    }


def dispatch(brief: dict, action, now: datetime, grant: Grant | None) -> dict:
    if action is None:
        return {**brief, "outcome": "unsupported"}
    decision = authorize(Mode.BOUNDED_WRITE, "create", brief["item"], now, grant)
    if not decision.allowed:
        return {**brief, "outcome": "failed", "reason": decision.reason}
    receipt = action(brief)
    if not receipt:
        return {**brief, "outcome": "unknown"}
    return {**brief, "outcome": "reported", "receipt": receipt, "state": "dispatched"}
