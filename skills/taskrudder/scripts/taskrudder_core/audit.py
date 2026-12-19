"""Validate and deduplicate event history in memory."""

import json
from copy import deepcopy

from taskrudder_core.domain import validate_record


def event_history(events: list[dict]) -> list[dict]:
    """Keep first occurrences and corrections in input order. Reject conflicting IDs."""
    by_id: dict[str, dict] = {}
    fingerprints: dict[str, str] = {}
    for event in events:
        validate_record(event)
        if event["kind"] != "event":
            raise ValueError("expected an event")
        try:
            fingerprint = json.dumps(event, sort_keys=True, allow_nan=False, separators=(",", ":"))
        except (TypeError, ValueError) as exc:
            raise ValueError("event must be JSON serializable") from exc
        event_id = event["id"]
        if event_id in by_id:
            if fingerprints[event_id] != fingerprint:
                raise ValueError(f"conflicting event ID: {event_id}")
            continue
        original = event["correction_of"]
        if original is not None:
            if original not in by_id:
                raise ValueError(f"correction references missing event: {original}")
            if by_id[original]["entity_id"] != event["entity_id"]:
                raise ValueError("correction must refer to the same entity")
        changes = event["payload"].get("changes", [])
        if not isinstance(changes, list) or any(
            not isinstance(change, dict)
            or set(change) != {"field", "before", "after"}
            or not isinstance(change["field"], str)
            or not change["field"]
            for change in changes
        ):
            raise ValueError("changes must contain field, before and after")
        by_id[event_id] = deepcopy(event)
        fingerprints[event_id] = fingerprint
    return list(by_id.values())
