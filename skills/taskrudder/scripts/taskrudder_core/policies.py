"""Resolve versioned department policy without granting permissions."""

from copy import deepcopy

from taskrudder_core.config import FIELD_ID, WorkspaceConfig, parse_config

OVERRIDABLE = frozenset({"timezone", "methodology", "roles", "fields"})


def migrate_policy(policy: dict) -> dict:
    """Return a validated current policy, retaining the complete legacy source."""
    if not isinstance(policy, dict) or type(policy.get("version")) is not int:
        raise ValueError("policy version required")
    if policy["version"] == 0:
        if set(policy) - {"version", "workspace", "department_overrides", "evidence"}:
            raise ValueError("unknown legacy policy fields")
        result = {
            "version": 1,
            "defaults": deepcopy(policy.get("workspace")),
            "departments": deepcopy(policy.get("department_overrides", {})),
            "evidence": deepcopy(policy.get("evidence", [])),
            "history": [{"from_version": 0, "source": deepcopy(policy)}],
        }
    elif policy["version"] == 1:
        result = deepcopy(policy)
    else:
        raise ValueError("unsupported policy version")
    validate_policy(result)
    return result


def validate_policy(policy: dict) -> None:
    if set(policy) - {"version", "defaults", "departments", "evidence", "history"}:
        raise ValueError("unknown policy fields")
    if type(policy.get("version")) is not int or policy["version"] != 1:
        raise ValueError("current policy version required")
    parse_config(policy.get("defaults"))
    if not isinstance(policy.get("evidence", []), list) or not isinstance(
        policy.get("history", []), list
    ):
        raise ValueError("evidence and history must be lists")
    departments = policy.get("departments", {})
    if not isinstance(departments, dict):
        raise ValueError("departments must be a table")
    for name, override in departments.items():
        if not isinstance(name, str) or not FIELD_ID.fullmatch(name):
            raise ValueError("invalid department name")
        if not isinstance(override, dict) or set(override) - OVERRIDABLE:
            raise ValueError("department cannot override security or version")
        parse_config(_merge(policy["defaults"], override))


def _merge(defaults: dict, override: dict) -> dict:
    result = deepcopy(defaults)
    for key, value in override.items():
        if key in ("roles", "fields") and isinstance(value, dict):
            result[key] = {**result.get(key, {}), **deepcopy(value)}
        else:
            result[key] = deepcopy(value)
    return result


def resolve_policy(policy: dict, department: str | None = None) -> WorkspaceConfig:
    validate_policy(policy)
    override = policy.get("departments", {}).get(department, {}) if department else {}
    return parse_config(_merge(policy["defaults"], override))
