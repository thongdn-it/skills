"""Synthetic US review routing and California threshold boundaries."""

import pytest

from tools.us_review import california_threshold, route


@pytest.mark.parametrize(
    ("year", "revenue", "count", "percent", "expected"),
    [
        (2026, 26_625_000, 99_999, 49, "THRESHOLD_NOT_MET"),
        (2026, 26_625_001, None, None, "THRESHOLD_MET"),
        (2027, 28_488_750, 99_999, 49, "THRESHOLD_NOT_MET"),
        (2027, 28_488_751, None, None, "THRESHOLD_MET"),
        (2026, None, 100_000, None, "THRESHOLD_MET"),
        (2026, None, None, 50, "THRESHOLD_MET"),
        (2026, 1, None, 0, "UNKNOWN"),
        (2029, 99_000_000, 200_000, 90, "UNKNOWN"),
    ],
)
def test_threshold(year, revenue, count, percent, expected):
    assert california_threshold(year, revenue, count, percent) == expected


@pytest.mark.parametrize(
    ("facts", "check"),
    [
        (
            {
                "coppa_scope": True,
                "under_13_collection": True,
                "third_party_targeted_disclosure": True,
                "disclosure_exception": False,
            },
            "coppa_separate_consent_review",
        ),
        (
            {"ca_scope": True, "sale_or_sharing": True, "gpc_received": True},
            "ca_opt_out_signal_review",
        ),
        (
            {
                "ca_scope": True,
                "sale_or_sharing": True,
                "known_under_16": True,
                "affirmative_authorization": False,
            },
            "ca_minor_authorization_gap",
        ),
    ],
)
def test_review_triggers(facts, check):
    assert route(facts)[check] == "REVIEW"


def test_unknown_and_exception():
    assert route({})["coppa_notice_consent"] == "UNKNOWN"
    facts = {
        "coppa_scope": True,
        "under_13_collection": True,
        "third_party_targeted_disclosure": True,
        "disclosure_exception": True,
    }
    assert route(facts)["coppa_separate_consent_review"] == "NO_TRIGGER_ON_FACTS"


def test_invalid_inputs():
    with pytest.raises(ValueError):
        california_threshold(2026, sale_share_percent=101)
    with pytest.raises(ValueError):
        route({"ca_scope": "yes"})


@pytest.mark.parametrize("value", [float("nan"), float("inf"), -1, True])
def test_invalid_numbers(value):
    with pytest.raises(ValueError):
        california_threshold(2026, revenue=value)


@pytest.mark.parametrize(
    ("facts", "expected"),
    [
        ({"nexus": True, "consumers": 99_999, "sale_benefit": False}, "NO_TRIGGER_ON_FACTS"),
        ({"nexus": True, "consumers": 100_000}, "REVIEW"),
        ({"nexus": True, "consumers": 24_999, "sale_benefit": True}, "NO_TRIGGER_ON_FACTS"),
        ({"nexus": True, "consumers": 25_000, "sale_benefit": True}, "REVIEW"),
        ({"nexus": True, "consumers": 25_000}, "UNKNOWN"),
        ({"nexus": False, "consumers": 100_000}, "NO_TRIGGER_ON_FACTS"),
    ],
)
def test_colorado_general(facts, expected):
    from tools.us_review import colorado_scope

    assert colorado_scope(**facts)["general"] == expected


def test_colorado_separate_scope():
    from tools.us_review import colorado_scope

    result = colorado_scope(nexus=True, consumers=1, sale_benefit=False, biometric=True)
    assert result == {
        "general": "NO_TRIGGER_ON_FACTS",
        "biometric": "REVIEW",
        "minors": "REVIEW",
    }
    assert colorado_scope()["minors"] == "UNKNOWN"
    with pytest.raises(ValueError):
        colorado_scope(consumers=True)
