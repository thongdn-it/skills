import pytest
from taskrudder_core.evaluation import aggregate_survey, evaluate_trace


def test_correctness_and_policy_are_independent():
    trace = {
        "expected": "a",
        "observed": "a",
        "outcome_evidence": "e",
        "policy_checks": [{"result": "fail", "evidence": "p"}],
    }
    assert evaluate_trace(trace) == {"correctness": "pass", "policy_adherence": "fail"}
    assert evaluate_trace({}) == {"correctness": "unknown", "policy_adherence": "unknown"}


def test_survey_requires_approval_and_suppresses_small_groups():
    policy = {
        "approval": "review",
        "approved_by": "human",
        "min_group": 3,
        "min_score": 1,
        "max_score": 5,
        "allowed_groups": ["small", "large"],
    }
    rows = [{"group": "small", "respondent": "a", "score": 4, "voluntary": True}]
    rows += [
        {"group": "large", "respondent": str(i), "score": 4, "voluntary": True} for i in range(3)
    ]
    rows += [{"group": "ignored", "respondent": "b", "score": 5, "voluntary": False}]
    result = aggregate_survey(rows, policy)
    assert result == {
        "small": {"suppressed": True},
        "large": {"suppressed": False, "n": 3, "mean": 4},
    }
    with pytest.raises(PermissionError):
        aggregate_survey(rows, {})
    with pytest.raises(ValueError, match="duplicate"):
        aggregate_survey(rows + rows[:1], policy)
