"""Compare static scanner evidence with synthetic fixture expectations."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

SCANNER = Path(__file__).with_name("scan_signals.py")
DEFAULT_FIXTURES = Path(__file__).resolve().parents[3] / "tests/fixtures/ads-audit"


def score(expected: set[tuple[str, str, int]], actual: set[tuple[str, str, int]]) -> dict:
    counts = defaultdict(lambda: {"tp": 0, "fp": 0, "fn": 0})
    for kind, _file, _line in expected & actual:
        counts[kind]["tp"] += 1
    for kind, _file, _line in actual - expected:
        counts[kind]["fp"] += 1
    for kind, _file, _line in expected - actual:
        counts[kind]["fn"] += 1
    return dict(sorted(counts.items()))


def evaluate(fixtures: Path) -> dict:
    root = fixtures.resolve()
    data = json.loads((root / "expectations.json").read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("cases"), list):
        raise ValueError("unsupported fixture manifest")
    expected = set()
    actual = set()
    cases = data["cases"]
    if not cases:
        raise ValueError("fixture manifest is empty")
    ids = set()
    for case in cases:
        case_id = case["id"]
        if case_id in ids:
            raise ValueError("duplicate fixture case")
        ids.add(case_id)
        case_root = (root / case["root"]).resolve()
        if not case_root.is_dir() or not case_root.is_relative_to(root):
            raise ValueError("fixture root missing or outside catalog")
        result = subprocess.run(
            [sys.executable, str(SCANNER), str(case_root)],
            text=True,
            capture_output=True,
            check=True,
        )
        output = json.loads(result.stdout)
        if output["warnings"]:
            raise ValueError("scanner skipped or could not read fixture files")
        for entry in case["expected_signals"]:
            expected.add((entry["kind"], f"{case_id}/{entry['file']}", entry["line"]))
        for entry in output["signals"]:
            actual.add((entry["kind"], f"{case_id}/{entry['file']}", entry["line"]))
    groups = score(expected, actual)
    return {
        "cases": len(cases),
        "groups": groups,
        "scope": "curated synthetic source signals only; not a real-world accuracy estimate",
        "runtime": "UNKNOWN",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixtures", nargs="?", type=Path, default=DEFAULT_FIXTURES)
    args = parser.parse_args()
    try:
        result = evaluate(args.fixtures)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(json.dumps({"error": type(exc).__name__}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return int(any(group["fp"] or group["fn"] for group in result["groups"].values()))


if __name__ == "__main__":
    raise SystemExit(main())
