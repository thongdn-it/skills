"""Confluence page planning and version guarded host updates."""

from datetime import datetime
from urllib.parse import urlsplit

from taskrudder_core.authorization import Grant, Mode, authorize
from taskrudder_core.contracts import Result
from taskrudder_core.tracker import Host


def _page_link(page: dict) -> str | None:
    value = page.get("url")
    if not isinstance(value, str):
        return None
    try:
        parsed = urlsplit(value)
        if (
            parsed.scheme == "https"
            and parsed.hostname
            and not parsed.username
            and not parsed.password
        ):
            return value
    except ValueError:
        pass
    return None


def _verified_page(page: dict, key: str, body: str) -> bool:
    return bool(
        page.get("key") == key
        and page.get("body") == body
        and page.get("id")
        and page.get("version")
        and _page_link(page)
    )


def create_page(host: Host, key: str, body: str, now: datetime, grant: Grant | None) -> dict:
    """Create a scoped page only when the host guarantees canonical uniqueness."""
    decision = authorize(Mode.BOUNDED_WRITE, "create", key, now, grant)
    if not decision.allowed:
        return {"outcome": "failed", "reason": decision.reason}
    if not key or not body:
        return {"outcome": "failed", "reason": "key and body required"}
    if not {"confluence.find", "confluence.create_unique"} <= host.capabilities.operations:
        return {"outcome": "unsupported", "draft": body}
    try:
        found = host.call("confluence.find", key=key)
    except (TimeoutError, PermissionError, OSError):
        return {"outcome": "unknown", "reason": "page lookup unavailable", "draft": body}
    if not found.get("complete"):
        return {"outcome": "partial", "draft": body}
    pages = found.get("pages", [])
    if pages:
        if len(pages) == 1 and _verified_page(pages[0], key, body):
            return {
                "outcome": "verified",
                "page": pages[0]["id"],
                "version": pages[0]["version"],
                "url": _page_link(pages[0]),
            }
        return {"outcome": "conflict", "draft": body}
    try:
        response = host.call("confluence.create_unique", key=key, body=body)
        for outcome in ("conflict", "partial", "denied"):
            if isinstance(response, dict) and response.get(outcome):
                return {"outcome": "failed" if outcome == "denied" else outcome, "draft": body}
    except PermissionError:
        return {"outcome": "failed", "reason": "permission denied", "draft": body}
    except (TimeoutError, OSError):
        pass
    try:
        check = host.call("confluence.find", key=key)
    except (TimeoutError, PermissionError, OSError):
        return {"outcome": "unknown", "reason": "readback unavailable", "draft": body}
    pages = check.get("pages", [])
    if check.get("complete") and len(pages) == 1 and _verified_page(pages[0], key, body):
        return {
            "outcome": "verified",
            "page": pages[0]["id"],
            "version": pages[0]["version"],
            "url": _page_link(pages[0]),
        }
    return {"outcome": "unknown", "reason": "readback did not confirm creation", "draft": body}


def update_page(
    host: Host, key: str, body: str, expected_version: str, now: datetime, grant: Grant | None
) -> dict:
    decision = authorize(Mode.BOUNDED_WRITE, "update", key, now, grant)
    if not decision.allowed:
        return {"outcome": "failed", "reason": decision.reason}
    if not {"confluence.find", "confluence.update_versioned"} <= host.capabilities.operations:
        return {"outcome": "unsupported", "draft": body}
    if not expected_version:
        return {"outcome": "conflict", "draft": body}
    try:
        page = host.call("confluence.find", key=key)
    except (TimeoutError, PermissionError, OSError):
        return {"outcome": "unknown", "reason": "page lookup unavailable", "draft": body}
    if not page.get("complete") or len(page.get("pages", [])) != 1:
        return {"outcome": "partial", "reason": "canonical page unresolved", "draft": body}
    current = page["pages"][0]
    if current.get("key") != key or not current.get("id") or not _page_link(current):
        return {"outcome": "conflict", "reason": "page identity mismatch", "draft": body}
    if current.get("version") != expected_version:
        return {"outcome": "conflict", "draft": body}
    if current.get("body") == body:
        return {
            "outcome": "verified",
            "page": current["id"],
            "version": current["version"],
            "url": _page_link(current),
        }
    try:
        response = host.call(
            "confluence.update_versioned",
            page_id=current["id"],
            expected_version=expected_version,
            body=body,
        )
        for outcome in ("conflict", "partial", "denied"):
            if isinstance(response, dict) and response.get(outcome):
                return {"outcome": "failed" if outcome == "denied" else outcome, "draft": body}
    except PermissionError:
        return {"outcome": "failed", "reason": "permission denied", "draft": body}
    except (TimeoutError, OSError):
        # A timed-out update may have succeeded. Read back before any retry.
        pass
    try:
        check = host.call("confluence.find", key=key)
    except (TimeoutError, PermissionError, OSError):
        return {"outcome": "unknown", "reason": "readback unavailable", "draft": body}
    pages = check.get("pages", [])
    if (
        check.get("complete")
        and len(pages) == 1
        and _verified_page(pages[0], key, body)
        and pages[0].get("id") == current["id"]
        and pages[0].get("version") != expected_version
    ):
        return {
            "outcome": "verified",
            "page": pages[0]["id"],
            "version": pages[0]["version"],
            "url": _page_link(pages[0]),
        }
    return {"outcome": "unknown", "reason": "readback did not confirm update", "draft": body}


def find_page(host: Host, key: str) -> Result | dict:
    missing = host.capabilities.require("confluence.find")
    return missing if missing else host.call("confluence.find", key=key)
