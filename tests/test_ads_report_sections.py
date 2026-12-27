import importlib.util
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
