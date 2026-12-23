"""Keep host-specific invocation and troubleshooting guidance available in both languages."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_ads_host_guidance_covers_discovery_and_activation():
    english = (ROOT / "skills/ads-audit/README.md").read_text(encoding="utf-8")
    vietnamese = (ROOT / "skills/ads-audit/README.vi.md").read_text(encoding="utf-8")
    for section in (english, vietnamese):
        for instruction in (
            "$ads-audit",
            "/ads-audit",
            "/skills list",
            "/skills reload",
            ".claude/skills/ads-audit/SKILL.md",
            ".gemini/skills/ads-audit/SKILL.md",
            "Upload plugin",
            "SKILL.md",
            "https://support.google.com/gemini/answer/17094296",
            "https://support.claude.com/en/articles/12512180-use-skills-in-claude",
        ):
            assert instruction in section
    skill = (ROOT / "skills/ads-audit/SKILL.md").read_text(encoding="utf-8")
    assert "name: ads-audit\n" in skill.split("---", maxsplit=2)[1]
