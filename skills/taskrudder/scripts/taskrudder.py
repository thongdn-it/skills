"""Offline TaskRudder command line."""

import argparse
import json
from pathlib import Path

from taskrudder_core.cohorts import instant
from taskrudder_core.exports import export_report
from taskrudder_core.reports import build_report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    validate = commands.add_parser("validate", help="validate a JSON record bundle")
    validate.add_argument("file", type=Path)
    report = commands.add_parser("report", help="render a synthetic or local report snapshot")
    report.add_argument("file", type=Path)
    report.add_argument("--format", choices=("json", "markdown", "csv", "html"), default="json")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        if args.command == "validate":
            try:
                from taskrudder_core.validation import validate_bundle
            except ModuleNotFoundError as exc:
                if exc.name != "jsonschema":
                    raise
                print(
                    json.dumps(
                        {
                            "errors": [
                                "Missing jsonschema. Install scripts/requirements.txt "
                                "in the Python environment used for this command."
                            ],
                            "validation": "NOT_RUN",
                        }
                    )
                )
                return 2
            errors = validate_bundle(data)
            print(json.dumps({"valid": not errors, "errors": errors}, ensure_ascii=False))
            return int(bool(errors))
        report = build_report(
            data["items"],
            data["events"],
            instant(data["start"]),
            instant(data["end"]),
            instant(data["as_of"]),
            data["timezone"],
            data["scope"],
            data["sources"],
            data["complete"],
            data.get("baseline"),
            data.get("current"),
            data.get("blockers"),
            data.get("goal"),
            data.get("actions"),
            data.get("revision", 1),
        )
        print(export_report(report, args.format), end="")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"errors": [str(exc)]}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
