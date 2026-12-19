"""Evaluate a proposed operation against an explicit, scoped grant."""

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class Mode(StrEnum):
    READ_ONLY = "read_only"
    BOUNDED_WRITE = "bounded_write"
    HIGH_RISK = "high_risk"


READ_ACTIONS = frozenset({"discover", "read", "search", "verify"})
WRITE_ACTIONS = frozenset({"create", "update", "comment", "link"})
HIGH_RISK_ACTIONS = frozenset(
    {
        "delete",
        "merge",
        "deploy",
        "start_sprint",
        "close_sprint",
        "production",
        "security",
        "payment",
        "schedule",
    }
)


@dataclass(frozen=True)
class Grant:
    """A grant supplied by a trusted host after authorization is established."""

    resource: str
    actions: frozenset[str]
    issued_at: datetime
    expires_at: datetime
    approved_by: str
    high_risk: bool = False
    targets: frozenset[str] = frozenset()


@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


def authorize(
    mode: Mode, action: str, resource: str, now: datetime, grant: Grant | None = None
) -> Decision:
    """Decide locally. The caller must also enforce connector permissions."""
    if action in READ_ACTIONS:
        return Decision(True, "read operation")
    if action not in WRITE_ACTIONS | HIGH_RISK_ACTIONS:
        return Decision(False, "unknown action")
    if mode == Mode.READ_ONLY:
        return Decision(False, "read only mode")
    if mode not in (Mode.BOUNDED_WRITE, Mode.HIGH_RISK):
        return Decision(False, "unknown mode")
    if grant is None or not grant.approved_by.strip():
        return Decision(False, "explicit grant required")
    if not resource or grant.resource != resource or action not in grant.actions:
        return Decision(False, "outside grant scope")
    times = (now, grant.issued_at, grant.expires_at)
    if any(t.tzinfo is None or t.utcoffset() is None for t in times):
        return Decision(False, "timestamps require offsets")
    if not grant.issued_at <= now < grant.expires_at:
        return Decision(False, "grant is not active")
    if action in HIGH_RISK_ACTIONS and (mode != Mode.HIGH_RISK or not grant.high_risk):
        return Decision(False, "separate high risk approval required")
    return Decision(True, "scoped grant")
