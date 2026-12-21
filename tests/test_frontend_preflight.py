"""Local checks for preview planning; no provider calls."""

import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "preflight",
    Path(__file__).resolve().parents[1] / "skills/frontend-preview/scripts/preflight.py",
)
PREFLIGHT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PREFLIGHT)


def test_preview_requires_authorization_and_complete_target():
    plan = {
        "target": "preview", "provider": "vercel", "commit": "a" * 40,
        "account": "example", "project": "fixture", "root": ".",
    }
    assert PREFLIGHT.validate(plan, True) == []
    assert PREFLIGHT.validate(plan, False) == ["preview authorization required"]
    assert PREFLIGHT.validate({**plan, "target": "production"}, True)
    assert PREFLIGHT.validate({}, True)
