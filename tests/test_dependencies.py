from taskrudder_core.dependencies import blocker, dependency_audit, risk_entry


def test_cycles_missing_and_unknown_priority():
    audit = dependency_audit({"a": ["b"], "b": ["a", "missing"]})
    assert audit["cycles"] == [["a", "b", "a"]]
    assert audit["missing"] == ["missing"]
    assert blocker("a", "b", None, "Review")["owner"] is None
    assert risk_entry("Delay", "high", None)["priority"] is None
