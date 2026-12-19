"""Print a synthetic schedule proposal without starting background work."""

import json
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/taskrudder/scripts"))

from taskrudder_core.authorization import Grant  # noqa: E402
from taskrudder_core.scheduling import plan_schedule, schedule_resource  # noqa: E402


def demo() -> dict:
    now = datetime(2026, 1, 1, tzinfo=UTC)
    resource = schedule_resource("demo-bot", "demo:project")
    grant = Grant(
        resource, frozenset({"schedule"}), now, now + timedelta(hours=1), "demo-owner", True
    )
    return plan_schedule("demo-bot", "demo:project", 3600, now, True, grant)


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))
