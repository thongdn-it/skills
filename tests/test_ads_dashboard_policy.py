import importlib.util
import sys
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/dashboard_policy.py"
spec = importlib.util.spec_from_file_location("dashboard_policy", path)
module = importlib.util.module_from_spec(spec)

sys.modules[spec.name] = module
spec.loader.exec_module(module)


def test_scoped_actions_and_rollback():
    scope = module.Scope("synthetic", "app", "test")
    live = module.Scope("synthetic", "app", "production")
    assert module.authorize("create_unit", scope, scope)
    assert not module.authorize("create_unit", live, scope)
    assert not module.authorize("enable_live", live, live)
    assert module.authorize("enable_live", live, live, confirmed=True)
    assert not module.authorize("identity", live, live, confirmed=True)
    assert module.after_timeout("unit", "unit") == "verified"
    assert module.after_timeout(None, "unit") == "retry_after_readback"
    assert module.after_timeout("other", "unit") == "stop_for_review"
    assert module.rollback_plan("new", "old", False) is None
    assert module.rollback_plan("new", "old", True)["restore"] == "old"


def test_dashboard_scope_and_all_actions():
    scope = module.Scope("synthetic", "app", "test")
    other = module.Scope("synthetic", "other", "test")
    assert module.authorize("read", scope, scope)
    assert not module.authorize("inspect", other, scope)
    assert not module.authorize("read", module.Scope(" ", "app", "test"))
    assert not module.authorize("create_unit", None, None)
    for action in ("register_referral", "submit_review", "enable_live",
                   "delete_unit", "change_live", "rollback"):
        assert not module.authorize(action, scope, scope)
        assert not module.authorize(action, other, scope, confirmed=True)
        assert module.authorize(action, scope, scope, confirmed=True)
    assert not module.authorize("unknown", scope, scope, confirmed=True)
    assert module.after_timeout(None, None) == "stop_for_review"
    assert module.after_timeout("unit", None) == "stop_for_review"
