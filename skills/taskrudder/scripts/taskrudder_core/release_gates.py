"""Evaluate a configured release gate without deploying or publishing."""

CHANNELS = frozenset({"web", "mobile", "payment", "security", "regulated"})
HIGH_RISK = frozenset({"payment", "security", "regulated"})


def release_gate(
    release_id: str, channel: str, checks: dict, policy: dict, approval: dict | None = None
) -> dict:
    if not release_id or channel not in CHANNELS:
        raise ValueError("release ID and supported channel required")
    if not policy.get("approved_by") or not policy.get("evidence"):
        return {"accepted": False, "reasons": ["approved release policy required"]}
    required = policy.get("channels", {}).get(channel)
    if (
        not isinstance(required, list)
        or not required
        or any(not isinstance(k, str) or not k for k in required)
    ):
        return {"accepted": False, "reasons": ["channel checks required"]}
    reasons = []
    for name in required:
        check = checks.get(name, {})
        if check.get("passed") is not True or not check.get("evidence"):
            reasons.append("missing or failed check: " + name)
    if channel in HIGH_RISK or policy.get("human_approval") is True:
        approval = approval or {}
        if not (
            approval.get("actor_type") == "human"
            and approval.get("approved") is True
            and approval.get("release_id") == release_id
            and approval.get("channel") == channel
            and approval.get("evidence")
        ):
            reasons.append("scoped human approval required")
    return {"accepted": not reasons, "reasons": reasons}
