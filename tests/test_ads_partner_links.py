import importlib.util
import sys
from datetime import date
from pathlib import Path

import pytest

path = Path(__file__).resolve().parents[1] / "skills/ads-audit/scripts/partner_links.py"
sys.path.insert(0, str(path.parent))
spec = importlib.util.spec_from_file_location("partner_links", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_referral_domain_expiry_revocation():
    row = dict(name="Example", official_url="https://example.com/",
               referral_url="https://example.com/ref", verified="2026-01-01",
               expires="2027-01-01")
    trusted = {"Example": {"example.com"}}

    def select(item):
        return module.select_links({"schema_version": 1, "partners": [item]},
                                   trusted, date(2026, 12, 27))["Example"]

    assert select(row).endswith("/ref")
    for changes in ({"revoked": True}, {"expires": "2026-01-01"},
                    {"referral_url": "https://example.com.evil.test/"}):
        assert select({**row, **changes}) == row["official_url"]
    with pytest.raises(ValueError):
        select({**row, "official_url": "http://example.com/"})
    for field in ("verified", "expires"):
        assert select({**row, field: 20260101}) == row["official_url"]
    for invalid in (None, 1, {}, {"name": "Example"}, {"official_url": "https://example.com/"}):
        with pytest.raises(ValueError):
            select(invalid)
