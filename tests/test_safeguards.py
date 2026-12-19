import pytest
from taskrudder_core.safeguards import correct_evidence, personnel_decision, workforce_report


def test_private_reports_and_corrections():
    with pytest.raises(PermissionError):
        workforce_report([{"actor": "a"}], True, False)
    assert workforce_report([{"actor": "a"}], False, False)["individuals"] is None
    assert correct_evidence({"v": 1}, {"v": 2}, "error", "reviewer")["original"] == {"v": 1}
    with pytest.raises(PermissionError):
        personnel_decision("promote")
