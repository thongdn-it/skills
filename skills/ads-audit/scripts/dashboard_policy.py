"""Evaluate dashboard action authorization using caller-supplied evidence."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Scope:
    account: str
    app: str
    environment: str


def authorize(action, target, approved_scope=None, confirmed=False):
    if not isinstance(target, Scope) or not all(
        isinstance(value, str) and value.strip()
        for value in (target.account, target.app, target.environment)
    ):
        return False
    if action in ("read", "inspect"):
        # Caller must already have authorized read access.
        return approved_scope is None or target == approved_scope
    if action == "identity":
        return False
    if action == "create_unit":
        return target == approved_scope
    if action in ("register_referral", "submit_review", "enable_live", "delete_unit",
                  "change_live", "rollback"):
        return target == approved_scope and confirmed
    return False


def after_timeout(existing_unit, expected_unit):
    """Read back a timed-out create before deciding whether to retry."""
    if not expected_unit:
        return "stop_for_review"
    if existing_unit == expected_unit:
        return "verified"
    if existing_unit is None:
        return "retry_after_readback"
    return "stop_for_review"


def rollback_plan(current, previous, confirmed):
    if not confirmed or previous is None:
        return None
    return {"expected_current": current, "restore": previous}
