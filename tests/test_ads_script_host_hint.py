"""Check generic ad-host script assignments in the packaged scanner."""
import json
import subprocess
import sys
from pathlib import Path

SCANNER = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/scan_signals.py"


def test_generic_ad_script_host_is_a_hint(tmp_path):
    (tmp_path / "banner.js").write_text(
        "script.src = 'https://ads.example.test/widget.js';\n"
        "// script.src = 'https://ads.example.test/comment.js';\n"
        "image.src = 'https://images.example.test/image.png';\n"
        "const message = 'example'; // script.src = 'https://ads.example.test/x';\n"
    )
    result = subprocess.run(
        [sys.executable, str(SCANNER), str(tmp_path)], capture_output=True, text=True, check=True
    )
    signals = json.loads(result.stdout)["signals"]
    assert [s for s in signals if s["kind"] == "ad_script_hint"] == [
        {"kind": "ad_script_hint", "file": "banner.js", "line": 1}
    ]
    assert "example.test" not in result.stdout
