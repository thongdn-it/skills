"""Synthetic routing checks for UK PECR and Swiss FADP/TCA review."""

import pytest

from tools.uk_ch_review import FIELDS, route

BASE = dict.fromkeys(FIELDS, False) | {"uk_scope": True, "device_access": True}
CHOICE = {
    "service_provider": True,
    "website_service_provider": True,
    "clear_information": True,
    "free_simple_objection": True,
}


@pytest.mark.parametrize(
    ("facts", "check", "expected"),
    [
        ({}, "uk_consent_review", "REVIEW"),
        ({"transmission_only": True}, "uk_consent_review", "NO_TRIGGER_ON_FACTS"),
        ({"strictly_necessary": True}, "uk_consent_review", "NO_TRIGGER_ON_FACTS"),
        (
            CHOICE
            | {"statistics_only_for_improvement": True, "sharing_only_for_improvement": True},
            "uk_statistics_exception",
            "REVIEW",
        ),
        (
            CHOICE
            | {"statistics_only_for_improvement": True, "sharing_only_for_improvement": False},
            "uk_consent_review",
            "REVIEW",
        ),
        (
            CHOICE
            | {
                "statistics_only_for_improvement": True,
                "sharing_only_for_improvement": True,
                "user_objected": True,
            },
            "uk_consent_review",
            "REVIEW",
        ),
        (CHOICE | {"appearance_only": True}, "uk_appearance_exception", "REVIEW"),
        (
            CHOICE | {"appearance_only": True, "clear_information": False},
            "uk_consent_review",
            "REVIEW",
        ),
        (
            CHOICE | {"appearance_only": True, "website_service_provider": False},
            "uk_consent_review",
            "REVIEW",
        ),
        ({"emergency_request_location_only": True}, "uk_consent_review", "NO_TRIGGER_ON_FACTS"),
        ({"uk_scope": None}, "uk_consent_review", "UNKNOWN"),
        ({"uk_scope": False, "ch_scope": True}, "ch_refusal_gap", "REVIEW"),
        (
            {"uk_scope": False, "ch_scope": True, "refusal_information": True},
            "ch_refusal_gap",
            "NO_TRIGGER_ON_FACTS",
        ),
        (
            {"uk_scope": False, "ch_scope": True, "telecom_service_or_charging": True},
            "ch_device_notice_review",
            "NO_TRIGGER_ON_FACTS",
        ),
        (
            {
                "uk_scope": False,
                "ch_scope": True,
                "personal_data": True,
                "high_risk_or_unexpected": True,
            },
            "ch_express_consent_review",
            "REVIEW",
        ),
        (
            {"uk_scope": False, "ch_scope": True, "personal_data": None},
            "ch_personal_data_review",
            "UNKNOWN",
        ),
        (
            {
                "uk_gdpr_scope": True,
                "personal_data": True,
                "uk_direct_child_service": True,
                "uk_consent_basis": True,
                "uk_child_under_13": True,
            },
            "uk_child_consent_review",
            "REVIEW",
        ),
        (
            {
                "uk_gdpr_scope": True,
                "personal_data": True,
                "uk_direct_child_service": True,
                "uk_consent_basis": True,
                "uk_child_under_13": False,
            },
            "uk_child_consent_review",
            "NO_TRIGGER_ON_FACTS",
        ),
        (
            {
                "uk_gdpr_scope": True,
                "personal_data": True,
                "uk_direct_child_service": True,
                "uk_consent_basis": True,
                "uk_child_under_13": True,
                "uk_preventive_or_counselling": True,
            },
            "uk_child_consent_review",
            "NO_TRIGGER_ON_FACTS",
        ),
        (
            {
                "uk_gdpr_scope": True,
                "personal_data": True,
                "uk_direct_child_service": True,
                "uk_consent_basis": True,
                "uk_child_under_13": None,
            },
            "uk_child_consent_review",
            "UNKNOWN",
        ),
        (
            {"ch_scope": True, "personal_data": True, "ch_data_collection": True},
            "ch_information_review",
            "REVIEW",
        ),
        (
            {
                "ch_scope": True,
                "personal_data": True,
                "ch_data_collection": True,
                "ch_information_exception": True,
            },
            "ch_information_review",
            "NO_TRIGGER_ON_FACTS",
        ),
        (
            {"ch_scope": True, "personal_data": True, "ch_personality_infringement": True},
            "ch_justification_gap",
            "REVIEW",
        ),
        (
            {
                "ch_scope": True,
                "personal_data": True,
                "ch_personality_infringement": True,
                "ch_overriding_interest": True,
            },
            "ch_justification_gap",
            "NO_TRIGGER_ON_FACTS",
        ),
        (
            {
                "ch_scope": True,
                "personal_data": True,
                "ch_personality_infringement": True,
                "ch_consent_justification": None,
            },
            "ch_justification_gap",
            "UNKNOWN",
        ),
    ],
)
def test_stipulated_cases(facts, check, expected):
    assert route(BASE | facts)[check] == expected


@pytest.mark.parametrize("facts", [{"unknown": True}, {"uk_scope": 1}, []])
def test_invalid_facts(facts):
    with pytest.raises(ValueError):
        route(facts)


def test_missing_facts_are_unknown():
    assert route({})["uk_consent_review"] == "UNKNOWN"
    assert route({})["ch_personal_data_review"] == "UNKNOWN"
