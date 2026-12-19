from taskrudder_core.quality import acceptance_gate


def test_merge_is_not_acceptance_and_independence_matters():
    assert not acceptance_gate(["test"], {}, None, [], None, "a")["accepted"]
    assert not acceptance_gate(["test"], {"test": True}, "a", ["e"], "test", "a", True)["accepted"]
    assert acceptance_gate(["test"], {"test": True}, "b", ["e"], "test", "a", True)["accepted"]
    assert (
        acceptance_gate(["test"], {"test": True}, "b", ["e"], "prod", "a", release=True)["gate"]
        == "release"
    )
