from taskrudder_core.scorecards import scorecards


def test_small_samples_and_missing_evidence_are_visible():
    cards = scorecards([{"type": "task", "team": "t"}, {"type": "bug", "team": "t"}])
    assert len(cards) == 2
    assert all(c["low_sample"] and c["findings"] for c in cards)
    assert all("score" not in c for c in cards)
    assert scorecards([{"evidence": []}])[0]["missing"]["evidence"] == 1
