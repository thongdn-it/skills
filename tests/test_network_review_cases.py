"""Test network review triage using synthetic observations."""

from itertools import product

import pytest

from tools.evaluate_network_review_cases import BRANCHES, CATEGORIES, NETWORKS, evaluate, load_cases

CASES = load_cases()


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_network_review(case):
    assert evaluate(case) == case["expected"]


def test_fixture_coverage():
    assert {c["network"] for c in CASES} == NETWORKS
    assert {c["category"] for c in CASES} == CATEGORIES
    assert {c["branch"] for c in CASES} == BRANCHES
    assert len({c["id"] for c in CASES}) == len(CASES)
    assert {(c["network"], c["category"], c["branch"]) for c in CASES} == set(
        product(NETWORKS, CATEGORIES, BRANCHES)
    )


@pytest.mark.parametrize(
    "change",
    [
        {"network": "unknown"},
        {"branch": "unknown"},
        {"category": "unknown"},
        {"facts": {"block_expected": 1}},
        {"facts": {"unknown": True}},
    ],
)
def test_invalid_observations(change):
    with pytest.raises(ValueError):
        evaluate({**CASES[0], **change})


def test_unreviewed_redirect_is_unknown():
    assert (
        evaluate(
            {
                "network": "GAM",
                "category": "redirect",
                "branch": "fallback",
                "facts": {"destination_matches": False, "redirect_reviewed": False},
            }
        )
        == "UNKNOWN"
    )


@pytest.mark.parametrize(
    "category,facts",
    [("redirect", {"effective_block": True}), ("adult", {"redirect_reviewed": True})],
)
def test_unrelated_facts_rejected(category, facts):
    with pytest.raises(ValueError, match="does not apply"):
        evaluate({"network": "GAM", "category": category, "branch": "fallback", "facts": facts})
