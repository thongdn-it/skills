"""Route stipulated UK and Swiss device reviews without deciding compliance."""

from .evaluate_eu_review_cases import all_of, any_of, negate

FIELDS = frozenset(
    {
        "uk_scope",
        "ch_scope",
        "device_access",
        "transmission_only",
        "strictly_necessary",
        "service_provider",
        "website_service_provider",
        "statistics_only_for_improvement",
        "sharing_only_for_improvement",
        "clear_information",
        "free_simple_objection",
        "user_objected",
        "appearance_only",
        "emergency_request_location_only",
        "telecom_service_or_charging",
        "refusal_information",
        "personal_data",
        "high_risk_or_unexpected",
        "uk_gdpr_scope",
        "uk_direct_child_service",
        "uk_consent_basis",
        "uk_child_under_13",
        "uk_preventive_or_counselling",
        "ch_data_collection",
        "ch_information_exception",
        "ch_personality_infringement",
        "ch_consent_justification",
        "ch_overriding_interest",
        "ch_legal_justification",
    }
)


def route(facts: dict) -> dict[str, str]:
    if not isinstance(facts, dict) or not set(facts) <= FIELDS:
        raise ValueError("unknown fact field")
    if any(v is not None and type(v) is not bool for v in facts.values()):
        raise ValueError("facts must be true, false or null")
    f = {key: facts.get(key) for key in FIELDS}
    choice = all_of(f["clear_information"], f["free_simple_objection"], negate(f["user_objected"]))
    statistics = all_of(
        f["service_provider"],
        f["statistics_only_for_improvement"],
        f["sharing_only_for_improvement"],
        choice,
    )
    appearance = all_of(f["website_service_provider"], f["appearance_only"], choice)
    exemption = any_of(
        f["transmission_only"],
        f["strictly_necessary"],
        statistics,
        appearance,
        f["emergency_request_location_only"],
    )
    uk_device = all_of(f["uk_scope"], f["device_access"])
    ch_device = all_of(f["ch_scope"], f["device_access"])
    ch_data = all_of(f["ch_scope"], f["personal_data"])
    ch_infringement = all_of(ch_data, f["ch_personality_infringement"])
    ch_justification = any_of(
        f["ch_consent_justification"],
        f["ch_overriding_interest"],
        f["ch_legal_justification"],
    )
    checks = {
        "uk_statistics_exception": all_of(uk_device, statistics),
        "uk_appearance_exception": all_of(uk_device, appearance),
        "uk_consent_review": all_of(uk_device, negate(exemption)),
        "ch_device_notice_review": all_of(ch_device, negate(f["telecom_service_or_charging"])),
        "ch_refusal_gap": all_of(
            ch_device,
            negate(f["telecom_service_or_charging"]),
            negate(f["refusal_information"]),
        ),
        "ch_personal_data_review": ch_data,
        "ch_express_consent_review": all_of(ch_data, f["high_risk_or_unexpected"]),
        "uk_child_consent_review": all_of(
            f["uk_gdpr_scope"],
            f["personal_data"],
            f["uk_direct_child_service"],
            f["uk_consent_basis"],
            f["uk_child_under_13"],
            negate(f["uk_preventive_or_counselling"]),
        ),
        "ch_principles_review": ch_data,
        "ch_information_review": all_of(
            ch_data, f["ch_data_collection"], negate(f["ch_information_exception"])
        ),
        "ch_justification_review": ch_infringement,
        "ch_justification_gap": all_of(ch_infringement, negate(ch_justification)),
    }
    return {
        key: "UNKNOWN" if value is None else "REVIEW" if value else "NO_TRIGGER_ON_FACTS"
        for key, value in checks.items()
    }
