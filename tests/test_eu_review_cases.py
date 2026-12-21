"""Exercise hypothetical review routing, including unknown and exception cases."""

import json

import pytest

from tools.evaluate_eu_review_cases import CASES, all_of, any_of, review

CASES_DATA = json.loads(CASES.read_text(encoding="utf-8"))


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
