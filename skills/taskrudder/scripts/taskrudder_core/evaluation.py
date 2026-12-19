"""Evaluate evidenced outcomes and policy checks separately."""

from collections import defaultdict


def evaluate_trace(trace: dict) -> dict:
    expected, observed = trace.get("expected"), trace.get("observed")
    correctness = "unknown"
    if expected is not None and observed is not None and trace.get("outcome_evidence"):
        correctness = "pass" if expected == observed else "fail"
    checks = trace.get("policy_checks")
    adherence = "unknown"
    if checks and all(c.get("evidence") and c.get("result") in ("pass", "fail") for c in checks):
        adherence = "fail" if any(c["result"] == "fail" for c in checks) else "pass"
    return {"correctness": correctness, "policy_adherence": adherence}


def aggregate_survey(rows: list[dict], policy: dict) -> dict:
    if not policy.get("approval") or not policy.get("approved_by"):
        raise PermissionError("approved survey policy required")
    minimum = policy.get("min_group")
    low, high = policy.get("min_score"), policy.get("max_score")
    allowed = policy.get("allowed_groups")
    if type(minimum) is not int or minimum < 2 or low is None or high is None or low >= high:
        raise ValueError("invalid survey policy")
    if not isinstance(allowed, list) or not allowed or any(not isinstance(g, str) for g in allowed):
        raise ValueError("approved groups required")
    groups, seen = defaultdict(list), set()
    for row in rows:
        if row.get("voluntary") is not True:
            continue
        group, respondent, score = row.get("group"), row.get("respondent"), row.get("score")
        if group not in allowed:
            raise PermissionError("group outside approved survey policy")
        if (
            not group
            or not respondent
            or type(score) not in (int, float)
            or not low <= score <= high
        ):
            raise ValueError("invalid voluntary response")
        if (group, respondent) in seen:
            raise ValueError("duplicate response")
        seen.add((group, respondent))
        groups[group].append(score)
    return {
        group: {"suppressed": True}
        if len(scores) < minimum
        else {"suppressed": False, "n": len(scores), "mean": sum(scores) / len(scores)}
        for group, scores in sorted(groups.items())
    }
