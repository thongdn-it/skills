from taskrudder_core.tracker import Capabilities, Host


def test_unsupported_capability_is_explicit():
    host = Host(Capabilities(frozenset({"read"})), lambda op, args: args)
    assert host.capabilities.require("write").outcome == "unsupported"
    assert host.call("read", key="demo:1") == {"key": "demo:1"}
