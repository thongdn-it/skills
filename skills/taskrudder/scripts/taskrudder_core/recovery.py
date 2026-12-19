"""Apply a scoped plan once and reconcile ambiguous results through readback."""

from datetime import datetime

from taskrudder_core.authorization import Grant, Mode, authorize
from taskrudder_core.contracts import (
    ConflictError,
    PartialWriteError,
    Plan,
    Result,
    UnsupportedError,
    Writer,
)


def _matches(result: Result, plan: Plan) -> bool:
    return (
        result.outcome == "verified"
        and result.complete
        and len(result.records) == 1
        and result.records[0].key == plan.key
        and all(
            k in result.records[0].data and result.records[0].data[k] == v
            for k, v in plan.data.items()
        )
    )


def _with_evidence(result: Result, plan: Plan) -> Result:
    refs = tuple(ref for ref in (plan.evidence, plan.due_approval) if ref)
    return Result(
        result.outcome, result.records, result.complete, result.errors, result.sources + refs
    )


def apply_plan(
    adapter: Writer, plan: Plan, mode: Mode, now: datetime, grant: Grant | None
) -> Result:
    if plan.action not in ("create", "update") or not plan.key:
        return Result("failed", errors=("invalid plan",))
    if "status" in plan.data:
        status = plan.data["status"]
        if status not in {"backlog", "ready", "in_progress", "review", "cancelled"}:
            return Result("failed", errors=("human acceptance or canonical status required",))
        if status == "in_progress" and not plan.evidence:
            return Result("failed", errors=("start or reopen evidence required",))
    if {"actual_start", "actual_end", "due_date"}.intersection(plan.data) and not plan.evidence:
        return Result("failed", errors=("date changes require evidence",))
    if "due_date" in plan.data and not plan.due_approval:
        return Result("failed", errors=("due date changes require approval",))
    decision = authorize(mode, plan.action, plan.key, now, grant)
    if not decision.allowed:
        return Result("failed", errors=(decision.reason,))
    for field in ("assignee", "assignee_id"):
        target = plan.data.get(field)
        if target is not None and (grant is None or target not in grant.targets):
            return Result("failed", errors=("assignee outside grant scope",))
    try:
        before = adapter.find(plan.key)
    except (TimeoutError, PermissionError, OSError):
        return Result("unknown", errors=("preflight unavailable",))
    if not before.complete or before.outcome != "verified":
        return Result("partial", before.records, False, ("incomplete preflight",), before.sources)
    if len(before.records) > 1:
        return Result(
            "conflict", before.records, True, ("duplicate canonical key",), before.sources
        )
    if before.records and before.records[0].key != plan.key:
        return Result("conflict", errors=("canonical key mismatch",))
    if _matches(before, plan):
        return _with_evidence(before, plan)
    if plan.action == "create" and before.records:
        return Result("conflict", before.records, True, ("key already exists",), before.sources)
    if plan.action == "update" and (
        not before.records
        or not plan.expected_version
        or before.records[0].version != plan.expected_version
    ):
        return Result("conflict", before.records, True, ("version mismatch",), before.sources)
    try:
        if plan.action == "create":
            adapter.create(plan.key, plan.data)
        else:
            adapter.update(before.records[0].locator, plan.data, plan.expected_version)
    except ConflictError:
        return Result("conflict", before.records, True, ("concurrent change",), before.sources)
    except PartialWriteError:
        return Result("partial", before.records, False, ("partial write; inspect before retry",))
    except UnsupportedError:
        return Result("unsupported", errors=("guarded write unavailable",))
    except PermissionError:
        return Result("failed", errors=("permission denied",))
    except (TimeoutError, OSError):
        # A timeout can occur after the remote operation succeeded. Never repeat it here.
        pass
    try:
        after = adapter.find(plan.key)
    except (TimeoutError, PermissionError, OSError):
        return Result("unknown", errors=("readback unavailable; recheck before retry",))
    if _matches(after, plan):
        return _with_evidence(after, plan)
    return Result(
        "partial" if after.complete else "unknown",
        after.records,
        False,
        ("readback does not confirm plan; recheck before retry",),
        after.sources,
    )
