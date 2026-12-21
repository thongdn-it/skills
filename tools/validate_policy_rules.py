"""Validate the shape of draft ad policy records, not their legal correctness."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

REQUIRED_TEXT = (
    "id",
    "subject",
    "region",
    "condition",
    "exceptions",
    "detection",
    "remediation",
    "limitations",
)
FIELDS = set(REQUIRED_TEXT) | {"status", "official_url", "effective_on", "last_checked"}
RULE_ID = re.compile(r"[A-Z0-9]+(?:-[A-Z0-9]+)*\Z")


def is_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def validate(records: object) -> list[str]:
    if not isinstance(records, list) or not records:
        return ["rules must be a nonempty array"]
    errors = []
    seen = set()
    for index, rule in enumerate(records):
        prefix = f"rule {index + 1}"
        if not isinstance(rule, dict):
            errors.append(f"{prefix}: expected object")
            continue
        if set(rule) != FIELDS:
            errors.append(f"{prefix}: missing or unknown fields")
        for field in REQUIRED_TEXT:
            if not isinstance(rule.get(field), str) or not rule[field].strip():
                errors.append(f"{prefix}: {field} must be nonempty text")
        identifier = rule.get("id")
        if isinstance(identifier, str):
            if not RULE_ID.fullmatch(identifier):
                errors.append(f"{prefix}: invalid id")
            if identifier in seen:
                errors.append(f"{prefix}: duplicate id {identifier}")
            seen.add(identifier)
        status = rule.get("status")
        if status not in ("VERIFIED", "UNVERIFIED"):
            errors.append(f"{prefix}: invalid status")
        source = rule.get("official_url")
        if source is not None:
            try:
                parsed = urlsplit(source) if isinstance(source, str) else None
                valid_source = parsed and parsed.scheme == "https" and bool(parsed.hostname)
            except ValueError:
                valid_source = False
            if not valid_source:
                errors.append(f"{prefix}: official_url must be an HTTPS URL or null")
        for field in ("effective_on", "last_checked"):
            if rule.get(field) is not None and not is_date(rule[field]):
                errors.append(f"{prefix}: {field} must be an ISO date or null")
        if status == "VERIFIED" and not (
            source and rule.get("effective_on") and rule.get("last_checked")
        ):
            errors.append(f"{prefix}: verified rules require a source and both dates")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "rules",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "resources/policy/ads/rules.json",
    )
    args = parser.parse_args()
    try:
        errors = validate(json.loads(args.rules.read_text(encoding="utf-8")))
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Cannot read rules: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Policy record structure OK; factual and legal verification is separate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
