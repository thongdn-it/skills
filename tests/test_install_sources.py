"""Keep release installation examples on explicit GitHub tag URLs."""

import shlex
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = (
    "README.md",
    "docs/install-and-troubleshoot.md",
    "skills/ads-audit/README.md",
    "resources/marketing/tvt-introduction-vi.md",
    "resources/marketing/social-posts.md",
    "release/taskrudder-v0.2.0-notes.md",
    "release/ads-audit-v1.0.0-notes.md",
)


def test_release_examples_use_tag_urls():
    text = "\n".join((ROOT / name).read_text(encoding="utf-8") for name in EXAMPLES)
    for tag in ("taskrudder-v0.2.0", "ads-audit-v1.0.0"):
        assert "https://github.com/thongdn-it/skills/tree/" + tag in text
        assert "thongdn-it/skills" + "@" + tag not in text


def test_marketing_install_commands_pin_both_releases():
    for name in ("tvt-introduction-vi.md", "social-posts.md"):
        text = (ROOT / "resources/marketing" / name).read_text(encoding="utf-8")
        commands = [
            shlex.split(line) for line in text.splitlines() if line.strip().startswith("npx skills")
        ]
        assert len(commands) == 2
        for skill, tag in (("taskrudder", "taskrudder-v0.2.0"), ("ads-audit", "ads-audit-v1.0.0")):
            matching = [
                cmd
                for cmd in commands
                if "--skill" in cmd and cmd[cmd.index("--skill") + 1] == skill
            ]
            assert len(matching) == 1
            command = matching[0]
            assert command[:3] == ["npx", "skills@1.11.0", "add"]
            assert f"https://github.com/thongdn-it/skills/tree/{tag}" in command
            assert "--no-config" in command and "--no-telemetry" in command
