"""Actor registry with separate human and AI identities."""


def register_actor(actor: dict) -> dict:
    if not actor.get("id") or actor.get("actor_type") not in ("human", "ai"):
        raise ValueError("actor ID and type required")
    if actor["actor_type"] == "human" and any(
        actor.get(k) for k in ("family", "instance", "model")
    ):
        raise ValueError("human cannot have AI identity")
    family, instance = actor.get("family"), actor.get("instance")
    if instance and (not family or not instance.startswith(family + "-")):
        raise ValueError("instance does not match family")
    return {
        **actor,
        "instance_verified": bool(instance and actor.get("verification") == "verified"),
        "exclude_delivery": True,
    }


def delivery_actor(actor: dict) -> str | None:
    if actor["actor_type"] == "human":
        return actor["id"]
    return actor["id"] if actor.get("instance_verified") else None
