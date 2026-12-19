import pytest
from taskrudder_core.contracts import Record
from taskrudder_core.portfolio import Brief, onboarding


def test_repeat_brief_reuses_canonical_keys():
    brief = Brief("demo:new", "Example", ("demo:old",), ("delivery",), True)
    records = [
        Record("demo:old", "demo:old", "1", {"kind": "project", "aliases": []}),
        Record("demo:old/capability/delivery", "demo:epic", "2", {"kind": "epic"}),
    ]
    plans = onboarding(brief, records, True)
    assert plans[0].key == "demo:old"
    assert plans[0].data["qa"] == "unverified"
    assert plans[0].data["implementation"] == "legacy"
    assert plans[-1].action == "update"
    assert plans[-1].expected_version == "2"


def test_ambiguous_or_partial_search_stops():
    brief = Brief("demo:new", "Example", ("demo:old",), ())
    records = [
        Record(k, k, "1", {"kind": "project", "aliases": []}) for k in ("demo:new", "demo:old")
    ]
    with pytest.raises(ValueError, match="ambiguous"):
        onboarding(brief, records, True)
    with pytest.raises(ValueError, match="complete"):
        onboarding(brief, records, False)


def test_repeat_preserves_verified_qa_and_existing_aliases():
    brief = Brief("demo:new", "Example", ("demo:old",), ())
    records = [
        Record(
            "demo:old",
            "DEMO-1",
            "3",
            {
                "kind": "project",
                "aliases": ["demo:older"],
                "implementation": "legacy",
                "qa": "verified",
            },
        )
    ]
    data = onboarding(brief, records, True)[0].data
    assert data["qa"] == "verified"
    assert data["implementation"] == "legacy"
    assert data["aliases"] == ["demo:old", "demo:older"]
