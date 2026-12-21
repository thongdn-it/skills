"""Synthetic observations for Vietnam review, with no legal verdicts."""

import pytest

from tools.evaluate_vietnam_review_cases import CHECKS, conjunction, evaluate, load_cases

CASES = load_cases()


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_synthetic_vietnam_review(case):
    assert evaluate(case["check"], case["facts"]) == case["expected"]


def test_fixture_covers_all_checks():
    assert {case["check"] for case in CASES} == CHECKS
    assert len({case["id"] for case in CASES}) == len(CASES)


def test_unknown_and_false_propagation():
    assert conjunction(True, None) is None
    assert conjunction(False, None) is False
    assert evaluate("close_video", {"in_vietnam_scope": False}) == "OUTSIDE_TEST_SCOPE"
    assert evaluate("close_video", {"in_vietnam_scope": True}) == "UNKNOWN"


@pytest.mark.parametrize(
    "facts",
    [
        {"in_vietnam_scope": 1},
        {"wait_seconds": -1},
        {"wait_seconds": float("nan")},
        {"close_interactions": 1.5},
        {"unrecognized": True},
    ],
)
def test_invalid_observations_rejected(facts):
    with pytest.raises(ValueError):
        evaluate("close_video", facts)


def test_invalid_check_rejected():
    with pytest.raises(ValueError):
        evaluate("legal_compliance", {})
