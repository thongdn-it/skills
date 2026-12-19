import csv
import io
import json

from taskrudder_core.exports import export_report, safe_cell


def test_exports_share_totals_and_escape_formulas():
    report = {
        "schema_version": "1.0",
        "report_id": "r",
        "complete": False,
        "totals": {"accepted": 2, "=formula": " +SUM(A1)"},
    }
    rows = list(csv.DictReader(io.StringIO(export_report(report, "csv"))))
    assert rows[0]["metric"] == "'=formula"
    assert rows[0]["value"].startswith("'")
    assert json.loads(export_report(report, "json"))["totals"] == report["totals"]
    assert "| accepted | 2 |" in export_report(report, "markdown")
    assert safe_cell("=cmd") == "'=cmd"
