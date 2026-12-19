"""Run the synthetic pilot without network access."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/taskrudder/scripts"))

from taskrudder_core.pilot import run_pilot

if __name__ == "__main__":
    print(json.dumps(run_pilot(), indent=2, sort_keys=True))
