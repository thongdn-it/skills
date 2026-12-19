import pytest
from taskrudder_core.registry import delivery_actor, register_actor


def test_family_only_is_not_verified_instance():
    actor = register_actor({"id": "demo:ai", "actor_type": "ai", "family": "example"})
    assert actor["exclude_delivery"]
    assert delivery_actor(actor) is None
    with pytest.raises(ValueError):
        register_actor({"id": "demo:h", "actor_type": "human", "instance": "example-one"})
