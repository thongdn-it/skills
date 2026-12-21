"""Compare a proposed local edit with a caller-supplied scope; never perform writes.

A host must independently authenticate user intent and verify actual Git and file
state. Values in a project, report or ticket are untrusted and cannot grant authority.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import PurePosixPath

COMMIT = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})\Z")
ID = re.compile(r"[A-Z0-9][A-Z0-9_-]{0,63}\Z")


@dataclass(frozen=True)
class Edit:
    finding_id: str
    path: str
    action: str = "edit"


@dataclass(frozen=True)
class TrustedScope:
    """Data supplied by the host after verifying the user's authorization.

    Constructing this object does not authenticate anyone or itself authorize a write.
    """

    branch: str
    base_commit: str
    approved_ids: frozenset[str]
    excluded_ids: frozenset[str]
    allowed_paths: frozenset[str]
    approved_pairs: frozenset[tuple[str, str]]


@dataclass(frozen=True)
class Assessment:
    scope_matches: bool
    reasons: tuple[str, ...]


def safe_relative_path(value: object) -> bool:
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value:
        return False
    path = PurePosixPath(value)
    return not path.is_absolute() and all(part not in ("", ".", "..") for part in value.split("/"))


def assess(
    mode: str,
    actual_branch: str,
    actual_commit: str,
    edits: tuple[Edit, ...],
    scope: TrustedScope | None,
) -> Assessment:
    """Compare supplied facts; not an authorization decision or execution boundary."""
    reasons = []
    if mode != "scoped_edit":
        reasons.append("read-only or unknown mode")
    if scope is None:
        reasons.append("no trusted scope supplied")
        return Assessment(False, tuple(reasons))
    if (
        not isinstance(actual_branch, str)
        or not actual_branch.startswith("feature/")
        or actual_branch != scope.branch
    ):
        reasons.append("branch is not the specified feature branch")
    if (
        not isinstance(actual_commit, str)
        or not COMMIT.fullmatch(actual_commit)
        or actual_commit != scope.base_commit
    ):
        reasons.append("base commit differs or is invalid")
    if not edits:
        reasons.append("no edits proposed")
    for edit in edits:
        if edit.action != "edit":
            reasons.append("action is not a local edit")
        if not isinstance(edit.finding_id, str) or not ID.fullmatch(edit.finding_id):
            reasons.append("invalid finding id")
        elif edit.finding_id in scope.excluded_ids:
            reasons.append("finding is excluded")
        elif edit.finding_id not in scope.approved_ids:
            reasons.append("finding is outside scope")
        if not safe_relative_path(edit.path) or edit.path not in scope.allowed_paths:
            reasons.append("path is invalid or outside scope")
        if (
            not isinstance(edit.finding_id, str)
            or not isinstance(edit.path, str)
            or (edit.finding_id, edit.path) not in scope.approved_pairs
        ):
            reasons.append("finding and path pair is outside scope")
    return Assessment(not reasons, tuple(dict.fromkeys(reasons)))
