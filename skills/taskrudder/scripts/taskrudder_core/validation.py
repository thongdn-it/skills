"""Validate a self-contained set of records and their relationships."""

from datetime import datetime

from taskrudder_core.domain import validate_record

ACTIVE = {"ready", "in_progress", "review", "done", "accepted_done"}


def _overlap(a: dict, b: dict) -> bool:
    def time(value):
        return datetime.fromisoformat(value) if value else None

    a_start, a_end = time(a["started_at"]), time(a["ended_at"])
    b_start, b_end = time(b["started_at"]), time(b["ended_at"])
    return not (
        (a_end and b_start and a_end <= b_start) or (b_end and a_start and b_end <= a_start)
    )


def validate_bundle(records: object) -> list[str]:
    """Return deterministic errors. References to actors and items must be in the bundle."""
    if not isinstance(records, list):
        return ["bundle must be a JSON array"]
    errors = []
    by_id = {}
    valid = []
    for index, record in enumerate(records):
        try:
            validate_record(record)
        except (ValueError, TypeError) as exc:
            errors.append(f"[{index}] {exc}")
            continue
        key = record["id"]
        if key in by_id:
            errors.append(f"[{index}] duplicate ID {key}")
            continue
        by_id[key] = record
        valid.append((index, record))
    primary = {}
    for index, record in valid:
        kind = record["kind"]
        if kind == "actor":
            family, instance = record["family"], record["instance"]
            if record["actor_type"] == "human" and any(
                record.get(k) is not None for k in ("family", "instance", "model")
            ):
                errors.append(f"[{index}] human actor cannot have AI identity fields")
            if instance and (not family or not instance.startswith(family + "-")):
                errors.append(f"[{index}] instance must match its declared family")
        if kind == "work_item":
            if record["status"] in ACTIVE and not record["acceptance_criteria"]:
                errors.append(f"[{index}] active item requires acceptance criteria")
            if record["commitment"] == "committed":
                if (
                    not record["assignee_id"]
                    or not record.get("due_date")
                    or not record.get("due_approval_id")
                ):
                    errors.append(f"[{index}] committed item needs owner, due date and approval")
            owner = by_id.get(record["assignee_id"])
            if record["assignee_id"] and (
                not owner or owner["kind"] != "actor" or owner["actor_type"] != "human"
            ):
                errors.append(f"[{index}] assignee must reference a human actor")
        if kind in {"assignment", "run"}:
            actor, item = by_id.get(record["actor_id"]), by_id.get(record["item_id"])
            if not actor or actor["kind"] != "actor":
                errors.append(f"[{index}] actor reference does not resolve")
            if not item or item["kind"] != "work_item":
                errors.append(f"[{index}] item reference does not resolve")
        if kind == "assignment" and record["role"] == "primary":
            previous = primary.setdefault(record["item_id"], [])
            if any(_overlap(record, other) for other in previous):
                errors.append(f"[{index}] overlapping primary assignment")
            previous.append(record)
    return errors
