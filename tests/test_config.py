from pathlib import Path

import pytest
from taskrudder_core.config import load_config

EXAMPLE = (
    Path(__file__).resolve().parents[1] / "skills/taskrudder/references/workspace.example.toml"
)


def test_example_loads():
    config = load_config(EXAMPLE)
    assert config.timezone == "UTC"
    assert config.methodology == "scrum"
    assert config.fields["title"] == "summary"
    assert config.roles["reviewer"] == ("reviewer",)


@pytest.mark.parametrize(
    "body",
    [
        'timezone = "Invalid/Nowhere"',
        'methodology = "unknown"',
        '[fields]\ntitle = "summary"\nstatus = "summary"',
        '[fields]\nsecret = "token"',
        '[roles]\nreviewer = "someone"',
        'token = "secret"',
    ],
)
def test_invalid_config_rejected(tmp_path, body):
    path = tmp_path / "policy.toml"
    path.write_text("version = 1\n" + body, encoding="utf-8")
    with pytest.raises(ValueError):
        load_config(path)


def test_missing_private_config_uses_defaults(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert load_config().methodology == "generic"
    with pytest.raises(FileNotFoundError):
        load_config(tmp_path / "missing.toml")


@pytest.mark.parametrize("version", ["true", "1.0", "2"])
def test_version_must_be_integer(tmp_path, version):
    path = tmp_path / "policy.toml"
    path.write_text(f"version = {version}", encoding="utf-8")
    with pytest.raises(ValueError):
        load_config(path)
