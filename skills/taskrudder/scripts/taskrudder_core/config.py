"""Load and validate local workspace policy from TOML."""

import re
import tomllib
from dataclasses import dataclass
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

DEFAULT_PATH = Path(".taskrudder/workspace.toml")
FIELD_NAMES = frozenset(
    {
        "title",
        "status",
        "assignee",
        "description",
        "priority",
        "labels",
        "due_date",
        "actual_start",
        "actual_end",
        "acceptance_criteria",
        "dependencies",
    }
)
ROLE_NAMES = frozenset({"accountable", "primary", "reviewer", "approver", "assist"})
FIELD_ID = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")


@dataclass(frozen=True)
class WorkspaceConfig:
    timezone: str
    methodology: str
    roles: dict[str, tuple[str, ...]]
    fields: dict[str, str]


def load_config(path: Path | None = None) -> WorkspaceConfig:
    """Load a private policy, or safe defaults when the default file is absent."""
    if path is None:
        if not DEFAULT_PATH.exists():
            return WorkspaceConfig("UTC", "generic", {}, {})
        path = DEFAULT_PATH
    with path.open("rb") as stream:
        data = tomllib.load(stream)
    return parse_config(data)


def parse_config(data: dict) -> WorkspaceConfig:
    if not isinstance(data, dict):
        raise ValueError("configuration must be a table")
    unknown = set(data) - {"version", "timezone", "methodology", "roles", "fields"}
    if unknown:
        raise ValueError(f"unknown configuration keys: {sorted(unknown)}")
    if type(data.get("version")) is not int or data["version"] != 1:
        raise ValueError("configuration version must be 1")
    timezone = data.get("timezone", "UTC")
    if not isinstance(timezone, str):
        raise ValueError("timezone must be a zone name")
    try:
        ZoneInfo(timezone)
    except (ValueError, ZoneInfoNotFoundError) as exc:
        raise ValueError(f"unknown timezone: {timezone}") from exc
    methodology = data.get("methodology", "generic")
    if methodology not in ("generic", "scrum", "kanban"):
        raise ValueError("unsupported methodology")
    roles = data.get("roles", {})
    fields = data.get("fields", {})
    if not isinstance(roles, dict) or set(roles) - ROLE_NAMES:
        raise ValueError("invalid role mapping")
    for name, members in roles.items():
        if (
            not isinstance(members, list)
            or not members
            or any(not isinstance(m, str) or not FIELD_ID.fullmatch(m) for m in members)
            or len(set(members)) != len(members)
        ):
            raise ValueError(f"invalid members for role {name}")
    if not isinstance(fields, dict) or set(fields) - FIELD_NAMES:
        raise ValueError("invalid canonical field mapping")
    if any(not isinstance(v, str) or not FIELD_ID.fullmatch(v) for v in fields.values()):
        raise ValueError("invalid tracker field ID")
    if len(set(fields.values())) != len(fields):
        raise ValueError("tracker field IDs must be unique")
    return WorkspaceConfig(timezone, methodology, {k: tuple(v) for k, v in roles.items()}, fields)
