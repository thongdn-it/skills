from taskrudder_core.specification import check_spec, draft_template


def test_draft_and_commitment():
    draft = draft_template("Example")
    assert not check_spec(draft)
    assert check_spec({**draft, "commitment": "committed"})
    assert check_spec({**draft, "status": "ready"})
    assert check_spec({"title": "Missing fields"})
