"""Estimate per-arm sample size for a two-sided binary difference, never launch a test."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

FIELDS = {"baseline_rate", "variant_rate", "alpha", "power", "loss_fraction"}
MAX_SAMPLE_PER_ARM = 10**9


def calculate(data: object) -> dict:
    if not isinstance(data, dict) or set(data) != FIELDS:
        raise ValueError("all five numeric fields are required")
    values = {}
    for field in FIELDS:
        value = data[field]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("parameters must be finite numbers")
        try:
            values[field] = float(value)
        except OverflowError as exc:
            raise ValueError("parameter out of range") from exc
        if not math.isfinite(values[field]):
            raise ValueError("parameters must be finite numbers")
    p0, p1, alpha, power, loss = (
        values[k] for k in ("baseline_rate", "variant_rate", "alpha", "power", "loss_fraction")
    )
    if not (0 < p0 < 1 and 0 < p1 < 1 and abs(p1 - p0) >= 1e-9):
        raise ValueError("rates must be distinct and strictly between zero and one")
    if not (0.001 <= alpha <= 0.2 and 0.5 <= power <= 0.99 and 0 <= loss < 0.9):
        raise ValueError("alpha, power or loss is outside supported range")
    normal = NormalDist()
    mean = (p0 + p1) / 2
    z_alpha, z_power = normal.inv_cdf(1 - alpha / 2), normal.inv_cdf(power)
    numerator = (
        z_alpha * math.sqrt(2 * mean * (1 - mean))
        + z_power * math.sqrt(p0 * (1 - p0) + p1 * (1 - p1))
    ) ** 2
    n = math.ceil(numerator / ((p1 - p0) ** 2))
    enrolled = math.ceil(n / (1 - loss))
    if enrolled > MAX_SAMPLE_PER_ARM:
        raise ValueError("sample size exceeds supported range")
    warnings = []
    if min(n * p0, n * (1 - p0), n * p1, n * (1 - p1)) < 5:
        warnings.append("small expected cell count; normal approximation may be unreliable")
    return {
        "model": "two-independent-proportions-normal-approximation",
        "allocation": "1:1",
        "sides": 2,
        "analyzable_per_arm": n,
        "enroll_per_arm_after_loss_allowance": enrolled,
        "total_enroll": 2 * enrolled,
        "warnings": warnings,
        "experiment_launched": False,
        "approval": "NOT_GRANTED",
        "guaranteed_power": False,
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
    parser.add_argument("assumptions", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(
            args.assumptions.read_text(encoding="utf-8"), object_pairs_hook=unique_object
        )
        output = calculate(data)
    except (OSError, UnicodeError, ValueError, ArithmeticError):
        print("Invalid or unreadable assumptions", file=sys.stderr)
        return 2
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
