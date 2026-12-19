"""Record reproducible defects and evidence for causal claims."""

from taskrudder_core.runs import redact


def bug_record(
    steps: list[str],
    expected: str,
    actual: str,
    environment: str,
    impact: str,
    severity: str | None = None,
    priority: str | None = None,
    log: str = "",
) -> dict:
    if not all((steps, expected, actual, environment, impact)):
        raise ValueError("reproduction, expected, actual, environment and impact required")
    return {
        "steps": steps,
        "expected": expected,
        "actual": actual,
        "environment": environment,
        "impact": impact,
        "severity": severity,
        "priority": priority,
        "log": redact(log),
        "root_cause": None,
        "caused_by": None,
        "fix": None,
    }


def record_rca(
    bug: dict,
    hypothesis: str,
    confirmed: bool,
    source: str | None,
    caused_by: str | None,
    fix_evidence: str | None,
) -> dict:
    if caused_by and not (confirmed and source):
        raise ValueError("causation requires confirmed RCA and source")
    return {
        **bug,
        "root_cause": hypothesis,
        "rca_confirmed": confirmed,
        "source": source,
        "caused_by": caused_by,
        "fix": fix_evidence,
    }
