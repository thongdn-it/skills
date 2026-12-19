import pytest
from taskrudder_core.efficiency import time_cost


def test_missing_cost_and_shared_pool():
    runs = [
        {"cost": 20, "currency": "USD", "subscription_pool": "p"},
        {"cost": 20, "currency": "USD", "subscription_pool": "p"},
        {"cost": 10, "currency": "EUR"},
        {},
    ]
    result = time_cost(runs, 2)
    assert result["cost_by_currency"] == {"EUR": 10}
    assert result["subscription_by_currency"] == {"USD": 20}
    assert result["cost_per_accepted"] == {"EUR": 5}
    assert result["human_minutes"] is None


def test_conflicting_pool_and_negative_count_are_rejected():
    with pytest.raises(ValueError, match="conflicting"):
        time_cost(
            [
                {"cost": 20, "currency": "USD", "subscription_pool": "p"},
                {"cost": 30, "currency": "USD", "subscription_pool": "p"},
            ],
            1,
        )
    with pytest.raises(ValueError, match="negative"):
        time_cost([], -1)


def test_intervention_requires_evidence():
    result = time_cost(
        [{"intervention": {"level": 3, "evidence": "review"}}, {"intervention": {"level": 2}}, {}],
        0,
    )
    assert result["intervention_levels"][3] == 1
    assert result["coverage"]["intervention"] == 1
    with pytest.raises(ValueError, match="level"):
        time_cost([{"intervention": {"level": 5, "evidence": "review"}}], 0)
