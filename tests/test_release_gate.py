import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_release", ROOT / "tools/check_release.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_release_requires_human_approval_and_candidate_evidence():
    assert module.blockers({"schema_version": "1.0"})
    candidate = "abc123"
    manifest = {
        "schema_version": "1.0",
        "candidate_ref": candidate,
        "namespace": "example",
        "copyright_holder": "Example",
        "owner_approval": {
            "actor_type": "human",
            "scope": "public_release",
            "evidence": "demo:approval",
            "candidate_ref": candidate,
            "at": "2026-01-01T00:00:00Z",
        },
        "evidence": {
            k: {"status": "verified", "ref": "demo:" + k, "candidate_ref": candidate}
            for k in module.PREPUBLISH
        },
    }
    assert not module.blockers(manifest)
    assert module.blockers(manifest, "postpublish")
    manifest["evidence"]["ci"]["candidate_ref"] = "other"
    assert any("ci evidence" in e for e in module.blockers(manifest))
