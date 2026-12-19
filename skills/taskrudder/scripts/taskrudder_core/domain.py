"""Validate versioned canonical records without contacting a tracker."""

import json
import re
from datetime import datetime
from importlib.resources import files

from jsonschema import Draft202012Validator, FormatChecker

_SCHEMA = json.loads(
    files("taskrudder_core").joinpath("schemas/domain-v1.json").read_text(encoding="utf-8")
)
_FORMAT = FormatChecker()


@_FORMAT.checks("date-time", raises=(ValueError, TypeError))
def _offset_datetime(value: object) -> bool:
    if not isinstance(value, str):
        return True
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)", value):
        return False
    return datetime.fromisoformat(value).utcoffset() is not None


def validate_record(record: dict) -> None:
    """Raise ValueError for an unknown kind or invalid record."""
    if not isinstance(record, dict):
        raise ValueError("record must be an object")
    kind = record.get("kind")
    if not isinstance(kind, str) or kind not in _SCHEMA["$defs"]:
        raise ValueError("unknown record kind")
    schema = _SCHEMA["$defs"][kind]
    errors = sorted(
        Draft202012Validator(schema, format_checker=_FORMAT).iter_errors(record),
        key=lambda error: str(error.path),
    )
    if errors:
        raise ValueError("; ".join(error.message for error in errors))
    intervals = {
        "report": ("period_start", "period_end"),
        "iteration": ("start", "end"),
        "assignment": ("started_at", "ended_at"),
        "run": ("started_at", "ended_at"),
        "incident": ("started_at", "resolved_at"),
    }
    if kind in intervals:
        start, end = (record[key] for key in intervals[kind])
        if start is not None and end is not None:
            first, last = datetime.fromisoformat(start), datetime.fromisoformat(end)
            if last < first or (kind == "report" and last == first):
                raise ValueError("interval end must follow start")
