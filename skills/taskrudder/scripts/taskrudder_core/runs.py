"""Keep measured execution evidence separate from assignment intent."""

import re
from datetime import datetime


def redact(text: str) -> str:
    text = re.sub(
        r"-----BEGIN [^-]*PRIVATE KEY-----[\s\S]*?-----END [^-]*PRIVATE KEY-----",
        "[REDACTED]",
        text,
    )
    text = re.sub(
        r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
        r"AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{16,}|sk-[A-Za-z0-9_-]{20,})\b",
        "[REDACTED]",
        text,
    )
    text = re.sub(
        r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b",
        "[REDACTED]",
        text,
    )
    text = re.sub(r"(?i)(bearer\s+)[A-Za-z0-9._~+/-]+=*", r"\1[REDACTED]", text)
    text = re.sub(r"(?i)((?:token|password|api[_-]?key)\s*[:=]\s*)[^\s,;]+", r"\1[REDACTED]", text)
    return re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "[REDACTED]", text)


def run_evidence(
    actor: str,
    session: str,
    start: datetime,
    source: str,
    end: datetime | None = None,
    cost: float | None = None,
    currency: str | None = None,
    human_minutes: float | None = None,
) -> dict:
    if not all((actor, session, source)) or start.tzinfo is None:
        raise ValueError("actor, session, source and aware start required")
    if end and (end.tzinfo is None or end < start):
        raise ValueError("invalid end")
    if cost is not None and (cost < 0 or not currency):
        raise ValueError("cost needs currency and nonnegative value")
    if human_minutes is not None and human_minutes < 0:
        raise ValueError("effort must be nonnegative")
    return {
        "actor": actor,
        "session": session,
        "start": start.isoformat(),
        "end": end.isoformat() if end else None,
        "source": source,
        "cost": cost,
        "currency": currency,
        "human_minutes": human_minutes,
    }
