import pytest
from taskrudder_core.bugs import bug_record, record_rca


def test_causation_requires_evidence():
    bug = bug_record(["step"], "expected", "actual", "test", "impact", log="token=hidden")
    assert "hidden" not in bug["log"]
    with pytest.raises(ValueError):
        record_rca(bug, "hypothesis", False, None, "actor", None)
    assert record_rca(bug, "cause", True, "source", "actor", "fix")["fix"] == "fix"
