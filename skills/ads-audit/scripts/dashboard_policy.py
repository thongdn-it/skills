"""Evaluate dashboard action authorization using caller-supplied evidence."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Scope:
    account: str
    app: str
    environment: str


def authorize(action, target, approved_scope=None, confirmed=False):
    if not all((target.account, target.app, target.environment)):
        return False
    if action in ("read", "inspect"):
        return True  # Caller must already have authorized read access.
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
    if existing_unit == expected_unit:
        return "verified"
    if existing_unit is None:
        return "retry_after_readback"
    return "stop_for_review"


def rollback_plan(current, previous, confirmed):
    if not confirmed or previous is None:
        return None
    return {"expected_current": current, "restore": previous}
