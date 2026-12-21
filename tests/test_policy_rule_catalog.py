"""Validate rule records structurally without asserting legal correctness."""

import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/validate_policy_rules.py"
SPEC = importlib.util.spec_from_file_location("validate_policy_rules", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
RULES = json.loads((ROOT / "resources/policy/ads/rules.json").read_text(encoding="utf-8"))


def test_draft_rules_have_required_fields_and_are_not_marked_verified():
    assert MODULE.validate(RULES) == []
    assert all(rule["status"] == "UNVERIFIED" for rule in RULES)


def test_missing_source_must_not_be_verified():
    rule = copy.deepcopy(RULES[0])
    rule.update(status="UNVERIFIED", official_url=None, effective_on=None, last_checked=None)
    assert MODULE.validate([rule]) == []
    rule["status"] = "VERIFIED"
    assert any("verified rules require" in error for error in MODULE.validate([rule]))


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("official_url", "http://example.org/policy"),
        ("last_checked", "2026-02-30"),
        ("subject", " "),
    ],
)
def test_rejects_invalid_fields(field, value):
    rule = copy.deepcopy(RULES[0])
    rule[field] = value
    assert MODULE.validate([rule])


def test_duplicate_ids_rejected():
    assert any("duplicate id" in error for error in MODULE.validate([RULES[0], RULES[0]]))


def test_cli_reports_invalid_json_and_malformed_rule(tmp_path):
    path = tmp_path / "rules.json"
    path.write_text("not json")
    args = [sys.executable, str(SCRIPT), str(path)]
    assert subprocess.run(args, capture_output=True, check=False).returncode == 2
    path.write_text(json.dumps([{"id": "RULE-1", "status": "VERIFIED"}]))
    assert subprocess.run(args, capture_output=True, check=False).returncode == 1
