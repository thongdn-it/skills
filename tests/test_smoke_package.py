import importlib.util
from pathlib import Path
from zipfile import ZipFile

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("smoke_package", ROOT / "tools/smoke_package.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_rejects_unsafe_archive(tmp_path):
    archive = tmp_path / "unsafe.zip"
    with ZipFile(archive, "w") as z:
        z.writestr("taskrudder/../../escape", "data")
    with pytest.raises(ValueError, match="unsafe"):
        module.smoke(archive)
