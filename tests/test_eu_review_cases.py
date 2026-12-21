"""Exercise hypothetical review routing, including unknown and exception cases."""

import pytest

import tools.evaluate_eu_review_cases as eu
from tools.evaluate_eu_review_cases import all_of, any_of, load_cases, review

CASES_DATA = load_cases()


@pytest.mark.parametrize("case", CASES_DATA, ids=lambda case: case["id"])
def test_synthetic_eu_review(case):
    assert review(case["facts"]) == case["expected"]


def test_unknown_propagation():
    assert all_of(True, None) is None
    assert all_of(False, None) is False
    assert any_of(False, None) is None
    assert any_of(True, None) is True


@pytest.mark.parametrize("facts", [{"personal_data": 1}, {"unexpected": True}, []])
def test_invalid_facts_rejected(facts):
    with pytest.raises(ValueError):
        review(facts)


def test_case_ids_unique():
    assert len({case["id"] for case in CASES_DATA}) == len(CASES_DATA)


def test_contradictory_personal_data_rejected():
    with pytest.raises(ValueError):
        review({"personal_data": False, "profiling": True})
    with pytest.raises(ValueError):
        review({"personal_data": False, "special_category": True})


def test_fixture_defaults_flag_must_be_boolean(tmp_path, monkeypatch):
    path = tmp_path / "cases.json"
    path.write_text('{"defaults": {}, "cases": [{"use_defaults": "false", "facts": {}}]}')
    monkeypatch.setattr(eu, "CASES", path)
    with pytest.raises(ValueError):
        load_cases()
