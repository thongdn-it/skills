"""Generate local TaskRudder drafts and compare reports without tracker writes."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from render_report import unique_object, validate

PROJECT_ID = re.compile(r"[a-z][a-z0-9._-]*:[A-Za-z0-9][A-Za-z0-9._:/-]*\Z")


def load_report(path: Path) -> dict:
    report = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    errors = validate(report)
    if errors:
        raise ValueError("invalid report: " + "; ".join(errors[:20]))
    return report


def drafts(report: dict, project_id: str) -> dict:
    if not PROJECT_ID.fullmatch(project_id):
        raise ValueError("invalid project ID")
    errors = validate(report)
    if errors:
        raise ValueError("invalid report: " + "; ".join(errors[:20]))
    items, links = [], []
    for finding in report["findings"]:
        finding_id = finding["id"]
        item_id = f"ads:{project_id.encode('utf-8').hex()}/{finding_id}"
        items.append(
            {
                "schema_version": "1.0",
                "kind": "work_item",
                "id": item_id,
                "title": f"Review audit finding {finding_id}",
                "project_id": project_id,
                "type": "task",
                "parent_id": None,
                "goal": "Review the audit finding and decide on an authorized response.",
                "scope": f"Review finding {finding_id} in the source audit report.",
                "acceptance_criteria": [
                    "Review evidence and applicability with an authorized person.",
                    "Obtain required authorization before making changes.",
                    "Re-audit the same finding and record evidence.",
                    "Obtain human acceptance of the outcome.",
                ],
                "status": "backlog",
                "commitment": "not-committed",
                "assignee_id": None,
                "dependencies": [],
            }
        )
        links.append(
            {
                "finding_id": finding_id,
                "project_id": project_id,
                "work_item_id": item_id,
                "source_report_id": report["report_id"],
                "reported_status": finding["status"],
            }
        )
    return {"work_items": items, "links": links}


def compare(previous: dict, current: dict) -> dict:
    for report in (previous, current):
        errors = validate(report)
        if errors:
            raise ValueError("invalid report: " + "; ".join(errors[:20]))
    before = {finding["id"]: finding["status"] for finding in previous["findings"]}
    after = {finding["id"]: finding["status"] for finding in current["findings"]}
    results = []
    for finding_id in sorted(before.keys() | after.keys()):
        state = (
            "PRESENT_REVIEW_REQUIRED"
            if finding_id in before and finding_id in after
            else "NEW_REVIEW_REQUIRED"
            if finding_id in after
            else "NOT_OBSERVED_NOT_RESOLVED"
        )
        results.append(
            {
                "finding_id": finding_id,
                "previous_status": before.get(finding_id),
                "current_status": after.get(finding_id),
                "assessment": state,
            }
        )
    return {
        "previous_report_id": previous["report_id"],
        "current_report_id": current["report_id"],
        "findings": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    draft_parser = sub.add_parser("draft")
    draft_parser.add_argument("report", type=Path)
    draft_parser.add_argument("project_id")
    compare_parser = sub.add_parser("compare")
    compare_parser.add_argument("previous", type=Path)
    compare_parser.add_argument("current", type=Path)
    args = parser.parse_args()
    try:
        result = (
            drafts(load_report(args.report), args.project_id)
            if args.command == "draft"
            else compare(load_report(args.previous), load_report(args.current))
        )
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Cannot produce handoff: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
