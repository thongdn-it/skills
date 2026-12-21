"""Check report field parity, validation and untrusted Markdown handling."""

import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "resources/prototypes/ads-audit/render_report.py"
SPEC = importlib.util.spec_from_file_location("render_report", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
SAMPLE = json.loads((ROOT / "tests/fixtures/ad-reports/synthetic.json").read_text())


def test_json_and_markdown_retain_required_finding_fields(tmp_path):
    path = tmp_path / "report.json"
    path.write_text(json.dumps(SAMPLE))

    def run(fmt):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(path), "--format", fmt],
            check=True,
            capture_output=True,
            text=True,
        ).stdout

    json_output = json.loads(run("json"))
    assert json_output == SAMPLE
    tokens = MarkdownIt().parse(run("markdown"))
    visible = " ".join(
        child.content
        for token in tokens
        for child in (token.children or [])
        if child.type in ("text", "code_inline")
    )
    finding = SAMPLE["findings"][0]
    for value in (
        finding["id"],
        finding["title"],
        finding["severity"],
        finding["status"],
        finding["sources"][0]["kind"],
        finding["sources"][0]["reference"],
        finding["evidence"][0],
        finding["remediation"],
        finding["test"]["status"],
        finding["test"]["details"],
        finding["rollback"],
    ):
        assert value in visible


@pytest.mark.parametrize(
    "key", ["id", "severity", "status", "sources", "evidence", "remediation", "test", "rollback"]
)
def test_missing_finding_field_rejected(key):
    sample = copy.deepcopy(SAMPLE)
    del sample["findings"][0][key]
    assert MODULE.validate(sample)


@pytest.mark.parametrize(
    "timestamp", ["bad", "2026-12-21T01:00:00", "2026-02-30T01:00:00Z", "2026-12-21T01:00:00+25:00"]
)
def test_invalid_or_timezone_free_timestamp_rejected(timestamp):
    sample = copy.deepcopy(SAMPLE)
    sample["created_at"] = timestamp
    assert MODULE.validate(sample)


def test_duplicate_ids_and_verified_without_pass_rejected():
    sample = copy.deepcopy(SAMPLE)
    sample["findings"].append(copy.deepcopy(sample["findings"][0]))
    assert "findings: duplicate id" in MODULE.validate(sample)
    sample = copy.deepcopy(SAMPLE)
    sample["findings"][0]["status"] = "VERIFIED"
    assert any("requires test status PASS" in x for x in MODULE.validate(sample))


def test_untrusted_text_cannot_create_html_or_markdown_link():
    sample = copy.deepcopy(SAMPLE)
    sample["findings"][0]["evidence"] = [
        "<script>alert(1)</script> ![pixel](https://example.invalid/a)\r# heading"
    ]
    assert MODULE.validate(sample) == []
    text = MODULE.markdown(sample)
    assert "<script>" not in text
    assert "![pixel](" not in text
    assert "\r" not in text
    parsed = MarkdownIt().parse(text)
    assert all(
        child.type not in {"image", "link_open"}
        and (child.type != "html_inline" or child.content == "<br>")
        for token in parsed
        for child in (token.children or [])
    )


def test_empty_findings_does_not_claim_compliance():
    sample = copy.deepcopy(SAMPLE)
    sample["findings"] = []
    assert MODULE.validate(sample) == []
    assert "not proof of compliance" in MODULE.markdown(sample)


def test_duplicate_json_keys_are_not_silently_accepted(tmp_path):
    path = tmp_path / "report.json"
    path.write_text('{"schema_version":"1.0","schema_version":"2.0"}')
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 2
