import pytest
from taskrudder_core.domain import validate_record


def test_valid_and_invalid_records():
    record = {
        "schema_version": "1.0",
        "kind": "actor",
        "id": "demo:actor-1",
        "actor_type": "ai",
        "roles": [],
        "family": None,
        "instance": None,
        "model": None,
    }
    validate_record(record)
    with pytest.raises(ValueError):
        validate_record({**record, "id": "title only"})
    with pytest.raises(ValueError):
        validate_record({**record, "schema_version": "2.0"})
