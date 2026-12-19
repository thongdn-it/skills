"""Calendar and fiscal reporting windows in the workspace timezone."""

from datetime import date, datetime, time
from zoneinfo import ZoneInfo

from taskrudder_core.cohorts import unique_events


def _month(year: int, month: int, offset: int) -> date:
    total = year * 12 + month - 1 + offset
    return date(total // 12, total % 12 + 1, 1)


def window(
    day: date, period: str, timezone: str, fiscal_start: int = 1
) -> tuple[datetime, datetime]:
    if not 1 <= fiscal_start <= 12 or period not in ("month", "quarter", "year"):
        raise ValueError("invalid fiscal calendar")
    if period == "month":
        start, end = day.replace(day=1), _month(day.year, day.month, 1)
    else:
        fiscal_year = day.year if day.month >= fiscal_start else day.year - 1
        offset = (day.month - fiscal_start) % 12
        size = 3 if period == "quarter" else 12
        start = _month(fiscal_year, fiscal_start, (offset // size) * size)
        end = _month(start.year, start.month, size)
    zone = ZoneInfo(timezone)
    return datetime.combine(start, time.min, zone), datetime.combine(end, time.min, zone)


def aggregate_events(periods: list[list[dict]]) -> list[dict]:
    return unique_events([event for period in periods for event in period])


def aggregate_ratio(counts: list[tuple[int, int]]) -> float | None:
    numerator = sum(n for n, _ in counts)
    denominator = sum(d for _, d in counts)
    return numerator / denominator if denominator else None
