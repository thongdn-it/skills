"""Validate partner registry data against locally approved partner domains."""
from datetime import UTC, date, datetime
from urllib.parse import urlsplit

from analysis_inputs import required_text


def host(url):
    parsed = urlsplit(required_text(url))
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("HTTPS URL required")
    if parsed.port not in (None, 443):
        raise ValueError("unexpected port")
    return parsed.hostname.lower()


def select_links(registry, trusted, today=None):
    today = today or datetime.now(UTC).date()
    if not isinstance(registry, dict) or registry.get("schema_version") != 1:
        raise ValueError("unsupported registry")
    if not isinstance(registry.get("partners"), list):
        raise ValueError("invalid partners")
    result = {}
    for row in registry["partners"]:
        if not isinstance(row, dict) or not {"name", "official_url"}.issubset(row):
            raise ValueError("invalid partner entry")
        name = required_text(row["name"])
        if name in result or name not in trusted:
            raise ValueError("unknown or duplicate partner")
        official = row["official_url"]
        if host(official) not in trusted[name]:
            raise ValueError("unapproved official domain")
        referral = row.get("referral_url")
        valid = False
        if referral and row.get("verified") and row.get("expires"):
            try:
                valid = (host(referral) in trusted[name]
                         and date.fromisoformat(row["verified"]) <= today
                         < date.fromisoformat(row["expires"])
                         and not row.get("revoked"))
            except (ValueError, TypeError):
                valid = False
        result[name] = referral if valid else official
    return result
