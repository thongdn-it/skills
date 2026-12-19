from taskrudder_core.release_gates import release_gate


def test_release_gate_requires_evidence_and_scoped_human_approval():
    policy = {"approved_by": "owner", "evidence": "policy", "channels": {"payment": ["review"]}}
    checks = {"review": {"passed": True, "evidence": "review-proof"}}
    assert not release_gate("r1", "payment", checks, policy)["accepted"]
    approval = {
        "actor_type": "human",
        "approved": True,
        "release_id": "r1",
        "channel": "payment",
        "evidence": "approval",
    }
    assert release_gate("r1", "payment", checks, policy, approval)["accepted"]
    assert not release_gate("r2", "payment", checks, policy, approval)["accepted"]
    assert not release_gate("r1", "payment", {}, policy, approval)["accepted"]
    assert not release_gate("r1", "web", checks, policy)["accepted"]
