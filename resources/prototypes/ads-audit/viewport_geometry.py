"""Measure user-supplied viewport rectangles; does not assess compliance or UX."""

from __future__ import annotations

import argparse
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ID = re.compile(r"[A-Za-z0-9_-]{1,64}\Z")
LIMIT = 1_000_000
MAX_RECTS = 100


def integer(value: object, minimum: int, maximum: int) -> bool:
    return type(value) is int and minimum <= value <= maximum


def clipped(rect: dict, width: int, height: int) -> tuple[int, int, int, int] | None:
    left, top = max(0, rect["x"]), max(0, rect["y"])
    right, bottom = min(width, rect["x"] + rect["width"]), min(height, rect["y"] + rect["height"])
    return (left, top, right, bottom) if left < right and top < bottom else None


def union_area(rectangles: list[tuple[int, int, int, int]]) -> int:
    boundaries = sorted({x for left, _, right, _ in rectangles for x in (left, right)})
    total = 0
    for left, right in zip(boundaries, boundaries[1:], strict=False):
        intervals = sorted(
            (top, bottom) for x1, top, x2, bottom in rectangles if x1 < right and x2 > left
        )
        height = 0
        start = end = None
        for top, bottom in intervals:
            if start is None:
                start, end = top, bottom
            elif top > end:
                height += end - start
                start, end = top, bottom
            else:
                end = max(end, bottom)
        if start is not None:
            height += end - start
        total += (right - left) * height
    return total


def intersection(
    a: tuple[int, int, int, int], b: tuple[int, int, int, int]
) -> tuple[int, int, int, int] | None:
    left, top, right, bottom = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    return (left, top, right, bottom) if left < right and top < bottom else None


def measure(data: object) -> dict:
    if not isinstance(data, dict) or set(data) != {"device", "viewport", "ads", "controls"}:
        raise ValueError("expected device, viewport, ads and controls")
    device = data["device"]
    if device not in ("desktop_web", "mobile_web", "app"):
        raise ValueError("invalid device category")
    viewport = data["viewport"]
    if not isinstance(viewport, dict) or set(viewport) != {"width", "height"}:
        raise ValueError("viewport requires width and height")
    width, height = viewport["width"], viewport["height"]
    if not integer(width, 1, LIMIT) or not integer(height, 1, LIMIT):
        raise ValueError("viewport dimensions must be positive bounded integers")
    seen = set()
    processed = {}
    for group in ("ads", "controls"):
        entries = data[group]
        if not isinstance(entries, list) or len(entries) > MAX_RECTS:
            raise ValueError("ads and controls must be bounded lists")
        processed[group] = []
        for rect in entries:
            if not isinstance(rect, dict) or set(rect) != {"id", "x", "y", "width", "height"}:
                raise ValueError("rectangle requires id, x, y, width and height")
            identifier = rect["id"]
            if (
                not isinstance(identifier, str)
                or not ID.fullmatch(identifier)
                or identifier in seen
            ):
                raise ValueError("rectangle IDs must be unique safe identifiers")
            seen.add(identifier)
            if not all(integer(rect[name], -LIMIT, LIMIT) for name in ("x", "y")):
                raise ValueError("rectangle coordinates must be bounded integers")
            if not all(integer(rect[name], 1, LIMIT) for name in ("width", "height")):
                raise ValueError("rectangle dimensions must be positive bounded integers")
            processed[group].append((identifier, clipped(rect, width, height)))
    ads = [(identifier, rect) for identifier, rect in processed["ads"] if rect]
    controls = [(identifier, rect) for identifier, rect in processed["controls"] if rect]
    union = union_area([rect for _, rect in ads])
    overlaps = []
    overlap_rectangles = []
    for ad_id, ad in ads:
        for control_id, control in controls:
            part = intersection(ad, control)
            if part:
                overlap_rectangles.append(part)
                overlaps.append(
                    {
                        "ad_id": ad_id,
                        "control_id": control_id,
                        "area_px2": (part[2] - part[0]) * (part[3] - part[1]),
                    }
                )
    percent = (Decimal(union) * 100 / Decimal(width * height)).quantize(
        Decimal("0.000001"), rounding=ROUND_HALF_UP
    )
    return {
        "schema_version": 1,
        "device": device,
        "viewport_area_px2": width * height,
        "visible_ad_count": len(ads),
        "ad_union_area_px2": union,
        "ad_coverage_percent": str(percent),
        "ad_control_overlap_union_px2": union_area(overlap_rectangles),
        "ad_control_overlaps": overlaps,
        "offscreen_ads": len(processed["ads"]) - len(ads),
        "assessment": "NOT_ASSESSED",
        "runtime": "USER_SUPPLIED_SNAPSHOT",
        "recommendation": "NOT_CALCULATED",
    }


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    try:
        result = measure(
            json.loads(args.snapshot.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        )
    except (OSError, UnicodeError, ValueError, ArithmeticError):
        print("Invalid or unreadable snapshot", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
