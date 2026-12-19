import json
from pathlib import Path

import pytest
from taskrudder_core.domain import validate_record

FIXTURES = json.loads(
    (Path(__file__).parent / "fixtures/domain-v1.json").read_text(encoding="utf-8")
)


@pytest.mark.parametrize("record", FIXTURES, ids=lambda record: record["kind"])
def test_versioned_fixture(record):
    validate_record(record)
    with pytest.raises(ValueError):
        validate_record({**record, "id": "unscoped"})
    with pytest.raises(ValueError):
        validate_record({**record, "schema_version": "2.0"})


def test_report_requires_positive_interval():
    report = next(record for record in FIXTURES if record["kind"] == "report")
    with pytest.raises(ValueError, match="interval"):
        validate_record({**report, "period_end": report["period_start"]})
