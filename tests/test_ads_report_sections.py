import importlib.util
import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/render_report.py"
spec = importlib.util.spec_from_file_location("render_report", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_analysis_precedes_findings():
    report = dict(report_id="TEST", created_at="2026-12-27", mode="full-audit",
                  summary="Example", analysis={"source": "synthetic"}, findings=[])
    markdown = module.markdown(report)
    assert markdown.index("## Analysis") < markdown.index("## Findings")


def test_analysis_schema_validation():
    report = json.loads((path.parents[1] / "assets/report-example.json").read_text())
    report["analysis"] = {"source": "synthetic", "revenue_state": "estimated"}
    assert module.validate(report) == []
    for analysis in ({"revenue_state": "unknown"}, {"unexpected": "value"}):
        assert module.validate({**report, "analysis": analysis})
