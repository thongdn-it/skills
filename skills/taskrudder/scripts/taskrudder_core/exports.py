"""Render one report consistently as JSON, Markdown or safe CSV."""

import csv
import io
import json
from html import escape


def safe_cell(value) -> str:
    text = str(value) if value is not None else ""
    if isinstance(value, str) and (
        text.startswith(("\t", "\r", "\n")) or text.lstrip().startswith(("=", "+", "-", "@"))
    ):
        return "'" + text
    return text


def export_report(report: dict, format: str) -> str:
    if format == "json":
        return json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    totals = sorted(report["totals"].items())
    if format == "html":
        rows = "".join(
            "<tr><th>" + escape(str(key)) + "</th><td>" + escape(str(value)) + "</td></tr>"
            for key, value in totals
        )
        title = escape("Report " + str(report["report_id"]))
        status = escape(
            "Complete: "
            + str(report["complete"])
            + " · Schema: "
            + str(report.get("schema_version", ""))
            + " · Revision: "
            + str(report.get("revision", 1))
        )
        return (
            '<!doctype html><html lang="en"><meta charset="utf-8">'
            "<title>"
            + title
            + "</title><main><h1>"
            + title
            + "</h1><p>"
            + status
            + "</p><table><thead><tr><th>Metric</th><th>Value</th></tr></thead><tbody>"
            + rows
            + "</tbody></table></main></html>\n"
        )
    if format == "csv":
        out = io.StringIO(newline="")
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["schema_version", "report_id", "revision", "complete", "metric", "value"])
        for key, value in totals:
            writer.writerow(
                [
                    safe_cell(report["schema_version"]),
                    safe_cell(report["report_id"]),
                    safe_cell(report.get("revision", 1)),
                    safe_cell(report["complete"]),
                    safe_cell(key),
                    safe_cell(value),
                ]
            )
        return out.getvalue()
    if format == "markdown":
        lines = [
            "# Report " + str(report["report_id"]),
            "",
            "Schema: "
            + str(report["schema_version"])
            + " · Revision: "
            + str(report.get("revision", 1)),
            "Complete: " + str(report["complete"]),
            "Period complete: " + str(report.get("period_complete", True)),
            "",
            "| Metric | Value |",
            "| --- | --- |",
        ]
        for key, value in totals:
            k = str(key).replace("|", "\\|").replace("\n", " ")
            v = str(value).replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {k} | {v} |")
        if report.get("goal"):
            lines.extend(["", "## Goal", "", str(report["goal"])])
        for section in ("blockers", "actions"):
            if report.get(section):
                lines.extend(["", "## " + section.title(), ""])
                for entry in report[section]:
                    lines.append("- " + json.dumps(entry, ensure_ascii=False, sort_keys=True))
        return "\n".join(lines) + "\n"
    raise ValueError("unsupported export format")
