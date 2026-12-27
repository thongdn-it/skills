"""Validate a redacted audit report and render JSON or Markdown to stdout."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path

SCHEMA = Path(__file__).with_name("report-schema.json")
MARKDOWN_META = re.compile(r"([\\`*_{}\[\]()#!|~])")


def validate(report: object) -> list[str]:
    from jsonschema import Draft202012Validator, FormatChecker

    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    errors = []
    for error in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(report):
        location = "/".join(str(part) for part in error.absolute_path) or "report"
        errors.append(f"{location}: {error.validator}")
    if errors or not isinstance(report, dict):
        return errors
    timestamp = report["created_at"]
    try:
        if not re.fullmatch(
            r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})", timestamp
        ):
            raise ValueError
        if datetime.fromisoformat(timestamp.replace("Z", "+00:00")).tzinfo is None:
            raise ValueError
    except ValueError:
        errors.append("created_at: valid RFC3339 timestamp with timezone required")
    seen = set()
    for finding in report["findings"]:
        if finding["id"] in seen:
            errors.append("findings: duplicate id")
        seen.add(finding["id"])
        if finding["status"] == "VERIFIED" and finding["test"]["status"] != "PASS":
            errors.append("findings: VERIFIED requires test status PASS")

    def blank_strings(value):
        if isinstance(value, str):
            return not value.strip()
        if isinstance(value, list):
            return any(blank_strings(item) for item in value)
        if isinstance(value, dict):
            return any(blank_strings(item) for item in value.values())
        return False

    if blank_strings(report):
        errors.append("report: whitespace-only text is not allowed")
    return errors


def safe_text(value: str) -> str:
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    return MARKDOWN_META.sub(r"\\\1", html.escape(value, quote=True)).replace("\n", "<br>")


def markdown(report: dict) -> str:
    lines = [
        f"# Audit report {safe_text(report['report_id'])}",
        "",
        f"- Created: {safe_text(report['created_at'])}",
        f"- Mode: {safe_text(report['mode'])}",
        "",
        "## Summary",
        "",
        safe_text(report["summary"]),
        "",
        "## Findings",
        "",
    ]
    if report.get("analysis"):
        lines += ["## Analysis", ""]
        for label, value in report["analysis"].items():
            lines += [f"- {safe_text(label)}: {safe_text(value)}"]
        lines.append("")
    if not report["findings"]:
        lines += ["No findings recorded. This is not proof of compliance.", ""]
    for f in report["findings"]:
        lines += [
            f"### {safe_text(f['id'])}: {safe_text(f['title'])}",
            "",
            f"- Severity: {safe_text(f['severity'])}",
            f"- Status: {safe_text(f['status'])}",
            "- Sources:",
        ]
        lines += [
            f"  - {safe_text(source['kind'])}: {safe_text(source['reference'])}"
            for source in f["sources"]
        ]
        lines += ["- Evidence:"]
        lines += [f"  - {safe_text(entry)}" for entry in f["evidence"]]
        lines += [
            f"- Remediation: {safe_text(f['remediation'])}",
            f"- Test: {safe_text(f['test']['status'])} — {safe_text(f['test']['details'])}",
            f"- Rollback: {safe_text(f['rollback'])}",
            "",
        ]
    return "\n".join(lines)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    args = parser.parse_args()
    try:
        report = json.loads(
            args.report.read_text(encoding="utf-8"), object_pairs_hook=unique_object
        )
        errors = validate(report)
    except ModuleNotFoundError as error:
        if error.name != "jsonschema":
            raise
        print(
            "Install dependencies with: python -m pip install -r scripts/requirements.txt",
            file=sys.stderr,
        )
        return 2
    except (OSError, UnicodeError, ValueError):
        print("Could not read report or schema", file=sys.stderr)
        return 2
    if errors:
        print("Invalid report: " + "; ".join(errors[:20]), file=sys.stderr)
        return 1
    print(
        json.dumps(report, indent=2, ensure_ascii=False)
        if args.format == "json"
        else markdown(report)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
