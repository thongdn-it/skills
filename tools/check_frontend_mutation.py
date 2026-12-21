"""Check that the isolated filter test detects a fault, then passes twice."""

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "tests/fixtures/frontend"


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="frontend-mutation-") as temp:
        root = Path(temp)
        for relative in ("shared/items.ts", "tests/items.test.ts"):
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, target)
        (root / "node_modules").symlink_to(ROOT / "node_modules", target_is_directory=True)
        (root / "package.json").write_text('{"type":"module"}\n')
        source = root / "shared/items.ts"
        original = source.read_text()
        needle = "return items.filter(item => item.name.toLowerCase().includes(term));"
        assert needle in original
        source.write_text(original.replace(needle, "return [];"))
        command = [str(ROOT / "node_modules/.bin/vitest"), "run", "tests/items.test.ts"]
        failed = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=120)
        assert failed.returncode != 0 and "failed" in (failed.stdout + failed.stderr).lower()
        source.write_text(original)
        for _ in range(2):
            subprocess.run(command, cwd=root, check=True, capture_output=True, timeout=120)
        print("mutation: detected; restored fixture: PASS twice")


if __name__ == "__main__":
    main()
