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
    "check,preconditions",
    [
        (
            check,
            {
                "nonfixed_position_or_time": True,
                "obscures_main_content": True,
                "interrupts_access": True,
            },
        )
        for check in ("classification", "close_static", "close_video", "report")
    ]
    + [
        (
            "takedown",
            {"authority_verified": True, "request_received": True, "request_channel_valid": True},
        ),
        (
            "takedown_law",
            {"authority_verified": True, "request_received": True},
        ),
        (
            "urgent_takedown",
            {
                "authority_verified": True,
                "request_received": True,
                "request_channel_valid": True,
                "national_security": True,
            },
        ),
        ("children", {"child_audience": True}),
        ("restricted", {"regulated_product": True}),
        ("data", {"personal_data": True}),
        ("identification", {"ad_displayed": True}),
        ("landing", {}),
    ],
)
@pytest.mark.parametrize("role,expected", [(False, "OUTSIDE_TEST_SCOPE"), (None, "UNKNOWN")])
def test_role_scope_is_required(check, preconditions, role, expected):
    assert (
        evaluate(check, {"in_vietnam_scope": True, "role_in_scope": role, **preconditions})
        == expected
    )


def test_known_false_precondition_dominates_unknown_scope():
    assert (
        evaluate(
            "takedown",
            {"in_vietnam_scope": None, "role_in_scope": True, "authority_verified": False},
        )
        == "OUTSIDE_TEST_SCOPE"
    )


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


def test_unrelated_facts_rejected():
    with pytest.raises(ValueError, match="does not apply"):
        evaluate("children", {"personal_data": True})


def test_product_classification_requires_evidence():
    scope = {"in_vietnam_scope": True, "role_in_scope": True}
    assert evaluate("restricted", {**scope, "regulated_product": True}) == "SPECIALIST_REVIEW"
    assert (
        evaluate("restricted", {**scope, "regulated_product": True, "prohibited_product": False})
        == "REGULATED_PRODUCT_REVIEW"
    )
    assert (
        evaluate("restricted", {**scope, "prohibited_product": True}) == "PROHIBITED_PRODUCT_REVIEW"
    )


def test_urgent_facts_require_urgent_check():
    with pytest.raises(ValueError, match="does not apply"):
        evaluate("takedown", {"national_security": True})

def test_decree_channel_does_not_resolve_statutory_trigger():
    facts = {
        "in_vietnam_scope": True,
        "role_in_scope": True,
        "authority_verified": True,
        "request_received": True,
        "removed_or_blocked": True,
        "response_hours": 1,
    }
    assert evaluate("takedown_law", facts) == "MEETS_TEST_CONDITION"
    assert evaluate("takedown", {**facts, "request_channel_valid": False}) == "OUTSIDE_TEST_SCOPE"
    assert evaluate("takedown", facts) == "UNKNOWN"
    with pytest.raises(ValueError, match="does not apply"):
        evaluate("takedown_law", {**facts, "request_channel_valid": False})
