"""Evidence based review and acceptance gates."""


def acceptance_gate(
    criteria: list[str],
    checks: dict[str, bool],
    reviewer: str | None,
    evidence: list[str],
    environment: str | None,
    primary: str | None,
    independent: bool = False,
    release: bool = False,
) -> dict:
    missing = sorted(c for c in criteria if checks.get(c) is not True)
    reasons = []
    if not criteria:
        reasons.append("no acceptance criteria")
    if missing:
        reasons.append("unchecked criteria")
    if not reviewer or not evidence or not environment:
        reasons.append("reviewer, environment and evidence required")
    if independent and reviewer == primary:
        reasons.append("independent reviewer required")
    return {
        "accepted": not reasons,
        "missing": missing,
        "reasons": reasons,
        "gate": "release" if release else "implementation",
    }
