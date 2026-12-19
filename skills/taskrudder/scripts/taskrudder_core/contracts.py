"""Host independent contracts. Adapters are supplied by the host."""

from dataclasses import dataclass
from typing import Any, Protocol


@dataclass(frozen=True)
class Record:
    key: str
    locator: str
    version: str
    data: dict[str, Any]


@dataclass(frozen=True)
class Page:
    records: tuple[Record, ...] = ()
    next_cursor: str | None = None
    complete: bool = True
    errors: tuple[str, ...] = ()
    sources: tuple[str, ...] = ()


@dataclass(frozen=True)
class Result:
    outcome: str
    records: tuple[Record, ...] = ()
    complete: bool = False
    errors: tuple[str, ...] = ()
    sources: tuple[str, ...] = ()


@dataclass(frozen=True)
class Plan:
    action: str
    key: str
    data: dict[str, Any]
    expected_version: str | None = None
    evidence: str | None = None
    due_approval: str | None = None


class ConflictError(Exception):
    """The remote version changed or a canonical key already exists."""


class PartialWriteError(Exception):
    """The host reports that only part of a write succeeded."""


class UnsupportedError(Exception):
    """The host cannot provide the required guarded operation."""


class Writer(Protocol):
    """Create must enforce unique keys; update must check the supplied version."""

    def find(self, key: str) -> Result: ...
    def create(self, key: str, data: dict[str, Any]) -> None: ...
    def update(self, locator: str, data: dict[str, Any], expected_version: str) -> None: ...


def collect_pages(fetch, max_pages: int = 100) -> Result:
    """Bound pagination and preserve partial results and source evidence."""
    records, sources, errors = [], [], []
    cursor = None
    seen = set()
    for _ in range(max_pages):
        if cursor in seen:
            errors.append("repeated cursor")
            break
        seen.add(cursor)
        try:
            page: Page = fetch(cursor)
        except (TimeoutError, PermissionError, OSError) as exc:
            errors.append(type(exc).__name__)
            break
        records.extend(page.records)
        sources.extend(page.sources)
        errors.extend(page.errors)
        if not page.complete or page.errors:
            errors.append("page incomplete")
            break
        cursor = page.next_cursor
        if cursor is None:
            return Result("verified", tuple(records), True, (), tuple(sources))
    else:
        errors.append("page limit reached")
    return Result("partial", tuple(records), False, tuple(errors), tuple(sources))
